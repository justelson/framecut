"""Local format validation and immutable snapshots. No network access."""
import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

ALLOWED = {".md", ".json", ".png", ".jpg", ".jpeg", ".webp", ".mp3", ".wav", ".ttf", ".otf", ".cube"}
MAX_BYTES = 25 * 1024 * 1024

def read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def contained(root, relative):
    if not isinstance(relative, str) or not relative or Path(relative).is_absolute():
        raise ValueError("Expected relative path")
    path = root / relative
    if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
        raise ValueError("Path escapes format root")
    return path

def inventory(root):
    result = {}
    size = 0
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            raise ValueError("Symlinks are not allowed")
        if path.is_file():
            if path.suffix.lower() not in ALLOWED:
                raise ValueError("Unsupported file type: " + path.name)
            size += path.stat().st_size
            if size > MAX_BYTES:
                raise ValueError("Format exceeds 25 MiB; link large demos externally")
            result[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result

def validate_style(root):
    if not (root / "STYLE.md").is_file():
        raise ValueError("Missing STYLE.md")
    data = read(root / "style.json")
    if data.get("schema_version") != 1:
        raise ValueError("Unsupported schema version")
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", data.get("id", "")):
        raise ValueError("Invalid format ID")
    if not re.fullmatch(r"\d+\.\d+\.\d+", data.get("version", "")):
        raise ValueError("Expected three-part version")
    for field in ("name", "description"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError("Missing " + field)
    if data.get("status") not in ("preview", "stable", "verified"):
        raise ValueError("Invalid status")
    demo = data.get("demo_url")
    if demo is not None and (not isinstance(demo, str) or not demo.startswith("https://")):
        raise ValueError("Demo must be an HTTPS URL")
    if data["status"] == "verified":
        evidence = data.get("verification_evidence")
        if not demo or not evidence or not contained(root, evidence).is_file():
            raise ValueError("Verified formats need a demo and evidence file; human review still required")
    assets = data.get("assets", [])
    if not isinstance(assets, list):
        raise ValueError("Assets must be a list")
    for asset in assets:
        if not isinstance(asset, dict) or not asset.get("license"):
            raise ValueError("Asset license required")
        if not contained(root, asset.get("path")).is_file():
            raise ValueError("Missing asset")
    inventory(root)
    return data

def fingerprint(files):
    return hashlib.sha256(json.dumps(files, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

def snapshot(source, destination):
    data = validate_style(source)
    if destination.exists():
        raise ValueError("Destination exists; choose a new version directory")
    if destination.resolve().is_relative_to(source.resolve()):
        raise ValueError("Snapshot must be outside source format")
    files = inventory(source)
    if "snapshot.json" in files:
        raise ValueError("Source is already a snapshot")
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, destination)
    if inventory(destination) != files:
        raise ValueError("Source changed while copying; snapshot is not valid")
    lock = {"schema_version": 1, "id": data["id"], "version": data["version"], "files": files, "fingerprint": fingerprint(files)}
    (destination / "snapshot.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")
    return lock

def verify(root):
    lock = read(root / "snapshot.json")
    files = inventory(root)
    files.pop("snapshot.json", None)
    if files != lock["files"] or fingerprint(files) != lock["fingerprint"]:
        raise ValueError("Snapshot changed; review and approve a new version")
    validate_style(root)
    return {"ok": True, "fingerprint": lock["fingerprint"]}

def validate(root):
    catalog = read(root / "formats/catalog.json")
    if catalog.get("schema_version") != 1 or not isinstance(catalog.get("formats"), list):
        raise ValueError("Invalid catalog")
    seen = set()
    for entry in catalog["formats"]:
        if entry["id"] in seen:
            raise ValueError("Duplicate catalog ID")
        seen.add(entry["id"])
        data = validate_style(contained(root / "formats", entry["path"]))
        for key in ("id", "name", "version", "demo_url", "status"):
            if entry.get(key) != data.get(key):
                raise ValueError("Catalog and format disagree on " + key)
    return {"ok": True, "formats": len(seen)}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("doctor")
    for name in ("validate", "verify", "inspect"):
        commands.add_parser(name).add_argument("path", type=Path)
    snap = commands.add_parser("snapshot")
    snap.add_argument("source", type=Path)
    snap.add_argument("destination", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "doctor":
            result = {"python": sys.version.split()[0], "ffmpeg": bool(shutil.which("ffmpeg")), "ffprobe": bool(shutil.which("ffprobe")), "agent_reach": bool(shutil.which("agent-reach")), "note": "Availability only; test an actual encode before editing"}
        elif args.command == "snapshot":
            result = snapshot(args.source.resolve(), args.destination.resolve())
        elif args.command == "verify":
            result = verify(args.path.resolve())
        elif args.command == "inspect":
            result = validate_style(args.path.resolve())
        else:
            result = validate(args.path.resolve())
        print(json.dumps(result, indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.exit(1, str(exc) + "\n")

if __name__ == "__main__":
    main()
