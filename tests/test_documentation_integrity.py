import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch, Mock

import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import cmr_audit.documentation as documentation
from cmr_audit.cli import main


class DocumentationIntegrityTests(unittest.TestCase):
    def test_ownership_passes_when_canonical_document_is_indexed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs").mkdir()
            (root / "docs" / "guide.md").write_text("# Guide\n", encoding="utf-8")
            (root / "docs" / "README.md").write_text("[Guide](guide.md)\n", encoding="utf-8")
            manifest = {
                "schema_version": 1,
                "canonical_documents": [{
                    "canonical_path": "docs/guide.md",
                    "index_path": "docs/README.md",
                }],
            }
            manifest_path = root / "ownership.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with patch.object(documentation, "ROOT", root), patch.object(documentation, "OWNERSHIP_FILE", manifest_path):
                result = documentation.check_ownership()
            self.assertEqual(result.errors, [])
            self.assertEqual(result.summary["registered_documents"], 1)

    def test_ownership_reports_missing_index_link(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "docs").mkdir()
            (root / "docs" / "guide.md").write_text("# Guide\n", encoding="utf-8")
            (root / "docs" / "README.md").write_text("# Index\n", encoding="utf-8")
            manifest_path = root / "ownership.json"
            manifest_path.write_text(json.dumps({
                "canonical_documents": [{
                    "canonical_path": "docs/guide.md",
                    "index_path": "docs/README.md",
                }],
            }), encoding="utf-8")
            with patch.object(documentation, "ROOT", root), patch.object(documentation, "OWNERSHIP_FILE", manifest_path):
                result = documentation.check_ownership()
            self.assertEqual(len(result.errors), 1)
            self.assertEqual(result.errors[0].code, "documentation.ownership.index.link_missing")

    def test_conflict_candidates_are_advisory_and_reference_both_lines(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first, second = root / "one.md", root / "two.md"
            first.write_text("The development environment must keep at least 5 GB of free storage available for temporary files.\n", encoding="utf-8")
            second.write_text("The development environment must keep at least 10 GB of free storage available for temporary files.\n", encoding="utf-8")
            with patch.object(documentation, "ROOT", root), patch.object(documentation, "_markdown_files", return_value=[first, second]):
                result = documentation.check_conflict_candidates()
            self.assertEqual(len(result.findings), 1)
            self.assertEqual(result.findings[0].severity, "warning")
            self.assertIn("one.md:1", result.findings[0].location)
            self.assertIn("two.md:1", result.findings[0].location)


    def test_conflict_scan_ignores_milestone_count_boilerplate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            first, second = root / "one.md", root / "two.md"
            first.write_text("This file contains 50 detailed tasks across 5 parent milestones. The period index owns each parent title. Read only the required parent section.\\n", encoding="utf-8")
            second.write_text("This file contains 10 detailed tasks across 1 parent milestones. The period index owns each parent title. Read only the required parent section.\\n", encoding="utf-8")
            with patch.object(documentation, "ROOT", root), patch.object(documentation, "_markdown_files", return_value=[first, second]):
                result = documentation.check_conflict_candidates()
            self.assertEqual(result.findings, [])

    def test_markdown_adapter_preserves_existing_checker_arguments_and_results(self):
        completed = Mock(returncode=1, stdout="::error file=docs/a.md,line=7::Broken link\nMarkdown files checked: 1\nTask definitions found: 1000\nErrors: 1\nWarnings: 0\n", stderr="")
        with patch.object(documentation, "ROOT", Path("/repo")), patch.object(documentation.subprocess, "run", return_value=completed) as run:
            result, output, code = documentation.check_markdown("origin/main", True)
        self.assertEqual(code, 1)
        self.assertEqual(len(result.errors), 1)
        self.assertEqual(result.findings[0].location, "docs/a.md:7")
        self.assertIn("--changed-only", run.call_args.args[0])
        self.assertIn("origin/main", run.call_args.args[0])

    def test_shared_cli_registers_documentation_command(self):
        with patch("cmr_audit.cli.run_documentation_check") as run, patch("cmr_audit.cli.render_json", return_value="{}\\n"), patch("builtins.print"):
            run.return_value = (Mock(findings=[], summary={"ownership_entries": 5, "conflict_candidates": 0}), "", 0)
            code = main(["documentation", "check", "--format", "json"])
        self.assertEqual(code, 0)
        run.assert_called_once_with(None, False)


if __name__ == "__main__":
    unittest.main()
