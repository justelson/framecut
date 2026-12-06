"""Check raw speech assembly, ordered captions and protected performances. No network."""
import argparse
import hashlib
import json
import sys
import wave
from contextlib import ExitStack
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def integer(value, label):
    require(type(value) is int and value >= 0, label + " must be a nonnegative integer sample index")
    return value


def span(row, limit, label):
    start, end = integer(row["start"], label), integer(row["end"], label)
    require(start < end <= limit, label + " is empty or outside its audio")
    return start, end


def local(root, value):
    require(isinstance(value, str) and bool(value), "Expected a relative audio path")
    path = root / value
    require(not Path(value).is_absolute() and path.resolve().is_relative_to(root.resolve()), "Audio path escapes project")
    require(path.is_file(), "Missing audio: " + value)
    return path


def digest(path):
    with path.open("rb") as handle:
        h = hashlib.sha256()
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(block)
        return h.hexdigest()


def same_audio(source, assembly, source_start, output_start, count):
    source.setpos(source_start)
    assembly.setpos(output_start)
    while count:
        n = min(count, 65536)
        source_bytes, assembly_bytes = source.readframes(n), assembly.readframes(n)
        expected = n * source.getnchannels() * source.getsampwidth()
        require(len(source_bytes) == expected and len(assembly_bytes) == expected, "Truncated PCM data does not match declared WAV frame count")
        require(source_bytes == assembly_bytes, "Raw speech differs from selected source samples (gap, retime, cut or processing)")
        count -= n


def readable_pcm_end(stream):
    require(stream.getnframes() > 0, "Empty PCM stream")
    stream.setpos(stream.getnframes() - 1)
    require(len(stream.readframes(1)) == stream.getnchannels() * stream.getsampwidth(),
            "Truncated PCM data at declared end, including excluded ramp samples")


def check(path):
    path = path.resolve()
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    require(data.get("schema_version") == 1, "Unsupported timeline schema")
    rate = integer(data["sample_rate"], "sample_rate")
    require(rate > 0, "Sample rate must be positive")
    ramp = integer(data.get("edge_ramp_samples", 0), "edge_ramp_samples")
    require(ramp <= rate // 100, "Only outer de-click ramps of at most 10 ms may be excluded")
    tolerance = integer(data.get("caption_tolerance_samples", 0), "caption_tolerance_samples")
    require(tolerance <= rate // 10, "Caption timing tolerance cannot exceed 100 ms")
    source_rows = data["sources"]
    cuts = data["cuts"]
    require(bool(source_rows) and bool(cuts), "Sources and cuts are required")
    sources, audio_hashes, mapped = {}, {}, []
    with ExitStack() as stack:
        assembled_path = local(path.parent, data["speech_wav"])
        assembly = stack.enter_context(wave.open(str(assembled_path), "rb"))
        shape = (assembly.getframerate(), assembly.getnchannels(), assembly.getsampwidth())
        require(shape[0] == rate and assembly.getcomptype() == "NONE", "Raw assembly must be uncompressed PCM at the declared sample rate")
        readable_pcm_end(assembly)
        for row in source_rows:
            require(isinstance(row["id"], str) and row["id"] and row["id"] not in sources, "Duplicate/invalid source ID")
            source_path = local(path.parent, row["path"])
            source = stack.enter_context(wave.open(str(source_path), "rb"))
            require((source.getframerate(), source.getnchannels(), source.getsampwidth()) == shape, "Decode selected source channels to the raw assembly's PCM format first")
            readable_pcm_end(source)
            sources[row["id"]] = source
            audio_hashes[row["id"]] = digest(source_path)
        cursor, seen = 0, set()
        for cut in cuts:
            require(isinstance(cut["id"], str) and cut["id"] and cut["id"] not in seen, "Duplicate/invalid cut ID")
            seen.add(cut["id"])
            require(cut["source"] in sources, "Unknown cut source")
            source = sources[cut["source"]]
            start, end = span(cut, source.getnframes(), "Cut " + cut["id"])
            require(end - start > 2 * ramp, "Cut too short for declared edge ramps")
            mapped.append({**cut, "output_start": cursor, "output_end": cursor + end - start})
            cursor += end - start
        require(cursor == assembly.getnframes(), "Assembly length must equal exact sum of selected samples; no inserted or missing samples")
        maximum = data.get("max_duration_samples")
        if maximum is not None:
            require(cursor < integer(maximum, "max_duration_samples"), "Assembly exceeds the requested strict runtime maximum")
        for cut in mapped:
            same_audio(sources[cut["source"]], assembly, cut["start"] + ramp,
                       cut["output_start"] + ramp, cut["end"] - cut["start"] - 2 * ramp)

    words = {}
    for word in data["words"]:
        require(isinstance(word["id"], str) and word["id"] and word["id"] not in words, "Duplicate/invalid word ID")
        require(isinstance(word["text"], str) and word["text"].strip(), "Empty word text")
        span(word, cursor, "Word " + word["id"])
        words[word["id"]] = word
    order = data["spoken_word_ids"]
    require(bool(order) and len(order) == len(set(order)) and set(order) == set(words), "Canonical spoken order must cover every word exactly once")
    starts = [words[key]["start"] for key in order]
    require(starts == sorted(starts), "Word timestamps contradict canonical spoken order; repair stale neighboring ASR timing, do not sort away the script")
    word_overlaps = [{"outgoing": a, "incoming": b, "boundary_overrun_samples": words[a]["end"] - words[b]["start"],
                      "overlap_samples": min(words[a]["end"], words[b]["end"]) - words[b]["start"]}
                for a, b in zip(order, order[1:]) if words[a]["end"] > words[b]["start"]]
    caption_ids, previous_end = [], 0
    enabled = data.get("captions_enabled", True)
    require(type(enabled) is bool, "captions_enabled must be boolean")
    if not enabled:
        require(not data["captions"], "Captions disabled but caption events exist")
    for caption in data["captions"]:
        start, end = span(caption, cursor, "Caption")
        require(start >= previous_end, "Overlapping or out-of-order captions")
        previous_end = end
        ids = caption["word_ids"]
        require(bool(ids) and all(key in words for key in ids), "Caption has empty/unknown word IDs")
        for key in ids:
            require(start - tolerance <= words[key]["start"] < end + tolerance,
                    "Caption does not cover its word onset: " + key)
            require(words[key]["end"] <= end + tolerance and end > words[key]["start"] and start < words[key]["end"],
                    "Caption ends before its spoken word finishes: " + key)
        caption_ids.extend(ids)
    if enabled:
        require(caption_ids == order, "Caption word order/coverage differs from canonical speech")

    events = data["framing_events"]
    require(events and events[0]["at"] == 0, "Framing events must start at sample 0")
    times = [integer(event["at"], "framing event") for event in events]
    require(times == sorted(set(times)) and times[-1] < cursor, "Invalid framing event order or range")
    for event in events:
        require(isinstance(event["framing"], str) and event["framing"], "Framing needs a stable geometry identifier")
    protected_results = []
    for item in data["protected_performances"]:
        require(item["source"] in sources, "Unknown protected source")
        start, end = span(item, sources[item["source"]].getnframes(), "Protected performance")
        containers = [cut for cut in mapped if cut["source"] == item["source"] and cut["start"] <= start and cut["end"] >= end]
        require(len(containers) == 1, "Protected performance must occur once inside one uninterrupted source cut")
        overlaps = [cut for cut in mapped if cut["source"] == item["source"] and cut["start"] < end and cut["end"] > start]
        require(len(overlaps) == 1, "Protected performance is duplicated elsewhere in the edit")
        cut = containers[0]
        a, b = cut["output_start"] + start - cut["start"], cut["output_start"] + end - cut["start"]
        verified_start, verified_end = max(start, cut["start"] + ramp), min(end, cut["end"] - ramp)
        require(verified_end > verified_start, "Protected performance lies entirely inside unverified edge ramps")
        steady = item.get("steady_framing", False)
        require(type(steady) is bool, "steady_framing must be boolean")
        if steady:
            prior = [event["framing"] for event in events if event["at"] <= a][-1]
            require(all(event["framing"] == prior for event in events if a < event["at"] < b), "Protected performance contains a framing change")
        protected_results.append({"source": item["source"], "output_start": a, "output_end": b,
                                  "verified_source_start": verified_start, "verified_source_end": verified_end,
                                  "excluded_lead_samples": verified_start - start, "excluded_tail_samples": end - verified_end})
    return {"ok": True, "plan_sha256": digest(path), "raw_assembly_sha256": digest(assembled_path),
            "source_pcm_sha256": audio_hashes, "samples": cursor, "duration_s": cursor / rate,
            "words": len(order), "word_overlap_review_required": word_overlaps, "protected_performances": protected_results,
            "limit": "Mechanical raw-assembly and timeline checks only; semantic continuity, phoneme decisions, cadence and final export need separate review."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("review", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.review), indent=2))
    except (ValueError, OSError, KeyError, TypeError, wave.Error, EOFError) as exc:
        parser.exit(1, str(exc) + "\n")


if __name__ == "__main__":
    main()
