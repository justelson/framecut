# Source the imagery the format actually requires

Elson Classic uses existing sourced images: licensed photographs, public-domain artwork, sculptures, historical portraits and archival material. Match each image to the actual spoken idea. Abstract ideas still need relevant sourced imagery; do not turn them into an automatically generated diagram deck. Do not repeat identical or near-duplicate images without approval. Keep full source images contained at their natural aspect ratios.

Do not generate substitute images, SVGs, drawings made with code, custom diagrams, mockups or text cards for Classic. This includes Pillow, Canvas, Matplotlib, HTML/CSS or SVG illustrations saved as PNG/JPEG. The restriction concerns origin and treatment, not the filename extension. "Original art," "rights-cleared," "placeholder," "metaphor" or "illustrated format" are not exceptions. Do not introduce prohibited imagery in a review preview. Normal spoken captions and explicitly requested factual labels are separate treatments; they cannot be used to disguise a generated insert.

Use permitted search/fetch/browser tools and inspect the actual downloaded image. Preserve its source page, rights/attribution, original file and transformation history. Check each file's rights; an entire site is not a blanket license. A creator-supplied existing image can remain private. Source accessibility and permission to edit do not alone authorize publication.

Before preview or final rendering, create an asset manifest from the actual render plan and run:

    python scripts/check_assets.py /project/assets.json

The manifest has `schema_version: 1`, `assets` and `used_asset_ids`. Every asset needs a unique `id`, relative `path`, SHA-256, `origin` (`existing_external` or `creator_supplied`), a factual `source` (HTTPS source page or existing creator-file reference), and a `rights` note. List `generated: false`, `lineage_origins` covering every original/derived input, and the actual `operations` (allowed here: download, copy, decode, contain_resize, format_convert, color_convert). A derived asset inherits the origin of its inputs. Mark generated origins truthfully; never relabel them to pass the gate. Source files stay available for visual comparison. `used_asset_ids` must list every image used by the renderer, including previews and ending inserts. Bind the renderer's actual asset IDs to that list; a separate approved-looking manifest does not validate other files.

The audit rejects missing provenance, declared generation, prohibited transformations, SVG content even under a raster filename, changed bytes and unlisted assets. It checks the supplied record and file signatures; it cannot independently establish copyright, classify a photograph from pixels, or detect dishonest provenance. Inspect every decoded asset against its source and review the rendered contact sheet as well. On failure, stop the visual render, replace the offending asset and rerun the gate. Keep verified dialogue and unrelated approved work intact.

Different custom formats may need different explicitly requested source treatments. Record those instructions in that creator's format; do not silently relax Classic or a creator's stricter rule. This checker deliberately enforces Classic's existing-image policy and must not be represented as validation of other treatments.
