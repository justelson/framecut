# Check the actual speech and caption timeline

The agent generates this review file and runs the checker. Do not ask the creator to fill it in or understand sample indices. Use it before expensive picture rendering and again after changing speech, caption timing/order or protected performance framing:

```text
python scripts/check_timeline.py PROJECT/timeline-review.json
```

The checker verifies raw PCM source selection, cumulative sample length, canonical word order, caption coverage/timing and uninterrupted protected performances. Its report fingerprints the plan, source PCM and raw assembly. It does **not** detect phonemes, infer missing premises, measure good taste, listen to audio, verify pictures or certify the final mux. Pair it with the editorial and final-export checks. Never use its `ok` result to dismiss a creator's pacing complaint.

Inspect any `word_overlap_review_required` entries against the speech: these flag overruns at adjacent canonical word boundaries, with both the overrun and actual pair intersection in samples. They are not a list of every overlapping pair. Approximate ASR endings can overlap despite correct order, but stale spans also cause real caption errors. The report identifies exact protected sample ranges compared and any outer ramp samples excluded. Those excluded edges still require phoneme inspection; the checker verifies their physical presence but does not prove a particular fade shape or full-edge byte identity.

## Runnable adapter example

```text
python examples/timeline-review.py work/timeline-self-test
python scripts/check_timeline.py work/timeline-self-test/timeline-review.json
```

Use a new output directory. The example connects a small renderer's actual cut/word/caption arrays to the checker and produces a passing fixture. It uses synthetic PCM with illustrative word labels; it proves the mechanical wiring, not speech recognition or editorial quality. Adapt its export mapping to the real renderer and feed the actual selected-channel decoded source and raw assembly. This is not a native importer for arbitrary editing apps. The creator never needs to run these commands.

## Input contract

Generate the JSON from the renderer's current timeline, not a parallel manually maintained copy. All time fields below are nonnegative integer **audio sample indices**, with exclusive `end`. Source spans use the named source's clock; words, captions and framing events use the assembled output clock. No universal runtime or pause threshold is imposed.

| Field | Contract |
| --- | --- |
| `schema_version` | `1` |
| `sample_rate` | Common PCM sample rate, such as `48000` |
| `speech_wav` | Project-relative raw assembled WAV, before high-pass, limiting or mixing |
| `sources` | Objects with unique `id` and project-relative decoded PCM WAV `path`; match channel selection, sample format and rate to the assembly |
| `cuts` | Output-ordered objects with unique `id`, `source`, `start`, `end`; output starts are the exact cumulative lengths, with no padding or retiming |
| `edge_ramp_samples` | Optional de-click ramp allowance, default 0; at most 10 ms at each cut's **outer edges**. All remaining samples must match source bytes |
| `words` | Objects with unique `id`, `text`, output `start`, `end`; retain accepted wording while repairing approximate timestamps |
| `spoken_word_ids` | IDs in the independently selected spoken-script order. Do not derive this by sorting suspect ASR timestamps |
| `captions_enabled` | Boolean, default true; a false override requires an empty `captions` list |
| `captions` | Non-overlapping output `start`, `end`, `word_ids`; concatenating their word IDs must reproduce `spoken_word_ids` exactly |
| `caption_tolerance_samples` | Optional boundary tolerance for frame quantization, default 0; no more than 100 ms. Caption/word intervals must still intersect. Use only the measured renderer requirement, normally at most one output frame |
| `framing_events` | Ordered objects with output `at` and `framing`; first event is at 0. `framing` is a stable identifier derived from actual crop/transform geometry, not a cosmetic label hiding different crops |
| `protected_performances` | Objects with `source`, source `start`, `end`, optional boolean `steady_framing`. Each span must occur once within one continuous source cut. Use an empty list when no such unit is appropriate |
| `max_duration_samples` | Optional strict upper bound only when requested; the final encoded duration still needs checking |

Captions render their text from these same word IDs; compare the actual burned text and sidecar with that list. An external renderer needs an adapter to this small contract. Existing Framecut project records and other renderer formats are not automatically converted. Preserve the original ASR response separately; do not falsify it to satisfy a check.

Continuous raw PCM identity establishes preserved samples and original pauses, not an approved sound mix. Compare final audio against the locked **processed** mix separately. Verify protected framing in the real export as well as its timeline description. If a renderer needs an audio edit inside a protected span, resolve that editorial conflict rather than deleting the protection from the review file.

For a speech repair, compare the ordered word IDs/text with the latest accepted script minus the exact authorized change. Review every changed boundary with source context. Reuse a previous report only when its plan and audio hashes still match; a file named `passed.json` from an earlier cut is not current evidence.
