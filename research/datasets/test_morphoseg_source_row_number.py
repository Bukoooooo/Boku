"""Tests for MorphoSeg audit source-locator stability."""
import unittest

from research.datasets.morphoseg_audit_utils import source_row_number, review_pair_id


class MorphoSegSourceRowNumberTests(unittest.TestCase):
    def test_first_batch_is_one_based(self):
        self.assertEqual(source_row_number(0, 0), 1)
        self.assertEqual(source_row_number(0, 4999), 5000)

    def test_second_batch_continues_after_first_batch(self):
        self.assertEqual(source_row_number(5000, 0), 5001)
        self.assertEqual(source_row_number(5000, 17), 5018)

    def test_review_pair_id_is_stable_for_same_source_rows(self):
        args = ("snapshot-v1", "example", 12, "a" * 64, "train", 34, "b" * 64)
        self.assertEqual(review_pair_id(*args), review_pair_id(*args))

    def test_review_pair_id_distinguishes_identical_payloads_at_different_locators(self):
        first = review_pair_id("snapshot-v1", "example", 12, "a" * 64, "train", 34, "b" * 64)
        second = review_pair_id("snapshot-v1", "example", 13, "a" * 64, "train", 34, "b" * 64)
        third = review_pair_id("snapshot-v1", "example", 12, "a" * 64, "train", 35, "b" * 64)
        self.assertEqual(len(first), 64)
        self.assertNotEqual(first, second)
        self.assertNotEqual(first, third)

    def test_row_number_is_deterministic_for_later_batches(self):
        self.assertEqual(source_row_number(10000, 4999), 15000)


if __name__ == "__main__":
    unittest.main()
