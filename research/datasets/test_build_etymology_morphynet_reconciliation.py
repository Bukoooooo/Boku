import csv
import gzip
import json
import tempfile
import unittest
from pathlib import Path

from build_etymology_morphynet_reconciliation import build_reconciliation


FIELDS = [
    "term_id", "lang", "term", "reltype", "related_term_id",
    "related_lang", "related_term", "position", "group_tag",
    "parent_tag", "parent_position",
]


class EtymologyMorphyNetReconciliationTests(unittest.TestCase):
    def test_builds_boku_anchored_shared_and_source_only_queues(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            etymology = root / "etymology.csv.gz"
            with gzip.open(etymology, "wt", encoding="utf-8", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(FIELDS)
                writer.writerow(["1", "English", "active", "has_prefix_with_root", "2", "English", "act", "0", "", "", ""])
                writer.writerow(["3", "English", "scientist", "has_suffix_with_root", "4", "English", "science", "0", "", "", ""])

            etymology_queue = root / "etymology-queue.csv"
            with etymology_queue.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=[
                    "candidate_term", "known_anchor", "relation_category",
                    "anchor_family_bases", "anchor_status",
                ])
                writer.writeheader()
                writer.writerows([
                    {"candidate_term": "active", "known_anchor": "act", "relation_category": "lexeme_derivation_relation", "anchor_family_bases": "act", "anchor_status": "curated_family_anchor"},
                    {"candidate_term": "scientist", "known_anchor": "science", "relation_category": "lexeme_derivation_relation", "anchor_family_bases": "science", "anchor_status": "curated_family_anchor"},
                    {"candidate_term": "household", "known_anchor": "house", "relation_category": "word_formation", "anchor_family_bases": "", "anchor_status": "vocabulary_only_anchor"},
                ])

            morphynet = root / "morphynet.tsv"
            morphynet.write_text(
                "act\tactive\tN\tJ\t-ive\tsuffix\n"
                "science\tscientific\tN\tJ\t-ific\tsuffix\n",
                encoding="utf-8",
            )
            vocabulary = root / "vocabulary.json"
            vocabulary.write_text(json.dumps([["act"], ["science"], ["house"]]), encoding="utf-8")
            families = root / "families.json"
            families.write_text(json.dumps({"groups": [
                {"base": "act", "words": ["act"]},
                {"base": "science", "words": ["science"]},
            ]}), encoding="utf-8")
            codes = root / "codes.csv"
            codes.write_text("en,English\n", encoding="utf-8")

            output = root / "out"
            summary = build_reconciliation(
                etymology, etymology_queue, morphynet, vocabulary, families, codes, output
            )
            self.assertEqual(summary["etymology_db_boku_unique_candidate_anchor_pairs"], 2)
            self.assertEqual(summary["etymology_db_boku_pair_status_row_counts"]["shared_with_morphynet"], 1)
            self.assertEqual(summary["etymology_db_boku_pair_status_row_counts"]["etymology_db_only_vs_morphynet"], 1)
            self.assertEqual(summary["morphynet_boku_pair_status_row_counts"]["shared_with_etymology_db"], 1)
            self.assertEqual(summary["morphynet_boku_pair_status_row_counts"]["morphynet_only_vs_etymology_db"], 1)
            self.assertEqual(summary["etymology_db_boku_unique_pair_status_counts"]["shared_with_morphynet"], 1)
            self.assertEqual(summary["etymology_db_boku_unique_pair_status_counts"]["etymology_db_only_vs_morphynet"], 1)
            self.assertEqual(summary["morphynet_boku_unique_pair_status_counts"]["shared_with_etymology_db"], 1)
            self.assertEqual(summary["morphynet_boku_unique_pair_status_counts"]["morphynet_only_vs_etymology_db"], 1)
            self.assertEqual(summary["etymology_db_boku_family_candidate_memberships"], 2)
            self.assertFalse(summary["automatic_import"])
            self.assertTrue((output / "etymology-db-lexeme-derivation-boku-crosscheck.csv").exists())
            self.assertTrue((output / "morphynet-boku-lexeme-pair-crosscheck.csv").exists())


if __name__ == "__main__":
    unittest.main()
