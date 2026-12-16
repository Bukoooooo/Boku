import unittest

from research.datasets.audit_lira_phonics_candidate import (
    summarize_letter_sound_pairs,
    summarize_words,
)


class LiraPhonicsCandidateTests(unittest.TestCase):
    def test_word_coverage_and_variants_are_aggregated(self):
        rows = [
            {"word": "cat", "variant": 0, "syllable_count": 1, "syllable_types": ["closed"], "syllable_division": None},
            {"word": "read", "variant": 0, "syllable_count": 1, "syllable_types": ["vce"], "syllable_division": None},
            {"word": "read", "variant": 1, "syllable_count": 1, "syllable_types": ["unknown"], "syllable_division": None},
            {"word": "novel", "variant": 0, "syllable_count": 2, "syllable_types": [], "syllable_division": "VCV"},
        ]
        result = summarize_words(rows, {"cat", "read", "dog"})
        self.assertEqual(result["unique_nonblank_words"], 3)
        self.assertEqual(result["boku_vocabulary_overlap"], 2)
        self.assertEqual(result["boku_vocabulary_not_covered"], 1)
        self.assertEqual(result["matched_boku_words_with_multiple_variants"], 1)
        self.assertEqual(result["unique_words_with_unknown_syllable_type"], 1)
        self.assertEqual(result["unique_words_with_missing_syllable_types"], 1)
        self.assertEqual(result["raw_source_rows_exported"], False)

    def test_letter_sound_pairs_count_words_and_pronunciation_groups(self):
        rows = [
            {"word": "cat", "pronunciation": "K AE T", "syllable_index": 0},
            {"word": "cat", "pronunciation": "K AE T", "syllable_index": 0},
            {"word": "read", "pronunciation": "R EH D", "syllable_index": 0},
            {"word": "read", "pronunciation": "R IY D", "syllable_index": 0},
        ]
        result = summarize_letter_sound_pairs(rows, {"cat", "read", "dog"})
        self.assertEqual(result["letter_sound_pair_rows"], 4)
        self.assertEqual(result["unique_nonblank_words"], 2)
        self.assertEqual(result["boku_vocabulary_overlap"], 2)
        self.assertEqual(result["distinct_word_pronunciation_groups"], 3)
        self.assertEqual(result["matched_boku_word_pronunciation_groups"], 3)


if __name__ == "__main__":
    unittest.main()
