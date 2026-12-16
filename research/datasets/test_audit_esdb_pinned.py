import unittest

from research.datasets.audit_esdb_pinned import (
    EXPECTED_GIT_BLOB,
    EXPECTED_BYTES,
    build_report,
    summarize_word_list,
    verify_pinned_payload,
)


class EsdbPinnedAuditTests(unittest.TestCase):
    def test_only_lowercase_simple_forms_enter_candidate_pool(self):
        rows = ["apple", "can't", "mother-in-law", "Apple", "NASA", "two words", "word2", ""]
        result = summarize_word_list(rows, {"apple"}, {"mother-in-law"})
        self.assertEqual(result["lowercase_alphabetic_apostrophe_hyphen_forms"], 3)
        self.assertEqual(result["lowercase_forms_without_apostrophes_hyphens_retained"], 2)
        self.assertEqual(result["existing_boku_vocabulary_overlap"], 1)
        self.assertEqual(result["novel_lowercase_spelling_candidates"], 1)
        self.assertEqual(result["novel_lowercase_forms_with_apostrophes"], 1)
        self.assertEqual(result["novel_candidates_already_in_curated_family_groups"], 1)
        self.assertEqual(result["capitalized_or_uppercase_forms_excluded"], 2)
        self.assertEqual(result["raw_source_rows_exported"], False)
        self.assertEqual(result["candidate_records_approved"], 0)

    def test_normalization_deduplicates_case_and_unicode_composition(self):
        result = summarize_word_list(["café", "cafe\u0301", "CAFÉ"], set(), set())
        self.assertEqual(result["unique_normalized_nonblank_forms"], 1)
        self.assertEqual(result["duplicate_normalized_forms_excess"], 2)
        self.assertEqual(result["lowercase_alphabetic_apostrophe_hyphen_forms"], 1)

    def test_capitalization_variants_are_counted_as_one_normalized_form(self):
        result = summarize_word_list(["Apple", "APPLE"], set(), set())
        self.assertEqual(result["capitalized_or_uppercase_forms_excluded"], 2)
        self.assertEqual(result["unique_normalized_capitalized_or_uppercase_forms_excluded"], 1)
        self.assertEqual(result["unique_raw_capitalized_forms_excluded"], 2)

    def test_titlecase_uppercase_and_mixed_case_are_separated(self):
        result = summarize_word_list(["Apple", "NASA", "iPhone"], set(), set())
        self.assertEqual(result["unique_title_case_forms_excluded"], 1)
        self.assertEqual(result["unique_all_uppercase_forms_excluded"], 1)
        self.assertEqual(result["unique_mixed_case_forms_excluded"], 1)
        self.assertEqual(result["capitalized_or_uppercase_forms_excluded"], 3)
        punctuated = summarize_word_list(["O'Neil"], set(), set())
        self.assertEqual(punctuated["capitalized_or_uppercase_forms_excluded"], 1)
        self.assertEqual(punctuated["unique_capitalized_or_uppercase_forms_with_nonalpha_chars_excluded"], 1)

    def test_hyphenated_lowercase_forms_remain_separate_candidates(self):
        result = summarize_word_list(["mother-in-law"], set(), set())
        self.assertEqual(result["novel_lowercase_spelling_candidates"], 1)
        self.assertEqual(result["novel_candidates_with_hyphens"], 1)

    def test_candidate_metadata_crosscheck_separates_pos_and_syllables(self):
        rows = ["apple", "mother-in-law", "cant", "can't"]
        metadata = {
            "apple": {"pos": ["noun"], "syllables": 2},
            "mother-in-law": {"pos": ["noun"], "syllables": 3},
            "cant": {"syllables": 1},
            "can't": {"pos": ["verb"], "syllables": 1},
        }
        result = summarize_word_list(
            rows, {"apple"}, {"mother-in-law"}, metadata
        )
        self.assertEqual(result["novel_candidates_with_existing_metadata"], 2)
        self.assertEqual(result["novel_candidates_with_pos_metadata"], 1)
        self.assertEqual(result["novel_candidates_with_syllable_metadata"], 2)
        self.assertEqual(result["novel_candidates_with_both_pos_and_syllable_metadata"], 1)
        self.assertEqual(result["family_overlap_candidates_with_both_pos_and_syllable_metadata"], 1)

    def test_pinned_payload_size_and_blob_must_match(self):
        with self.assertRaises(ValueError):
            verify_pinned_payload(b"not the pinned output")

    def test_build_report_keeps_raw_source_rows_out(self):
        payload = b"apple\nbanana\nApple\n"
        # Use a small synthetic fixture by patching the pinned identity contract.
        import research.datasets.audit_esdb_pinned as module
        old_size, old_blob = module.EXPECTED_BYTES, module.EXPECTED_GIT_BLOB
        import hashlib
        try:
            module.EXPECTED_BYTES = len(payload)
            module.EXPECTED_GIT_BLOB = hashlib.sha1(
                b"blob " + str(len(payload)).encode("ascii") + b"\0" + payload
            ).hexdigest()
            report = build_report(payload, {"apple"}, set())
        finally:
            module.EXPECTED_BYTES, module.EXPECTED_GIT_BLOB = old_size, old_blob
        self.assertEqual(report["summary"]["novel_lowercase_spelling_candidates"], 1)
        self.assertFalse(report["summary"]["raw_source_rows_exported"])
        self.assertFalse(report["rights_boundary"]["full_database_or_affix_files_cleared"])


if __name__ == "__main__":
    unittest.main()
