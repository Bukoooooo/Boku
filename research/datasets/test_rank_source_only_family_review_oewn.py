import csv
import tempfile
import unittest
from pathlib import Path

from rank_source_only_family_review_oewn import rank_review


class SourceOnlyOEWNPriorityTests(unittest.TestCase):
    def test_evidence_bands_distinguish_relation_pos_and_headword_signals(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "input.csv"
            fields = [
                "source_kind", "candidate_words", "oewn_headword_match",
                "oewn_pos_status", "oewn_derivation_pair_match",
                "oewn_derivation_curated_family_match", "priority_band",
            ]
            rows = [
                {"source_kind": "morphynet", "candidate_words": "activeness", "oewn_headword_match": "yes", "oewn_pos_status": "match", "oewn_derivation_pair_match": "yes", "oewn_derivation_curated_family_match": "yes", "priority_band": "curated"},
                {"source_kind": "morphynet", "candidate_words": "reactant", "oewn_headword_match": "yes", "oewn_pos_status": "match", "oewn_derivation_pair_match": "yes", "oewn_derivation_curated_family_match": "no", "priority_band": "curated"},
                {"source_kind": "morphynet", "candidate_words": "acting", "oewn_headword_match": "yes", "oewn_pos_status": "partial_match", "oewn_derivation_pair_match": "yes", "oewn_derivation_curated_family_match": "yes", "priority_band": "curated"},
                {"source_kind": "morphynet", "candidate_words": "creator", "oewn_headword_match": "yes", "oewn_pos_status": "match", "oewn_derivation_pair_match": "no", "oewn_derivation_curated_family_match": "no", "priority_band": "curated"},
                {"source_kind": "etymology_db", "candidate_words": "active", "oewn_headword_match": "yes", "oewn_pos_status": "not_comparable", "oewn_derivation_pair_match": "no", "oewn_derivation_curated_family_match": "no", "priority_band": "curated"},
                {"source_kind": "etymology_db", "candidate_words": "newword", "oewn_headword_match": "no", "oewn_pos_status": "no_oewn_headword", "oewn_derivation_pair_match": "no", "oewn_derivation_curated_family_match": "no", "priority_band": "curated"},
            ]
            with source.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerows(rows)
            output, summary_path = root / "ranked.csv", root / "summary.json"
            summary = rank_review(source, output, summary_path)
            with output.open(encoding="utf-8", newline="") as handle:
                ranked = list(csv.DictReader(handle))
            by_word = {row["candidate_words"]: row for row in ranked}
            self.assertEqual(by_word["activeness"]["oewn_evidence_priority_rank"], "1")
            self.assertEqual(by_word["reactant"]["oewn_evidence_priority_rank"], "2")
            self.assertEqual(by_word["acting"]["oewn_evidence_priority_rank"], "3")
            self.assertEqual(by_word["creator"]["oewn_evidence_priority_rank"], "5")
            self.assertEqual(by_word["active"]["oewn_evidence_priority_rank"], "9")
            self.assertEqual(by_word["newword"]["oewn_evidence_priority_rank"], "10")
            self.assertEqual(summary["rows_ranked"], 6)
            self.assertFalse(summary["automatic_import"])


if __name__ == "__main__":
    unittest.main()
