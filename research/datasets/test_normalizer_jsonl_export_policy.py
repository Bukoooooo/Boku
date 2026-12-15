import json
import unittest
from pathlib import Path

from research.datasets.source_export_policy import (
    ALLOWED_DATASET_ASSERTIONS,
    GRAPH_ASSERTION_KINDS,
    jsonl_export_allowed,
    aggregate_fingerprint_allowed,
    aggregate_fingerprint_block_reason,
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

    def test_allowed_dataset_ids_exist_in_reviewed_source_manifest(self):
        manifest = json.loads(
            Path("data/research/dataset_source_manifest_2026-12-12.json").read_text(encoding="utf-8")
        )
        manifest_ids = {source["id"] for source in manifest["sources"]}
        self.assertTrue(set(ALLOWED_DATASET_ASSERTIONS).issubset(manifest_ids))

    def test_catvar_preposition_supplement_is_never_family_evidence(self):
        from research.datasets.source_export_policy import catvar_family_candidate_allowed

        self.assertTrue(catvar_family_candidate_allowed("CatVar/catvar-master/catvar21.signed"))
        self.assertFalse(catvar_family_candidate_allowed("CatVar/catvar-master/catvar2.prep.signed"))
        self.assertFalse(catvar_family_candidate_allowed("CatVar/unknown.signed"))

    def test_wrong_kind_for_known_dataset_is_rejected(self):
        self.assertFalse(jsonl_export_allowed("morphynet", "inflection"))
        self.assertFalse(jsonl_export_allowed("morphynet", "semantic_relation"))
        self.assertFalse(jsonl_export_allowed("unimorph", "family_candidate"))
        self.assertFalse(jsonl_export_allowed("linguabase", "semantic_relation"))
        self.assertFalse(jsonl_export_allowed("open_english_wordnet", "family_candidate"))

    def test_non_graph_and_review_only_sources_are_rejected(self):
        for dataset_id in ("catvar", "fixie", "morphoseg", "unknown_dataset", ""):
            for assertion_kind in GRAPH_ASSERTION_KINDS:
                self.assertFalse(jsonl_export_allowed(dataset_id, assertion_kind))
        for dataset_id in ALLOWED_DATASET_ASSERTIONS:
            for assertion_kind in (
                "lexical_definition", "segmentation", "morpheme_entry",
                "etymology", "sense_label", "group_resource",
            ):
                self.assertFalse(jsonl_export_allowed(dataset_id, assertion_kind))

    def test_unreviewed_sources_do_not_emit_aggregate_fingerprints(self):
        self.assertFalse(aggregate_fingerprint_allowed("catvar", "family_candidate"))
        self.assertFalse(aggregate_fingerprint_allowed("unknown_dataset", "derivation"))
        self.assertFalse(aggregate_fingerprint_allowed("morphynet", "derivation"))
        self.assertFalse(aggregate_fingerprint_allowed("unimorph", "derivation"))
        self.assertTrue(aggregate_fingerprint_allowed("unimorph", "inflection"))
        self.assertFalse(aggregate_fingerprint_allowed("linguabase", "family_candidate"))
        self.assertFalse(aggregate_fingerprint_allowed("open_english_wordnet", "semantic_relation"))

    def test_cognet_fingerprint_block_has_stable_aggregate_reason(self):
        for dataset_id in ("morphynet", "unimorph"):
            self.assertEqual(
                aggregate_fingerprint_block_reason(dataset_id, "derivation"),
                "cognet_noncommercial_lineage_unresolved",
            )
        self.assertIsNone(aggregate_fingerprint_block_reason("unimorph", "inflection"))
        self.assertEqual(
            aggregate_fingerprint_block_reason("linguabase", "family_candidate"),
            "linguabase_family_upstream_rights_unresolved",
        )
        self.assertEqual(
            aggregate_fingerprint_block_reason("unknown_dataset", "derivation"),
            "source_or_assertion_kind_not_allowlisted",
        )
        self.assertEqual(
            aggregate_fingerprint_block_reason("open_english_wordnet", "semantic_relation"),
            "oewn_redistribution_review_required",
        )

    def test_cognet_tainted_derivations_are_local_research_only(self):
        for dataset_id in ("morphynet", "unimorph"):
            self.assertTrue(jsonl_export_allowed(dataset_id, "derivation"))
            self.assertFalse(aggregate_fingerprint_allowed(dataset_id, "derivation"))

    def test_malformed_inputs_are_rejected_without_exceptions(self):
        for dataset_id, assertion_kind in (
            (None, "derivation"),
            ([], "derivation"),
            ({}, "derivation"),
            ("morphynet", None),
            ("morphynet", []),
            ("morphynet", {}),
            (None, None),
        ):
            self.assertFalse(jsonl_export_allowed(dataset_id, assertion_kind))

    def test_expected_pairs_are_allowed(self):
        self.assertTrue(jsonl_export_allowed("morphynet", "derivation"))
        self.assertTrue(jsonl_export_allowed("unimorph", "derivation"))
        self.assertTrue(jsonl_export_allowed("unimorph", "inflection"))
        self.assertTrue(jsonl_export_allowed("linguabase", "family_candidate"))
        self.assertTrue(jsonl_export_allowed("open_english_wordnet", "semantic_relation"))


if __name__ == "__main__":
    unittest.main()
