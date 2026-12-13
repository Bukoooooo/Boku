import unittest

from research.datasets.source_export_policy import (
    ALLOWED_DATASET_ASSERTIONS,
    GRAPH_ASSERTION_KINDS,
    jsonl_export_allowed,
)


class JsonlExportPolicyTests(unittest.TestCase):
    def test_only_explicit_dataset_kind_pairs_are_allowed(self):
        expected = {
            ("morphynet", "derivation"),
            ("unimorph", "derivation"),
            ("unimorph", "inflection"),
            ("linguabase", "family_candidate"),
            ("open_english_wordnet", "semantic_relation"),
        }
        actual = {
            (dataset_id, assertion_kind)
            for dataset_id, kinds in ALLOWED_DATASET_ASSERTIONS.items()
            for assertion_kind in kinds
        }
        self.assertEqual(actual, expected)

    def test_wrong_kind_for_known_dataset_is_rejected(self):
        self.assertFalse(jsonl_export_allowed("morphynet", "inflection"))
        self.assertFalse(jsonl_export_allowed("morphynet", "semantic_relation"))
        self.assertFalse(jsonl_export_allowed("unimorph", "family_candidate"))
        self.assertFalse(jsonl_export_allowed("linguabase", "semantic_relation"))
        self.assertFalse(jsonl_export_allowed("open_english_wordnet", "family_candidate"))

    def test_catvar_and_unknown_datasets_are_rejected(self):
        for assertion_kind in GRAPH_ASSERTION_KINDS:
            self.assertFalse(jsonl_export_allowed("catvar", assertion_kind))
            self.assertFalse(jsonl_export_allowed("unknown_dataset", assertion_kind))
            self.assertFalse(jsonl_export_allowed("", assertion_kind))

    def test_non_graph_assertion_kinds_are_rejected(self):
        for dataset_id in ALLOWED_DATASET_ASSERTIONS:
            self.assertFalse(jsonl_export_allowed(dataset_id, "lexical_definition"))
            self.assertFalse(jsonl_export_allowed(dataset_id, "segmentation"))
            self.assertFalse(jsonl_export_allowed(dataset_id, "morpheme_entry"))
            self.assertFalse(jsonl_export_allowed(dataset_id, "etymology"))

    def test_expected_pairs_are_allowed(self):
        self.assertTrue(jsonl_export_allowed("morphynet", "derivation"))
        self.assertTrue(jsonl_export_allowed("unimorph", "derivation"))
        self.assertTrue(jsonl_export_allowed("unimorph", "inflection"))
        self.assertTrue(jsonl_export_allowed("linguabase", "family_candidate"))
        self.assertTrue(jsonl_export_allowed("open_english_wordnet", "semantic_relation"))


if __name__ == "__main__":
    unittest.main()
