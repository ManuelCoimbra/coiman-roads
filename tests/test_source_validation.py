import json
import socket
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from cmr_audit.cli import main
from cmr_audit.reporting import render_json
from cmr_audit.source_validation import (SourceValidationError, load_source_schema,
                                          validate_source_document, validate_source_files)


SCHEMA_PATH = ROOT / "config/audit/schemas/lisboa-source-schemas.v1.json"
FIXTURES = ROOT / "tests/fixtures/lisboa_sources"


class LisboaSourceValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = load_source_schema(SCHEMA_PATH)

    def load_fixture(self, name):
        return json.loads((FIXTURES / name).read_text(encoding="utf-8"))

    def test_all_four_valid_source_families_pass(self):
        names = [
            "lisboa-general-toilets.valid.json",
            "lisboa-automatic-toilets.valid.json",
            "lisboa-playgrounds.valid.json",
            "lisboa-fire-stations.valid.json",
        ]
        for name in names:
            with self.subTest(fixture=name):
                result = validate_source_document(self.load_fixture(name), self.schema)
                self.assertEqual(result.errors, [])
                self.assertEqual(result.summary["features_checked"], 1)
                self.assertTrue(result.summary["structural_validation_only"])

    def test_invalid_fixtures_emit_stable_finding_codes(self):
        expected = {
            "missing-required-property.invalid.json": ("source.feature.property.missing", "error"),
            "duplicate-feature-id.invalid.json": ("source.feature.id.duplicate", "warning"),
            "wrong-geometry-type.invalid.json": ("source.geometry.type.invalid", "error"),
            "malformed-coordinates.invalid.json": ("source.geometry.coordinates.invalid", "error"),
            "invalid-date.invalid.json": ("source.feature.date.invalid", "error"),
            "missing-crs.invalid.json": ("source.crs.invalid", "error"),
            "conflicting-crs.invalid.json": ("source.crs.conflict", "error"),
            "unexpected-property.invalid.json": ("source.feature.property.unexpected", "warning"),
        }
        for fixture, (code, severity) in expected.items():
            with self.subTest(fixture=fixture):
                result = validate_source_document(self.load_fixture(fixture), self.schema)
                findings = [item for item in result.findings if item.code == code]
                self.assertTrue(findings, f"Expected finding {code}")
                self.assertTrue(all(item.severity == severity for item in findings))

    def test_unknown_crs_and_feature_survey_date_stay_unknown(self):
        result = validate_source_document(
            self.load_fixture("lisboa-general-toilets.valid.json"), self.schema
        )
        self.assertEqual(result.summary["declared_crs"], "unknown")
        service = result.summary["service_metadata"][0]
        self.assertEqual(service["crs"], "unknown")
        self.assertIsNone(service["feature_survey_date"])
        self.assertIsNone(service["service_data_edit_date"])

    def test_service_edit_date_is_separate_from_feature_survey_date(self):
        result = validate_source_document(
            self.load_fixture("lisboa-fire-stations.valid.json"), self.schema
        )
        service = result.summary["service_metadata"][0]
        self.assertEqual(service["service_data_edit_date"], "2026-10-30")
        self.assertIsNone(service["feature_survey_date"])

    def test_catalogue_and_service_provenance_records_remain_distinct(self):
        result = validate_source_document(
            self.load_fixture("lisboa-playgrounds.valid.json"), self.schema
        )
        self.assertEqual(
            result.summary["provenance_record_types"],
            ["catalogue_dataset", "catalogue_resource", "service_layer"],
        )

    def test_multiple_service_publications_remain_separate_and_advisory(self):
        result = validate_source_document(
            self.load_fixture("lisboa-playgrounds.valid.json"), self.schema
        )
        self.assertTrue(any(
            item.code == "source.provenance.service_layer.multiple"
            for item in result.warnings
        ))
        self.assertEqual(len(result.summary["service_metadata"]), 2)
        self.assertEqual(result.summary["service_metadata"][1]["crs"], "unknown")

    def test_duplicate_feature_ids_remain_advisory(self):
        result = validate_source_document(
            self.load_fixture("duplicate-feature-id.invalid.json"), self.schema
        )
        self.assertFalse(any(item.code == "source.feature.id.duplicate" for item in result.errors))
        self.assertTrue(any(item.code == "source.feature.id.duplicate" for item in result.warnings))

    def test_output_is_deterministic(self):
        data = self.load_fixture("lisboa-playgrounds.valid.json")
        first = render_json(validate_source_document(data, self.schema))
        second = render_json(validate_source_document(data, self.schema))
        self.assertEqual(first, second)

    def test_cli_validates_fixture_without_network_access_or_input_changes(self):
        schema_bytes = SCHEMA_PATH.read_bytes()
        fixture_path = FIXTURES / "lisboa-fire-stations.valid.json"
        fixture_bytes = fixture_path.read_bytes()
        with patch("socket.create_connection", side_effect=AssertionError("network access attempted")):
            with patch("builtins.print"):
                code = main([
                    "data", "validate-source", "--schema", str(SCHEMA_PATH),
                    "--input", str(fixture_path), "--format", "json",
                ])
        self.assertEqual(code, 0)
        self.assertEqual(SCHEMA_PATH.read_bytes(), schema_bytes)
        self.assertEqual(fixture_path.read_bytes(), fixture_bytes)

    def test_service_layer_crs_policy_is_checked_when_dataset_crs_is_unknown(self):
        data = self.load_fixture("lisboa-automatic-toilets.valid.json")
        data["declared_crs"] = "unknown"
        data["source_records"][2]["metadata"]["crs"] = "OGC:CRS84"
        result = validate_source_document(data, self.schema)
        self.assertTrue(any(item.code == "source.crs.policy" for item in result.errors))

    def test_facility_attributes_do_not_create_operational_claims(self):
        toilets = validate_source_document(
            self.load_fixture("lisboa-general-toilets.valid.json"), self.schema
        )
        fire = validate_source_document(
            self.load_fixture("lisboa-fire-stations.valid.json"), self.schema
        )
        for result in (toilets, fire):
            self.assertNotIn("public_access", result.summary)
            self.assertNotIn("operational_status", result.summary)
            self.assertNotIn("response_readiness", result.summary)

    def test_epsg3857_coordinates_are_preserved_without_geographic_range_checks(self):
        data = self.load_fixture("lisboa-automatic-toilets.valid.json")
        data["features"][0]["geometry"]["coordinates"] = [25000000, 30000000]
        result = validate_source_document(data, self.schema)
        self.assertFalse(any(item.code == "source.geometry.coordinates.range" for item in result.findings))
        self.assertEqual(data["features"][0]["geometry"]["coordinates"], [25000000, 30000000])

    def test_malformed_identifiers_report_findings_without_crashing(self):
        data = self.load_fixture("lisboa-automatic-toilets.valid.json")
        data["source_records"][0]["record_id"] = ["bad"]
        data["features"][0]["id"] = ["bad"]
        result = validate_source_document(data, self.schema)
        codes = [item.code for item in result.errors]
        self.assertIn("source.provenance.id.invalid", codes)
        self.assertIn("source.feature.id.invalid", codes)

    def test_missing_provenance_records_have_distinct_finding_ids(self):
        data = self.load_fixture("lisboa-playgrounds.valid.json")
        data["source_records"] = [
            item for item in data["source_records"] if item["record_type"] == "catalogue_resource"
        ]
        result = validate_source_document(data, self.schema)
        findings = [item for item in result.errors if item.code == "source.provenance.type.missing"]
        self.assertEqual(len(findings), 2)
        self.assertEqual(len({item.finding_id for item in findings}), 2)

    def test_missing_catalogue_resource_record_is_rejected(self):
        data = self.load_fixture("lisboa-playgrounds.valid.json")
        data["source_records"] = [
            item for item in data["source_records"] if item["record_type"] != "catalogue_resource"
        ]
        result = validate_source_document(data, self.schema)
        self.assertTrue(any(
            item.code == "source.provenance.type.missing" and "catalogue_resource" in item.message
            for item in result.errors
        ))

    def test_cli_rejects_inputs_outside_synthetic_fixture_directory(self):
        with self.assertRaises(SourceValidationError):
            validate_source_files(SCHEMA_PATH, Path(__file__))

    def test_cli_text_output_reports_crs_and_provenance(self):
        fixture_path = FIXTURES / "lisboa-fire-stations.valid.json"
        with patch("builtins.print") as output:
            code = main([
                "data", "validate-source", "--schema", str(SCHEMA_PATH),
                "--input", str(fixture_path),
            ])
        rendered = "\n".join(str(call.args[0]) for call in output.call_args_list)
        self.assertEqual(code, 0)
        self.assertIn("Declared CRS: EPSG:3857", rendered)
        self.assertIn("catalogue_dataset", rendered)
        self.assertNotIn("Geometry types: {}", rendered)

    def test_cli_returns_nonzero_for_invalid_fixture(self):
        fixture_path = FIXTURES / "conflicting-crs.invalid.json"
        with patch("builtins.print"):
            code = main([
                "data", "validate-source", "--schema", str(SCHEMA_PATH),
                "--input", str(fixture_path), "--format", "json",
            ])
        self.assertEqual(code, 1)


if __name__ == "__main__":
    unittest.main()
