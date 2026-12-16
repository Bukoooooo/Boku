import gzip
import unittest

from research.datasets.audit_bawf_remaining_assets import inspect_csv_payload


class RemainingBawfAssetTests(unittest.TestCase):
    def test_gzip_asset_reports_schema_and_counts_without_row_values(self):
        raw = b"compound,component\\nbluebird,blue bird\\n"
        result = inspect_csv_payload(gzip.compress(raw), "fixture.csv.gz", True)
        self.assertEqual(result["header_columns"], ["compound", "component"])
        self.assertEqual(result["row_count_excluding_header"], 1)
        self.assertEqual(result["nonempty_cells_by_column"], {"compound": 1, "component": 1})
        self.assertNotIn("bluebird", str(result))
        self.assertFalse(result["raw_source_rows_exported"])

    def test_plain_csv_asset_reports_empty_rows(self):
        raw = b"base,alternative\\nlight,\\n,\\n"
        result = inspect_csv_payload(raw, "fixture.csv", False)
        self.assertEqual(result["row_count_excluding_header"], 2)
        self.assertEqual(result["blank_rows"], 1)
        self.assertEqual(result["nonempty_cells_by_column"], {"base": 1, "alternative": 0})


if __name__ == "__main__":
    unittest.main()
