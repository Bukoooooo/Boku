import unittest

from research.datasets.audit_lira_phonics_candidate import (
    check_written_syllable_alignment,
    summarize_boku_syllable_count_agreement,
    summarize_missing_count_word_alignment,
    summarize_letter_sound_pairs,
    summarize_words,
    summarize_written_syllable_alignment,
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


    def test_reconstructs_graphemes_without_silent_letters_or_duplicate_multiphoneme_graphemes(self):
        word = {
            "word": "box",
            "syllable_count": 1,
            "path": [
                {"grapheme": "b", "phoneme": "B", "rule": "b"},
                {"grapheme": "o", "phoneme": "AA", "rule": "o"},
                {"grapheme": "x", "phoneme": "K S", "rule": "x"},
            ],
        }
        pairs = [
            {"pair_index": 0, "grapheme": "b", "phoneme": "B", "syllable_index": 0},
            {"pair_index": 1, "grapheme": "o", "phoneme": "AA", "syllable_index": 0},
            {"pair_index": 2, "grapheme": "x", "phoneme": "K", "syllable_index": 0},
            {"pair_index": 3, "grapheme": "x", "phoneme": "S", "syllable_index": 0},
        ]
        result = check_written_syllable_alignment(word, pairs)
        self.assertEqual(result["status"], "exact_no_silent_graphemes")
        self.assertEqual(result["reconstructed_syllable_count"], 1)

    def test_reconstructs_two_written_syllables_from_syllable_indices(self):
        word = {
            "word": "sunset",
            "syllable_count": 2,
            "path": [
                {"grapheme": "s", "phoneme": "S", "rule": "s"},
                {"grapheme": "u", "phoneme": "AH", "rule": "u"},
                {"grapheme": "n", "phoneme": "N", "rule": "n"},
                {"grapheme": "s", "phoneme": "S", "rule": "s"},
                {"grapheme": "e", "phoneme": "EH", "rule": "e"},
                {"grapheme": "t", "phoneme": "T", "rule": "t"},
            ],
        }
        pairs = [
            {"pair_index": i, "grapheme": item["grapheme"], "phoneme": item["phoneme"],
             "syllable_index": 0 if i < 3 else 1}
            for i, item in enumerate(word["path"])
        ]
        result = check_written_syllable_alignment(word, pairs)
        self.assertEqual(result["status"], "exact_no_silent_graphemes")
        self.assertEqual(result["reconstructed_syllable_count"], 2)

    def test_silent_graphemes_are_not_guessed_into_a_syllable(self):
        word = {
            "word": "cake",
            "syllable_count": 1,
            "path": [
                {"grapheme": "c", "phoneme": "K", "rule": "c"},
                {"grapheme": "a", "phoneme": "EY", "rule": "a_e"},
                {"grapheme": "k", "phoneme": "K", "rule": "k"},
                {"grapheme": "e", "phoneme": "", "rule": "silent_e"},
            ],
        }
        pairs = [
            {"pair_index": 0, "grapheme": "c", "phoneme": "K", "syllable_index": 0},
            {"pair_index": 1, "grapheme": "a", "phoneme": "EY", "syllable_index": 0},
            {"pair_index": 2, "grapheme": "k", "phoneme": "K", "syllable_index": 0},
        ]
        result = check_written_syllable_alignment(word, pairs)
        self.assertEqual(result["status"], "silent_grapheme_requires_review")
        self.assertEqual(result["silent_graphemes"], 1)

    def test_path_pair_mismatch_is_rejected(self):
        word = {
            "word": "cat",
            "syllable_count": 1,
            "path": [{"grapheme": "c", "phoneme": "K", "rule": "c"}],
        }
        pairs = [{"pair_index": 0, "grapheme": "k", "phoneme": "K", "syllable_index": 0}]
        result = check_written_syllable_alignment(word, pairs)
        self.assertEqual(result["status"], "path_pair_mismatch")


    def test_conflicting_duplicate_variant_paths_are_held_for_review(self):
        words = [
            {"word": "read", "pronunciation": "R EH D", "variant": 0, "syllable_count": 1,
             "path": [{"grapheme": "r", "phoneme": "R", "rule": "r"}]},
            {"word": "read", "pronunciation": "R EH D", "variant": 1, "syllable_count": 1,
             "path": [{"grapheme": "re", "phoneme": "R", "rule": "re"}]},
        ]
        result = summarize_written_syllable_alignment(words, [], {"read"})
        self.assertEqual(result["groups_with_duplicate_word_rows"], 1)
        self.assertEqual(result["groups_with_conflicting_paths"], 1)
        self.assertEqual(result["boku_alignment_status_counts"], {"conflicting_paths": 1})
        self.assertEqual(result["boku_exact_reconstruction_coverage_pct"], 0)

    def test_conflicting_syllable_counts_are_held_for_review(self):
        path = [{"grapheme": "c", "phoneme": "K", "rule": "c"}]
        words = [
            {"word": "cat", "pronunciation": "K AE T", "variant": 0, "syllable_count": 1, "path": path},
            {"word": "cat", "pronunciation": "K AE T", "variant": 1, "syllable_count": 2, "path": path},
        ]
        result = summarize_written_syllable_alignment(words, [], {"cat"})
        self.assertEqual(result["groups_with_conflicting_syllable_counts"], 1)
        self.assertEqual(result["boku_alignment_status_counts"], {"conflicting_syllable_counts": 1})


    def test_boku_syllable_counts_are_compared_by_word_and_variant(self):
        rows = [
            {"word": "cat", "syllable_count": 1, "variant": 0},
            {"word": "read", "syllable_count": 1, "variant": 0},
            {"word": "read", "syllable_count": 2, "variant": 1},
            {"word": "record", "syllable_count": 2, "variant": 0},
            {"word": "shore", "syllable_count": 1, "variant": 0},
            {"word": "tomato", "syllable_count": 2, "variant": 0},
            {"word": "extra", "syllable_count": 1, "variant": 0, "syllable_types": ["closed"], "path": [{"grapheme": "e", "phoneme": "EH", "rule": "e"}], "syllable_division": None},
            {"word": "outside", "syllable_count": 2, "variant": 0},
        ]
        metadata = {
            "cat": {"syllables": 1},
            "read": {"syllables": 1},
            "record": {"syllables": 3},
            "shore": {"syllables": 1, "syllablesEstimated": True},
            "tomato": {"syllables": 3, "syllablesEstimated": True},
            "outside": {"syllables": 2},
        }
        result = summarize_boku_syllable_count_agreement(rows, metadata, {"cat", "read", "record", "shore", "tomato", "extra"})
        self.assertEqual(result["boku_words_compared_with_lira"], 5)
        self.assertEqual(result["boku_vocabulary_metadata_words_with_syllable_count"], 5)
        self.assertEqual(result["boku_metadata_words_with_syllable_count"], 6)
        self.assertEqual(result["boku_words_with_unambiguous_matching_count"], 2)
        self.assertEqual(result["boku_words_with_unambiguous_count_mismatch"], 2)
        self.assertEqual(result["boku_words_with_lira_variant_count_disagreement"], 1)
        self.assertEqual(result["boku_manual_estimate_matches"], 1)
        self.assertEqual(result["boku_manual_estimate_mismatches"], 1)
        self.assertEqual(result["boku_cmudict_based_matches"], 1)
        self.assertEqual(result["boku_cmudict_based_mismatches"], 1)
        self.assertEqual(result["boku_vocabulary_words_missing_syllable_count"], 1)
        self.assertEqual(result["boku_missing_syllable_count_words_with_lira_data"], 1)
        self.assertEqual(result["boku_missing_syllable_count_words_with_unambiguous_lira_count"], 1)
        self.assertFalse(result["raw_source_rows_exported"])


    def test_missing_boku_counts_report_only_exact_written_syllable_alignments(self):
        words = [
            {"word": "cake", "pronunciation": "K EY K", "syllable_count": 1,
             "path": [
                 {"grapheme": "c", "phoneme": "K", "rule": "c"},
                 {"grapheme": "a", "phoneme": "EY", "rule": "a_e"},
                 {"grapheme": "k", "phoneme": "K", "rule": "k"},
                 {"grapheme": "e", "phoneme": "", "rule": "silent_e"},
             ]},
            {"word": "box", "pronunciation": "B AA K S", "syllable_count": 1,
             "path": [
                 {"grapheme": "b", "phoneme": "B", "rule": "b"},
                 {"grapheme": "o", "phoneme": "AA", "rule": "o"},
                 {"grapheme": "x", "phoneme": "K S", "rule": "x"},
             ]},
        ]
        pairs = [
            {"word": "cake", "pronunciation": "K EY K", "pair_index": 0, "grapheme": "c", "phoneme": "K", "syllable_index": 0},
            {"word": "cake", "pronunciation": "K EY K", "pair_index": 1, "grapheme": "a", "phoneme": "EY", "syllable_index": 0},
            {"word": "cake", "pronunciation": "K EY K", "pair_index": 2, "grapheme": "k", "phoneme": "K", "syllable_index": 0},
            {"word": "box", "pronunciation": "B AA K S", "pair_index": 0, "grapheme": "b", "phoneme": "B", "syllable_index": 0},
            {"word": "box", "pronunciation": "B AA K S", "pair_index": 1, "grapheme": "o", "phoneme": "AA", "syllable_index": 0},
            {"word": "box", "pronunciation": "B AA K S", "pair_index": 2, "grapheme": "x", "phoneme": "K", "syllable_index": 0},
            {"word": "box", "pronunciation": "B AA K S", "pair_index": 3, "grapheme": "x", "phoneme": "S", "syllable_index": 0},
        ]
        result = summarize_missing_count_word_alignment(words, pairs, {"cat": {"syllables": 1}}, {"cat", "cake", "box"})
        self.assertEqual(result["boku_vocabulary_words_missing_syllable_count"], 2)
        self.assertEqual(result["missing_count_words_with_lira_pronunciation_data"], 2)
        self.assertEqual(result["missing_count_words_with_any_exact_written_syllable_reconstruction"], 1)
        self.assertEqual(result["missing_count_words_with_all_pronunciation_groups_exact"], 1)
        self.assertEqual(result["missing_count_word_pronunciation_group_status_counts"], {
            "exact_no_silent_graphemes": 1,
            "silent_grapheme_requires_review": 1,
        })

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
