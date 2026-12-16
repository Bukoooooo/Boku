"""Guard the source/license register against missing dataset provenance controls."""
import json
import unittest
from pathlib import Path


REGISTER = Path(__file__).with_name("source_license_register.json")


class SourceLicenseRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(REGISTER.read_text(encoding="utf-8"))

    def test_supported_schema_and_expected_collections(self):
        self.assertEqual(self.data["schema_version"], 1)
        expected = {
            "CatVar", "English-Morpheme-Segmentation", "Etymology-DB",
            "Linguabase", "MorphoSeg-English", "MorphyNet",
            "Open-English-WordNet", "UniMorph", "BAWF", "Lira-Phonics",
        }
        self.assertEqual(set(self.data["datasets"]), expected)

    def test_every_collection_has_license_evidence_and_status(self):
        for name, record in self.data["datasets"].items():
            with self.subTest(dataset=name):
                self.assertTrue(record.get("license") or record.get("data_license"))
                self.assertTrue(record.get("evidence"))
                self.assertTrue(record.get("integration_status"))

    def test_every_collection_has_actionable_provenance_controls(self):
        allowed_statuses = {
            "review_required",
            "candidate_subject_to_data_validation",
            "data_unavailable_in_mirror",
            "official_snapshot_acquired_research_only",
            "blocked_pending_osl_external_deployment_and_embedded_source_rights_review",
        }
        for name, record in self.data["datasets"].items():
            with self.subTest(dataset=name):
                self.assertTrue(record.get("upstream", "").startswith("https://"))
                self.assertIsInstance(record.get("conditions"), list)
                self.assertTrue(record["conditions"])
                self.assertIn(record["integration_status"], allowed_statuses)
                self.assertIsInstance(record.get("evidence"), str)
                self.assertGreater(len(record["evidence"].strip()), 20)


    def test_bawf_composite_source_is_pinned_and_not_approved(self):
        record = self.data["datasets"]["BAWF"]
        self.assertEqual(record["upstream_commit"], "be24901b2083e7662bef5a1e53588f5d5a12e24f")
        self.assertEqual(record["integration_status"], "review_required")
        self.assertEqual(record["review_gate"], "composite_source_rights_and_linguistic_review_required")
        conditions = " ".join(record["conditions"])
        self.assertIn("Nation", conditions)
        self.assertIn("MorphoLex", conditions)
        self.assertIn("CC BY-NC-SA 4.0", conditions)
        self.assertIn("CC BY-SA 3.0", conditions)
        self.assertIn("CC BY-SA 4.0", conditions)
        dependencies = record["upstream_dependencies"]
        self.assertEqual(dependencies["MorphoLex"]["license"], "CC BY-NC-SA 4.0")
        self.assertEqual(dependencies["MorphyNet_Batsuren_2021"]["license"], "CC BY-SA 3.0")
        self.assertEqual(dependencies["Wiktionary"]["license"], "CC BY-SA 4.0")
        self.assertIn("unresolved", dependencies["Nation_2017_BNC_COCA"]["license_status"])
        self.assertTrue(record["snapshot"]["compound_and_family_stats_word_key_sets_match"])
        self.assertEqual(record["snapshot"]["compound_and_family_stats_conflicting_duplicate_word_keys_per_file"], 2)
        self.assertEqual(record["snapshot"]["alternative_basewords_identical_duplicate_rows"], 63)
        self.assertEqual(record["snapshot"]["approved_records"], 0)
        self.assertFalse(record["snapshot"]["raw_rows_exported"])


    def test_lira_phonics_candidate_is_pinned_and_not_approved(self):
        record = self.data["datasets"]["Lira-Phonics"]
        self.assertEqual(record["upstream_commit"], "0e89a5cabe76d9bb63770f283bd90c4d3f2b79e3")
        self.assertEqual(record["integration_status"], "review_required")
        self.assertEqual(record["review_gate"], "syllable_quality_and_manual_validation_required")
        self.assertEqual(record["upstream_dependencies"]["CMUdict_0_7b"]["license"], "BSD 2-clause")
        self.assertEqual(record["snapshot"]["records_approved"], 0)
        self.assertFalse(record["snapshot"]["production_import"])
        self.assertFalse(record["snapshot"]["raw_rows_exported"])
        self.assertEqual(record["snapshot"]["boku_unambiguous_count_mismatches"], 16)
        self.assertEqual(record["snapshot"]["boku_variant_count_disagreements"], 8)
        self.assertEqual(record["snapshot"]["boku_manual_estimate_matches"], 52)
        self.assertEqual(record["snapshot"]["boku_vocabulary_words_missing_syllable_count"], 1153)
        self.assertEqual(record["snapshot"]["boku_missing_count_words_with_lira_data"], 503)

    def test_oewn_private_mirror_is_pinned_to_exact_2025_release(self):
        record = self.data["datasets"]["Open-English-WordNet"]
        snapshot = record["verified_upstream_snapshot"]
        self.assertEqual(snapshot["release_tag"], "2025-edition")
        self.assertEqual(snapshot["exact_json_files_matched"], 73)
        self.assertEqual(snapshot["total_json_files"], 73)
        self.assertEqual(snapshot["sha256"], "7d749f6e2c39e6970e4997839dcf6e42fd281f3c2fae0171d2192bae8cfa4b51")
        self.assertIn("not the 2026 edition", record["mirror_limitation"])
        notice = record["verified_notice_evidence"]
        self.assertIn("2023 Copyright 2023", notice["notice_2025"])
        self.assertIn("2026 Copyright 2026", notice["notice_2026"])
        self.assertIn("WordNet 3.1 / Copyright 2011", notice["difference"])

    def test_morphynet_cognet_noncommercial_dependency_is_flagged(self):
        record = self.data["datasets"]["MorphyNet"]
        cognet = record["upstream_dependencies"]["CogNet"]
        self.assertEqual(cognet["license"], "CC BY-NC-SA 4.0")
        self.assertFalse(cognet["row_level_source_flag_available"])
        self.assertIn("Do not import", record["public_distribution_gate"])

    def test_fixie_version_and_published_schema_are_pinned(self):
        record = self.data["datasets"]["English-Morpheme-Segmentation"]
        self.assertEqual(record["upstream_version"], "1.0")
        self.assertEqual(record["segmentation_rows"], 8740)
        self.assertEqual(record["affix_sense_rows"], 171)
        self.assertIn("rodrigolmirco/english-morpheme-segmentation", record["huggingface_repository"])
        self.assertEqual(record["upstream_commit"], "fd619a80317b66db947ca4a2b86b62dcb657c1ea")
        self.assertEqual(record["private_mirror_verification"]["files_matched"], 3)

    def test_unimorph_derivation_is_not_a_clean_cognet_distribution_workaround(self):
        record = self.data["datasets"]["UniMorph"]
        gate = record["derivation_distribution_gate"]
        self.assertIn("not an independent clean substitute", gate)
        self.assertIn("222,638", gate)
        self.assertIn("local-only", gate)
        self.assertIn("inflection and segmentation", gate)

    def test_fixie_zenodo_record_files_are_fully_byte_verified(self):
        record = self.data["datasets"]["English-Morpheme-Segmentation"]
        zenodo = record["zenodo_record"]
        self.assertEqual(zenodo["record_id"], 24264741)
        self.assertEqual(zenodo["version"], "1.0")
        self.assertEqual(zenodo["publication_date"], "2026-11-15")
        self.assertEqual(len(zenodo["files"]), 4)
        self.assertTrue(all(len(item["sha256"]) == 64 for item in zenodo["files"]))
        verification = zenodo["verification"]
        self.assertEqual(verification["zenodo_files_downloaded"], 4)
        self.assertEqual(verification["zenodo_sizes_and_md5_verified"], 4)
        self.assertEqual(verification["pinned_huggingface_files_byte_identical"], 4)
        self.assertEqual(verification["private_mirror_data_files_byte_identical"], 3)
        self.assertIn("all four matched", record["verification_note"])

    def test_cognet_candidate_pin_is_explicit_but_not_overclaimed(self):
        record = self.data["datasets"]["MorphyNet"]
        cognet = record["upstream_dependencies"]["CogNet"]
        self.assertEqual(cognet["version"], "v2.0")
        self.assertEqual(cognet["historical_candidate_commit"], "819c3aeb373ec66621a7ea6b74ff082a91d8b03a")
        self.assertEqual(cognet["archive_git_blob_sha"], "b09638b53749e78a643859e8aad63eb7970efe3d")
        self.assertFalse(cognet["row_level_source_flag_available"])
        self.assertIn("not proven", cognet["exact_historical_release_used_by_morphynet"])
        self.assertIn("CC BY-NC-SA 4.0", record["public_distribution_gate"])
        self.assertFalse(cognet["row_level_provenance_marker_available"])
        self.assertFalse(cognet["affected_english_rows_isolatable"])
        self.assertIn("not a row count", cognet["paper_reported_english_enrichment"])
        self.assertIn("225,131", cognet["version_scope_caveat"])

    def test_linguabase_exact_upstream_release_is_pinned(self):
        record = self.data["datasets"]["Linguabase"]
        self.assertEqual(record["upstream_commit"], "5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e")
        self.assertIn("10.5281/zenodo.20788427", record["doi"])
        self.assertEqual(record["private_mirror_version_status"], "modified_or_mixed_not_byte_identical_to_v1_0_or_v1_1")
        self.assertEqual(record["private_mirror_verification"]["files_compared"], 60)
        self.assertEqual(record["private_mirror_verification"]["neither_release_or_modified"], 40)
        file_status = record["private_mirror_file_level_status"]
        self.assertEqual(file_status["vocabulary/vocabulary.core.parquet"], "neither_release_or_modified")
        self.assertEqual(file_status["vocabulary/vocabulary.full.parquet"], "neither_release_or_modified")
        self.assertEqual(file_status["word_families/word_families.core.parquet"], "neither_release_or_modified")
        self.assertEqual(file_status["word_families/word_families.full.parquet"], "v1.1_only")
        self.assertIn("clean release snapshot", record["private_mirror_verification_note"])

    def test_morphoseg_processed_source_identity_is_correct(self):
        record = self.data["datasets"]["MorphoSeg-English"]
        self.assertEqual(record["upstream"], "https://huggingface.co/datasets/browndw/morphoseg-en")
        self.assertIn("10.5281/zenodo.5172856", record["evidence"])
        self.assertEqual(record["upstream_commit"], "b09130939d0e3fa453e50e80617f9383a0e6fd29")
        self.assertEqual(len(record["upstream_file_sha256"]), 3)
        self.assertIn("historical val", " ".join(record["conditions"]))

    def test_linguabase_cc0_does_not_overclaim_third_party_clearance(self):
        record = self.data["datasets"]["Linguabase"]
        self.assertEqual(
            record["lineage_status"],
            "publisher_declared_cc0_but_third_party_rights_and_table_level_provenance_unresolved",
        )
        dependencies = " ".join(record["upstream_data_dependencies"])
        self.assertIn("WordNet", dependencies)
        self.assertIn("Roget", dependencies)
        self.assertIn("NASA", dependencies)
        self.assertIn("Library of Congress", dependencies)
        conditions = " ".join(record["conditions"])
        self.assertIn("section 4(c)", conditions)
        self.assertIn("do not assume", conditions.lower())

    def test_linguabase_manifest_marks_table_lineage_unresolved(self):
        manifest_path = Path(__file__).parents[2] / "data/research/dataset_source_manifest_2026-12-12.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        record = next(source for source in manifest["sources"] if source["id"] == "linguabase")
        self.assertEqual(
            record["lineage_status"],
            "publisher_declared_cc0_but_third_party_rights_and_table_level_provenance_unresolved",
        )
        dependencies = " ".join(record["upstream_data_dependencies"])
        for source_name in ("WordNet", "Roget", "NASA", "Library of Congress"):
            self.assertIn(source_name, dependencies)

    def test_license_register_and_export_gates_are_consistent(self):
        from research.datasets.source_export_policy import (
            aggregate_fingerprint_allowed,
            aggregate_fingerprint_block_reason,
            jsonl_export_allowed,
        )

        self.assertFalse(jsonl_export_allowed("catvar", "family_candidate"))
        self.assertFalse(jsonl_export_allowed("fixie", "segmentation"))
        self.assertFalse(jsonl_export_allowed("morphoseg", "segmentation"))
        self.assertFalse(jsonl_export_allowed("etymology_db", "derivation"))

        for dataset_id in ("morphynet", "unimorph"):
            self.assertTrue(jsonl_export_allowed(dataset_id, "derivation"))
            self.assertFalse(aggregate_fingerprint_allowed(dataset_id, "derivation"))
            self.assertEqual(
                aggregate_fingerprint_block_reason(dataset_id, "derivation"),
                "cognet_noncommercial_lineage_unresolved",
            )

        self.assertTrue(jsonl_export_allowed("unimorph", "inflection"))
        self.assertTrue(aggregate_fingerprint_allowed("unimorph", "inflection"))

        self.assertTrue(jsonl_export_allowed("linguabase", "family_candidate"))
        self.assertFalse(aggregate_fingerprint_allowed("linguabase", "family_candidate"))
        self.assertEqual(
            aggregate_fingerprint_block_reason("linguabase", "family_candidate"),
            "linguabase_family_upstream_rights_unresolved",
        )

        self.assertTrue(jsonl_export_allowed("open_english_wordnet", "semantic_relation"))
        self.assertFalse(aggregate_fingerprint_allowed("open_english_wordnet", "semantic_relation"))
        self.assertEqual(
            aggregate_fingerprint_block_reason("open_english_wordnet", "semantic_relation"),
            "oewn_redistribution_review_required",
        )

        etymology = self.data["datasets"]["Etymology-DB"]
        self.assertEqual(etymology["integration_status"], "official_snapshot_acquired_research_only")
        self.assertFalse(jsonl_export_allowed("etymology_db", "derivation"))

    def test_restricted_or_missing_sources_are_not_marked_approved(self):
        for name in ("CatVar", "MorphoSeg-English", "MorphyNet", "UniMorph", "Open-English-WordNet", "BAWF"):
            self.assertEqual(self.data["datasets"][name]["integration_status"],
                             "blocked_pending_osl_external_deployment_and_embedded_source_rights_review" if name=="CatVar" else "review_required")
        self.assertEqual(self.data["datasets"]["Etymology-DB"]["integration_status"], "official_snapshot_acquired_research_only")


if __name__ == "__main__":
    unittest.main()
