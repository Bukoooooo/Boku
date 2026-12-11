import csv
import gzip
import json
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path

from scripts.rank_unanchored_components_by_linguabase_familiarity import rank_components


class UnanchoredLinguabaseFamiliarityTests(unittest.TestCase):
    def write_vocab(self, path):
        fields = [
            "word", "familiarity_rank", "familiarity_score", "in_core",
            "core_rank", "in_boku_vocabulary", "source_tier",
        ]
        rows = [
            {"word": "common", "familiarity_rank": "2", "familiarity_score": "0.95",
             "in_core": "false", "core_rank": "", "in_boku_vocabulary": "false", "source_tier": "full"},
            {"word": "common", "familiarity_rank": "1", "familiarity_score": "0.97",
             "in_core": "true", "core_rank": "1", "in_boku_vocabulary": "false", "source_tier": "core"},
            {"word": "familiar", "familiarity_rank": "9000", "familiarity_score": "0.90",
             "in_core": "false", "core_rank": "", "in_boku_vocabulary": "false", "source_tier": "full"},
            {"word": "moderate", "familiarity_rank": "45000", "familiarity_score": "0.75",
             "in_core": "false", "core_rank": "", "in_boku_vocabulary": "false", "source_tier": "full"},
            {"word": "mid", "familiarity_rank": "90000", "familiarity_score": "0.60",
             "in_core": "false", "core_rank": "", "in_boku_vocabulary": "false", "source_tier": "full"},
            {"word": "rare", "familiarity_rank": "200000", "familiarity_score": "0.20",
             "in_core": "false", "core_rank": "", "in_boku_vocabulary": "false", "source_tier": "full"},
        ]
        with gzip.open(path, "wt", encoding="utf-8", newline="") as target:
            writer = csv.DictWriter(target, fieldnames=fields, delimiter="\t", lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)

    def write_components(self, path):
        components = [
            {"component_id": "c1", "word_count": 3, "words": [{"lemma": "common"}, {"lemma": "familiar"}, {"lemma": "rare"}],
             "edges": [{"edge_id": "e1", "production_approved": False}]},
            {"component_id": "c2", "word_count": 2, "words": [{"lemma": "moderate"}, {"lemma": "rare"}], "edges": []},
            {"component_id": "c3", "word_count": 2, "words": [{"lemma": "mid"}, {"lemma": "rare"}], "edges": []},
            {"component_id": "c4", "word_count": 2, "words": [{"lemma": "rare"}, {"lemma": "missing"}], "edges": []},
        ]
        with gzip.open(path, "wt", encoding="utf-8") as target:
            for component in components:
                target.write(json.dumps(component) + "\n")

    def test_ranks_components_without_approving_them(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            vocabulary = root / "vocab.tsv.gz"
            components = root / "components.jsonl.gz"
            output = root / "ranked.jsonl.gz"
            summary = root / "summary.json"
            report = root / "report.md"
            self.write_vocab(vocabulary)
            self.write_components(components)

            rank_components(Namespace(
                components=components, vocabulary=vocabulary,
                out_gzip=output, summary=summary, report=report,
            ))

            with gzip.open(output, "rt", encoding="utf-8") as source:
                records = [json.loads(line) for line in source]
            self.assertEqual([r["linguabase_familiarity"]["priority"] for r in records],
                             ["F1_core_or_top10k", "F2_top50k",
                              "F3_top100k_or_multiple_ranked_members", "F4_low_or_unmatched"])
            self.assertEqual(records[0]["linguabase_familiarity"]["best_familiarity_rank"], 1)
            self.assertEqual(records[0]["linguabase_familiarity"]["core_word_count"], 1)
            self.assertFalse(records[0]["production_approved"])
            self.assertEqual(records[0]["human_decision"], "pending")
            self.assertEqual(records[0]["edges"][0]["edge_id"], "e1")

            data = json.loads(summary.read_text(encoding="utf-8"))
            self.assertEqual(data["stats"]["components"], 4)
            self.assertEqual(data["stats"]["human_decisions"], 0)
            self.assertEqual(data["stats"]["production_approvals"], 0)
            self.assertTrue(data["policy"]["familiarity_priority_is_triage_only"])
            self.assertTrue(report.exists())

    def test_duplicate_vocab_rows_keep_best_rank_and_core_membership(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            vocabulary = root / "vocab.tsv.gz"
            components = root / "components.jsonl.gz"
            output = root / "ranked.jsonl.gz"
            summary = root / "summary.json"
            report = root / "report.md"
            self.write_vocab(vocabulary)
            self.write_components(components)
            rank_components(Namespace(
                components=components, vocabulary=vocabulary,
                out_gzip=output, summary=summary, report=report,
            ))
            with gzip.open(output, "rt", encoding="utf-8") as source:
                first = json.loads(next(source))
            common = next(w for w in first["words"] if w["lemma"] == "common")
            self.assertEqual(common["linguabase_familiarity_rank"], 1)
            self.assertTrue(common["linguabase_in_core"])


if __name__ == "__main__":
    unittest.main()
