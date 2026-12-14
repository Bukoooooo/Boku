import csv
import json
import tempfile
import unittest
from pathlib import Path

from prepare_family_review_template import generate_template


class FamilyReviewTemplateTests(unittest.TestCase):
    def write_csv(self, path, fields, rows):
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_template_uses_family_scoped_evidence_and_leaves_decision_blank(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            group = root / "group.csv"
            group_fields = [
                "family_base", "candidate_word", "review_status", "relation_count",
                "candidate_pos_values", "source_pos_values", "target_pos_values",
                "affix_types", "morphemes", "relation_directions", "anchor_statuses",
                "known_anchor_words", "source_words", "target_words", "morphynet_relation_evidence",
                "morphology_review_flags", "morphology_review_notes",
                "oewn_headword_match", "oewn_pos_values", "oewn_pos_status",
                "oewn_derivation_matched_pos_values", "oewn_derivation_matched_pos_status",
                "oewn_derivation_curated_family_match", "oewn_derivation_matched_family_bases",
                "oewn_derivation_matched_anchor_words", "oewn_derivation_match_relation_count",
                "source_name", "source_license", "source_url", "source_citation",
            ]
            base_row = {
                "candidate_word": "action",
                "review_status": "new_vocabulary_candidate_review",
                "relation_count": "2",
                "candidate_pos_values": "N",
                "source_pos_values": "V",
                "target_pos_values": "N",
                "affix_types": "suffix",
                "morphemes": "ion",
                "relation_directions": "source_to_target",
                "anchor_statuses": "curated_family_anchor",
                "known_anchor_words": "act",
                "source_words": "act",
                "target_words": "action",
                "morphynet_relation_evidence": '[{"source_word":"act","target_word":"action"}]',
                "morphology_review_flags": "no_common_inflection_pattern_flag",
                "morphology_review_notes": "",
                "oewn_headword_match": "yes",
                "oewn_pos_values": "n",
                "oewn_pos_status": "match",
                "oewn_derivation_matched_pos_values": "N",
                "oewn_derivation_matched_pos_status": "match",
                "oewn_derivation_curated_family_match": "yes",
                "oewn_derivation_matched_family_bases": "act",
                "oewn_derivation_matched_anchor_words": "act",
                "oewn_derivation_match_relation_count": "1",
                "source_name": "MorphyNet",
                "source_license": "CC BY-SA 3.0",
                "source_url": "https://example.test",
                "source_citation": "citation",
            }
            science_row = {**base_row, "oewn_derivation_curated_family_match": "no", "oewn_pos_status": "mismatch", "oewn_derivation_matched_pos_values": "", "oewn_derivation_matched_pos_status": "no_matched_relation_pos"}
            self.write_csv(group, group_fields, [
                {"family_base": "act", **base_row},
                {"family_base": "science", **science_row},
            ])
            ranked = root / "ranked.csv"
            self.write_csv(
                ranked,
                ["candidate_word", "linguabase_familiarity_rank", "linguabase_core_match"],
                [{"candidate_word": "action", "linguabase_familiarity_rank": "100", "linguabase_core_match": "yes"}],
            )
            output, summary_path = root / "template.csv", root / "summary.json"
            summary = generate_template(group, ranked, output, summary_path)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(summary["template_rows"], 2)
            self.assertEqual(rows[0]["morphemes"], "ion")
            self.assertEqual(json.loads(rows[0]["morphynet_relation_evidence"])[0]["source_word"], "act")
            self.assertEqual(rows[0]["oewn_pos_status"], "match")
            self.assertEqual(rows[0]["review_decision"], "")
            self.assertEqual(rows[0]["accepted_family_base"], "")
            self.assertEqual(rows[0]["override_inflection_flag"], "false")

            priority_output = root / "priority.csv"
            priority_summary = root / "priority-summary.json"
            priority = generate_template(group, ranked, priority_output, priority_summary, True)
            with priority_output.open(encoding="utf-8", newline="") as handle:
                priority_rows = list(csv.DictReader(handle))
            self.assertEqual(priority["template_rows"], 1)
            self.assertEqual(priority["family_group_count"], 1)
            self.assertEqual(priority_rows[0]["family_base"], "act")


if __name__ == "__main__":
    unittest.main()
