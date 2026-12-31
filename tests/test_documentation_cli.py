"""End-to-end command contract tests for documentation integrity checks."""
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from unittest.mock import patch

from cmr_audit.cli import main
from cmr_audit.models import AuditResult, Finding


def result(toolkit, command, findings=None, summary=None):
    return AuditResult(toolkit, command, {}, findings or [], summary or {})


class DocumentationCliIntegrationTests(unittest.TestCase):
    def run_json(self, markdown_code=0, markdown_findings=None):
        markdown = result(
            "documentation", "markdown", markdown_findings,
            {"markdown_files_checked": 12, "task_definitions_found": 40, "errors": markdown_code, "warnings": 0},
        )
        ownership = result("documentation", "ownership", summary={"registered_documents": 9})
        conflicts = result("documentation", "conflicts", summary={"candidates": 2})
        output = StringIO()
        with patch("cmr_audit.documentation.check_markdown", return_value=(markdown, "legacy checker output\n", markdown_code)), \
             patch("cmr_audit.documentation.check_ownership", return_value=ownership), \
             patch("cmr_audit.documentation.check_conflict_candidates", return_value=conflicts), \
             redirect_stdout(output):
            code = main(["documentation", "check", "--format", "json"])
        return code, json.loads(output.getvalue())

    def test_json_cli_returns_combined_markdown_ownership_and_conflict_summary(self):
        code, payload = self.run_json()
        self.assertEqual(code, 0)
        self.assertEqual(payload["toolkit"], "documentation")
        self.assertEqual(payload["command"], "check")
        self.assertEqual(payload["scope"]["markdown_mode"], "all")
        self.assertEqual(payload["summary"]["markdown_files_checked"], 12)
        self.assertEqual(payload["summary"]["ownership_entries"], 9)
        self.assertEqual(payload["summary"]["conflict_candidates"], 2)
        self.assertEqual(payload["findings"], [])

    def test_json_cli_returns_nonzero_when_markdown_check_fails(self):
        finding = Finding(
            "documentation.markdown.error", "error", "Broken local link.",
            "docs/example.md:7", "documentation-markdown-error-0001",
        )
        code, payload = self.run_json(markdown_code=1, markdown_findings=[finding])
        self.assertEqual(code, 1)
        self.assertEqual(len(payload["findings"]), 1)
        self.assertEqual(payload["findings"][0]["code"], "documentation.markdown.error")
        self.assertEqual(payload["findings"][0]["location"], "docs/example.md:7")

    def test_text_cli_includes_legacy_output_and_combined_summary(self):
        markdown = result("documentation", "markdown", summary={"markdown_files_checked": 12})
        ownership = result("documentation", "ownership", summary={"registered_documents": 9})
        conflicts = result("documentation", "conflicts", summary={"candidates": 2})
        output = StringIO()
        with patch("cmr_audit.documentation.check_markdown", return_value=(markdown, "Markdown files checked: 12\n", 0)), \
             patch("cmr_audit.documentation.check_ownership", return_value=ownership), \
             patch("cmr_audit.documentation.check_conflict_candidates", return_value=conflicts), \
             redirect_stdout(output):
            code = main(["documentation", "check"])
        rendered = output.getvalue()
        self.assertEqual(code, 0)
        self.assertIn("Markdown files checked: 12", rendered)
        self.assertIn("Ownership entries: 9", rendered)
        self.assertIn("Advisory conflict candidates: 2", rendered)

    def test_changed_only_requires_base_ref(self):
        errors = StringIO()
        with redirect_stderr(errors):
            with self.assertRaises(SystemExit) as raised:
                main(["documentation", "check", "--changed-only"])
        self.assertEqual(raised.exception.code, 2)
        self.assertIn("--changed-only requires --base", errors.getvalue())


if __name__ == "__main__":
    unittest.main()
