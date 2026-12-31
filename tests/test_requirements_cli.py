"""End-to-end command contract tests for requirements traceability."""
import json
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from cmr_audit.cli import main
from cmr_audit.models import AuditResult, Finding


class RequirementsCliIntegrationTests(unittest.TestCase):
    def test_json_cli_returns_traceability_summary_for_valid_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            manifest = Path(directory) / "traceability.json"
            manifest.write_text(json.dumps({"schema_version": 1, "records": []}), encoding="utf-8")
            output = StringIO()
            with redirect_stdout(output):
                code = main([
                    "requirements", "trace", "--manifest", str(manifest),
                    "--scope", "all", "--format", "json",
                ])
            payload = json.loads(output.getvalue())
        self.assertEqual(code, 0)
        self.assertEqual(payload["toolkit"], "requirements")
        self.assertEqual(payload["command"], "trace")
        self.assertEqual(payload["scope"]["scope"], "all")
        self.assertEqual(payload["summary"]["records_checked"], 0)
        self.assertTrue(payload["summary"]["read_only"])
        self.assertEqual(payload["findings"], [])

    def test_json_cli_returns_nonzero_and_preserves_error_findings(self):
        expected = AuditResult(
            "requirements", "trace", {"scope": "all"},
            [Finding(
                "requirements.mapping.evidence_missing", "error",
                "Completed task has no evidence reference.", "CMR-0001",
                "requirements-evidence-missing-0001",
            )],
            {"scope": "all", "records_checked": 1, "status_counts": {},
             "reference_counts": {}, "completion_authority": "No completion is inferred."},
        )
        output = StringIO()
        with patch("cmr_audit.cli.load_requirements_manifest", return_value={"schema_version": 1, "records": []}), \
             patch("cmr_audit.cli.trace_requirements", return_value=expected), \
             redirect_stdout(output):
            code = main([
                "requirements", "trace", "--manifest", "unused.json",
                "--scope", "all", "--format", "json",
            ])
        payload = json.loads(output.getvalue())
        self.assertEqual(code, 1)
        self.assertEqual(payload["findings"][0]["code"], "requirements.mapping.evidence_missing")
        self.assertEqual(payload["findings"][0]["severity"], "error")

    def test_text_cli_reports_scope_counts_and_completion_boundary(self):
        expected = AuditResult(
            "requirements", "trace", {"scope": "27-09"}, [],
            {
                "scope": "27-09", "records_checked": 2,
                "status_counts": {"completed": 1, "in_progress": 1},
                "reference_counts": {"requirement_refs": 2, "design_refs": 1,
                                     "test_refs": 2, "evidence_refs": 1},
                "completion_authority": "No completion, test pass or release approval is inferred.",
            },
        )
        output = StringIO()
        with patch("cmr_audit.cli.load_requirements_manifest", return_value={"schema_version": 1, "records": []}), \
             patch("cmr_audit.cli.trace_requirements", return_value=expected), \
             redirect_stdout(output):
            code = main([
                "requirements", "trace", "--manifest", "unused.json", "--scope", "27-09",
            ])
        rendered = output.getvalue()
        self.assertEqual(code, 0)
        self.assertIn("Scope: 27-09", rendered)
        self.assertIn("Records checked: 2", rendered)
        self.assertIn("completed=1", rendered)
        self.assertIn("requirement_refs=2", rendered)
        self.assertIn("No completion, test pass or release approval is inferred.", rendered)

    def test_missing_manifest_uses_cli_error_exit_code(self):
        errors = StringIO()
        with tempfile.TemporaryDirectory() as directory:
            missing = Path(directory) / "missing.json"
            with redirect_stderr(errors):
                with self.assertRaises(SystemExit) as raised:
                    main([
                        "requirements", "trace", "--manifest", str(missing),
                        "--scope", "all", "--format", "json",
                    ])
        self.assertEqual(raised.exception.code, 2)
        self.assertIn("Traceability manifest not found", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
