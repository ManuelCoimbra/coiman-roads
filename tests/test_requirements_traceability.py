import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import cmr_audit.requirements as requirements
from cmr_audit.cli import main


class RequirementsTraceabilityTests(unittest.TestCase):
    def _fixture(self, root):
        for directory in ("docs/planning", "docs/specs", "tests", "evidence"):
            (root / directory).mkdir(parents=True, exist_ok=True)
        source = root / "docs/planning/parents.md"
        source.write_text(
            "# Milestones\n\n## Parent 27-09\n| ID | Task | Completion evidence |\n"
            "|---|---|---|\n| CMR-0081 | Define quality dimensions | A reviewed quality specification. |\n",
            encoding="utf-8")
        for path in ("docs/specs/requirements.md", "docs/specs/design.md",
                     "tests/test_quality.py", "evidence/review.md"):
            (root / path).write_text("# Reference\n", encoding="utf-8")
        return {"schema_version": 1, "records": [{
            "task_id": "CMR-0081", "parent_id": "27-09",
            "source_path": "docs/planning/parents.md", "status": "completed",
            "requirement_refs": [{"path": "docs/specs/requirements.md", "section": "Quality"}],
            "design_refs": [{"path": "docs/specs/design.md", "section": "Data quality"}],
            "test_refs": [{"path": "tests/test_quality.py", "selector": "QualityTests"}],
            "evidence_refs": [{"path": "evidence/review.md", "description": "Reviewed quality definition"}],
            "dependencies": []}]}

    def test_valid_record_maps_existing_task_and_all_traceability_layers(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, data = Path(tmp), None
            data = self._fixture(root)
            with patch.object(requirements, "ROOT", root):
                result = requirements.trace(data, "27-09")
            self.assertEqual(result.errors, [])
            self.assertEqual(result.summary["records_checked"], 1)
            self.assertEqual(result.summary["reference_counts"]["test_refs"], 1)
            self.assertEqual(result.summary["status_counts"]["completed"], 1)

    def test_completed_record_without_evidence_is_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); data = self._fixture(root)
            data["records"][0]["evidence_refs"] = []
            with patch.object(requirements, "ROOT", root):
                result = requirements.trace(data, "all")
            self.assertIn("requirements.mapping.evidence_missing", [item.code for item in result.errors])

    def test_missing_canonical_requirement_reference_is_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); data = self._fixture(root)
            data["records"][0]["requirement_refs"] = []
            with patch.object(requirements, "ROOT", root):
                result = requirements.trace(data, "all")
            self.assertIn("requirements.mapping.requirement_missing", [item.code for item in result.errors])

    def test_unknown_task_id_in_declared_parent_is_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); data = self._fixture(root)
            data["records"][0]["task_id"] = "CMR-0082"
            with patch.object(requirements, "ROOT", root):
                result = requirements.trace(data, "all")
            self.assertIn("requirements.task_source.missing", [item.code for item in result.errors])

    def test_unsafe_reference_path_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); data = self._fixture(root)
            data["records"][0]["requirement_refs"] = [{"path": "../../outside.md"}]
            with patch.object(requirements, "ROOT", root):
                result = requirements.trace(data, "all")
            self.assertIn("requirements.path.unsafe", [item.code for item in result.errors])

    def test_duplicate_task_identifiers_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); data = self._fixture(root)
            data["records"].append(dict(data["records"][0]))
            with patch.object(requirements, "ROOT", root):
                result = requirements.trace(data, "all")
            self.assertIn("requirements.task_id.duplicate", [item.code for item in result.errors])

    def test_dependency_outside_scope_is_informational_not_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); data = self._fixture(root)
            data["records"][0]["dependencies"] = ["CMR-0053"]
            with patch.object(requirements, "ROOT", root):
                result = requirements.trace(data, "27-09")
            self.assertTrue(any(item.code == "requirements.dependencies.out_of_scope" for item in result.findings))
            self.assertIn("No completion", result.summary["completion_authority"])

    def test_cli_registers_requirements_trace_command(self):
        with tempfile.TemporaryDirectory() as tmp:
            manifest = Path(tmp) / "register.json"
            manifest.write_text(json.dumps({"schema_version": 1, "records": []}), encoding="utf-8")
            with patch("builtins.print"):
                code = main(["requirements", "trace", "--manifest", str(manifest),
                             "--scope", "all", "--format", "json"])
            self.assertEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
