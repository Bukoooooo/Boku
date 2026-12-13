"""Tests for metadata-only dataset count availability classification."""
import unittest
from research.datasets.dataset_audit_summary import has_record_count
from research.datasets.audit_private_datasets import count_delimited_rows


class DatasetAuditSummaryTests(unittest.TestCase):
    def test_parquet_row_count_is_available(self):
        self.assertTrue(has_record_count({"rows": 123, "schema": []}))

    def test_json_dictionary_key_count_is_available(self):
        self.assertTrue(has_record_count({"top_level_keys": 26, "top_level_type": "dict"}))

    def test_fixed_collection_lengths_are_available(self):
        self.assertTrue(has_record_count({"collection_lengths": {"m": 2, "w": 3}}))

    def test_zero_is_a_valid_count(self):
        self.assertTrue(has_record_count({"records": 0}))

    def test_schema_without_cardinality_is_not_counted(self):
        self.assertFalse(has_record_count({"path": "x.json", "schema": []}))

    def test_null_count_is_not_available(self):
        self.assertFalse(has_record_count({"rows": None}))

    def test_empty_collection_lengths_are_not_available(self):
        self.assertFalse(has_record_count({"collection_lengths": {}}))

    def test_malformed_or_boolean_count_is_not_available(self):
        self.assertFalse(has_record_count({"data_rows": "12"}))
        self.assertFalse(has_record_count({"rows": True}))

    def test_collection_lengths_require_valid_values(self):
        self.assertFalse(has_record_count({"collection_lengths": {"m": 2, "w": None}}))

    def test_empty_delimited_file_has_zero_rows(self):
        self.assertEqual(count_delimited_rows([], iter(()), False), 0)

    def test_header_only_file_has_zero_data_rows(self):
        self.assertEqual(count_delimited_rows(["word"], iter(()), True), 0)

    def test_headerless_file_counts_first_record(self):
        self.assertEqual(count_delimited_rows(["word"], iter((["next"], ["last"])), False), 3)

    def test_headered_file_excludes_header(self):
        self.assertEqual(count_delimited_rows(["word"], iter((["next"], ["last"])), True), 2)


if __name__ == "__main__":
    unittest.main()
