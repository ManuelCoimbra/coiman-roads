"""Integrity checks for the Phase 6A synthetic network fixture catalogue.

These tests do not validate graph topology, routing, access or geographic truth.
"""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures" / "network"


class NetworkContractFixtureTests(unittest.TestCase):
    def setUp(self):
        self.manifest = json.loads((FIXTURES / "manifest.json").read_text(encoding="utf-8"))

    def test_schema_is_valid_json_and_declares_closed_versioned_contract(self):
        schema_path = ROOT / self.manifest["schema"]
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(schema["$defs"]["edge"]["additionalProperties"], False)
        self.assertEqual(
            set(schema["$defs"]["edge"]["properties"]["mode"]["enum"]),
            {"road", "pedestrian", "cycling", "rail"},
        )

    def test_manifest_has_five_positive_and_four_negative_fixtures(self):
        self.assertEqual(len(self.manifest["positive"]), 5)
        self.assertEqual(len(self.manifest["negative"]), 4)

    def test_every_fixture_is_readable_and_marked_synthetic(self):
        entries = self.manifest["positive"] + self.manifest["negative"]
        for entry in entries:
            with self.subTest(path=entry["path"]):
                data = json.loads((FIXTURES / entry["path"]).read_text(encoding="utf-8"))
                self.assertEqual(data["schema_version"], 1)
                self.assertIs(data["fixture_only"], True)
                self.assertTrue(data["network_id"])
                self.assertTrue(data["source_records"])
                self.assertEqual(data["network_state"], "current")

    def test_fixture_entity_ids_are_unique_within_each_collection(self):
        entries = self.manifest["positive"] + self.manifest["negative"]
        collections = ("source_records", "nodes", "edges", "turn_restrictions", "crossings", "transfers", "scheduled_services")
        for entry in entries:
            data = json.loads((FIXTURES / entry["path"]).read_text(encoding="utf-8"))
            for collection in collections:
                identifiers = [item["id"] for item in data[collection]]
                with self.subTest(path=entry["path"], collection=collection):
                    self.assertEqual(len(identifiers), len(set(identifiers)))

    def test_negative_fixtures_declare_expected_findings(self):
        for entry in self.manifest["negative"]:
            with self.subTest(path=entry["path"]):
                self.assertIn(entry["expected_result"], {"reject", "review"})
                self.assertTrue(entry["expected_findings"])
                data = json.loads((FIXTURES / entry["path"]).read_text(encoding="utf-8"))
                self.assertEqual(data["fixture_expectation"]["expected_findings"], entry["expected_findings"])

    def test_positive_fixtures_cover_required_modes_and_transfer_services(self):
        modes = set()
        has_transfer = False
        service_types = set()
        for entry in self.manifest["positive"]:
            data = json.loads((FIXTURES / entry["path"]).read_text(encoding="utf-8"))
            modes.update(edge["mode"] for edge in data["edges"])
            has_transfer = has_transfer or bool(data["transfers"])
            service_types.update(service["service_type"] for service in data["scheduled_services"])
        self.assertTrue({"road", "pedestrian", "cycling", "rail"}.issubset(modes))
        self.assertTrue(has_transfer)
        self.assertEqual(service_types, {"ferry", "flight"})


if __name__ == "__main__":
    unittest.main()
