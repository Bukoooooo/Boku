import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from scripts.audit_linguabase_content_safety import build


class LinguabaseContentSafetyAuditTests(unittest.TestCase):
    def test_exact_join_preserves_missing_and_duplicate_label_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            candidates = root / "candidates.tsv.gz"
            scores = root / "scores.tsv.gz"
            output = root / "output.tsv.gz"
            summary = root / "summary.json"
            report = root / "report.md"

            with gzip.open(candidates, "wt", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(
                    stream, fieldnames=["word", "review_priority"],
                    delimiter="\t", lineterminator="\n"
                )
                writer.writeheader()
                writer.writerows([
                    {"word": "crown", "review_priority": "P1"},
                    {"word": "bridge", "review_priority": "P2"},
                    {"word": "missingword", "review_priority": "P3"},
                    {"word": "Crown", "review_priority": "P4"},
                ])

            score_fields = [
                "word", "iconability", "game_suitability", "morph_type",
                "kid_appropriate", "sensitivity", "content_rating",
            ]
            with gzip.open(scores, "wt", encoding="utf-8", newline="") as stream:
                writer = csv.DictWriter(
                    stream, fieldnames=score_fields, delimiter="\t",
                    lineterminator="\n"
                )
                writer.writeheader()
                writer.writerows([
                    {"word": "crown", "iconability": "0.97", "game_suitability": "7",
                     "morph_type": "simple", "kid_appropriate": "5",
                     "sensitivity": "5", "content_rating": "G"},
                    {"word": "bridge", "iconability": "0.74", "game_suitability": "7",
                     "morph_type": "simple", "kid_appropriate": "5",
                     "sensitivity": "5", "content_rating": "PG"},
                    {"word": "bridge", "iconability": "0.74", "game_suitability": "7",
                     "morph_type": "simple", "kid_appropriate": "4",
                     "sensitivity": "3", "content_rating": "R"},
                ])

            args = SimpleNamespace(
                input=candidates, scores=scores, output=output,
                summary=summary, report=report,
                source_revision="test-revision",
            )
            build(args)

            with gzip.open(output, "rt", encoding="utf-8", newline="") as stream:
                rows = list(csv.DictReader(stream, delimiter="\t"))

            self.assertEqual(len(rows), 4)
            self.assertEqual(rows[0]["scores_labels_match_status"], "exact_word_match")
            self.assertEqual(rows[0]["scores_label_content_rating"], "G")
            self.assertEqual(rows[0]["content_rating_review_bucket"], "G")
            self.assertEqual(rows[1]["scores_labels_match_status"],
                             "duplicate_source_rows_needs_review")
            self.assertEqual(rows[1]["scores_labels_source_row_count"], "2")
            self.assertEqual(rows[1]["content_rating_values"], "G|PG" if False else "PG|R")
            self.assertEqual(rows[1]["content_rating_review_bucket"],
                             "conflicting_duplicate_ratings")
            self.assertEqual(len(json.loads(rows[1]["scores_labels_records_json"])), 2)
            self.assertEqual(rows[2]["scores_labels_match_status"], "no_exact_word_match")
            self.assertEqual(rows[2]["content_rating_review_bucket"], "missing_scores_labels")
            self.assertEqual(rows[3]["scores_labels_match_status"], "no_exact_word_match")
            self.assertTrue(all(row["content_safety_review_status"] ==
                                "pending_human_review" for row in rows))

            data = json.loads(summary.read_text(encoding="utf-8"))
            self.assertEqual(data["stats"]["vocabulary_candidates"], 4)
            self.assertEqual(data["stats"]["exact_matches"], 2)
            self.assertEqual(data["stats"]["missing_exact_matches"], 2)
            self.assertEqual(data["stats"]["duplicate_exact_word_rows"], 1)
            self.assertEqual(data["stats"]["human_safety_approvals"], 0)
            self.assertTrue(data["policy"]["no_casefold_or_fuzzy_join"])


if __name__ == "__main__":
    unittest.main()
