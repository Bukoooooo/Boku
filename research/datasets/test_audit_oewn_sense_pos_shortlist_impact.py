import csv
import json
import tempfile
import unittest
from pathlib import Path

from audit_oewn_sense_pos_shortlist_impact import audit


class OEWNSensePosShortlistImpactTests(unittest.TestCase):
    def write(self, path, fields, rows):
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def test_exact_relation_edge_join_flags_shortlist_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shortlist = root / "shortlist.csv"
            review = root / "review.csv"
            evidence_a = [
                {"source_word": "anchor", "target_word": "candidate", "candidate_pos": "N", "oewn_derivation_pair_match": "yes"}
            ]
            evidence_b = [
                {"source_word": "base", "target_word": "candidate2", "candidate_pos": "V", "oewn_derivation_pair_match": "yes"}
            ]
            evidence_c = [
                {"source_word": "base3", "target_word": "candidate3", "candidate_pos": "J", "oewn_derivation_pair_match": "no"}
            ]
            self.write(shortlist, ["candidate_word", "morphynet_relation_evidence"], [
                {"candidate_word": "candidate", "morphynet_relation_evidence": json.dumps(evidence_a)},
                {"candidate_word": "candidate2", "morphynet_relation_evidence": json.dumps(evidence_b)},
                {"candidate_word": "candidate3", "morphynet_relation_evidence": json.dumps(evidence_c)},
            ])
            self.write(review, ["candidate_word", "source_word", "target_word", "candidate_pos", "review_reason"], [
                {"candidate_word": "candidate", "source_word": "anchor", "target_word": "candidate", "candidate_pos": "N", "review_reason": "candidate_sense_pos_conflict"},
            ])
            annotated = root / "annotated.csv"
            clean = root / "clean.csv"
            hold = root / "hold.csv"
            result = audit(shortlist, review, annotated, clean, hold)
            self.assertEqual(result["strict_shortlist_rows"], 3)
            self.assertEqual(result["shortlist_rows_with_oewn_matched_edges"], 2)
            self.assertEqual(result["shortlist_rows_without_oewn_matched_edges"], 1)
            self.assertEqual(result["shortlist_rows_with_sense_pos_review_flags"], 2)
            self.assertEqual(result["shortlist_rows_without_sense_pos_review_flags"], 1)
            self.assertEqual(result["flagged_shortlist_row_reason_counts"], {
                "candidate_sense_pos_conflict": 1, "no_oewn_matched_edge": 1
            })
            with clean.open(encoding="utf-8", newline="") as handle:
                clean_rows = list(csv.DictReader(handle))
            with hold.open(encoding="utf-8", newline="") as handle:
                hold_rows = list(csv.DictReader(handle))
            self.assertEqual(len(clean_rows), 1)
            self.assertEqual(len(hold_rows), 2)
            self.assertTrue(all(row["sense_pos_review_status"] == "hold_for_sense_pos_review" for row in hold_rows))
            self.assertEqual(result["unique_candidates_with_sense_pos_review_flags"], 1)
            self.assertFalse(result["shortlist_modified"])
            self.assertFalse(result["automatic_import"])

    def test_malformed_evidence_json_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shortlist = root / "shortlist.csv"
            review = root / "review.csv"
            self.write(shortlist, ["candidate_word", "morphynet_relation_evidence"], [
                {"candidate_word": "candidate", "morphynet_relation_evidence": "not-json"}
            ])
            self.write(review, ["candidate_word", "source_word", "target_word", "candidate_pos", "review_reason"], [])
            with self.assertRaisesRegex(ValueError, "malformed relation evidence"):
                audit(shortlist, review)


if __name__ == "__main__":
    unittest.main()
