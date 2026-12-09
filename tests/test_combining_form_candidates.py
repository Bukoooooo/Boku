import json
import unittest
from pathlib import Path

INVENTORY = (
    Path(__file__).resolve().parents[1]
    / "data"
    / "research"
    / "combining_forms_candidates.json"
)


class CombiningFormCandidateInventoryTest(unittest.TestCase):
    def test_inventory_is_research_only_and_provenance_is_present(self):
        data = json.loads(INVENTORY.read_text(encoding="utf-8"))
        self.assertEqual(data["schema_version"], 1)
        self.assertEqual(data["status"], "research_candidates_only")
        self.assertFalse(data["policy"]["approved"])
        self.assertTrue(data["policy"]["creates_no_word_family_edges"])
        self.assertTrue(data["policy"]["candidate_classifications_require_manual_review"])
        self.assertEqual(data["source"]["license"], "MIT")
        self.assertEqual(data["source"]["git_blob_sha"],
                         "d92561d0ea2780da72c6eda7654a73c1c161dec2")
        notices = Path(__file__).resolve().parents[1] / data["source"]["third_party_notices"]
        self.assertTrue(notices.exists())
        self.assertIn("Copyright (c) 2019 Colin Goldberg",
                      notices.read_text(encoding="utf-8"))

    def test_candidate_forms_are_unique_and_unreviewed(self):
        data = json.loads(INVENTORY.read_text(encoding="utf-8"))
        forms = [record["form"] for record in data["records"]]
        self.assertEqual(len(forms), 31)
        self.assertEqual(len(forms), len(set(forms)))
        for record in data["records"]:
            self.assertEqual(record["review_status"], "unreviewed")
            self.assertIsNone(record["confidence"])
            self.assertIn("candidate", record["candidate_class"])
            self.assertIsInstance(record["source_positions"], list)
            self.assertIsInstance(record["source_examples"], list)


if __name__ == "__main__":
    unittest.main()
