import unittest

from research.datasets.linguabase_family_tier_logic import compare_pair_sets


class FamilyTierComparisonTests(unittest.TestCase):
    def test_reports_shared_and_tier_specific_pairs(self):
        result = compare_pair_sets({"a", "b", "c"}, {"b", "c", "d", "e"})
        self.assertEqual(result["core_unique_pairs"], 3)
        self.assertEqual(result["full_unique_pairs"], 4)
        self.assertEqual(result["shared_unique_pairs"], 2)
        self.assertEqual(result["core_only_unique_pairs"], 1)
        self.assertEqual(result["full_only_unique_pairs"], 2)
        self.assertEqual(result["union_unique_pairs"], 5)
        self.assertEqual(result["jaccard_similarity"], 0.4)
        self.assertAlmostEqual(result["core_containment_in_full"], 2 / 3)
        self.assertEqual(result["full_containment_in_core"], 0.5)

    def test_does_not_assume_core_is_subset_of_full(self):
        result = compare_pair_sets({"core-only"}, {"full-only"})
        self.assertEqual(result["shared_unique_pairs"], 0)
        self.assertEqual(result["core_only_unique_pairs"], 1)
        self.assertEqual(result["full_only_unique_pairs"], 1)
        self.assertEqual(result["jaccard_similarity"], 0.0)

    def test_empty_sets_are_defined(self):
        result = compare_pair_sets(set(), set())
        self.assertEqual(result["union_unique_pairs"], 0)
        self.assertEqual(result["jaccard_similarity"], 1.0)
        self.assertEqual(result["core_containment_in_full"], 1.0)
        self.assertEqual(result["full_containment_in_core"], 1.0)

    def test_output_contains_only_aggregate_metrics(self):
        result = compare_pair_sets({"private-form-hash"}, {"other-private-form-hash"})
        self.assertNotIn("private-form-hash", repr(result))
        self.assertNotIn("other-private-form-hash", repr(result))


if __name__ == "__main__":
    unittest.main()
