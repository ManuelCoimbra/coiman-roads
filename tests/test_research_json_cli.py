"""End-to-end JSON contract tests for the shared research CLI."""
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path

from cmr_audit.cli import main as cli_main

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "data" / "research" / "aml-register.template.json"


class ResearchJsonCliTests(unittest.TestCase):
    def run_json(self, *arguments):
        output = StringIO()
        with redirect_stdout(output):
            exit_code = cli_main(["research", *arguments, "--format", "json"])
        return exit_code, json.loads(output.getvalue())

    def test_validate_json_reports_valid_empty_aml_register(self):
        code, payload = self.run_json("validate", "--profile", "aml", "--register", str(TEMPLATE))
        self.assertEqual(code, 0)
        self.assertEqual(payload["toolkit"], "research")
        self.assertEqual(payload["command"], "validate")
        self.assertEqual(payload["scope"]["profile"], "aml")
        self.assertEqual(payload["summary"]["sources"], 0)
        self.assertEqual(payload["summary"]["assessments"], 0)
        self.assertEqual(payload["summary"]["unassessed_pairs"], 198)
        self.assertEqual(payload["findings"], [])

    def test_coverage_json_includes_all_unassessed_pairs(self):
        code, payload = self.run_json("coverage", "--profile", "aml", "--register", str(TEMPLATE))
        self.assertEqual(code, 0)
        self.assertEqual(payload["command"], "coverage")
        self.assertEqual(payload["summary"]["unassessed_pairs"], 198)
        self.assertEqual(len(payload["summary"]["unassessed"]), 198)
        self.assertEqual(
            payload["summary"]["unassessed"][0],
            {"administrative_unit": "Alcochete", "category": "toilets"},
        )

    def test_matrix_json_reports_draft_output_and_writes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "nested" / "matrix.md"
            code, payload = self.run_json(
                "matrix", "--profile", "aml", "--register", str(TEMPLATE), "--output", str(output)
            )
            self.assertEqual(code, 0)
            self.assertEqual(payload["command"], "matrix")
            self.assertEqual(payload["outputs"], [str(output)])
            self.assertTrue(output.is_file())
            text = output.read_text(encoding="utf-8")
            self.assertIn("# Generated AML Research Coverage Matrix", text)
            self.assertIn("Not assessed", text)

    def test_report_json_reports_draft_output_and_writes_file(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "nested" / "report.md"
            code, payload = self.run_json(
                "report", "--profile", "aml", "--register", str(TEMPLATE), "--output", str(output)
            )
            self.assertEqual(code, 0)
            self.assertEqual(payload["command"], "report")
            self.assertEqual(payload["outputs"], [str(output)])
            self.assertTrue(output.is_file())
            text = output.read_text(encoding="utf-8")
            self.assertIn("# AML Research Audit Report", text)
            self.assertIn("- Assessments: 0 / 198", text)
            self.assertIn("- Unassessed pairs: 198", text)

    def test_invalid_register_returns_json_error_and_nonzero_exit(self):
        with tempfile.TemporaryDirectory() as directory:
            invalid = Path(directory) / "invalid.json"
            invalid.write_text(json.dumps({"profile_id": "aml", "schema_version": 1}), encoding="utf-8")
            code, payload = self.run_json("validate", "--profile", "aml", "--register", str(invalid))
            self.assertEqual(code, 1)
            self.assertEqual(payload["toolkit"], "research")
            self.assertEqual(payload["command"], "validate")
            self.assertTrue(payload["findings"])
            self.assertTrue(all(item["severity"] == "error" for item in payload["findings"]))

    def test_invalid_register_prevents_matrix_output_creation(self):
        with tempfile.TemporaryDirectory() as directory:
            invalid = Path(directory) / "invalid.json"
            invalid.write_text(json.dumps({"profile_id": "aml", "schema_version": 1}), encoding="utf-8")
            output = Path(directory) / "should-not-exist" / "matrix.md"
            code, payload = self.run_json(
                "matrix", "--profile", "aml", "--register", str(invalid), "--output", str(output)
            )
            self.assertEqual(code, 1)
            self.assertTrue(payload["findings"])
            self.assertEqual(payload["outputs"], [])
            self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
