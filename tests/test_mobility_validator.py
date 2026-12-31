"""Tests for the read-only, synthetic-only Phase 6B mobility validator."""
import copy
import json
import unittest
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from cmr_audit.cli import main as cli_main
from cmr_audit.models import AuditResult, Finding
from cmr_audit.mobility import MobilityValidationError, main as mobility_main, validate_bundle, validate_manifest

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "network"


def fixture(name="valid/road.json"):
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


def codes(findings):
    return [item.code for item in findings]


class MobilityValidatorTests(unittest.TestCase):
    def test_malformed_reference_and_enum_types_report_findings_without_crashing(self):
        data = fixture()
        data["network_state"] = []
        data["edges"][0]["mode"] = []
        data["edges"][0]["to_node"] = []
        data["edges"][0]["source_ref"] = {}
        data["nodes"][0]["access"]["status"] = []
        data["nodes"][0]["mode"] = []
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.schema.root_invalid", found)
        self.assertIn("mobility.edge.mode.unsupported", found)
        self.assertIn("mobility.node.reference_unresolved", found)
        self.assertIn("mobility.provenance.source_unresolved", found)

    def test_schema_version_rejects_boolean_and_non_integer_values(self):
        for version in (True, 1.0, "1", 2):
            data = fixture()
            data["schema_version"] = version
            with self.subTest(version=version):
                self.assertIn("mobility.schema.version_unsupported",
                              codes(validate_bundle(data, "fixture.json")))

    def test_manifest_version_rejects_boolean(self):
        manifest_path = FIXTURES / "manifest.json"
        original = manifest_path.read_text(encoding="utf-8")
        try:
            manifest = json.loads(original)
            manifest["manifest_version"] = True
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaises(MobilityValidationError):
                validate_manifest("tests/fixtures/network/manifest.json")
        finally:
            manifest_path.write_text(original, encoding="utf-8")

    def test_non_finite_coordinates_are_rejected(self):
        for value in (float("inf"), float("-inf"), float("nan")):
            data = fixture()
            data["nodes"][0]["position"]["x"] = value
            with self.subTest(value=value):
                self.assertIn("mobility.schema.root_invalid",
                              codes(validate_bundle(data, "fixture.json")))

    def test_period_and_retrieval_timestamps_require_canonical_formats(self):
        data = fixture()
        data["effective_period"]["valid_from"] = "20270101"
        data["source_records"][0]["retrieved_at"] = "2026-01-01 00:00:00+00:00"
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.period.invalid", found)
        self.assertIn("mobility.schema.root_invalid", found)

    def test_duplicate_identifier_emits_one_stable_finding(self):
        data = fixture()
        duplicate = copy.deepcopy(data["nodes"][0])
        data["nodes"].extend([duplicate, copy.deepcopy(duplicate)])
        findings = [item for item in validate_bundle(data, "fixture.json")
                    if item.code == "mobility.id.duplicate"]
        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].finding_id, "mobility:mobility.id.duplicate:road-a")

    def test_crossing_references_must_be_network_features_and_connectors(self):
        data = fixture()
        data["crossings"] = [{
            "id": "cross-1", "crossing_type": "bridge", "feature_a": "src-road",
            "feature_b": "road-b", "level_a": 0, "level_b": 0,
            "physical_connection": True, "connector_ref": "road-a",
            "source_ref": "src-road",
        }]
        self.assertIn("mobility.crossing.reference_unresolved",
                      codes(validate_bundle(data, "fixture.json")))

    def test_declared_connector_node_resolves_crossing_reference(self):
        data = fixture()
        data["nodes"].append({
            "id": "connector-1", "node_type": "connector", "mode": "facility",
            "level": 0, "position": {"x": 1, "y": 1},
            "access": {"status": "permitted"}, "verification_status": "provisional",
            "source_ref": "src-road",
        })
        data["crossings"] = [{
            "id": "cross-1", "crossing_type": "bridge", "feature_a": "road-a",
            "feature_b": "road-b", "level_a": 0, "level_b": 0,
            "physical_connection": True, "connector_ref": "connector-1",
            "source_ref": "src-road",
        }]
        findings = validate_bundle(data, "fixture.json")
        self.assertNotIn("mobility.crossing.reference_unresolved", codes(findings))
        self.assertNotIn("mobility.crossing.connector_missing", codes(findings))

    def test_scheduled_service_endpoints_must_use_facility_mode(self):
        data = fixture("valid/transfers-and-services.json")
        data["nodes"][2]["mode"] = "road"
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.service.facility_invalid", found)

    def test_existing_positive_fixtures_have_no_errors(self):
        manifest = json.loads((FIXTURES / "manifest.json").read_text(encoding="utf-8"))
        for entry in manifest["positive"]:
            with self.subTest(path=entry["path"]):
                findings = validate_bundle(fixture(entry["path"]), "tests/fixtures/network/" + entry["path"])
                self.assertNotIn("error", [item.severity for item in findings])

    def test_existing_review_fixture_preserves_unknown_access_as_warning(self):
        findings = validate_bundle(fixture("invalid/unknown-access-as-permitted.json"), "fixture.json")
        match = [item for item in findings if item.code == "mobility.access.unknown"]
        self.assertGreaterEqual(len(match), 1)
        self.assertTrue(all(item.severity == "warning" for item in match))

    def test_existing_invalid_fixtures_emit_expected_codes(self):
        manifest = json.loads((FIXTURES / "manifest.json").read_text(encoding="utf-8"))
        for entry in manifest["negative"]:
            data = fixture(entry["path"])
            findings = validate_bundle(data, "tests/fixtures/network/" + entry["path"])
            for expected in entry["expected_findings"]:
                with self.subTest(path=entry["path"], expected=expected):
                    self.assertIn(expected, codes(findings))

    def test_manifest_expected_results_match_fixture_outcomes(self):
        manifest = json.loads((FIXTURES / "manifest.json").read_text(encoding="utf-8"))
        for group in ("positive", "negative"):
            for entry in manifest[group]:
                findings = validate_bundle(
                    fixture(entry["path"]),
                    "tests/fixtures/network/" + entry["path"],
                )
                errors = [item for item in findings if item.severity == "error"]
                warnings = [item for item in findings if item.severity == "warning"]
                with self.subTest(path=entry["path"]):
                    if entry["expected_result"] == "accept":
                        self.assertFalse(errors)
                    elif entry["expected_result"] == "review":
                        self.assertFalse(errors)
                        self.assertTrue(warnings)
                    else:
                        self.assertTrue(errors)
                    self.assertTrue(set(entry.get("expected_findings", [])).issubset(set(codes(findings))))

    def test_duplicate_entity_id_is_error_with_stable_identity(self):
        data = fixture()
        data["nodes"].append(copy.deepcopy(data["nodes"][0]))
        findings = validate_bundle(data, "fixture.json")
        item = next(f for f in findings if f.code == "mobility.id.duplicate")
        self.assertEqual(item.severity, "error")
        self.assertEqual(item.finding_id, "mobility:mobility.id.duplicate:road-a")

    def test_missing_source_and_node_references_are_reported(self):
        data = fixture()
        data["edges"][0]["source_ref"] = "missing-source"
        data["edges"][0]["to_node"] = "missing-node"
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.provenance.source_unresolved", found)
        self.assertIn("mobility.node.reference_unresolved", found)

    def test_endpoint_modes_and_levels_are_checked(self):
        data = fixture()
        data["edges"][0]["mode"] = "cycling"
        data["edges"][0]["level_from"] = 9
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.edge.endpoint_mode_mismatch", found)
        self.assertIn("mobility.edge.level_mismatch", found)

    def test_level_change_requires_explicit_connector(self):
        data = fixture()
        data["nodes"][1]["level"] = 1
        data["edges"][0]["level_to"] = 1
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.edge.level.connector_missing", found)

    def test_turn_sequence_must_be_directed_and_contiguous(self):
        data = fixture()
        data["turn_restrictions"][0]["via_node"] = "road-c"
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.turn.sequence_disconnected", found)

    def test_transfer_path_must_be_pedestrian_and_connected(self):
        data = fixture("valid/transfers-and-services.json")
        data["transfers"][0]["pathway_edge_ids"] = ["missing-edge"]
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.transfer.reference_unresolved", found)
        data = fixture("valid/transfers-and-services.json")
        data["transfers"][0]["from_node"] = "station-entrance"
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.transfer.pathway_disconnected", found)

    def test_transfer_rejects_non_pedestrian_path(self):
        data = fixture("valid/transfers-and-services.json")
        data["edges"][0]["mode"] = "rail"
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.transfer.pathway_mode_invalid", found)

    def test_invalid_effective_period_is_reported(self):
        data = fixture()
        data["effective_period"] = {"valid_from": "2027-01-02", "valid_to": "2027-01-01"}
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.period.invalid", found)

    def test_crossing_requires_resolvable_features_and_connector(self):
        data = fixture()
        data["crossings"] = [{
            "id": "cross-1", "crossing_type": "bridge", "feature_a": "road-a",
            "feature_b": "missing-feature", "level_a": 0, "level_b": 1,
            "physical_connection": True, "source_ref": "src-road"
        }]
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.crossing.reference_unresolved", found)
        self.assertIn("mobility.crossing.connector_missing", found)

    def test_service_endpoints_must_be_facility_nodes(self):
        data = fixture("valid/transfers-and-services.json")
        data["scheduled_services"][0]["from_facility"] = "station-platform"
        found = set(codes(validate_bundle(data, "fixture.json")))
        self.assertIn("mobility.service.facility_invalid", found)

    def test_verification_and_transfer_uncertainty_are_warnings(self):
        data = fixture("valid/transfers-and-services.json")
        data["nodes"][0]["verification_status"] = "stale"
        data["transfers"][0]["accessibility"] = "unknown"
        found = {(item.code, item.severity) for item in validate_bundle(data, "fixture.json")}
        self.assertIn(("mobility.verification.stale", "warning"), found)
        self.assertIn(("mobility.transfer.accessibility.unknown", "warning"), found)
        self.assertIn(("mobility.transfer.duration.estimated", "warning"), found)

    def test_scheduled_service_and_temporal_state_are_context_only(self):
        data = fixture("valid/transfers-and-services.json")
        data["network_state"] = "historical"
        findings = validate_bundle(data, "fixture.json")
        self.assertIn(("mobility.network.state.historical", "info"), {(f.code, f.severity) for f in findings})
        self.assertIn("mobility.service.scheduled_only", codes(findings))

    def test_cli_reports_expected_negative_fixtures_as_aggregate_errors(self):
        output = StringIO()
        with redirect_stdout(output):
            code = cli_main([
                "mobility", "validate", "--manifest",
                "tests/fixtures/network/manifest.json", "--format", "json",
            ])
        payload = json.loads(output.getvalue())
        self.assertEqual(code, 1)
        self.assertEqual(payload["toolkit"], "network_mobility")
        self.assertEqual(payload["summary"]["fixtures_checked"], 9)
        self.assertGreater(payload["summary"]["errors"], 0)

    def test_cli_returns_two_for_invalid_manifest_argument(self):
        errors = StringIO()
        with redirect_stderr(errors):
            code = cli_main(["mobility", "validate", "--manifest", "../manifest.json"])
        self.assertEqual(code, 2)
        self.assertIn("Manifest must be tests/fixtures/network/manifest.json", errors.getvalue())

    def test_cli_returns_zero_when_aggregate_has_warnings_only(self):
        result = AuditResult(
            "network_mobility", "mobility validate", {},
            [Finding("mobility.access.unknown", "warning", "Unknown access.", "fixture.json",
                     "mobility:mobility.access.unknown:node-1")],
            {"fixtures_checked": 1, "errors": 0, "warnings": 1, "info": 0},
        )
        with patch("cmr_audit.mobility.validate_manifest", return_value=result):
            with redirect_stdout(StringIO()):
                code = mobility_main(["--manifest", "manifest.json"])
        self.assertEqual(code, 0)

    def test_mobility_subcommand_help_exits_successfully(self):
        with self.assertRaises(SystemExit) as raised:
            cli_main(["mobility", "validate", "--help"])
        self.assertEqual(raised.exception.code, 0)

    def test_repeated_manifest_runs_render_identically(self):
        from cmr_audit.reporting import render_json
        first = render_json(validate_manifest("tests/fixtures/network/manifest.json"))
        second = render_json(validate_manifest("tests/fixtures/network/manifest.json"))
        self.assertEqual(first.encode("utf-8"), second.encode("utf-8"))

    def test_manifest_rejects_external_and_traversal_paths(self):
        with self.assertRaises(MobilityValidationError):
            validate_manifest("../manifest.json")
        manifest_path = FIXTURES / "manifest.json"
        original = manifest_path.read_text(encoding="utf-8")
        try:
            manifest = json.loads(original)
            manifest["positive"][0]["path"] = "../../outside.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaises(MobilityValidationError):
                validate_manifest("tests/fixtures/network/manifest.json")
        finally:
            manifest_path.write_text(original, encoding="utf-8")


if __name__ == "__main__":
    unittest.main()
