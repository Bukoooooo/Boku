import gzip
import unittest

from research.datasets.audit_bawf_remaining_assets import compare_word_key_sets, inspect_csv_payload


class RemainingBawfAssetTests(unittest.TestCase):
    def test_gzip_asset_reports_schema_and_counts_without_row_values(self):
        raw = b"compound,component\nbluebird,blue bird\n"
        result = inspect_csv_payload(gzip.compress(raw), "fixture.csv.gz", True)
        self.assertEqual(result["header_columns"], ["compound", "component"])
        self.assertEqual(result["row_count_excluding_header"], 1)
        self.assertEqual(result["nonempty_cells_by_column"], {"compound": 1, "component": 1})
        self.assertEqual(result["unique_word_key_values"], 0)
        self.assertIsNone(result["word_key_field"])
        self.assertNotIn("bluebird", str(result))
        self.assertFalse(result["raw_source_rows_exported"])



    def test_word_key_counts_are_casefolded_and_never_exported(self):
        raw = b"Word,component\nCat,animal\ncat,feline\nDOG,animal\n,blank\n"
        result = inspect_csv_payload(raw, "fixture.csv", False)
        self.assertEqual(result["word_key_field"], "Word")
        self.assertEqual(result["rows_with_word_key"], 3)
        self.assertEqual(result["unique_word_key_values"], 2)
        self.assertEqual(result["duplicate_word_key_rows"], 1)
        self.assertEqual(result["blank_word_key_rows"], 1)
        self.assertEqual(result["_word_keys"], {"cat", "dog"})
        self.assertFalse(result["raw_source_rows_exported"])


    def test_duplicate_word_keys_are_split_by_payload_identity(self):
        raw = b"Word,source\ncat,A\ncat,A\ndog,B\ndog,C\n"
        result = inspect_csv_payload(raw, "fixture.csv", False)
        self.assertEqual(result["unique_word_key_values"], 2)
        self.assertEqual(result["duplicate_word_key_rows"], 2)
        self.assertEqual(result["duplicate_word_keys"], 2)
        self.assertEqual(result["duplicate_keys_with_identical_payload"], 1)
        self.assertEqual(result["duplicate_keys_with_conflicting_payload"], 1)
        self.assertEqual(result["identical_duplicate_rows"], 1)
        self.assertEqual(result["conflicting_duplicate_rows"], 1)
        self.assertFalse(result["raw_source_rows_exported"])

    def test_word_key_comparison_exports_counts_not_values(self):
        result = compare_word_key_sets(
            {"cat", "dog", "bird"},
            {"dog", "bird", "fish"},
            "left.csv",
            "right.csv",
        )
        self.assertEqual(result["overlapping_unique_word_keys"], 2)
        self.assertEqual(result["left_only_unique_word_keys"], 1)
        self.assertEqual(result["right_only_unique_word_keys"], 1)
        self.assertFalse(result["exact_set_match"])
        self.assertNotIn("cat", str(result))
        self.assertFalse(result["raw_word_keys_exported"])

    def test_plain_csv_asset_reports_empty_rows(self):
        raw = b"base,alternative\nlight,\n,\n"
        result = inspect_csv_payload(raw, "fixture.csv", False)
        self.assertEqual(result["row_count_excluding_header"], 2)
        self.assertEqual(result["blank_rows"], 1)
        self.assertEqual(result["nonempty_cells_by_column"], {"base": 1, "alternative": 0})
        self.assertEqual(result["unique_word_key_values"], 0)


if __name__ == "__main__":
    unittest.main()
