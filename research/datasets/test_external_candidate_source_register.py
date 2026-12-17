"""Guard research-only external source candidates separately from private mirrors."""
import json
import unittest

import jsonschema
from pathlib import Path

ROOT = Path(__file__).parents[2]
EXTERNAL = ROOT / "research/datasets/external_candidate_source_register.json"
PRIVATE = ROOT / "research/datasets/source_license_register.json"


class ExternalCandidateSourceRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.external = json.loads(EXTERNAL.read_text(encoding="utf-8"))
        cls.private = json.loads(PRIVATE.read_text(encoding="utf-8"))
        schema_path = ROOT / "schemas/external-candidate-source-register.schema.json"
        schema = json.loads(schema_path.read_text(encoding="utf-8"))
        jsonschema.validate(instance=cls.external, schema=schema)

    def test_external_register_has_exact_candidate_scope(self):
        self.assertEqual(self.external["schema_version"], 1)
        self.assertEqual(set(self.external["datasets"]), {"BAWF", "Lira-Phonics", "ESDB-SCOWL", "Simple-English-Dictionary", "OpenGloss-v2.4-inflections", "CommonMorph-English-UK", "OpenGloss-v1.3-Dictionary"})
        self.assertTrue(self.external["purpose"].startswith("Research-only"))

    def test_external_candidates_are_not_private_mirrored_collections(self):
        self.assertTrue(set(self.external["datasets"]).isdisjoint(self.private["datasets"]))
        self.assertEqual(len(self.private["datasets"]), 8)

    def test_each_external_candidate_is_review_only_and_has_provenance(self):
        for name, record in self.external["datasets"].items():
            with self.subTest(dataset=name):
                self.assertTrue(record["upstream"].startswith("https://"))
                self.assertTrue(record["evidence"])
                self.assertTrue(record["conditions"])
                self.assertEqual(record["integration_status"], "review_required")

    def test_esdb_is_a_pinned_plain_word_list_candidate_not_approved_headwords(self):
        record = self.external["datasets"]["ESDB-SCOWL"]
        self.assertEqual(record["upstream_commit"], "92f7c7b7943e0f51d29a267cb5f402d5ed78f28b")
        self.assertEqual(record["snapshot"]["generated_output_commit"], "fb126c0b3666c73ee6e2e76a0302c3725cca0ac7")
        self.assertEqual(record["snapshot"]["lowercase_non_apostrophe_novel_candidates"], 69440)
        self.assertEqual(record["snapshot"]["audit_run_id"], 49820270342)
        self.assertEqual(record["snapshot"]["sha256"], "148a0f38631a989759b7852b35d274185c865084cd7c3b656e36200e3a6dd43a")
        self.assertEqual(record["snapshot"]["novel_candidates_with_both_pos_and_syllable_metadata"], 543)
        self.assertEqual(record["snapshot"]["family_overlap_candidates_with_both_pos_and_syllable_metadata"], 5)
        self.assertEqual(record["snapshot"]["approved_records"], 0)
        self.assertFalse(record["snapshot"]["production_import"])
        self.assertIn("plain word lists", record["conditions"][0])

    def test_wordnet_derived_dictionary_is_not_cleared_by_mit_code_license(self):
        record = self.external["datasets"]["Simple-English-Dictionary"]
        self.assertIn("code only", record["license"])
        self.assertEqual(record["code_license"], "MIT (generator code only)")
        self.assertIn("historical corpus version", record["data_license"])
        self.assertIn("tusharlock10/Dictionary/blob/master/LICENSE", record["code_license_url"])
        self.assertEqual(record["integration_status"], "review_required")
        self.assertIn("exact_corpus_version", record["review_gate"])
        self.assertIn("independent definition", " ".join(record["conditions"]))
        self.assertTrue(any(item.startswith("Do not count") for item in record["conditions"]))


    def test_opengloss_is_large_synthetic_form_table_not_approved_vocabulary(self):
        record = self.external["datasets"]["OpenGloss-v2.4-inflections"]
        self.assertEqual(record["snapshot"]["public_card_row_count"], 881364)
        self.assertEqual(sum(record["snapshot"]["relation_counts"].values()), 881364)
        self.assertFalse(record["snapshot"]["payload_revision_pinned"])
        self.assertEqual(record["snapshot"]["approved_records"], 0)
        self.assertFalse(record["snapshot"]["production_import"])
        self.assertIn("not ground truth", " ".join(record["conditions"]))

    def test_opengloss_v13_dictionary_is_pinned_and_review_only(self):
        record = self.external["datasets"]["OpenGloss-v1.3-Dictionary"]
        self.assertEqual(record["snapshot"]["revision"], "23e762f81d82e860e6fac1421b377d1688dda9c1")
        self.assertEqual(record["snapshot"]["dictionary_shards"], 10)
        self.assertEqual(record["snapshot"]["declared_lexemes"], 205988)
        self.assertEqual(record["integration_status"], "review_required")
        self.assertFalse(record["snapshot"]["production_import"])
        self.assertIn("synthetic", " ".join(record["conditions"]).lower())
        self.assertIn("not promote", " ".join(record["conditions"]).lower())

    def test_commonmorph_uk_variety_is_preserved_and_review_only(self):
        record = self.external["datasets"]["CommonMorph-English-UK"]
        self.assertEqual(record["snapshot"]["public_page_reported_forms"], 5091)
        self.assertEqual(record["snapshot"]["language_variety"], "English (UK)")
        self.assertFalse(record["snapshot"]["payload_revision_pinned"])
        self.assertEqual(record["snapshot"]["approved_records"], 0)
        self.assertIn("English (UK)", " ".join(record["conditions"]))

    def test_bawf_component_licensing_and_duplicate_audit_are_preserved(self):
        record = self.external["datasets"]["BAWF"]
        self.assertEqual(record["upstream_commit"], "be24901b2083e7662bef5a1e53588f5d5a12e24f")
        self.assertIn("CC BY 4.0", record["license"])
        self.assertIn("be24901b2083e7662bef5a1e53588f5d5a12e24f", record["license_url"])
        self.assertIn("Creative Commons Attribution 4.0", record["evidence"])
        self.assertEqual(record["review_gate"], "composite_source_rights_and_linguistic_review_required")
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


    def test_esdb_plain_word_list_is_pinned_and_review_only(self):
        record = self.external["datasets"]["ESDB-SCOWL"]
        self.assertEqual(record["upstream_commit"], "92f7c7b7943e0f51d29a267cb5f402d5ed78f28b")
        self.assertEqual(record["snapshot"]["generated_output_commit"], "fb126c0b3666c73ee6e2e76a0302c3725cca0ac7")
        self.assertEqual(record["snapshot"]["audit_run_id"], 49820270342)
        self.assertEqual(record["snapshot"]["lowercase_non_apostrophe_novel_candidates"], 69440)
        self.assertEqual(record["snapshot"]["approved_records"], 0)
        self.assertFalse(record["snapshot"]["production_import"])
        self.assertIn("Not labelled SPDX MIT", record["license"])
        self.assertIn("plain word lists", " ".join(record["conditions"]))

    def test_lira_phonics_candidate_is_pinned_and_not_approved(self):
        record = self.external["datasets"]["Lira-Phonics"]
        self.assertEqual(record["upstream_commit"], "0e89a5cabe76d9bb63770f283bd90c4d3f2b79e3")
        self.assertEqual(record["snapshot"]["audit_run_id"], 49747664469)
        self.assertEqual(record["review_gate"], "syllable_quality_and_manual_validation_required")
        self.assertEqual(record["upstream_dependencies"]["CMUdict_0_7b"]["license"], "BSD 2-clause")
        self.assertEqual(record["snapshot"]["boku_vocabulary_words_missing_syllable_count"], 1153)
        self.assertEqual(record["snapshot"]["boku_missing_count_words_with_lira_data"], 503)
        self.assertEqual(record["snapshot"]["boku_missing_count_words_with_any_exact_written_reconstruction"], 370)
        self.assertEqual(record["snapshot"]["boku_missing_count_words_with_all_pronunciation_groups_exact"], 369)
        self.assertEqual(record["snapshot"]["boku_unambiguous_count_mismatches"], 16)
        self.assertEqual(record["snapshot"]["boku_variant_count_disagreements"], 8)
        self.assertEqual(record["snapshot"]["records_approved"], 0)
        self.assertFalse(record["snapshot"]["production_import"])
        self.assertFalse(record["snapshot"]["raw_rows_exported"])


if __name__ == "__main__":
    unittest.main()
