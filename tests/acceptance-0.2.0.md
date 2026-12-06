# Framecut 0.2.0 acceptance scope

## Independent decision review

A fresh GPT-6.2 Sol agent read the public skill and routed references, without the private editing skill, private project files, prior conversation or hidden behavioral review criteria. It answered scenarios 11–16 before seeing their grading criteria. This was a decision exercise, not another media edit.

| Case | Observed decision |
| --- | --- |
| Redundant hook and lost context | Remove the restatement; preserve the reveal; restore the shortest recorded antecedent and clear future-video topic; budget whole optional middle thoughts. |
| Small delayed joins | Reject the 250 ms pass; inspect every local onset/decay, preserve quiet consonants and intentional closing breaths. |
| Inserted words and stale ASR | Keep canonical `starting → from → now → choose` order; repair the neighboring span and rebuild both captions and sidecar. |
| Natural ending versus effect quota | Preserve a continuous take and steady framing where performance warrants it; do not inherit another creator's clock ritual. |
| Claims about an approved demo | Distinguish a corrected accepted example, mechanical checks, creator review, missing agent listening and unverified first-pass/VM coverage. |
| Narrow preamble correction | Remove only the named passage from the latest baseline; retain its selected anecdote and compare ordered words against that exact change. |

The reviewer also found checker holes involving truncated WAV payloads, excluded ramps and caption tail coverage. Those were corrected with regression cases, including physical PCM-end reads even inside excluded ramps, explicit protected-range exclusions, caption/word interval intersection and tail checks. Adjacent word-boundary overruns remain visible for review rather than being silently sorted or clamped away.

## Executable coverage

The test suite covers format/snapshot safety, asset provenance and prohibited generated imagery, source PCM identity and length, truncated data, runtime, canonical caption order/coverage, stale overlapping timing, protected continuous source ranges, steady framing and explicit caption overrides. A runnable synthetic adapter fixture exercises the actual CLI on Windows and Linux CI. Synthetic PCM proves mechanical behavior only.

## Approved historical example

The V3 demonstration is the unchanged creator-approved file identified in [example.json](../formats/elson-classic/example.json). Its original full decode, processed-audio identity, source-image comparison and continuous-ending proof passed. The initial edit did not meet the creator's expectations; V3 followed corrections. This evidence does not establish broad first-pass reliability.

The new timeline checker was also exercised against an adapter of the historical renderer's real raw assembly and timing metadata. Raw source-sample identity and exact assembly length succeeded, but the **complete new gate did not pass the historical word-timing metadata**. Two legacy word-end spans conflict with caption coverage: “relationships” and the combined “used to follow” token. The saved assembled transcription gives more precise endings than those old source timestamps. It also suggests a possible short caption-tail discrepancy around 1:04.676–1:04.900, pending direct playback review. The creator-approved media has not been silently changed, and it is not labelled as passing the newly introduced caption gate.

This finding is a reason to validate current ordered word spans before future renders. Do not loosen the gate or rewrite historical ASR to manufacture a pass. Keep creator acceptance, historical media checks, current mechanical checks and unresolved perceptual checks separate.

## Still unverified

Another fresh real edit under the updated workflow; agent-side subjective listening; a completed full VM editing run; broad input coverage including single-phone and discontinuous pickup media; consistently strong first-pass judgment. Passing unit tests or these six decision cases does not establish those outcomes.
