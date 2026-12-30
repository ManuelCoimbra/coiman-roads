import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import cmr_audit.data_quality as quality
from cmr_audit.cli import main


class DataQualityTests(unittest.TestCase):
    def schema(self):
        return {
            "schema_version": 1,
            "geometry_types": ["Point", "MultiPoint", "LineString", "MultiLineString", "Polygon", "MultiPolygon"],
            "verification_statuses": ["unverified", "provisional", "verified", "disputed", "stale", "unavailable", "unknown"],
            "required_geometry_metadata": ["purpose", "crs", "positional_accuracy_m", "source_ref", "capture_method", "observed_at", "verification_status"],
        }

    def feature(self, fid="a", coords=None):
        return {"id": fid, "geometry": {"type": "Point", "coordinates": coords or [-9.1, 38.7]},
            "geometry_metadata": {"purpose": "display", "crs": "OGC:CRS84", "positional_accuracy_m": 2,
                "source_ref": "synthetic", "capture_method": "fixture",
                "observed_at": "2026-01-01T12:00:00Z", "verification_status": "provisional"},
            "properties": {"label": "synthetic"}}

    def test_valid_fixture_passes(self):
        data = json.loads((ROOT / "tests/fixtures/geospatial/valid-feature-collection.json").read_text())
        result = quality.validate_collection(data, self.schema())
        self.assertEqual(result.errors, [])
        self.assertEqual(result.summary["features"], 1)

    def test_unclosed_polygon_fixture_fails(self):
        data = json.loads((ROOT / "tests/fixtures/geospatial/invalid-unclosed-polygon.json").read_text())
        result = quality.validate_collection(data, self.schema())
        self.assertIn("data.geometry.ring.unclosed", [f.code for f in result.errors])

    def test_duplicate_ids_are_errors(self):
        result = quality.validate_collection({"schema_version": 1, "dataset_id": "x",
            "features": [self.feature(), self.feature()]}, self.schema())
        self.assertIn("data.feature.id.duplicate", [f.code for f in result.errors])

    def test_duplicate_geometry_is_warning(self):
        result = quality.validate_collection({"schema_version": 1, "dataset_id": "x",
            "features": [self.feature("a"), self.feature("b")]}, self.schema())
        self.assertTrue(any(f.code == "data.geometry.duplicate" for f in result.warnings))

    def test_crs84_range_is_enforced(self):
        result = quality.validate_collection({"schema_version": 1, "dataset_id": "x",
            "features": [self.feature(coords=[181, 38])]}, self.schema())
        self.assertIn("data.geometry.coordinate.range", [f.code for f in result.errors])

    def test_mixed_dimensions_are_rejected(self):
        feature = self.feature()
        feature["geometry"] = {"type": "LineString", "coordinates": [[1, 2], [3, 4, 5]]}
        result = quality.validate_collection({"schema_version": 1, "dataset_id": "x", "features": [feature]}, self.schema())
        self.assertIn("data.geometry.dimension.mixed", [f.code for f in result.errors])

    def test_unknown_crs_skips_range_check(self):
        feature = self.feature()
        feature["geometry_metadata"]["crs"] = "EPSG:3763"
        result = quality.validate_collection({"schema_version": 1, "dataset_id": "x", "features": [feature]}, self.schema())
        self.assertFalse(any(f.code == "data.geometry.coordinate.range" for f in result.findings))
        self.assertTrue(any(f.code == "data.geometry.range.skipped" for f in result.findings))

    def test_cli_validates_fixture_read_only(self):
        schema = ROOT / "config/audit/schemas/geospatial-feature-collection.v1.json"
        fixture = ROOT / "tests/fixtures/geospatial/valid-feature-collection.json"
        with patch("builtins.print"):
            code = main(["data", "validate", "--schema", str(schema), "--input", str(fixture), "--format", "json"])
        self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
