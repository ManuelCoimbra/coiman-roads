"""End-to-end tests for context commands and the shared CLI surface."""
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO

from cmr_audit.cli import main


class ContextCliIntegrationTests(unittest.TestCase):
    def test_plan_json_uses_real_canonical_task_guide_route(self):
        output = StringIO()
        with redirect_stdout(output):
            code = main([
                "context", "plan",
                "--task", "Compare AML municipality coverage",
                "--guide", "data-and-research.md",
                "--route", "AML municipal source comparison and amenity coverage",
                "--format", "json",
            ])
        payload = json.loads(output.getvalue())
        self.assertEqual(code, 0)
        self.assertEqual(payload["toolkit"], "context")
        self.assertEqual(payload["command"], "plan")
        self.assertEqual(payload["summary"]["route_selection"], "explicit")
        self.assertGreater(payload["summary"]["selected_characters"], 0)
        self.assertIsNone(payload["summary"]["estimated_tokens"])
        paths = {item["path"] for item in payload["summary"]["required_documents"]}
        self.assertIn("CLAUDE.md", paths)
        self.assertIn("docs/data/portugal/aml-municipal-category-coverage-matrix.md", paths)

    def test_invalid_plan_route_uses_cli_input_error_exit_code(self):
        errors = StringIO()
        with redirect_stderr(errors):
            with self.assertRaises(SystemExit) as raised:
                main([
                    "context", "plan",
                    "--task", "Compare AML municipality coverage",
                    "--guide", "data-and-research.md",
                    "--route", "This route does not exist",
                ])
        self.assertEqual(raised.exception.code, 2)
        self.assertIn("error:", errors.getvalue().lower())

    def test_handover_json_preserves_supplied_task_state(self):
        output = StringIO()
        with redirect_stdout(output):
            code = main([
                "context", "handover",
                "--task", "Verify CLI contracts",
                "--status", "Tests complete",
                "--next", "Review the pull request",
                "--changed", "tests/test_context_cli.py",
                "--tested", "python -m unittest: passed",
                "--read", "CLAUDE.md",
                "--decision", "Keep token estimates uncalibrated",
                "--approval-required", "None",
                "--format", "json",
            ])
        payload = json.loads(output.getvalue())
        self.assertEqual(code, 0)
        self.assertEqual(payload["toolkit"], "context")
        self.assertEqual(payload["command"], "handover")
        self.assertEqual(payload["summary"]["task"], "Verify CLI contracts")
        self.assertEqual(payload["summary"]["validation_evidence"], ["python -m unittest: passed"])
        self.assertIn("CLAUDE.md", payload["summary"]["canonical_documents_read"])
        self.assertIn("Keep token estimates uncalibrated", payload["summary"]["decisions_and_authority"])

    def test_root_help_and_version_exit_successfully(self):
        help_output = StringIO()
        with redirect_stdout(help_output):
            with self.assertRaises(SystemExit) as help_exit:
                main(["--help"])
        self.assertEqual(help_exit.exception.code, 0)
        self.assertIn("CMR shared audit toolkits", help_output.getvalue())

        version_output = StringIO()
        with redirect_stdout(version_output):
            with self.assertRaises(SystemExit) as version_exit:
                main(["--version"])
        self.assertEqual(version_exit.exception.code, 0)
        self.assertTrue(version_output.getvalue().strip())

    def test_all_toolkit_subcommand_help_routes_exit_successfully(self):
        commands = [
            ["research", "validate"],
            ["documentation", "check"],
            ["context", "plan"],
            ["requirements", "trace"],
            ["data", "validate"],
            ["mobility", "validate"],
        ]
        for command in commands:
            with self.subTest(command=command):
                output = StringIO()
                with redirect_stdout(output):
                    with self.assertRaises(SystemExit) as raised:
                        main([*command, "--help"])
                self.assertEqual(raised.exception.code, 0)
                self.assertIn("usage:", output.getvalue().lower())


if __name__ == "__main__":
    unittest.main()
