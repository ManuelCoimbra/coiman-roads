import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import cmr_audit
import cmr_audit.profiles as profiles

class SharedAuditCoreTests(unittest.TestCase):
    def test_aml_profile_preserves_198_pair_scope(self):
        profile = cmr_audit.load_profile("aml")
        self.assertEqual(len(profile["administrative_units"]), 18)
        self.assertEqual(len(profile["categories"]), 11)
        data = cmr_audit.load(ROOT / "data/research/aml-register.template.json")
        self.assertEqual(cmr_audit.validate(data, profile), ([], []))
        self.assertEqual(len(cmr_audit.gaps(data, profile)), 198)

    def test_generic_profile_uses_profile_defined_unit_fields(self):
        profile = {
            "schema_version": 1, "profile_id": "test", "region": "TEST",
            "administrative_unit_label": "district",
            "register_unit_field": "administrative_units",
            "source_unit_field": "administrative_units",
            "assessment_unit_field": "administrative_unit",
            "administrative_units": ["North", "South"],
            "categories": [{"id": "parks", "name": "Parks"}],
        }
        data = {
            "schema_version": 1, "profile_id": "test", "region": "TEST",
            "administrative_units": ["North", "South"],
            "categories": [{"id": "parks", "name": "Parks"}],
            "sources": [{
                "id": "north-parks", "title": "Parks", "publisher": "Test",
                "url": "https://example.org/parks", "administrative_units": ["North"],
                "categories": ["parks"], "source_type": "dataset", "checked_on": "2026-12-30",
                "licence": {"status": "open", "name": "CC0"}, "resource_id": "parks-1",
                "crs": "EPSG:4326", "feature_date_start": "2026-01-01",
            }],
            "assessments": [{
                "administrative_unit": "North", "category": "parks", "evidence": ["R"],
                "source_ids": ["north-parks"], "reviewed_on": "2026-12-30",
                "search_scope": "Synthetic profile fixture.",
            }],
        }
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "test.json").write_text(json.dumps(profile), encoding="utf-8")
            with patch.object(profiles, "PROFILE_DIR", Path(tmp)):
                loaded = cmr_audit.profile_for_register(data)
                self.assertEqual(cmr_audit.validate(data, loaded), ([], []))
                self.assertEqual(cmr_audit.gaps(data, loaded), [("South", "parks")])

    def test_profile_rejects_duplicate_administrative_units(self):
        profile = {
            "schema_version": 1, "profile_id": "test", "region": "TEST",
            "administrative_units": ["North", "North"],
            "categories": [{"id": "parks", "name": "Parks"}],
        }
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "test.json").write_text(json.dumps(profile), encoding="utf-8")
            with patch.object(profiles, "PROFILE_DIR", Path(tmp)):
                with self.assertRaises(cmr_audit.ProfileError):
                    cmr_audit.load_profile("test")

    def test_json_cli_reports_invalid_input_as_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            invalid = Path(tmp, "invalid.json")
            invalid.write_text("{broken", encoding="utf-8")
            result = subprocess.run(
                [sys.executable, "-m", "cmr_audit", "research", "validate",
                 "--profile", "aml", "--register", str(invalid), "--format", "json"],
                cwd=ROOT, capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 1)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["findings"][0]["finding_id"], "research-input-invalid-0001")

    def test_findings_receive_stable_ids(self):
        profile = cmr_audit.load_profile("aml")
        result = cmr_audit.audit({"schema_version": 1, "region": "AML"}, profile, "validate")
        self.assertTrue(result.errors)
        self.assertEqual(result.errors[0].finding_id, "research-register-error-0001")

    def test_shared_cli_emits_stable_json(self):
        result = subprocess.run(
            [sys.executable, "-m", "cmr_audit", "research", "validate",
             "--profile", "aml", "--register", str(ROOT / "data/research/aml-register.template.json"),
             "--format", "json"],
            cwd=ROOT, capture_output=True, text=True, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["schema_version"], 1)
        self.assertEqual(payload["scope"]["coverage_pairs"], 198)
        self.assertEqual(payload["summary"]["unassessed_pairs"], 198)
        self.assertEqual(payload["findings"], [])

if __name__ == "__main__":
    unittest.main()
