import csv
import tempfile
import unittest
from pathlib import Path

from prepare_source_only_family_review import prepare_template
from validate_source_only_family_review import validate_decisions


class SourceOnlyFamilyReviewTests(unittest.TestCase):
    def write_csv(self, path, fields, rows):
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_compact_template_filters_to_curated_single_word_pairs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            edb = root / "edb.csv"
            fields = [
                "left_word", "right_word", "candidate_words", "known_anchors",
                "anchor_statuses", "curated_family_bases", "relation_types",
                "source_pos_values", "target_pos_values", "candidate_pos_values",
                "affix_types", "morphemes", "relation_directions",
                "morphology_review_flags", "morphology_review_notes",
                "candidate_shapes", "review_statuses", "source_record_count",
                "source_license", "source_url", "source_citation",
                "priority_band", "priority_rank",
            ]
            self.write_csv(edb, fields, [
                {"left_word": "act", "right_word": "active", "candidate_words": "active", "known_anchors": "act", "anchor_statuses": "curated_family_anchor", "curated_family_bases": "act", "relation_types": "has_suffix_with_root", "candidate_shapes": "single_token", "priority_band": "curated_family_anchor", "priority_rank": "1"},
                {"left_word": "know", "right_word": "know-it-all", "candidate_words": "know-it-all", "known_anchors": "know", "anchor_statuses": "curated_family_anchor", "curated_family_bases": "know", "relation_types": "has_prefix_with_root", "candidate_shapes": "hyphenated_compound", "priority_band": "curated_family_anchor", "priority_rank": "1"},
                {"left_word": "entrepreneur", "right_word": "-preneur", "candidate_words": "-preneur", "known_anchors": "entrepreneur", "anchor_statuses": "curated_family_anchor", "curated_family_bases": "entrepreneur", "relation_types": "back-formation_from", "candidate_shapes": "affix_or_bound_form", "priority_band": "curated_family_bound_form_review", "priority_rank": "3"},
                {"left_word": "science", "right_word": "scientist", "candidate_words": "scientist", "known_anchors": "science", "anchor_statuses": "vocabulary_only_anchor", "curated_family_bases": "", "relation_types": "has_suffix_with_root", "candidate_shapes": "single_token", "priority_band": "vocabulary_only_anchor", "priority_rank": "2"},
            ])
            morphynet = root / "morphynet.csv"
            mfields = fields + ["source_kind"]
            self.write_csv(morphynet, mfields, [
                {"left_word": "help", "right_word": "unhelp", "candidate_words": "unhelp", "known_anchors": "help", "anchor_statuses": "curated_family_anchor", "curated_family_bases": "help", "relation_types": "prefix", "morphology_review_flags": "no_common_inflection_pattern_flag", "review_statuses": "new_vocabulary_candidate_review", "priority_band": "curated_family_anchor_no_common_inflection_flag", "priority_rank": "1"},
                {"left_word": "teach", "right_word": "teacher", "candidate_words": "teacher", "known_anchors": "teach", "anchor_statuses": "curated_family_anchor", "curated_family_bases": "teach", "relation_types": "suffix", "morphology_review_flags": "possible_inflection_or_derivation", "review_statuses": "new_vocabulary_candidate_review", "priority_band": "curated_family_anchor_morphology_review", "priority_rank": "2"},
                {"left_word": "word", "right_word": "word group", "candidate_words": "word group", "known_anchors": "word", "anchor_statuses": "curated_family_anchor", "curated_family_bases": "word", "relation_types": "suffix", "review_statuses": "manual_review_multiword", "priority_band": "manual_multiword_review", "priority_rank": "5"},
                {"left_word": "know", "right_word": "know-it-all", "candidate_words": "know-it-all", "known_anchors": "know", "anchor_statuses": "curated_family_anchor", "curated_family_bases": "know", "relation_types": "suffix", "review_statuses": "manual_review_hyphenated_compound", "priority_band": "manual_hyphenated_compound_review", "priority_rank": "5"},
            ])
            output, summary = root / "template.csv", root / "summary.json"
            result = prepare_template(edb, morphynet, output, summary)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(result["template_rows"], 3)
            self.assertEqual(result["rows_by_source"], {"etymology_db": 1, "morphynet": 2})
            self.assertNotIn("-preneur", {r["candidate_words"] for r in rows})
            self.assertNotIn("know-it-all", {r["candidate_words"] for r in rows})
            self.assertNotIn("scientist", {r["candidate_words"] for r in rows})
            self.assertNotIn("word group", {r["candidate_words"] for r in rows})
            self.assertNotIn("know-it-all", {r["candidate_words"] for r in rows})
            self.assertTrue(all(r["review_decision"] == "" for r in rows))

    def test_validator_requires_evidence_and_inflection_override(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            edb = root / "edb.csv"
            morphynet = root / "morphynet.csv"
            fields = [
                "left_word", "right_word", "candidate_words", "known_anchors",
                "anchor_statuses", "curated_family_bases", "candidate_shapes",
                "review_statuses", "morphology_review_flags",
            ]
            self.write_csv(edb, fields, [{
                "left_word": "act", "right_word": "active", "candidate_words": "active",
                "known_anchors": "act", "anchor_statuses": "curated_family_anchor",
                "curated_family_bases": "act", "candidate_shapes": "single_token",
            }])
            self.write_csv(morphynet, fields, [{
                "left_word": "teach", "right_word": "teacher", "candidate_words": "teacher",
                "known_anchors": "teach", "anchor_statuses": "curated_family_anchor",
                "curated_family_bases": "teach", "morphology_review_flags": "possible_inflection_or_derivation",
            }])
            decisions = root / "decisions.csv"
            decision_fields = [
                "source_kind", "left_word", "right_word", "review_decision",
                "accepted_family_base", "decision_evidence", "reviewer_notes",
                "override_inflection_flag", "reviewed_by", "reviewed_at",
                "morphology_review_flags", "curated_family_bases",
            ]
            self.write_csv(decisions, decision_fields, [
                {"source_kind": "etymology_db", "left_word": "act", "right_word": "active",
                 "review_decision": "accept_derivational", "accepted_family_base": "act",
                 "decision_evidence": "POS and suffix evidence checked", "reviewer_notes": "",
                 "override_inflection_flag": "false", "reviewed_by": "reviewer",
                 "reviewed_at": "2026-12-14T00:00:00Z", "curated_family_bases": "act"},
                {"source_kind": "morphynet", "left_word": "teach", "right_word": "teacher",
                 "review_decision": "accept_derivational", "accepted_family_base": "teach",
                 "decision_evidence": "Derivation appears lexicalized", "reviewer_notes": "",
                 "override_inflection_flag": "false", "reviewed_by": "reviewer",
                 "reviewed_at": "2026-12-14T00:00:00Z",
                 "morphology_review_flags": "possible_inflection_or_derivation", "curated_family_bases": "teach"},
            ])
            result = validate_decisions(decisions, edb, morphynet)
            self.assertEqual(result["rows_checked"], 2)
            self.assertGreater(result["error_count"], 0)
            self.assertTrue(any(e["field"] == "override_inflection_flag" for e in result["errors"]))
            self.assertFalse(result["automatic_import"])


if __name__ == "__main__":
    unittest.main()
