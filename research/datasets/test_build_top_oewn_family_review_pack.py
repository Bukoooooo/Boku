import csv
import json
import tempfile
import unittest
from pathlib import Path

from build_top_oewn_family_review_pack import build_pack


class TopOEWNFamilyReviewPackTests(unittest.TestCase):
    def test_pack_includes_only_direct_relation_full_pos_rows_and_keeps_decisions_blank(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            evidence = root / "evidence.csv"
            fields = [
                "source_kind", "candidate_words", "known_anchors", "curated_family_bases",
                "oewn_evidence_priority_band", "oewn_derivation_pair_match",
                "oewn_pos_status", "oewn_derivation_curated_family_match", "linguabase_core_match", "review_decision", "accepted_family_base",
                "decision_evidence", "reviewer_notes", "override_inflection_flag",
                "reviewed_by", "reviewed_at",
            ]
            with evidence.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerows([
                    {
                        "source_kind": "morphynet", "candidate_words": "educative",
                        "known_anchors": "educate", "curated_family_bases": "educate",
                        "oewn_evidence_priority_band": "family_base_relation_and_pos_match",
                        "oewn_derivation_pair_match": "no", "oewn_derivation_curated_family_match": "yes", "oewn_pos_status": "match", "linguabase_core_match": "yes",
                        "review_decision": "", "accepted_family_base": "",
                        "decision_evidence": "", "reviewer_notes": "",
                        "override_inflection_flag": "false", "reviewed_by": "", "reviewed_at": "",
                    },
                    {
                        "source_kind": "morphynet", "candidate_words": "reactionary",
                        "known_anchors": "reaction", "curated_family_bases": "act",
                        "oewn_evidence_priority_band": "anchor_pair_relation_and_pos_match",
                        "oewn_derivation_pair_match": "yes", "oewn_derivation_curated_family_match": "no", "oewn_pos_status": "match", "linguabase_core_match": "no",
                        "review_decision": "", "accepted_family_base": "",
                        "decision_evidence": "", "reviewer_notes": "",
                        "override_inflection_flag": "false", "reviewed_by": "", "reviewed_at": "",
                    },
                    {
                        "source_kind": "morphynet", "candidate_words": "believing",
                        "known_anchors": "believe", "curated_family_bases": "believe",
                        "oewn_evidence_priority_band": "headword_partial_pos_only",
                        "oewn_derivation_pair_match": "no", "oewn_pos_status": "partial_match", "linguabase_core_match": "no",
                        "review_decision": "", "accepted_family_base": "",
                        "decision_evidence": "", "reviewer_notes": "",
                        "override_inflection_flag": "false", "reviewed_by": "", "reviewed_at": "",
                    },
                ])
            output, summary_path = root / "top32.csv", root / "summary.json"
            summary = build_pack(evidence, output, summary_path)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(summary["template_rows"], 2)
            self.assertEqual(summary["priority_band_counts"]["family_base_relation_and_pos_match"], 1)
            self.assertEqual(summary["priority_band_counts"]["anchor_pair_relation_and_pos_match"], 1)
            self.assertEqual(summary["anchor_pair_priority_rows"], 1)
            self.assertEqual(summary["family_base_priority_rows"], 1)
            self.assertEqual(summary["rows_with_linguabase_core_match"], 1)
            self.assertTrue(summary["all_rows_have_direct_oewn_relation_evidence"])
            self.assertEqual({row["candidate_words"] for row in rows}, {"educative", "reactionary"})
            self.assertTrue(all(not row["review_decision"] for row in rows))
            self.assertEqual(summary["review_decisions_filled"], 0)
            self.assertFalse(summary["automatic_import"])
            self.assertEqual(json.loads(summary_path.read_text())["template_rows"], 2)

    def test_pack_rejects_qualifying_band_with_partial_pos(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            evidence = root / "evidence.csv"
            evidence.write_text(
                "source_kind,candidate_words,curated_family_bases,oewn_evidence_priority_band,oewn_derivation_pair_match,oewn_pos_status\n"
                "morphynet,acting,act,family_base_relation_and_pos_match,yes,partial_match\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                build_pack(evidence, root / "out.csv", root / "summary.json")


if __name__ == "__main__":
    unittest.main()
