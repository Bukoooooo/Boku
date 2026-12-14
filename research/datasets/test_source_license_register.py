"""Guard the source/license register against missing dataset provenance controls."""
import json
import unittest
from pathlib import Path


REGISTER = Path(__file__).with_name("source_license_register.json")


class SourceLicenseRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REGISTER.read_text(encoding="utf-8"))

    def test_supported_schema_and_expected_collections(self):
        self.assertEqual(self.data["schema_version"], 1)
        expected = {
            "CatVar", "English-Morpheme-Segmentation", "Etymology-DB",
            "Linguabase", "MorphoSeg-English", "MorphyNet",
            "Open-English-WordNet", "UniMorph",
        }
        self.assertEqual(set(self.data["datasets"]), expected)

    def test_every_collection_has_license_evidence_and_status(self):
        for name, record in self.data["datasets"].items():
            with self.subTest(dataset=name):
                self.assertTrue(record.get("license") or record.get("data_license"))
                self.assertTrue(record.get("evidence"))
                self.assertTrue(record.get("integration_status"))

    def test_every_collection_has_actionable_provenance_controls(self):
        allowed_statuses = {
            "review_required",
            "candidate_subject_to_data_validation",
            "data_unavailable_in_mirror",
        }
        for name, record in self.data["datasets"].items():
            with self.subTest(dataset=name):
                self.assertTrue(record.get("upstream", "").startswith("https://"))
                self.assertIsInstance(record.get("conditions"), list)
                self.assertTrue(record["conditions"])
                self.assertIn(record["integration_status"], allowed_statuses)
                self.assertIsInstance(record.get("evidence"), str)
                self.assertGreater(len(record["evidence"].strip()), 20)

    def test_restricted_or_missing_sources_are_not_marked_approved(self):
        for name in ("CatVar", "MorphoSeg-English", "MorphyNet", "UniMorph", "Open-English-WordNet"):
            self.assertEqual(self.data["datasets"][name]["integration_status"], "review_required")
        self.assertEqual(self.data["datasets"]["Etymology-DB"]["integration_status"], "data_unavailable_in_mirror")


if __name__ == "__main__":
    unittest.main()
