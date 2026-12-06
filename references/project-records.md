# Save editing decisions and track project files

Create a separate project directory with work and delivery folders. Save source hashes and probes, raw and normalized word timestamps, take map, recorded editing directions, exact source-to-output cut map, captions and accepted spelling corrections, visual cues, synchronization maps, asset provenance, dialogue/mix hashes, encoder settings and verification evidence.

Save framecut-edit.json with schema_version, project_id, pinned style fingerprint, approval or delegated editorial scope, sources, selected take intervals, source sample ranges, output sample positions, sample rates, source picture timestamps and discontinuities, rational frame rate, protected intervals, one-video overrides, visual/caption cues, authorized audio, output versions and verification references. State time units explicitly.

Every direction or correction needs a concrete target and an observable result. For example, keep a continuous ending from its first word through the return gesture, then record which exported interval proves it. Do not use a checkbox marked complete as evidence.
Maintain a current instruction ledger during the edit. Record added constraints, their scope, protected source/output intervals and final verification. Preserve already accepted speech during a visual-only correction. A creator's signature time-check can be protected for the current edit or saved as their personal preference when requested; it does not become a requirement for everyone installing Framecut.

Save the compact claim/setup/example/turn/payoff map and retained antecedents used to select the script. Save canonical spoken word IDs separately from ASR timestamps, so a timing correction cannot reorder the intended speech. Generate [timeline-review.json](timeline-checks.md) from the actual current renderer inputs, not a second hand-written plan. Store the checker output with its input hashes and invalidate it when the plan or raw assembly changes. Continuous performance and steady-framing intervals are explicit project constraints.

When captions or another optional treatment are disabled, record that explicit state and omit its production artifacts. Do not generate a sidecar or burn in captions merely to fill the record.

Save the creator profile in a reusable local location with a style snapshot, approved sample, permanent preferences and accepted spelling/wordplay. Keep one-video overrides in their project. Do not rely on chat memory for required settings.

A portable decision record preserves edit intent. It does not claim native import support in another application.

## Storage ownership

Maintain a project file inventory as files are created, including sources, proxies, extracted audio, downloads, review renders, segment caches, alternative versions, delivery packages and files placed outside the normal work directory. Mark shared assets and links from other projects. Associate each output with its source edit and version.

Before a large render, estimate temporary peak disk and memory requirements, inspect actual free space, and reuse valid intermediates. Fix local defects with a short sample and affected segments when the codec/timing permits. Do not accumulate a full set of 4K intermediates for every attempt without accounting for it.

Report whole-project size when asked, with source, work and exports separated. Distinguish logical size, allocated local bytes, hard links, cloud placeholders and shared media where relevant. Do not attribute a drive-wide change to editing or virtual-memory growth without measurements.

## Authorized cleanup

A new edit alone does not authorize deleting the last one. Honor an explicit cleanup request or a recorded standing instruction within its exact scope. Resolve "previous" and "current" to specific project IDs before moving anything. New incoming recordings and shared dependencies stay protected.

Inventory all requested source, work and final copies, including scratch directories. Use reversible disposal when requested. Verify resolved target paths, actual moved payloads and preserved exclusions. Stale Recycle Bin index records alone do not prove files are present. Measure disk free space again; moving files into the bin generally does not reclaim their storage yet.

If a batch is blocked, report what actually moved, what remains and why. Never bypass a deletion restriction. Do not silently abandon the remainder or expand to unrelated project caches. Stop project renders when the creator cancels that edit, then perform only the authorized cleanup.
