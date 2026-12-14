import csv
import json
import tempfile
import unittest
from pathlib import Path

from enrich_source_only_review_with_linguabase import enrich_with_linguabase


class LinguabaseSourceOnlyEnrichmentTests(unittest.TestCase):
    def test_adds_familiarity_metadata_without_changing_review_decisions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            evidence = root / "evidence.csv"
            fields = [
                "source_kind", "candidate_words", "known_anchors", "curated_family_bases",
                "review_decision", "reviewer_notes",
            ]
            with evidence.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=fields)
                writer.writeheader()
                writer.writerows([
                    {
                        "source_kind": "etymology_db", "candidate_words": "counteractive",
                        "known_anchors": "active", "curated_family_bases": "act",
                        "review_decision": "", "reviewer_notes": "",
                    },
                    {
                        "source_kind": "morphynet", "candidate_words": "educative",
                        "known_anchors": "educate", "curated_family_bases": "educate",
                        "review_decision": "", "reviewer_notes": "",
                    },
                ])
            metadata = {
                "counteractive": {
                    "familiarity_score": 0.73, "familiarity_rank": 4200,
                    "is_mwe": False, "n_words": 1,
                }
            }
            output, summary_path = root / "enriched.csv", root / "summary.json"
            summary = enrich_with_linguabase(evidence, metadata, output, summary_path)
            with output.open(encoding="utf-8", newline="") as handle:
                rows = list(csv.DictReader(handle))
            self.assertEqual(rows[0]["linguabase_core_match"], "yes")
            self.assertEqual(rows[0]["linguabase_familiarity_scores"], "0.73")
            self.assertEqual(rows[0]["linguabase_familiarity_ranks"], "4200")
            self.assertEqual(rows[0]["linguabase_is_mwe_values"], "False")
            self.assertEqual(rows[1]["linguabase_core_match"], "no")
            self.assertEqual(rows[1]["linguabase_familiarity_scores"], "")
            self.assertEqual(rows[0]["review_decision"], "")
            self.assertEqual(rows[1]["review_decision"], "")
            self.assertEqual(summary["rows_with_any_core_match"], 1)
            self.assertEqual(summary["rows_with_core_match_by_source"]["etymology_db"], 1)
            self.assertFalse(summary["automatic_import"])
            self.assertEqual(json.loads(summary_path.read_text())["review_rows_enriched"], 2)


if __name__ == "__main__":
    unittest.main()
