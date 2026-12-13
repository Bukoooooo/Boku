import unittest
from research.datasets.source_export_policy import jsonl_export_allowed

class JsonlExportPolicyTests(unittest.TestCase):
    def test_catvar_is_withheld_by_default(self):
        self.assertFalse(jsonl_export_allowed("catvar","derivation"))

    def test_catvar_cannot_be_enabled_by_a_runtime_override(self):
        self.assertFalse(jsonl_export_allowed("catvar","derivation"))
        self.assertFalse(jsonl_export_allowed("catvar","family_candidate"))
        self.assertFalse(jsonl_export_allowed("catvar","semantic_relation"))

    def test_other_sources_remain_exportable_to_local_runner(self):
        self.assertTrue(jsonl_export_allowed("morphynet","derivation"))
        self.assertTrue(jsonl_export_allowed("linguabase","semantic_relation"))
        self.assertFalse(jsonl_export_allowed("morphoseg","segmentation"))
        self.assertFalse(jsonl_export_allowed("linguabase","lexical_definition"))

if __name__=="__main__":
    unittest.main()
