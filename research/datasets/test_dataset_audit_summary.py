"""Tests for metadata-only dataset count availability classification."""
import unittest
from research.datasets.dataset_audit_summary import has_record_count

class DatasetAuditSummaryTests(unittest.TestCase):
    def test_parquet_row_count_is_available(self):
        self.assertTrue(has_record_count({"rows": 123, "schema": []}))

    def test_json_dictionary_key_count_is_available(self):
        self.assertTrue(has_record_count({"top_level_keys": 26, "top_level_type": "dict"}))

    def test_fixed_collection_lengths_are_available(self):
        self.assertTrue(has_record_count({"collection_lengths": {"m": 2, "w": 3}}))

    def test_schema_without_cardinality_is_not_counted(self):
        self.assertFalse(has_record_count({"path": "x.json", "schema": []}))

if __name__ == "__main__":
    unittest.main()
