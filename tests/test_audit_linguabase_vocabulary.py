import csv
import gzip
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class LinguabaseVocabularyAuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.vocab = self.root / "vocabulary.tsv.gz"
        self.graph = self.root / "graph.json"
        self.boku_vocabulary = self.root / "boku-vocabulary.json"
        self.boku_vocabulary.write_text(json.dumps([["act", 1], ["and", 2]]), encoding="utf-8")
        self.wordnet_dir = self.root / "wordnet"
        self.wordnet_dir.mkdir()
        self.scowl = self.root / "scowl.txt"
        self.scowl.write_text("# fixture\nact\nmystery\nACT\n", encoding="utf-8")
        (self.wordnet_dir / "index.noun").write_text("act n 1 0 1 0 00000001\nmystery n 1 0 1 0 00000002\n", encoding="latin-1")
        (self.wordnet_dir / "index.verb").write_text("run v 1 0 1 0 00000003\n", encoding="latin-1")
        (self.wordnet_dir / "index.adj").write_text("good a 1 0 1 0 00000004\n", encoding="latin-1")
        (self.wordnet_dir / "index.adv").write_text("quickly r 1 0 1 0 00000005\n", encoding="latin-1")
        self.output = self.root / "candidates.tsv.gz"
        self.summary = self.root / "summary.json"
        self.report = self.root / "report.md"
        fields = ["word", "familiarity_score", "familiarity_rank", "in_core", "core_rank", "is_mwe", "n_chars", "n_words"]
        with gzip.open(self.vocab, "wt", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", lineterminator="\n")
            w.writeheader()
            rows = [
                ["act", "0.9", "100", "true", "10", "false", "3", "1"],
                ["New York", "0.8", "200", "false", "", "true", "8", "2"],
                ["mystery", "0.5", "500", "false", "", "false", "7", "1"],
                ["ACT", "0.4", "600", "false", "", "false", "3", "1"],
                ["and", "0.95", "10", "true", "1", "false", "3", "1"],
            ]
            for row in rows:
                w.writerow(dict(zip(fields, row)))
        self.graph.write_text(json.dumps({"nodes": [
            {"lemma": "act", "boku_status": "in_boku_vocabulary", "placeholder": False},
            {"lemma": "mystery", "boku_status": "source_attested_not_in_boku", "pos": "noun", "placeholder": False},
            {"lemma": "fake", "boku_status": "in_boku_vocabulary", "placeholder": True},
        ]}), encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_exports_full_lexicon_as_unapproved_candidates(self):
        script = Path(__file__).resolve().parents[1] / "scripts" / "audit_linguabase_vocabulary.py"
        subprocess.run([sys.executable, str(script), "--vocabulary", str(self.vocab), "--boku-vocabulary", str(self.boku_vocabulary), "--graph", str(self.graph),
                        "--wordnet-dir", str(self.wordnet_dir), "--scowl", str(self.scowl),
                        "--source-revision", "fixture", "--output", str(self.output),
                        "--summary", str(self.summary), "--report", str(self.report)], check=True)
        with gzip.open(self.output, "rt", encoding="utf-8", newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        self.assertEqual(len(rows), 5)
        self.assertEqual(rows[0]["candidate_type"], "existing_boku_entry")
        self.assertEqual(rows[1]["candidate_type"], "multiword_expression")
        self.assertEqual(rows[2]["in_morphynet_graph"], "true")
        self.assertEqual(rows[2]["morphynet_pos"], "noun")
        self.assertEqual(rows[2]["wordnet_pos"], "noun")
        self.assertEqual(rows[2]["has_any_pos_evidence"], "true")
        self.assertEqual(rows[0]["scowl_attested"], "true")
        self.assertEqual(rows[2]["scowl_attested"], "true")
        self.assertEqual(rows[3]["scowl_attested"], "true")
        self.assertEqual(rows[4]["candidate_type"], "existing_boku_entry")
        self.assertEqual(rows[4]["in_boku_vocabulary"], "true")
        self.assertEqual(rows[0]["in_wordnet_lexicon"], "true")
        self.assertEqual(rows[2]["content_safety_status"], "not_assessed_scores_labels_not_imported")
        self.assertEqual(rows[2]["approved"], "false")
        summary = json.loads(self.summary.read_text(encoding="utf-8"))
        self.assertEqual(summary["stats"]["rows"], 4)
        self.assertEqual(summary["stats"]["multiword_rows"], 1)
        self.assertEqual(summary["stats"]["in_boku_rows"], 3)
        self.assertEqual(summary["stats"]["boku_vocabulary_unique_word_count"], 2)
        self.assertEqual(summary["stats"]["duplicate_casefolded_word_rows"], 1)
        self.assertEqual(summary["stats"]["human_approvals"], 0)
        self.assertEqual(summary["stats"]["wordnet_lemma_count"], 5)
        self.assertEqual(summary["stats"]["with_wordnet_pos_rows"], 3)
        self.assertEqual(summary["stats"]["scowl_attested_rows"], 3)
        self.assertTrue(summary["policy"]["scowl_attestation_is_not_pos_or_lexical_approval"])
        self.assertTrue(summary["policy"]["boku_membership_uses_canonical_vocabulary_not_candidate_graph"])


if __name__ == "__main__":
    unittest.main()
