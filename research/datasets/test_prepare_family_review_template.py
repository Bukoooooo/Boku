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
            self.write_csv(
                group,
                ["family_base", "candidate_word", "review_status", "relation_count",
                 "candidate_pos_values", "source_pos_values", "target_pos_values",
                 "affix_types", "relation_directions", "anchor_statuses",
                 "source_name", "source_license", "source_url", "source_citation"],
                [{
                    "family_base": "act", "candidate_word": "action",
                    "review_status": "new_vocabulary_candidate_review", "relation_count": "2",
                    "candidate_pos_values": "N", "source_pos_values": "V",
                    "target_pos_values": "N", "affix_types": "suffix",
                    "relation_directions": "source_to_target",
                    "anchor_statuses": "curated_family_anchor",
                    "source_name": "MorphyNet", "source_license": "CC BY-SA 3.0",
                    "source_url": "https://example.test", "source_citation": "citation",
                }],
            )
            ranked = root / "ranked.csv"
            self.write_csv(
                ranked,
                ["candidate_word", "morphology_review_flags", "oewn_pos_status",
                 "oewn_derivation_curated_family_match", "linguabase_core_match"],
                [{
                    "candidate_word": "action", "morphology_review_flags": "",
                    "oewn_pos_status": "match",
                    "oewn_derivation_curated_family_match": "yes",
                    "linguabase_core_match": "yes",
                }],
            )
            output, summary_path = root / "template.csv", root / "summary.json"
            summary = generate_template(group, ranked, output, summary_path)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(summary["template_rows"], 1)
            self.assertEqual(rows[0]["oewn_derivation_curated_family_match"], "yes")
            self.assertEqual(rows[0]["review_decision"], "")
            self.assertEqual(rows[0]["accepted_family_base"], "")
            self.assertEqual(rows[0]["override_inflection_flag"], "false")


if __name__ == "__main__":
    unittest.main()
