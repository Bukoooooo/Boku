import unittest
from research.datasets.semantic_review_policy import semantic_review_status

class SemanticReviewPolicyTests(unittest.TestCase):
    def test_unambiguous_row_remains_candidate(self):
        self.assertEqual(semantic_review_status(),("candidate",None))

    def test_duplicate_source_key_is_review_only(self):
        status,reason=semantic_review_status("duplicate_source_key")
        self.assertEqual(status,"insufficient_evidence")
        self.assertEqual(reason,"duplicate_source_key")

    def test_ambiguous_sense_inventory_is_review_only(self):
        status,reason=semantic_review_status("duplicate_sense_inventory")
        self.assertEqual(status,"insufficient_evidence")
        self.assertEqual(reason,"duplicate_sense_inventory")

    def test_missing_or_mismatched_sense_is_review_only(self):
        for reason in ("missing_sense_inventory","sense_label_not_in_unique_inventory"):
            with self.subTest(reason=reason):
                self.assertEqual(semantic_review_status(reason)[0],"insufficient_evidence")

if __name__=="__main__":
    unittest.main()
