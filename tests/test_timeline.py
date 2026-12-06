import array
import importlib.util
import json
import tempfile
import unittest
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("timeline", ROOT / "scripts/check_timeline.py")
timeline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(timeline)


class Timeline(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        pcm = array.array("h", [(i * 17) % 20000 - 10000 for i in range(1000)])
        self.pcm = pcm.tobytes()
        self.assembly = self.pcm[:800] + self.pcm[1000:]
        self.wav("source.wav", self.pcm)
        self.wav("speech.wav", self.assembly)
        self.plan = {
            "schema_version": 1, "sample_rate": 1000, "speech_wav": "speech.wav",
            "sources": [{"id": "mic", "path": "source.wav"}],
            "cuts": [{"id": "hook", "source": "mic", "start": 0, "end": 400},
                     {"id": "ending", "source": "mic", "start": 500, "end": 1000}],
            "words": [{"id": key, "text": text, "start": start, "end": start + 30}
                      for key, text, start in [("a", "starting", 10), ("b", "from", 100),
                                               ("c", "now", 450), ("d", "choose", 700)]],
            "spoken_word_ids": ["a", "b", "c", "d"],
            "captions_enabled": True,
            "captions": [{"start": 0, "end": 400, "word_ids": ["a", "b"]},
                         {"start": 400, "end": 900, "word_ids": ["c", "d"]}],
            "framing_events": [{"at": 0, "framing": "wide-geometry"}],
            "protected_performances": [{"source": "mic", "start": 500, "end": 1000, "steady_framing": True}],
            "max_duration_samples": 1000,
        }

    def wav(self, name, pcm):
        with wave.open(str(self.root / name), "wb") as stream:
            stream.setnchannels(1)
            stream.setsampwidth(2)
            stream.setframerate(1000)
            stream.writeframes(pcm)

    def check(self):
        path = self.root / "timeline-review.json"
        path.write_text(json.dumps(self.plan))
        return timeline.check(path)

    def test_current_plan_and_pcm_are_fingerprinted(self):
        result = self.check()
        self.assertTrue(result["ok"])
        self.assertEqual(result["samples"], 900)
        self.assertEqual(result["protected_performances"][0]["output_start"], 400)
        self.assertEqual(len(result["raw_assembly_sha256"]), 64)

    def test_inserted_join_padding_rejected(self):
        self.wav("speech.wav", self.assembly[:800] + b"\0" * 40 + self.assembly[800:])
        with self.assertRaisesRegex(ValueError, "length"):
            self.check()

    def test_interior_audio_mutation_rejected(self):
        self.wav("speech.wav", self.assembly[:1100] + b"\0\0" + self.assembly[1102:])
        with self.assertRaisesRegex(ValueError, "differs"):
            self.check()

    def test_equal_truncated_wavs_do_not_establish_pcm_identity(self):
        self.plan["cuts"] = [{"id": "all", "source": "mic", "start": 0, "end": 1000}]
        self.plan["max_duration_samples"] = 1100
        self.wav("speech.wav", self.pcm)
        for name in ("source.wav", "speech.wav"):
            p = self.root / name
            p.write_bytes(p.read_bytes()[:-600])
        with self.assertRaisesRegex(ValueError, "Truncated"):
            self.check()

    def test_protected_span_cannot_hide_in_excluded_ramp(self):
        self.plan["edge_ramp_samples"] = 5
        self.plan["protected_performances"] = [{"source": "mic", "start": 500, "end": 503}]
        with self.assertRaisesRegex(ValueError, "entirely"):
            self.check()

    def test_ramp_exclusions_are_reported_not_called_identical(self):
        self.plan["edge_ramp_samples"] = 5
        proof = self.check()["protected_performances"][0]
        self.assertEqual(proof["excluded_lead_samples"], 5)
        self.assertEqual(proof["excluded_tail_samples"], 5)

    def test_caption_cannot_vanish_after_only_the_onset(self):
        self.plan["captions"][0]["end"] = 101
        with self.assertRaisesRegex(ValueError, "finishes"):
            self.check()

    def test_overlapping_word_spans_are_visible_for_review(self):
        self.plan["words"][0]["end"] = 120
        self.assertEqual(self.check()["word_overlap_review_required"][0]["boundary_overrun_samples"], 20)

    def test_truncated_excluded_ramp_still_fails(self):
        self.plan["edge_ramp_samples"] = 5
        p = self.root / "speech.wav"
        p.write_bytes(p.read_bytes()[:-2])
        with self.assertRaisesRegex(ValueError, "Truncated"):
            self.check()

    def test_caption_tolerance_cannot_put_entire_event_after_word(self):
        self.plan["caption_tolerance_samples"] = 100
        self.plan["captions"][0]["start"] = 80
        with self.assertRaisesRegex(ValueError, "finishes"):
            self.check()

    def test_stale_choose_timestamp_cannot_reorder_inserted_words(self):
        self.plan["words"][-1].update(start=120, end=160)
        with self.assertRaisesRegex(ValueError, "canonical spoken order"):
            self.check()

    def test_missing_caption_word_rejected(self):
        self.plan["captions"][1]["word_ids"] = ["d"]
        with self.assertRaisesRegex(ValueError, "order/coverage"):
            self.check()

    def test_caption_reordering_rejected(self):
        self.plan["captions"][1]["word_ids"] = ["d", "c"]
        with self.assertRaisesRegex(ValueError, "order/coverage"):
            self.check()

    def test_late_caption_rejected(self):
        self.plan["captions"][0]["start"] = 200
        with self.assertRaisesRegex(ValueError, "word onset"):
            self.check()

    def test_continuous_ending_cannot_be_subdivided_even_without_a_gap(self):
        self.plan["cuts"][-1]["end"] = 750
        self.plan["cuts"].append({"id": "fragment", "source": "mic", "start": 750, "end": 1000})
        with self.assertRaisesRegex(ValueError, "uninterrupted"):
            self.check()

    def test_continuous_ending_cannot_gain_a_punch_in(self):
        self.plan["framing_events"].append({"at": 600, "framing": "tight-geometry"})
        with self.assertRaisesRegex(ValueError, "framing change"):
            self.check()

    def test_explicit_no_caption_override(self):
        self.plan["captions_enabled"] = False
        self.plan["captions"] = []
        self.assertTrue(self.check()["ok"])

    def test_project_path_escape_rejected(self):
        self.plan["speech_wav"] = "../elsewhere.wav"
        with self.assertRaisesRegex(ValueError, "escapes"):
            self.check()

    def test_strict_runtime_limit(self):
        self.plan["max_duration_samples"] = 900
        with self.assertRaisesRegex(ValueError, "runtime"):
            self.check()


if __name__ == "__main__":
    unittest.main()
