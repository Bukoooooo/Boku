import unittest
from research.datasets.normalize_dataset_assertions import jsonl_export_allowed

class JsonlExportPolicyTests(unittest.TestCase):
    def test_catvar_is_withheld_by_default(self):
        self.assertFalse(jsonl_export_allowed("catvar"))

    def test_catvar_requires_explicit_release_gate(self):
        self.assertTrue(jsonl_export_allowed("catvar",allow_osl_catvar=True))

    def test_other_sources_remain_exportable_to_local_runner(self):
        self.assertTrue(jsonl_export_allowed("morphynet"))
        self.assertTrue(jsonl_export_allowed("linguabase"))

if __name__=="__main__":
    unittest.main()
