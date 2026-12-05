# Verify the edit

## Review before the full render

Use the actual selected speech and source context. Review every join plus the opening, ending, restarts and internal stalls. Record the outgoing word ending, incoming word onset, quiet duration, retained breath/pause reason and any repair. Recheck the assembled audio after tightening it.

Compare a fresh cut transcript with the approved spoken script, including complete beginning and ending. Inspect repeated starts, negations, quiet fragments and passages the creator disputed. ASR agreement cannot dismiss a known false-start complaint. Waveforms and transcripts complement listening; they cannot prove subjective cadence alone.

Check that every explicit recorded instruction has a disposition and every selected take matches the take map. Check meaningful setup before each question or reference. Confirm that a continuity repair still removes idle time and retakes. Verify protected gesture, joke and goodbye sequences in context.

Create a short encoded preview containing the actual repaired joins, difficult graphics, longest captions, gesture timing, punch-in and return. Inspect it at delivery resolution and a realistic viewing size. Do not spend another full render on a known-bad cut. When the creator delegates the edit, these are agent quality checks rather than new routine approval requests.

## Synchronization

Check visible speech and the matching audio together in the actual export at beginning, middle and end of each recording, and around every pickup and timestamp discontinuity. Comparing source waveforms and separately sampling picture does not establish the relationship between them.

Verify output frame times against the source timestamp map as well as audio sample ranges. Record remaining uncertainty if audiovisual playback is unavailable. Never claim a full listening/playback pass from a montage or a successful decode.

## Technical export

Repeat the speech-boundary and quiet-gap audit on the actual finished export, including every join, opening, ending and flagged internal pause. Compare with the repaired baseline and source context. Check that the final mix still exposes quiet words and has no new lead-in gaps, clipped endings or discarded fragments. Saving a pre-render waveform alone does not satisfy this final check.

Decode the complete video and audio and verify the final seconds. Check duration, dimensions, orientation, cadence, frame count and mapped sample ranges. Do not use -shortest to conceal truncated audio.

When stream-copying locked AAC, compare payload hashes, packet counts and timing including the last packets. Re-encoded audio needs fresh verification and cannot be called PCM-identical. Audio identity only proves preservation of the baseline; it does not establish that the baseline was a good edit.

Before joining independently rendered segments with stream copy, check codec configuration, profile, pixel format, dimensions, sample aspect, time base, frame cadence, field order and color metadata. Matching file extensions and nominal resolution are insufficient. Normalize incompatible segments or encode one consistent stream. Treat changes between hardware-encoded cuts and software-rendered zooms as a specific compatibility risk to test.

For reported dark frames or playback glitches, inspect the reported intervals with a full frame scan and an independent decoder. Test the target player when available. A software decode with no black frames does not disprove a player-specific glitch. Preserve approved audio and timing while repairing picture encoding. State which player/mode was tested and whether the original symptom was reproduced.

## Visual and format fidelity

Before any preview or final visual render, run the [image-source audit](image-sourcing.md) against every asset actually referenced by the render plan. Inspect each decoded image and its provenance. For Classic, reject generated diagrams, SVGs, mockups, text cards and programmatically drawn PNG/JPEG substitutes. Attractive placement and legible captions cannot compensate for the wrong asset type. Replacing only the opening image does not repair prohibited assets elsewhere. Stop a render when a newly reported violation affects it; preserve the locked dialogue while replacing all affected visuals.

Inspect every distinct visual beat and crop return, plus opening/middle/ending. Check face and hands, source aspect, caption bounds, clipping, obscured reveals, unexpected black frames and sound from inserts. Inspect transitions as sequences, not only stills.

Check the chosen style's treatment across the whole timeline. For Classic, inspect image coverage and purposeful punch-ins through the opening, middle and ending. Token examples of an effect do not establish the requested rhythm. A list of shot counts cannot substitute for seeing the result.

Compare explanatory cues against spoken triggers and gestures using [overlays](overlays.md). Confirm correct symbol, stable position when intended, readable hold, stacking order and behavior after recuts.

Verify faithful captions, deliberate wordplay and creator-corrected wording in the final render and sidecars. Keep source quotes and factual notes separate. New ASR results must not overwrite accepted caption corrections.
Check every newly protected creator moment in the actual export, with its spoken words and source/output interval. For example, retaining a clock image does not prove that a requested spoken time-check remains. Measure the final encoded runtime separately; satisfy both constraints.

## Delivery and honest status

Deliver one clearly identified current file per requested variant with usable links, duration and a brief change summary. Label superseded versions and their relationship. Preserve originals and approved versions unless their cleanup is authorized.

Save what was inspected, repaired and remains unverified. Keep technical integrity, waveform analysis, reference comparison, sampled frames and actual listening distinct. If a check cannot be performed, state its specific limit and continue independent checks. A known unresolved clipping, sync or narrative defect means the affected version is still a draft. Do not present a generic "verified" stamp after checking only unrelated properties.
