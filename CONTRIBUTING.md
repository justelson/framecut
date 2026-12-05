# Contribute a format

Add a folder under formats with a stable ID, STYLE.md and style.json. Include repeatable editorial behavior, settings, exceptions and timestamped reference evidence. Include only assets you can redistribute with license and attribution. Link to an actual public demonstration. Never submit downloaded reference videos or private project data.

Add its ID, name, version, path, summary, demo URL and status to formats/catalog.json. Run python scripts/framecut.py validate . before submitting a pull request. The agent can prepare everything for a nontechnical creator, with their permission to publish.

Catalog review checks documentation, file safety, asset permissions, demo and the claimed fidelity evidence. Valid JSON does not establish accurate replication. Bump versions for updates. Existing users retain their approved snapshots until choosing an update.
When porting an established format, explicitly audit its prohibitions and asset sourcing rules against the original. A package is incomplete when its visual description survives but its "do not generate/substitute" constraints disappear. Classic assets must pass the sourcing and render-list audit in references/image-sourcing.md, including PNG/JPEG derivatives of generated drawings. Do not publish private reference instructions or histories as evidence.

For changes to editing decisions, run an independent review using [the behavioral cases](tests/behavior-cases.md) and document its limitations. For changes affecting media output, verify real rendered examples as well. Keep private chat evidence out of submissions.
