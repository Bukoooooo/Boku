"""Tests for MorphoSeg audit source-locator stability."""
import unittest

from research.datasets.audit_morphoseg_fixie_roles import source_row_number


class MorphoSegSourceRowNumberTests(unittest.TestCase):
    def test_first_batch_is_one_based(self):
        self.assertEqual(source_row_number(0, 0), 1)
        self.assertEqual(source_row_number(0, 4999), 5000)

    def test_second_batch_continues_after_first_batch(self):
        self.assertEqual(source_row_number(5000, 0), 5001)
        self.assertEqual(source_row_number(5000, 17), 5018)

    def test_row_number_is_deterministic_for_later_batches(self):
        self.assertEqual(source_row_number(10000, 4999), 15000)


if __name__ == "__main__":
    unittest.main()
