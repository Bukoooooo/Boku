import csv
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

    def test_template_merges_review_signals_and_leaves_decision_blank(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            group = root / "group.csv"
            group_fields = [
                "family_base", "candidate_word", "review_status", "relation_count",
                "candidate_pos_values", "source_pos_values", "target_pos_values",
                "affix_types", "relation_directions", "anchor_statuses",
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
                "relation_directions": "source_to_target",
                "anchor_statuses": "curated_family_anchor",
                "source_name": "MorphyNet",
                "source_license": "CC BY-SA 3.0",
                "source_url": "https://example.test",
                "source_citation": "citation",
            }
            self.write_csv(group, group_fields, [
                {"family_base": "act", **base_row},
                {"family_base": "science", **base_row},
            ])
            ranked = root / "ranked.csv"
            self.write_csv(
                ranked,
                ["candidate_word", "morphology_review_flags", "oewn_pos_status",
                 "oewn_derivation_curated_family_match", "oewn_derivation_matched_family_bases",
                 "linguabase_core_match"],
                [{
                    "candidate_word": "action",
                    "morphology_review_flags": "no_common_inflection_pattern_flag",
                    "oewn_pos_status": "match",
                    "oewn_derivation_curated_family_match": "yes",
                    "oewn_derivation_matched_family_bases": "act",
                    "linguabase_core_match": "yes",
                }],
            )
            output, summary_path = root / "template.csv", root / "summary.json"
            summary = generate_template(group, ranked, output, summary_path)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(summary["template_rows"], 2)
            self.assertEqual(rows[0]["oewn_derivation_curated_family_match"], "yes")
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


    def test_priority_shortlist_excludes_partial_oewn_pos_match(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            group = root / "group.csv"
            self.write_csv(group, [
                "family_base", "candidate_word", "review_status", "relation_count",
                "candidate_pos_values", "source_pos_values", "target_pos_values",
                "affix_types", "relation_directions", "anchor_statuses",
                "source_name", "source_license", "source_url", "source_citation",
            ], [{
                "family_base": "act", "candidate_word": "active",
                "review_status": "new_vocabulary_candidate_review", "relation_count": "1",
                "candidate_pos_values": "J;R", "source_pos_values": "V",
                "target_pos_values": "J", "affix_types": "suffix",
                "relation_directions": "source_to_target",
                "anchor_statuses": "curated_family_anchor",
                "source_name": "MorphyNet", "source_license": "CC BY-SA 3.0",
                "source_url": "https://example.test", "source_citation": "citation",
            }])
            ranked = root / "ranked.csv"
            self.write_csv(ranked, [
                "candidate_word", "morphology_review_flags", "oewn_pos_status",
                "oewn_derivation_curated_family_match", "oewn_derivation_matched_family_bases",
            ], [{
                "candidate_word": "active",
                "morphology_review_flags": "no_common_inflection_pattern_flag",
                "oewn_pos_status": "partial_match",
                "oewn_derivation_curated_family_match": "yes",
                "oewn_derivation_matched_family_bases": "act",
            }])
            summary = generate_template(
                group, ranked, root / "priority.csv", root / "summary.json", True
            )
            self.assertEqual(summary["template_rows"], 0)
            self.assertEqual(summary["family_group_count"], 0)

if __name__ == "__main__":
    unittest.main()
