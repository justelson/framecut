"""Runnable adapter example using synthetic PCM, not a production video or listening test."""
import argparse
import array
import json
import sys
import wave
from pathlib import Path


def write_pcm(path, samples, rate):
    pcm = array.array("h", samples)
    if sys.byteorder != "little":
        pcm.byteswap()
    with wave.open(str(path), "wb") as output:
        output.setnchannels(1)
        output.setsampwidth(2)
        output.setframerate(rate)
        output.writeframes(pcm.tobytes())


def create(directory):
    # A real adapter obtains these objects from its active renderer. It must not
    # reconstruct a second editorial plan just to make the checker pass.
    rate = 1000
    source = [(i * 17) % 20000 - 10000 for i in range(1000)]
    cuts = [{"id": "opening", "source": "mic", "start": 0, "end": 400},
            {"id": "ending", "source": "mic", "start": 500, "end": 1000}]
    words = [{"id": key, "text": text, "start": start, "end": start + 30}
             for key, text, start in [("a", "starting", 10), ("b", "from", 100),
                                      ("c", "now", 450), ("d", "choose", 700)]]
    script_order = ["a", "b", "c", "d"]  # From the chosen script, not timestamp sort.
    captions = [{"start": 0, "end": 400, "word_ids": ["a", "b"]},
                {"start": 400, "end": 900, "word_ids": ["c", "d"]}]
    assembly = [sample for cut in cuts for sample in source[cut["start"]:cut["end"]]]
    directory.mkdir(parents=True, exist_ok=False)
    write_pcm(directory / "source.wav", source, rate)
    write_pcm(directory / "speech.wav", assembly, rate)
    review = {
        "schema_version": 1, "sample_rate": rate, "speech_wav": "speech.wav",
        "sources": [{"id": "mic", "path": "source.wav"}], "cuts": cuts,
        "words": words, "spoken_word_ids": script_order, "captions_enabled": True,
        "captions": captions, "framing_events": [{"at": 0, "framing": "full-source-frame"}],
        "protected_performances": [{"source": "mic", "start": 500, "end": 1000,
                                    "steady_framing": True}],
    }
    (directory / "timeline-review.json").write_text(json.dumps(review, indent=2) + "\n", encoding="utf-8")
    print(directory / "timeline-review.json")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("new_directory", type=Path)
    create(parser.parse_args().new_directory)
