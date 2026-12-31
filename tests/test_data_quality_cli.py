"""End-to-end CLI contract tests for generic geospatial validation."""
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path

from cmr_audit.cli import main

ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "config/audit/schemas/geospatial-feature-collection.v1.json"
VALID = ROOT / "tests/fixtures/geospatial/valid-feature-collection.json"
INVALID = ROOT / "tests/fixtures/geospatial/invalid-unclosed-polygon.json"


class DataQualityCliIntegrationTests(unittest.TestCase):
    def test_json_cli_returns_structured_summary_for_valid_fixture(self):
        output = StringIO()
        with redirect_stdout(output):
            code = main([
                "data", "validate", "--schema", str(SCHEMA),
                "--input", str(VALID), "--format", "json",
            ])
        payload = json.loads(output.getvalue())
        self.assertEqual(code, 0)
        self.assertEqual(payload["toolkit"], "data")
        self.assertEqual(payload["command"], "validate")
        self.assertEqual(payload["summary"]["features"], 1)
        self.assertTrue(payload["summary"]["read_only"])
        self.assertEqual(payload["findings"], [])

    def test_json_cli_returns_nonzero_and_geometry_finding_for_invalid_fixture(self):
        output = StringIO()
        with redirect_stdout(output):
            code = main([
                "data", "validate", "--schema", str(SCHEMA),
                "--input", str(INVALID), "--format", "json",
            ])
        payload = json.loads(output.getvalue())
        self.assertEqual(code, 1)
        self.assertIn(
            "data.geometry.ring.unclosed",
            [finding["code"] for finding in payload["findings"]],
        )
        self.assertTrue(all(finding["severity"] == "error" for finding in payload["findings"]))

    def test_text_cli_reports_dataset_geometry_and_validation_limit(self):
        output = StringIO()
        with redirect_stdout(output):
            code = main([
                "data", "validate", "--schema", str(SCHEMA), "--input", str(VALID),
            ])
        rendered = output.getvalue()
        self.assertEqual(code, 0)
        self.assertIn("Dataset:", rendered)
        self.assertIn("Features checked: 1", rendered)
        self.assertIn("Geometry types:", rendered)
        self.assertIn("Structural checks only.", rendered)
        self.assertIn("not certified", rendered)

    def test_missing_schema_returns_cli_input_error_exit_code(self):
        errors = StringIO()
        with redirect_stderr(errors):
            with self.assertRaises(SystemExit) as raised:
                main([
                    "data", "validate", "--schema", str(ROOT / "missing-schema.json"),
                    "--input", str(VALID), "--format", "json",
                ])
        self.assertEqual(raised.exception.code, 2)
        self.assertIn("schema not found", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
