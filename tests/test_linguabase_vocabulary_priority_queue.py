import csv
import gzip
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class LinguabaseVocabularyPriorityQueueTests(unittest.TestCase):
    def test_deduplicates_and_assigns_review_tiers_without_approving(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "input.tsv.gz"
            output = root / "queue.tsv.gz"
            summary = root / "summary.json"
            report = root / "report.md"
            fields = [
                "word", "in_core", "is_mwe", "in_boku_vocabulary",
                "in_morphynet_graph", "morphynet_pos", "wordnet_pos", "familiarity_rank", "scowl_attested",
            ]
            rows = [
                ["corepos", "true", "false", "false", "true", "noun", "", "1", "true"],
                ["coreno", "true", "false", "false", "false", "", "", "2", "false"],
                ["fullpos", "false", "false", "false", "false", "", "verb", "3", "true"],
                ["fullno", "false", "false", "false", "false", "", "", "4", "false"],
                ["A phrase", "true", "true", "false", "true", "noun", "", "5", "true"],
                ["already", "true", "false", "true", "true", "noun", "", "6", "true"],
                ["COREPOS", "false", "false", "false", "true", "noun", "", "7", "true"],
            ]
            with gzip.open(source, "wt", encoding="utf-8", newline="") as stream:
                writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
                writer.writerow(fields)
                writer.writerows(rows)

            script = Path(__file__).resolve().parents[1] / "scripts" / "build_linguabase_vocabulary_priority_queue.py"
            subprocess.run([
                sys.executable, str(script), "--input", str(source),
                "--output", str(output), "--summary", str(summary), "--report", str(report),
            ], check=True)

            with gzip.open(output, "rt", encoding="utf-8", newline="") as stream:
                result = list(csv.DictReader(stream, delimiter="\t"))
            self.assertEqual([row["word"] for row in result], ["corepos", "coreno", "fullpos", "fullno"])
            self.assertEqual(len(result[0]), len(set(result[0])))
            self.assertEqual(result[0]["scowl_attested"], "true")
            self.assertEqual(
                [row["review_priority"] for row in result],
                [
                    "P1_core_with_lexical_pos_evidence",
                    "P2_core_without_lexical_pos_evidence",
                    "P3_full_with_lexical_pos_evidence",
                    "P4_full_without_lexical_pos_evidence",
                ],
            )
            data = json.loads(summary.read_text(encoding="utf-8"))
            self.assertEqual(data["stats"]["unique_single_word_candidates"], 4)
            self.assertEqual(data["stats"]["P1_core_with_lexical_pos_evidence_scowl_attested"], 1)
            self.assertEqual(data["stats"]["P2_core_without_lexical_pos_evidence_not_scowl_attested"], 1)
            self.assertEqual(data["stats"]["P3_full_with_lexical_pos_evidence_scowl_attested"], 1)
            self.assertEqual(data["stats"]["P4_full_without_lexical_pos_evidence_not_scowl_attested"], 1)
            self.assertEqual(data["stats"]["multiword_rows_excluded"], 1)
            self.assertEqual(data["stats"]["existing_boku_rows_excluded"], 1)
            self.assertEqual(data["stats"]["duplicate_casefolded_candidate_rows_excluded"], 1)
            self.assertEqual(data["stats"]["human_approvals"], 0)
            self.assertEqual(data["stats"]["production_approvals"], 0)
            self.assertIn("prioritizes review effort only", report.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
