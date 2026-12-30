import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import cmr_audit.context as context
from cmr_audit.cli import main
from cmr_audit.models import AuditResult


class ContextPlannerTests(unittest.TestCase):
    def _fixture(self, root):
        (root / "docs/development/task-guides").mkdir(parents=True)
        (root / "docs/development").mkdir(exist_ok=True)
        (root / "docs").mkdir(exist_ok=True)
        (root / "CLAUDE.md").write_text("Project rules.", encoding="utf-8")
        (root / "docs/development/task-guides/README.md").write_text("Task index.", encoding="utf-8")
        (root / "docs/development/task-guides/data-and-research.md").write_text(
            "# Data and Research\n\n| Task | Start with | Add when needed |\n"
            "|---|---|---|\n"
            "| AML public amenity category research | [Coverage matrix](../../data/matrix.md) | [Research guide](../RESEARCH_AUDIT_TOOLKIT.md) |\n",
            encoding="utf-8",
        )
        (root / "docs/data").mkdir(parents=True)
        (root / "docs/data/matrix.md").write_text("Matrix data.", encoding="utf-8")
        (root / "docs/development/RESEARCH_AUDIT_TOOLKIT.md").write_text("Research rules.", encoding="utf-8")

    def test_plan_uses_selected_existing_route_and_counts_characters(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            with patch.object(context, "ROOT", root):
                result = context.build_context_plan(
                    "Compare AML public amenities", "data-and-research.md",
                    "AML public amenity category research",
                )
            self.assertEqual(result.errors, [])
            self.assertEqual(result.summary["route_selection"], "explicit")
            self.assertEqual(result.summary["selected_characters"], sum(
                len((root / path).read_text(encoding="utf-8"))
                for path in [
                    "CLAUDE.md",
                    "docs/development/task-guides/README.md",
                    "docs/development/task-guides/data-and-research.md",
                    "docs/data/matrix.md",
                ]
            ))
            self.assertIsNone(result.summary["estimated_tokens"])
            self.assertFalse(result.summary["optional_dependencies"][0]["selected"])
            self.assertIn("Explicit guide", result.summary["classification_confidence"])
            self.assertTrue(result.summary["expected_outputs"])
            self.assertEqual(result.summary["missing_information"], [])

    def test_real_task_guide_route_resolves_canonical_aml_matrix(self):
        result = context.build_context_plan(
            "Compare AML municipality coverage",
            "data-and-research.md",
            "AML municipal source comparison and amenity coverage",
        )
        self.assertEqual(result.errors, [])
        paths = {item["path"] for item in result.summary["required_documents"]}
        self.assertIn("docs/data/portugal/aml-municipal-category-coverage-matrix.md", paths)
        self.assertGreater(result.summary["selected_characters"], 0)
        optional_path = "docs/data/portugal/aml-municipal-source-inventory.md"
        self.assertEqual(result.summary["optional_dependencies"][0]["path"], optional_path)
        self.assertFalse(result.summary["optional_dependencies"][0]["selected"])
        selected = context.build_context_plan(
            "Compare AML municipality coverage",
            "data-and-research.md",
            "AML municipal source comparison and amenity coverage",
            [optional_path],
        )
        self.assertEqual(selected.errors, [])
        self.assertEqual(selected.summary["selected_optional_documents"][0]["path"], optional_path)

    def test_optional_document_is_loaded_only_when_explicitly_selected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            with patch.object(context, "ROOT", root):
                result = context.build_context_plan(
                    "Research AML", "data-and-research.md",
                    "AML public amenity category research",
                    ["docs/development/RESEARCH_AUDIT_TOOLKIT.md"],
                )
            self.assertEqual(len(result.summary["selected_optional_documents"]), 1)
            self.assertTrue(result.summary["selected_optional_documents"][0]["exists"])

    def test_unknown_optional_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            with patch.object(context, "ROOT", root):
                with self.assertRaises(context.ContextPlanError):
                    context.build_context_plan(
                        "Research AML", "data-and-research.md",
                        "AML public amenity category research", ["docs/README.md"],
                    )

    def test_route_must_match_exact_existing_task_row(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            with patch.object(context, "ROOT", root):
                with self.assertRaises(context.ContextPlanError):
                    context.build_context_plan("Research AML", "data-and-research.md", "AML research")

    def test_duplicate_context_paths_are_counted_once(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            guide = root / "docs/development/task-guides/data-and-research.md"
            text = guide.read_text(encoding="utf-8").replace(
                "[Coverage matrix](../../data/matrix.md)",
                "[Coverage matrix](../../data/matrix.md) and [Matrix copy](../../data/matrix.md)",
            )
            guide.write_text(text, encoding="utf-8")
            with patch.object(context, "ROOT", root):
                result = context.build_context_plan(
                    "Research AML", "data-and-research.md",
                    "AML public amenity category research",
                )
            self.assertEqual(result.summary["duplicate_paths_removed"], ["docs/data/matrix.md"])
            self.assertEqual(result.summary["selected_document_count"], 4)

    def test_selected_optional_path_already_required_is_not_counted_twice(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            guide = root / "docs/development/task-guides/data-and-research.md"
            text = guide.read_text(encoding="utf-8").replace(
                "[Coverage matrix](../../data/matrix.md)",
                "[Coverage matrix](../../data/matrix.md) and [Research guide](../RESEARCH_AUDIT_TOOLKIT.md)",
            )
            guide.write_text(text, encoding="utf-8")
            with patch.object(context, "ROOT", root):
                result = context.build_context_plan(
                    "Research AML", "data-and-research.md",
                    "AML public amenity category research",
                    ["docs/development/RESEARCH_AUDIT_TOOLKIT.md"],
                )
            self.assertEqual(result.summary["duplicate_paths_removed"], ["docs/development/RESEARCH_AUDIT_TOOLKIT.md"])
            self.assertEqual(result.summary["selected_document_count"], 5)

    def test_route_rejects_links_outside_repository(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            guide = root / "docs/development/task-guides/data-and-research.md"
            text = guide.read_text(encoding="utf-8").replace(
                "../../data/matrix.md", "../../../../outside.md"
            )
            guide.write_text(text, encoding="utf-8")
            with patch.object(context, "ROOT", root):
                with self.assertRaises(context.ContextPlanError):
                    context.build_context_plan(
                        "Research AML", "data-and-research.md",
                        "AML public amenity category research",
                    )

    def test_missing_required_document_is_reported_as_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            self._fixture(root)
            (root / "docs/data/matrix.md").unlink()
            with patch.object(context, "ROOT", root):
                result = context.build_context_plan(
                    "Research AML", "data-and-research.md",
                    "AML public amenity category research",
                )
            self.assertEqual(len(result.errors), 1)
            self.assertEqual(result.errors[0].code, "context.required_document.missing")

    def test_every_task_route_has_one_canonical_start_document(self):
        guide_dir = ROOT / context.GUIDE_DIRECTORY
        for guide in sorted(guide_dir.glob("*.md")):
            if guide.name == "README.md":
                continue
            for line_number, line in enumerate(guide.read_text(encoding="utf-8").splitlines(), 1):
                if not line.lstrip().startswith("|") or context.TABLE_SEPARATOR.match(line):
                    continue
                cells = [part.strip() for part in line.strip().strip("|").split("|")]
                if len(cells) < 3 or cells[0].casefold() == "task":
                    continue
                with self.subTest(guide=guide.name, line=line_number, task=cells[0]):
                    self.assertEqual(len(context.LINK.findall(cells[1])), 1,
                                     "Each route must start with exactly one canonical document.")

    def test_task_guide_index_only_routes_to_supported_guide_files(self):
        guide_index = ROOT / context.TASK_GUIDE_INDEX
        guide_directory = (ROOT / context.GUIDE_DIRECTORY).resolve()
        for line_number, line in enumerate(guide_index.read_text(encoding="utf-8").splitlines(), 1):
            if not line.lstrip().startswith("|") or context.TABLE_SEPARATOR.match(line):
                continue
            cells = [part.strip() for part in line.strip().strip("|").split("|")]
            if len(cells) < 2 or cells[0].casefold() == "task area":
                continue
            with self.subTest(line=line_number, task_area=cells[0]):
                links = context.LINK.findall(cells[1])
                self.assertEqual(len(links), 1, "Each task area must link to one focused guide.")
                destination = links[0][1].strip().strip("<>")
                target = (guide_index.parent / destination).resolve()
                self.assertEqual(target.parent, guide_directory,
                                 "The context planner only accepts guides in its canonical directory.")
                self.assertTrue(target.is_file(), f"Missing focused guide: {target}")

    def test_cli_context_plan_uses_explicit_route_arguments(self):
        expected = AuditResult("context", "plan", {}, [], {"selected_characters": 12})
        with patch("cmr_audit.cli.build_context_plan", return_value=expected) as build, patch("builtins.print"):
            code = main([
                "context", "plan", "--task", "Research AML",
                "--guide", "data-and-research.md",
                "--route", "AML public amenity category research",
                "--format", "json",
            ])
        self.assertEqual(code, 0)
        build.assert_called_once_with(
            "Research AML", "data-and-research.md",
            "AML public amenity category research", [],
        )

    def test_cli_context_handover_renders_markdown(self):
        with patch("builtins.print") as output:
            code = main([
                "context", "handover", "--task", "Test planner",
                "--status", "Ready", "--next", "Review PR",
                "--changed", "cmr_audit/context.py",
                "--read", "CLAUDE.md",
                "--decision", "Keep token estimates uncalibrated",
                "--approval-required", "None",
            ])
        self.assertEqual(code, 0)
        self.assertIn("Claude Code Handover", output.call_args.args[0])

    def test_handover_is_compact_and_does_not_claim_validation(self):
        result = context.build_handover(
            "Add context planner", "Implementation complete",
            "Review the pull request", "Phase 3 only",
            ["cmr_audit/context.py"], ["python -m unittest: 6 tests passed"],
            ["Token calibration remains open"],
            ["CLAUDE.md"], ["Explicit route selection"], ["No further approval"],
        )
        rendered = context.render_handover(result)
        self.assertIn("Token calibration remains open", rendered)
        self.assertIn("A handover is a summary", rendered)
        self.assertIn("CLAUDE.md", rendered)
        self.assertIn("Explicit route selection", rendered)
        self.assertIn("No further approval", rendered)
        self.assertEqual(result.summary["validation_evidence"], ["python -m unittest: 6 tests passed"])


if __name__ == "__main__":
    unittest.main()
