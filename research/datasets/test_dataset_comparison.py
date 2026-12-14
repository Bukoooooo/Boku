"""Tests for aggregate relation comparison helpers."""
import unittest

from research.datasets.dataset_comparison import (
    compare_annotated_splits, compare_relation_sets, pairwise_set_overlaps, wordnet_entry_paths,
)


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

    def test_annotation_overlap_distinguishes_same_word_from_same_segmentation(self):
        left = {
            "happy": {("hap", "py")},
            "runner": {("run", "ner")},
        }
        right = {
            "happy": {("hap", "py")},
            "runner": {("run", "n", "er")},
            "sad": {("sad",)},
        }
        result = compare_annotated_splits("train", left, "validation", right)
        self.assertEqual(result["shared_words"], 2)
        self.assertEqual(result["words_with_identical_annotation_sets"], 1)
        self.assertEqual(result["words_with_different_annotation_sets"], 1)
        self.assertEqual(result["identical_word_segmentation_pairs"], 1)
        self.assertEqual(result["annotations_only_in_a"], 1)
        self.assertEqual(result["annotations_only_in_b"], 2)


    def test_wordnet_paths_come_only_from_audited_entries_files(self):
        audit = {"data_file_inspections": [
            {"path": "Open-English-WordNet/entries-z.json"},
            {"path": "Open-English-WordNet/entries-a.json"},
            {"path": "Open-English-WordNet/senses-a.json"},
            {"path": "Other/entries-b.json"},
            {"path": "Open-English-WordNet/entries-a.json"},
            {"path": None},
        ]}
        self.assertEqual(wordnet_entry_paths(audit), [
            "Open-English-WordNet/entries-a.json",
            "Open-English-WordNet/entries-z.json",
        ])

    def test_wordnet_path_selection_returns_empty_for_missing_audit_inventory(self):
        self.assertEqual(wordnet_entry_paths({}), [])
        self.assertEqual(wordnet_entry_paths({"data_file_inspections": None}), [])
        self.assertEqual(wordnet_entry_paths(None), [])
        self.assertEqual(wordnet_entry_paths([]), [])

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
