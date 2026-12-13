"""Regression tests for MorphoSeg current-versus-historical split policy."""
import unittest
from research.datasets.morphoseg_split_policy import (
    CURRENT_SPLITS, HISTORICAL_SPLITS, split_partition,
)

class MorphoSegSplitPolicyTests(unittest.TestCase):
    def test_current_splits_are_exactly_train_validation_test(self):
        self.assertEqual(set(CURRENT_SPLITS), {
            "train-00000-of-00001.parquet",
            "validation-00000-of-00001.parquet",
            "test-00000-of-00001.parquet",
        })

    def test_historical_val_is_separate(self):
        self.assertEqual(HISTORICAL_SPLITS, ("val-00000-of-00001.parquet",))
        self.assertTrue(set(CURRENT_SPLITS).isdisjoint(HISTORICAL_SPLITS))

    def test_each_split_maps_to_the_expected_bucket(self):
        for filename in CURRENT_SPLITS:
            self.assertEqual(split_partition(filename), "morphoseg_current")
        for filename in HISTORICAL_SPLITS:
            self.assertEqual(split_partition(filename), "morphoseg_historical_val")

    def test_unknown_split_is_not_silently_included(self):
        self.assertIsNone(split_partition("validation-extra.parquet"))

if __name__ == "__main__":
    unittest.main()
