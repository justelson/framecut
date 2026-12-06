import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("framecut", ROOT / "scripts/framecut.py")
fc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fc)

class Formats(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual(fc.validate(ROOT)["formats"], 1)

    def test_snapshot_survives_source_changes_and_detects_tampering(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "source"
            fc.shutil.copytree(ROOT / "formats/elson-classic", source)
            target = Path(folder) / "saved"
            fc.snapshot(source, target)
            (source / "STYLE.md").write_text("changed upstream")
            self.assertTrue(fc.verify(target)["ok"])
            with self.assertRaises(ValueError):
                fc.snapshot(source, target)
            (target / "STYLE.md").write_text("unapproved change")
            with self.assertRaises(ValueError):
                fc.verify(target)

    def test_catalog_cannot_escape(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            (root / "formats").mkdir()
            (root / "formats/catalog.json").write_text(json.dumps({"schema_version": 1, "formats": [{"id": "escape", "path": "../../escape"}]}))
            with self.assertRaises(ValueError):
                fc.validate(root)

    def test_release_statuses_and_invalid_status(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "format"
            fc.shutil.copytree(ROOT / "formats/elson-classic", root)
            data = fc.read(root / "style.json")
            for status in ("preview", "stable", "unknown"):
                with self.subTest(status=status):
                    data["status"] = status
                    (root / "style.json").write_text(json.dumps(data))
                    if status == "unknown":
                        with self.assertRaises(ValueError):
                            fc.validate_style(root)
                    else:
                        fc.validate_style(root)

    def test_verified_needs_evidence(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "format"
            fc.shutil.copytree(ROOT / "formats/elson-classic", root)
            data = fc.read(root / "style.json")
            data["status"] = "verified"
            (root / "style.json").write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                fc.validate_style(root)

    def test_scripts_rejected_from_formats(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "format"
            fc.shutil.copytree(ROOT / "formats/elson-classic", root)
            (root / "run.py").write_text("print('no')")
            with self.assertRaises(ValueError):
                fc.validate_style(root)

if __name__ == "__main__":
    unittest.main()
