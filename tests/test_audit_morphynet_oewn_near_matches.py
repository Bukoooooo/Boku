import csv
import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from audit_morphynet_oewn_near_matches import build


class MorphyNetOewnNearMatchAuditTests(unittest.TestCase):
    def write_queue(self, path, records):
        with gzip.open(path, "wt", encoding="utf-8", newline="\n") as stream:
            for record in records:
                stream.write(json.dumps(record) + "\n")

    def write_relations(self, path, rows):
        fields = [
            "relation_type", "family_review_scope", "source_lemma", "source_pos",
            "target_lemma", "target_pos", "source_sense_id", "target_sense_id",
            "relation_direction", "source_synset_id", "target_synset_id",
        ]
        with gzip.open(path, "wt", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", lineterminator="\n")
            writer.writeheader()
            for row in rows:
                writer.writerow({
                    "relation_type": "derivation",
                    "family_review_scope": "candidate_family_evidence",
                    "relation_direction": "source_to_target_as_encoded",
                    **row,
                })

    def t2(self, edge_id="e1"):
        return {
            "edge_id": edge_id,
            "source_node_id": "adapt#verb",
            "target_node_id": "adaptation#noun",
            "source_lemma": "adapt",
            "source_pos": "verb",
            "target_lemma": "adaptation",
            "target_pos": "noun",
            "morpheme": "ation",
            "morpheme_type": "suffix",
            "cross_source_review_tier": "T2_no_exact_oewn_pair_match",
        }

    def test_separates_same_direction_pos_and_reverse_direction_evidence(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp) / "queue.jsonl.gz"
            relations = Path(tmp) / "relations.tsv.gz"
            self.write_queue(queue, [self.t2()])
            self.write_relations(relations, [
                {"source_lemma": "adapt", "source_pos": "noun",
                 "target_lemma": "adaptation", "target_pos": "noun"},
                {"source_lemma": "adapt", "source_pos": "verb",
                 "target_lemma": "adaptation", "target_pos": "verb"},
                {"source_lemma": "adapt", "source_pos": "noun",
                 "target_lemma": "adaptation", "target_pos": "verb"},
                {"source_lemma": "adaptation", "source_pos": "noun",
                 "target_lemma": "adapt", "target_pos": "verb"},
                {"source_lemma": "adaptation", "source_pos": "verb",
                 "target_lemma": "adapt", "target_pos": "noun"},
                {"source_lemma": "adaptation", "source_pos": "noun",
                 "target_lemma": "adapt", "target_pos": "noun"},
                {"source_lemma": "adaptation", "source_pos": "verb",
                 "target_lemma": "adapt", "target_pos": "verb"},
            ])

            result = build(queue, relations)
            record = result["records"][0]
            self.assertEqual(set(record["alternative_match_categories"]), {
                "same_direction_lemma_pair_different_pos",
                "reverse_direction_exact_swapped_pos",
                "reverse_direction_lemma_pair_different_pos",
            })
            self.assertEqual(len(record["alternative_oewn_matches"]), 7)
            self.assertEqual(result["stats"]["same_direction_pos_pair_mismatch_source_only"], 1)
            self.assertEqual(result["stats"]["same_direction_pos_pair_mismatch_target_only"], 1)
            self.assertEqual(result["stats"]["same_direction_pos_pair_mismatch_both"], 1)
            self.assertEqual(result["stats"]["reverse_direction_pos_pair_mismatch_oewn_source_only"], 1)
            self.assertEqual(result["stats"]["reverse_direction_pos_pair_mismatch_oewn_target_only"], 1)
            self.assertEqual(result["stats"]["reverse_direction_pos_pair_mismatch_both"], 1)
            self.assertEqual(result["stats"]["edges_with_same_direction_pos_variant"], 1)
            self.assertEqual(result["stats"]["edges_with_reverse_direction_exact_swapped_pos"], 1)
            self.assertEqual(result["stats"]["edges_with_reverse_direction_pos_variant"], 1)
            self.assertEqual(record["human_decision"], "pending")
            self.assertFalse(record["production_approved"])

    def test_no_lemma_pair_match_is_explicit(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp) / "queue.jsonl.gz"
            relations = Path(tmp) / "relations.tsv.gz"
            self.write_queue(queue, [self.t2()])
            self.write_relations(relations, [
                {"source_lemma": "other", "source_pos": "noun",
                 "target_lemma": "word", "target_pos": "verb"},
            ])
            record = build(queue, relations)["records"][0]
            self.assertEqual(record["alternative_match_categories"],
                             ["no_directed_or_reverse_lemma_pair"])
            self.assertEqual(record["alternative_oewn_matches"], [])

    def test_exact_match_cannot_be_misclassified_as_t2(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp) / "queue.jsonl.gz"
            relations = Path(tmp) / "relations.tsv.gz"
            self.write_queue(queue, [self.t2()])
            self.write_relations(relations, [
                {"source_lemma": "adapt", "source_pos": "verb",
                 "target_lemma": "adaptation", "target_pos": "noun"},
            ])
            with self.assertRaises(ValueError):
                build(queue, relations)

    def test_duplicate_queue_edge_ids_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp) / "queue.jsonl.gz"
            relations = Path(tmp) / "relations.tsv.gz"
            self.write_queue(queue, [self.t2("same"), self.t2("same")])
            self.write_relations(relations, [])
            with self.assertRaises(ValueError):
                build(queue, relations)


if __name__ == "__main__":
    unittest.main()
