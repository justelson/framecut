import base64
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("check_assets", Path(__file__).resolve().parents[1] / "scripts/check_assets.py")
policy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)
PNG = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+aX1cAAAAASUVORK5CYII=")


class AssetPolicy(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.image = self.root / "source.png"
        self.image.write_bytes(PNG)
        self.record = {"id": "scene", "path": "source.png", "origin": "existing_external",
                       "generated": False, "lineage_origins": ["existing_external"],
                       "operations": ["download", "contain_resize"],
                       "source": "https://example.org/source-photo", "rights": "Test fixture",
                       "sha256": policy.digest(self.image)}

    def run_audit(self, used=None):
        path = self.root / "assets.json"
        path.write_text(json.dumps({"schema_version": 1, "assets": [self.record],
                                    "used_asset_ids": used or ["scene"]}))
        return policy.audit(path)

    def test_existing_image_and_creator_supplied_record(self):
        self.assertTrue(self.run_audit()["ok"])
        self.record.update(origin="creator_supplied", lineage_origins=["creator_supplied"], source="Creator's original photograph")
        self.assertTrue(self.run_audit()["ok"])

    def test_programmatic_png_is_not_a_sourced_image(self):
        self.record.update(origin="programmatic", generated=True)
        with self.assertRaisesRegex(ValueError, "origin"):
            self.run_audit()

    def test_generated_ancestor_and_drawing_operation_rejected(self):
        self.record["lineage_origins"] = ["existing_external", "svg_generated"]
        with self.assertRaisesRegex(ValueError, "derived input"):
            self.run_audit()
        self.record["lineage_origins"] = ["existing_external"]
        self.record["operations"] = ["draw_diagram", "format_convert"]
        with self.assertRaisesRegex(ValueError, "operation"):
            self.run_audit()

    def test_svg_disguised_as_raster_rejected(self):
        self.image.write_text('<svg xmlns="http://www.w3.org/2000/svg"/>')
        self.record["sha256"] = policy.digest(self.image)
        with self.assertRaisesRegex(ValueError, "renamed SVG"):
            self.run_audit()

    def test_unlisted_render_asset_rejected(self):
        with self.assertRaisesRegex(ValueError, "unreviewed"):
            self.run_audit(["scene", "unlisted-ending-card"])

    def test_missing_origin_and_changed_file_rejected(self):
        self.record.pop("generated")
        with self.assertRaisesRegex(ValueError, "origin"):
            self.run_audit()
        self.record["generated"] = False
        self.image.write_bytes(PNG + b"changed")
        with self.assertRaisesRegex(ValueError, "bytes changed"):
            self.run_audit()


if __name__ == "__main__":
    unittest.main()
