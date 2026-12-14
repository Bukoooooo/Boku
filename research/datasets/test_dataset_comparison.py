"""Tests for aggregate relation comparison helpers."""
import unittest

from research.datasets.dataset_comparison import compare_relation_sets, pairwise_set_overlaps


class RelationComparisonTests(unittest.TestCase):
    def test_directed_and_reversed_pairs_are_distinguished(self):
        left = {("run", "runner"), ("happy", "happiness"), ("play", "player")}
        right = {("run", "runner"), ("happiness", "happy"), ("play", "playful")}
        result = compare_relation_sets(left, right)
        self.assertEqual(result["shared_directed_pairs"], 1)
        self.assertEqual(result["shared_undirected_pairs"], 2)
        self.assertEqual(result["left_to_right_reversed_only_pairs"], 1)
        self.assertEqual(result["left_only_directed_pairs"], 2)
        self.assertEqual(result["right_only_directed_pairs"], 2)

    def test_duplicates_and_empty_values_are_ignored(self):
        result = compare_relation_sets(
            {("a", "b"), ("a", "b"), ("", "x")},
            {("a", "b"), ("b", "")},
        )
        self.assertEqual(result["left_unique_directed_pairs"], 1)
        self.assertEqual(result["right_unique_directed_pairs"], 1)
        self.assertEqual(result["shared_directed_pairs"], 1)

    def test_pairwise_set_overlaps_are_sorted_and_aggregate_only(self):
        result = pairwise_set_overlaps({
            "train": {"a", "b", "c"},
            "validation": {"c", "d"},
            "test": {"x"},
        })
        self.assertEqual(result[0]["set_a"], "train")
        self.assertEqual(result[0]["set_b"], "validation")
        self.assertEqual(result[0]["intersection"], 1)
        self.assertEqual(len(result), 3)


if __name__ == "__main__":
    unittest.main()
