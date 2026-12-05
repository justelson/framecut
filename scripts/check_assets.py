"""Audit Classic's declared image provenance and the files used by a render plan.

This is not a pixel classifier or a copyright determination. Source inspection
and rendered review remain required; dishonest provenance cannot be certified.
"""
import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit

ORIGINS = {"existing_external", "creator_supplied"}
OPERATIONS = {"download", "copy", "decode", "contain_resize", "format_convert", "color_convert"}


def digest(path):
    value = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def audit(manifest_path):
    manifest_path = Path(manifest_path).resolve()
    root = manifest_path.parent
    data = json.loads(manifest_path.read_text(encoding="utf-8-sig"))
    if data.get("schema_version") != 1:
        raise ValueError("Unsupported asset manifest version")
    assets = data.get("assets")
    used = data.get("used_asset_ids")
    if not isinstance(assets, list) or not assets:
        raise ValueError("Missing asset inventory")
    if not isinstance(used, list) or not used or any(not isinstance(x, str) for x in used):
        raise ValueError("List every image ID actually used by the renderer")
    seen = set()
    for asset in assets:
        if not isinstance(asset, dict):
            raise ValueError("Invalid asset record")
        name = asset.get("id")
        if not isinstance(name, str) or not name.strip() or name in seen:
            raise ValueError("Missing or duplicate asset ID")
        seen.add(name)
        origin = asset.get("origin")
        lineage = asset.get("lineage_origins")
        if origin not in ORIGINS or asset.get("generated") is not False:
            raise ValueError(f"{name}: generated or unknown image origin is forbidden in Classic")
        if (not isinstance(lineage, list) or not lineage
                or any(item not in ORIGINS for item in lineage)):
            raise ValueError(f"{name}: every derived input must have an existing-image origin")
        operations = asset.get("operations")
        if (not isinstance(operations, list)
                or any(op not in OPERATIONS for op in operations)):
            raise ValueError(f"{name}: missing history or prohibited image-making operation")
        source, rights = asset.get("source"), asset.get("rights")
        if not isinstance(source, str) or not source.strip() or not isinstance(rights, str) or not rights.strip():
            raise ValueError(f"{name}: factual source and rights note required")
        if origin == "existing_external":
            url = urlsplit(source)
            if url.scheme != "https" or not url.hostname or url.username or url.password:
                raise ValueError(f"{name}: expected an HTTPS source page without credentials")
        relative = asset.get("path")
        if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
            raise ValueError(f"{name}: expected a relative asset path")
        path = root / relative
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            raise ValueError(f"{name}: asset path escapes project inventory")
        if path.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
            raise ValueError(f"{name}: unsupported insert format; SVG is forbidden")
        with path.open("rb") as stream:
            header = stream.read(16)
        raster = (header.startswith(b"\x89PNG\r\n\x1a\n")
                  or header.startswith(b"\xff\xd8\xff")
                  or (header.startswith(b"RIFF") and header[8:12] == b"WEBP"))
        if not raster:
            raise ValueError(f"{name}: not a supported raster file (a renamed SVG is still forbidden)")
        if digest(path) != asset.get("sha256"):
            raise ValueError(f"{name}: bytes changed or SHA-256 is missing")
    unknown = set(used) - seen
    if unknown:
        raise ValueError("Render uses unreviewed assets: " + ", ".join(sorted(unknown)))
    return {"ok": True, "assets": len(assets), "used_assets": len(set(used)),
            "scope": "Declared provenance, image signatures, hashes and supplied render IDs; source and visual review still required"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(audit(args.manifest), indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.exit(1, str(exc) + "\n")


if __name__ == "__main__":
    main()
