import csv
import tempfile
import unittest
from pathlib import Path

from rank_morphynet_candidates import rank_candidates


class CandidateRankingTests(unittest.TestCase):
    def test_core_is_weak_signal_and_priority_is_deterministic(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "index.csv"
            source.write_text(
                "candidate_word,review_status,relation_count,source_pos_values,target_pos_values\n"
                "teacher,new_vocabulary_candidate_review,2,V,N\n"
                "teach,already_in_vocabulary_family_review,1,V,V\n"
                "multi word,manual_review_multiword,1,N,N\n"
                "zoology,new_vocabulary_candidate_review,4,N,N\n",
                encoding="utf-8",
            )
            output = root / "ranked.csv"
            summary = rank_candidates(source, {"teacher"}, output)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(rows[0]["candidate_word"], "teach")
            self.assertEqual(rows[1]["candidate_word"], "teacher")
            self.assertEqual(rows[1]["linguabase_core_match"], "yes")
            self.assertEqual(rows[-1]["candidate_word"], "multi word")
            self.assertEqual(summary["unique_candidates_ranked"], 4)
            self.assertEqual(summary["linguabase_core_matches"], 1)
            self.assertFalse(summary["automatic_import"])


if __name__ == "__main__":
    unittest.main()
