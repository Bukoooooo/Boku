import csv
import tempfile
import unittest
from pathlib import Path

from rank_morphynet_candidates import rank_candidates


class CandidateRankingTests(unittest.TestCase):
    def test_core_familiarity_rank_orders_core_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "index.csv"
            source.write_text(
                "candidate_word,review_status,relation_count,source_pos_values,target_pos_values\n"
                "teacher,new_vocabulary_candidate_review,2,V,N\n"
                "teach,already_in_vocabulary_family_review,1,V,V\n"
                "multi word,manual_review_multiword,1,N,N\n"
                "zoology,new_vocabulary_candidate_review,4,N,N\n"
                "friendly,new_vocabulary_candidate_review,1,J,R\n",
                encoding="utf-8",
            )
            output = root / "ranked.csv"
            metadata = {
                "teacher": {"familiarity_score": 0.9, "familiarity_rank": 10, "is_mwe": False, "n_words": 1},
                "friendly": {"familiarity_score": 0.7, "familiarity_rank": 20, "is_mwe": False, "n_words": 1},
            }
            summary = rank_candidates(source, metadata, output)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(rows[0]["candidate_word"], "teach")
            self.assertEqual(rows[1]["candidate_word"], "teacher")
            self.assertEqual(rows[2]["candidate_word"], "friendly")
            self.assertEqual(rows[1]["linguabase_core_match"], "yes")
            self.assertEqual(rows[1]["linguabase_familiarity_rank"], "10")
            self.assertEqual(rows[-1]["candidate_word"], "multi word")
            self.assertEqual(summary["unique_candidates_ranked"], 5)
            self.assertEqual(summary["linguabase_core_matches"], 2)
            self.assertFalse(summary["automatic_import"])


if __name__ == "__main__":
    unittest.main()
