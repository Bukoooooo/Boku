"""Tests for source-manifest-derived upstream dependency requirements."""
import json
import unittest
from pathlib import Path

from research.datasets.build_lineage_dependency_requirements import build_requirements

ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = ROOT / "data/research/dataset_source_manifest_2026-12-12.json"
LICENSE_PATH = ROOT / "research/datasets/source_license_register.json"


class LineageDependencyRequirementTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest_bytes = MANIFEST_PATH.read_bytes()
        cls.license_bytes = LICENSE_PATH.read_bytes()
        cls.manifest = json.loads(cls.manifest_bytes)
        cls.license_register = json.loads(cls.license_bytes)

    def test_inventory_covers_all_pinned_sources(self):
        result = build_requirements(self.manifest, self.license_register)
        self.assertEqual(len(result["sources"]), 8)
        self.assertEqual({row["dataset_id"] for row in result["sources"]},
                         {row["id"] for row in self.manifest["sources"]})

    def test_known_dependency_inventory_count_is_stable(self):
        result = build_requirements(self.manifest, self.license_register)
        self.assertEqual(len(result["requirements"]), 28)

    def test_morphynet_cognet_and_wiktionary_dependencies_are_present(self):
        result = build_requirements(self.manifest, self.license_register)
        labels = [row["dependency_label"] for row in result["requirements"]
                  if row["dependent_dataset_id"] == "morphynet"]
        self.assertTrue(any("Wiktionary" in label for label in labels))
        self.assertTrue(any("CogNet" in label for label in labels))

    def test_ambiguous_linguabase_lineage_is_preserved_as_requirements(self):
        result = build_requirements(self.manifest, self.license_register)
        labels = [row["dependency_label"] for row in result["requirements"]
                  if row["dependent_dataset_id"] == "linguabase"]
        self.assertTrue(any("do not map" in label.lower() or "does not map" in label.lower()
                            for label in labels))
        self.assertGreaterEqual(len(labels), 2)

    def test_requirement_ids_are_unique_and_source_bound(self):
        result = build_requirements(self.manifest, self.license_register)
        ids = [row["requirement_id"] for row in result["requirements"]]
        self.assertEqual(len(ids), len(set(ids)))
        for row in result["requirements"]:
            self.assertTrue(row["requirement_id"].startswith(f"req:{row['dependent_dataset_id']}:"))

    def test_inventory_never_claims_clearance(self):
        result = build_requirements(self.manifest, self.license_register)
        self.assertFalse(result["requirements_are_clearance"])
        self.assertFalse(result["production_authorized"])
        self.assertTrue(all(row["review_status"] == "requires_lineage_review"
                            for row in result["requirements"]))

    def test_generation_is_deterministic(self):
        first = build_requirements(self.manifest, self.license_register)
        second = build_requirements(self.manifest, self.license_register)
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
