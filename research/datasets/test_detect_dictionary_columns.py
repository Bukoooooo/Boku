"""Synthetic regression tests for geometry-based dictionary column bands."""
import unittest
from research.datasets.detect_dictionary_columns import detect_column_bands


class DetectColumnBandsTests(unittest.TestCase):
    def test_detects_three_unequal_width_columns(self):
        words = []
        for x0, x1 in [(30, 170), (220, 390), (440, 610)]:
            for y in range(30, 700, 24):
                words.append({"x0": x0, "x1": x1, "y0": y, "y1": y + 10})
        self.assertEqual(
            detect_column_bands(words, 640, bin_width=2, min_gutter=20),
            [(12.0, 172.0), (220.0, 392.0), (440.0, 628.0)]
        )

    def test_ignores_small_word_spacing_gaps(self):
        words = [(30, 80), (83, 130), (133, 180), (183, 230)]
        self.assertEqual(
            detect_column_bands(words, 260, bin_width=1, min_gutter=14),
            [(12.0, 248.0)]
        )

    def test_detects_two_columns_with_unequal_widths(self):
        words = [(35, 190), (35, 190), (255, 520), (255, 520)]
        self.assertEqual(
            detect_column_bands(words, 550, bin_width=1, min_gutter=20),
            [(12.0, 191.0), (255.0, 538.0)]
        )

    def test_accepts_pymupdf_word_tuples(self):
        # PyMuPDF order: x0, y0, x1, y1, text, block, line, word number.
        words = [
            (30, 40, 170, 50, "left", 0, 0, 0),
            (220, 40, 390, 50, "middle", 1, 0, 0),
            (440, 40, 610, 50, "right", 2, 0, 0),
        ]
        self.assertEqual(
            detect_column_bands(words, 640, bin_width=2, min_gutter=20),
            [(12.0, 172.0), (220.0, 392.0), (440.0, 628.0)]
        )

    def test_empty_input_returns_no_bands(self):
        self.assertEqual(detect_column_bands([], 600), [])

    def test_invalid_page_width_rejected(self):
        with self.assertRaises(ValueError):
            detect_column_bands([], 0)


if __name__ == "__main__":
    unittest.main()
