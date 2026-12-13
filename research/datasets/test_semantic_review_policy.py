import unittest
from research.datasets.semantic_review_policy import semantic_review_status, review_only_relation_items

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

    def test_duplicate_association_row_items_remain_review_only_candidates_for_assertion_builder(self):
        items=review_only_relation_items("association","bank",["loan","credit","loan","bank",""])
        self.assertEqual([x["object_form"] for x in items],["loan","credit"])
        self.assertTrue(all(x["relation"]["direction"]=="subject_to_object" for x in items))

    def test_duplicate_antonym_row_preserves_axis_and_rating(self):
        items=review_only_relation_items("antonym","hot",["cold:5","cool:7","broken","hot:3"],axis="temperature")
        self.assertEqual([x["object_form"] for x in items],["cold","cool"])
        self.assertEqual(items[0]["source_fields"]["strength_rating"],5)
        self.assertEqual(items[0]["relation"]["semantic_label"],"temperature")
        self.assertEqual(items[0]["relation"]["direction"],"symmetric")

    def test_ambiguous_sense_association_keeps_sense_label(self):
        items=review_only_relation_items("sense_association","bank",["loan","credit"],sense="financial institution")
        self.assertEqual(items[0]["source_fields"]["sense"],"financial institution")
        self.assertEqual(items[0]["relation"]["semantic_label"],"financial institution")

    def test_unknown_review_mode_is_rejected(self):
        with self.assertRaises(ValueError):
            review_only_relation_items("unknown","bank",["loan"])

if __name__=="__main__":
    unittest.main()
