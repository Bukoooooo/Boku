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

    def test_restricted_or_missing_sources_are_not_marked_approved(self):
        for name in ("CatVar", "MorphoSeg-English", "MorphyNet", "UniMorph", "Open-English-WordNet"):
            self.assertEqual(self.data["datasets"][name]["integration_status"], "review_required")
        self.assertEqual(self.data["datasets"]["Etymology-DB"]["integration_status"], "data_unavailable_in_mirror")


if __name__ == "__main__":
    unittest.main()
