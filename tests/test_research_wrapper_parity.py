"""Subprocess parity tests for the four supported research wrapper scripts."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTERS = (
    ROOT / "data/research/aml-register.template.json",
    ROOT / "data/research/aml-emergency-safety-register.json",
    ROOT / "data/research/aml-trees-green-infrastructure-register.json",
    ROOT / "data/research/aml-play-recreation-register.json",
    ROOT / "data/research/aml-public-services-register.json",
)


def invoke(arguments):
    return subprocess.run(
        [sys.executable, *map(str, arguments)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


class ResearchWrapperParityTests(unittest.TestCase):
    def test_validate_and_coverage_wrappers_match_shared_cli_text_output(self):
        for register in REGISTERS:
            for command, wrapper in (
                ("validate", "validate_sources.py"),
                ("coverage", "check_coverage.py"),
            ):
                with self.subTest(register=register.name, command=command):
                    legacy = invoke([
                        ROOT / "scripts" / wrapper,
                        "--register", register,
                    ])
                    shared = invoke([
                        "-m", "cmr_audit", "research", command,
                        "--profile", "aml", "--register", register,
                    ])
                    self.assertEqual(legacy.returncode, shared.returncode)
                    self.assertEqual(legacy.stdout, shared.stdout)
                    self.assertEqual(legacy.stderr, shared.stderr)

    def test_matrix_and_report_wrappers_match_shared_cli_artifacts(self):
        for register in REGISTERS:
            for command, wrapper, filename in (
                ("matrix", "generate_matrix.py", "matrix.md"),
                ("report", "generate_audit_report.py", "report.md"),
            ):
                with self.subTest(register=register.name, command=command):
                    with tempfile.TemporaryDirectory() as directory:
                        legacy_output = Path(directory) / ("legacy-" + filename)
                        shared_output = Path(directory) / ("shared-" + filename)
                        legacy = invoke([
                            ROOT / "scripts" / wrapper,
                            "--register", register,
                            "--output", legacy_output,
                        ])
                        shared = invoke([
                            "-m", "cmr_audit", "research", command,
                            "--profile", "aml", "--register", register,
                            "--output", shared_output,
                        ])
                        self.assertEqual(legacy.returncode, shared.returncode)
                        self.assertEqual(legacy.stderr, shared.stderr)
                        self.assertTrue(legacy.stdout.startswith("Wrote "))
                        self.assertTrue(shared.stdout.startswith("Wrote "))
                        self.assertTrue(legacy_output.is_file())
                        self.assertTrue(shared_output.is_file())
                        self.assertEqual(
                            legacy_output.read_bytes(),
                            shared_output.read_bytes(),
                        )

    def test_invalid_register_failure_matches_shared_cli(self):
        invalid_payloads = ("{invalid", '{"profile_id":"aml","schema_version":1}')
        for payload in invalid_payloads:
            with self.subTest(payload=payload):
                with tempfile.TemporaryDirectory() as directory:
                    register = Path(directory) / "invalid.json"
                    register.write_text(payload, encoding="utf-8")
                    legacy = invoke([
                        ROOT / "scripts/validate_sources.py",
                        "--register", register,
                    ])
                    shared = invoke([
                        "-m", "cmr_audit", "research", "validate",
                        "--profile", "aml", "--register", register,
                    ])
                    self.assertEqual(legacy.returncode, 1)
                    self.assertEqual(legacy.returncode, shared.returncode)
                    self.assertEqual(legacy.stdout, shared.stdout)
                    self.assertEqual(legacy.stderr, shared.stderr)
                    self.assertNotIn("Traceback", legacy.stderr)


if __name__ == "__main__":
    unittest.main()
