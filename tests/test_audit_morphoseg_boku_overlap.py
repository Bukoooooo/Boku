import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from audit_morphoseg_boku_overlap import audit_rows, normalize_form, audit_fixie_morphoseg, load_boku_pos_metadata


class MorphoSegAuditTests(unittest.TestCase):
    def test_normalization_is_unicode_and_case_insensitive(self):
        self.assertEqual(normalize_form("CAFÉ"), normalize_form("cafe\u0301"))

    def test_segmentation_rows_are_preserved_without_derivation_claims(self):
        rows = {
            "train": [{
                "word": "Beautifully",
                "segments": ["beauti", "ful", "ly"],
                "segment_roles": None,
                "segment_pos": ["root", "suffix", "suffix"],
                "original_segments": ["beauty", "-ful", "-ly"],
                "source": "wiktionary",
                "subcategory": "example",
            }],
            "validation": [],
            "test": [],
        }
        summary, matched, ambiguous, case_variants = audit_rows(rows, {"beautifully"})
        self.assertEqual(summary["unique_boku_forms_found"], 1)
        self.assertEqual(len(matched), 1)
        self.assertEqual(matched[0]["raw_record"]["segments"], ["beauti", "ful", "ly"])
        self.assertEqual(matched[0]["assertion_kind"], "segmentation")
        self.assertIn("does not establish", matched[0]["review_notes"][0])
        self.assertEqual(ambiguous, [])
        self.assertFalse(summary["policy"]["production_approved"])

    def test_multiple_analyses_are_quarantined_not_collapsed(self):
        rows = {
            "train": [
                {"word": "reform", "segments": ["re", "form"], "segment_roles": None,
                 "segment_pos": [], "original_segments": [], "source": "a", "subcategory": "x"},
                {"word": "Reform", "segments": ["reform"], "segment_roles": None,
                 "segment_pos": [], "original_segments": [], "source": "b", "subcategory": "y"},
            ],
            "validation": [],
            "test": [],
        }
        summary, matched, ambiguous, case_variants = audit_rows(rows, {"reform"})
        self.assertEqual(summary["matched_source_rows"], 2)
        self.assertEqual(len(ambiguous), 1)
        self.assertEqual(ambiguous[0]["analysis_count"], 2)
        self.assertEqual(ambiguous[0]["review_status"], "needs_review")


    def test_capitalization_only_variants_are_not_structural_ambiguities(self):
        rows = {
            "train": [
                {"word": "Angel", "segments": ["Angel"], "segment_roles": None,
                 "segment_pos": ["Base"], "original_segments": ["Angel"],
                 "source": "a", "subcategory": None},
                {"word": "angel", "segments": ["angel"], "segment_roles": None,
                 "segment_pos": ["Base"], "original_segments": ["angel"],
                 "source": "b", "subcategory": None},
            ],
            "validation": [],
            "test": [],
        }
        summary, matched, ambiguous, case_variants = audit_rows(rows, {"angel"})
        self.assertEqual(ambiguous, [])
        self.assertEqual(len(case_variants), 1)
        self.assertEqual(summary["matched_forms_with_multiple_segmentations"], 0)
        self.assertEqual(summary["matched_forms_with_case_only_segmentation_variants"], 1)


    def test_curated_family_map_is_limited_to_active_boku_forms(self):
        import json
        import tempfile
        from audit_morphoseg_boku_overlap import load_curated_family_map
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "families.json"
            path.write_text(json.dumps({"groups": [
                {"base": "beauty", "words": ["beauty", "beautiful", "beautifully"]},
                {"base": "care", "words": ["care", "careful"]},
            ]}), encoding="utf-8")
            family_map, all_forms, groups = load_curated_family_map(
                path, {"beauty", "beautiful", "care"}
            )
        self.assertEqual(set(family_map), {"beauty", "beautiful", "care"})
        self.assertEqual(len(all_forms), 5)
        self.assertEqual(groups[0]["forms_in_boku_vocabulary"], 2)


    def test_segmentation_assertion_preserves_provenance_and_unknown_classification(self):
        from audit_morphoseg_boku_overlap import make_segmentation_assertion
        row = {
            "word": "unhappy",
            "segments": ["un", "hap", "y"],
            "segment_roles": None,
            "segment_pos": ["Prefix", "Base", "Suffix"],
            "original_segments": ["un-", "hap", "-y"],
            "source": "wiki_morph",
            "subcategory": None,
        }
        assertion = make_segmentation_assertion("train", 12, row, "a" * 64)
        self.assertEqual(assertion["assertion_kind"], "segmentation")
        self.assertEqual(assertion["review_status"], "unreviewed")
        self.assertEqual(assertion["source"]["record_id"], "train:12")
        self.assertEqual(assertion["source"]["file_sha256"], "a" * 64)
        self.assertEqual(
            [part["role"] for part in assertion["segmentation"]["segments"]],
            ["prefix", "base", "suffix"],
        )
        self.assertEqual(assertion["segmentation"]["analysis_type"], "unresolved")
        self.assertEqual(assertion["segmentation"]["segments"][0]["underlying"], "un-")


    def test_fixie_morphoseg_comparison_separates_morpheme_and_role_agreement(self):
        from audit_morphoseg_boku_overlap import audit_fixie_morphoseg
        rows = {
            "train": [{
                "word": "unhappy",
                "segments": ["un", "hap", "y"],
                "original_segments": ["un-", "hap", "-y"],
                "segment_pos": ["Prefix", "Base", "Suffix"],
            }],
            "validation": [],
            "test": [],
        }
        fixie = [{
            "word": "unhappy",
            "segmentation": "un+hap+y",
            "morphemes": "un- + hap + -y",
            "structure": "prefix+root+suffix",
            "n_morphemes": "3",
        }]
        summary, comparisons, review_queue = audit_fixie_morphoseg(rows, fixie, {"unhappy"})
        self.assertEqual(summary["word_overlap_unique_forms"], 1)
        self.assertEqual(summary["boku_words_in_all_three_sources"], 1)
        self.assertEqual(summary["boku_three_source_both_agreements"], 1)
        self.assertEqual(comparisons[0]["comparison_status"], "underlying_and_role_agreement")
        self.assertEqual(review_queue, [])
        self.assertFalse(summary["lineage"]["independent_confirmation"])


    def test_underscore_tokens_are_preserved_without_inferred_subboundaries(self):
        from audit_morphoseg_boku_overlap import make_segmentation_assertion
        row = {
            "word": "action",
            "segments": ["act_ion"],
            "segment_roles": None,
            "segment_pos": ["Base"],
            "original_segments": ["act_ion"],
            "source": "wiki_morph",
            "subcategory": None,
        }
        assertion = make_segmentation_assertion("train", 99, row, "b" * 64)
        self.assertEqual(len(assertion["segmentation"]["segments"]), 1)
        self.assertEqual(assertion["segmentation"]["segments"][0]["surface"], "act_ion")
        self.assertTrue(any("Underscore-bearing" in note for note in assertion["review_notes"]))


    def test_partial_morphoseg_roles_are_metadata_gaps_not_role_conflicts(self):
        from audit_morphoseg_boku_overlap import audit_fixie_morphoseg
        rows = {
            "train": [{
                "word": "unhappy",
                "segments": ["un", "hap", "y"],
                "original_segments": ["un-", "hap", "-y"],
                "segment_pos": ["Prefix", None, "Suffix"],
                "source": "wiki_morph",
                "subcategory": None,
            }],
            "validation": [],
            "test": [],
        }
        fixie = [{
            "word": "unhappy",
            "segmentation": "un+hap+y",
            "morphemes": "un- + hap + -y",
            "structure": "prefix+root+suffix",
            "n_morphemes": "3",
        }]
        summary, comparisons, review_queue = audit_fixie_morphoseg(
            rows, fixie, {"unhappy"}, {"unhappy": ["adjective"]}
        )
        self.assertEqual(comparisons[0]["boku_parts_of_speech"], ["adjective"])
        self.assertEqual(comparisons[0]["comparison_status"], "underlying_agreement_role_metadata_incomplete")
        self.assertTrue(comparisons[0]["partial_role_agreement"])
        self.assertEqual(summary["boku_three_source_role_metadata_incomplete_rows"], 1)
        self.assertEqual(summary["boku_three_source_non_metadata_review_rows"], 0)
        self.assertEqual(len(review_queue), 1)


    def test_conflict_classifier_separates_suffix_allomorphs_and_underscores(self):
        from audit_morphoseg_boku_overlap import classify_fixie_morphoseg_comparison
        suffix_case = {
            "comparison_status": "role_agreement_underlying_disagreement",
            "fixie_morphemes": ["move", "-ed"],
            "morphoseg_original_segment_sequences": [["move", "-d"]],
            "fixie_roles": ["root", "suffix"],
        }
        underscore_case = {
            "comparison_status": "role_agreement_underlying_disagreement",
            "fixie_morphemes": ["adopt", "-ed"],
            "morphoseg_original_segment_sequences": [["ad_opt", "-ed"]],
            "fixie_roles": ["root", "suffix"],
        }
        depth_case = {
            "comparison_status": "underlying_and_role_disagreement",
            "fixie_morphemes": ["possible", "-ity"],
            "morphoseg_original_segment_sequences": [["possibility"]],
            "fixie_roles": ["root", "suffix"],
        }
        self.assertEqual(classify_fixie_morphoseg_comparison(suffix_case), "suffix_form_or_allomorph")
        self.assertEqual(classify_fixie_morphoseg_comparison(underscore_case), "underscore_encoding")
        underscore_depth_case = {
            "comparison_status": "underlying_and_role_disagreement",
            "fixie_morphemes": ["act", "-ion"],
            "morphoseg_original_segment_sequences": [["act_ion"]],
            "fixie_roles": ["root", "suffix"],
        }
        self.assertEqual(classify_fixie_morphoseg_comparison(depth_case), "segmentation_depth_difference")
        self.assertEqual(classify_fixie_morphoseg_comparison(underscore_depth_case), "underscore_encoding")


    def test_boku_pos_metadata_loader_preserves_wordnet_parts_of_speech(self):
        import json
        import tempfile
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "word-metadata.json"
            path.write_text(json.dumps({
                "_sources": {"partsOfSpeech": "Princeton WordNet 3.1"},
                "Happy": {"pos": ["adjective", "adverb"]},
                "go": {"pos": ["verb"]},
            }), encoding="utf-8")
            metadata, sources = load_boku_pos_metadata(path)
        self.assertEqual(metadata["happy"], ["adjective", "adverb"])
        self.assertEqual(metadata["go"], ["verb"])
        self.assertEqual(sources["partsOfSpeech"], "Princeton WordNet 3.1")

    def test_non_boku_words_are_not_exported_as_matched(self):
        rows = {
            "train": [{"word": "unlisted", "segments": ["un", "listed"],
                       "segment_roles": None, "segment_pos": None,
                       "original_segments": [], "source": "x", "subcategory": "y"}],
            "validation": [],
            "test": [],
        }
        summary, matched, ambiguous, case_variants = audit_rows(rows, {"known"})
        self.assertEqual(matched, [])
        self.assertEqual(summary["boku_forms_not_found"], 1)
        self.assertEqual(ambiguous, [])


if __name__ == "__main__":
    unittest.main()
