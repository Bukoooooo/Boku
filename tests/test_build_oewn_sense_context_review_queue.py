import csv
import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_oewn_sense_context_review_queue import build


class OewnSenseContextReviewQueueTests(unittest.TestCase):
    def write_queue(self, path, records):
        with gzip.open(path, "wt", encoding="utf-8", newline="\n") as stream:
            for record in records:
                stream.write(json.dumps(record) + "\n")

    def write_synsets(self, path, rows):
        fields = [
            "source_dataset", "source_revision", "synset_id", "pos_code",
            "pos_label", "ili", "attributes_json", "definitions_json", "examples_json",
        ]
        with gzip.open(path, "wt", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", lineterminator="\n")
            writer.writeheader()
            for row in rows:
                writer.writerow({
                    "source_dataset": "Open English WordNet",
                    "source_revision": "2025:pinned",
                    "synset_id": row["synset_id"],
                    "pos_code": row.get("pos_code", "n"),
                    "pos_label": row.get("pos_label", "noun"),
                    "ili": row.get("ili", ""),
                    "attributes_json": "{}",
                    "definitions_json": json.dumps([{"text": row.get("definition", "definition")}]),
                    "examples_json": json.dumps([{"text": row.get("example", "example")}]),
                })

    def test_exact_t1_records_receive_all_source_synset_context(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp) / "queue.jsonl.gz"
            synsets = Path(tmp) / "synsets.tsv.gz"
            relations = [
                {
                    "relation_type": "derivation",
                    "relation_direction": "source_to_target_as_encoded",
                    "source_lemma": "resist",
                    "source_pos_normalized": "verb",
                    "source_sense_id": "resist-sense-1",
                    "source_synset_id": "source-1",
                    "target_lemma": "resistant",
                    "target_pos_normalized": "adjective",
                    "target_sense_id": "resistant-sense-1",
                    "target_synset_id": "target-1",
                },
                {
                    "relation_type": "derivation",
                    "relation_direction": "source_to_target_as_encoded",
                    "source_lemma": "resist",
                    "source_pos_normalized": "verb",
                    "source_sense_id": "resist-sense-2",
                    "source_synset_id": "source-2",
                    "target_lemma": "resistant",
                    "target_pos_normalized": "adjective",
                    "target_sense_id": "resistant-sense-2",
                    "target_synset_id": "target-1",
                },
            ]
            t1 = {
                "edge_id": "e1",
                "source_node_id": "resist#verb",
                "target_node_id": "resistant#adjective",
                "source_lemma": "resist",
                "source_pos": "verb",
                "target_lemma": "resistant",
                "target_pos": "adjective",
                "morpheme": "ant",
                "morpheme_type": "suffix",
                "source_evidence": {"dataset": "MorphyNet", "source_rows": [1]},
                "cross_source_review_tier": "T1_exact_directed_oewn_corroboration",
                "oewn_derivation_records": relations,
                "human_decision": "pending",
                "production_approved": False,
            }
            t2 = {"edge_id": "e2", "cross_source_review_tier": "T2_no_exact_oewn_pair_match"}
            self.write_queue(queue, [t1, t2])
            self.write_synsets(synsets, [
                {"synset_id": "source-1", "definition": "to withstand"},
                {"synset_id": "source-2", "definition": "to oppose"},
                {"synset_id": "target-1", "pos_code": "a", "pos_label": "adjective", "definition": "able to withstand"},
            ])

            result = build(queue, synsets)
            self.assertEqual(result["stats"]["t1_edges"], 1)
            self.assertEqual(result["stats"]["unique_t1_edge_ids"], 1)
            self.assertEqual(result["stats"]["unique_queue_edge_ids"], 2)
            self.assertEqual(result["stats"]["unique_source_synsets_referenced"], 2)
            self.assertEqual(result["stats"]["unique_target_synsets_referenced"], 1)
            self.assertEqual(result["stats"]["oewn_relation_records"], 2)
            self.assertEqual(result["stats"]["relation_endpoint_context_slots"], 4)
            self.assertEqual(result["stats"]["endpoint_contexts_with_examples"], 4)
            self.assertEqual(result["stats"]["endpoint_contexts_without_examples"], 0)
            self.assertEqual(result["stats"]["edges_with_multiple_source_synsets"], 1)
            self.assertEqual(result["stats"]["edges_with_multiple_target_synsets"], 0)
            record = result["records"][0]
            self.assertEqual(len(record["source_synset_contexts"]), 2)
            self.assertEqual(len(record["target_synset_contexts"]), 1)
            self.assertEqual(record["sense_context_status"], "complete")
            self.assertEqual(record["oewn_relation_records_with_sense_context"][0]["relation_direction"],
                             "source_to_target_as_encoded")
            self.assertEqual(record["source_synset_contexts"][0]["definitions"][0]["text"],
                             "to withstand")
            self.assertEqual(record["human_decision"], "pending")
            self.assertFalse(record["production_approved"])
            self.assertEqual(result["stats"]["production_approvals"], 0)

    def test_missing_synset_context_is_explicit_not_inferred(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp) / "queue.jsonl.gz"
            synsets = Path(tmp) / "synsets.tsv.gz"
            t1 = {
                "edge_id": "e1", "source_lemma": "root", "source_pos": "noun",
                "target_lemma": "rooted", "target_pos": "adjective",
                "cross_source_review_tier": "T1_exact_directed_oewn_corroboration",
                "oewn_derivation_records": [{
                    "relation_type": "derivation", "source_lemma": "root",
                    "source_pos_normalized": "noun", "source_synset_id": "present",
                    "target_lemma": "rooted", "target_pos_normalized": "adjective",
                    "target_synset_id": "missing",
                }],
            }
            self.write_queue(queue, [t1])
            self.write_synsets(synsets, [{"synset_id": "present"}])
            record = build(queue, synsets)["records"][0]
            self.assertEqual(record["sense_context_status"], "partial_or_missing")
            self.assertEqual(record["missing_synset_ids"], ["missing"])
            self.assertIsNone(record["oewn_relation_records_with_sense_context"][0]["target_synset_context"])

    def test_mismatched_relation_pair_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp) / "queue.jsonl.gz"
            synsets = Path(tmp) / "synsets.tsv.gz"
            t1 = {
                "edge_id": "e1", "source_lemma": "root", "source_pos": "noun",
                "target_lemma": "rooted", "target_pos": "adjective",
                "cross_source_review_tier": "T1_exact_directed_oewn_corroboration",
                "oewn_derivation_records": [{
                    "relation_type": "derivation", "source_lemma": "root",
                    "source_pos_normalized": "noun", "source_synset_id": "s1",
                    "target_lemma": "other", "target_pos_normalized": "adjective",
                    "target_synset_id": "s2",
                }],
            }
            self.write_queue(queue, [t1])
            self.write_synsets(synsets, [{"synset_id": "s1"}, {"synset_id": "s2"}])
            with self.assertRaises(ValueError):
                build(queue, synsets)

    def test_duplicate_queue_edge_ids_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp) / "queue.jsonl.gz"
            synsets = Path(tmp) / "synsets.tsv.gz"
            self.write_queue(queue, [{"edge_id": "same"}, {"edge_id": "same"}])
            self.write_synsets(synsets, [])
            with self.assertRaises(ValueError):
                build(queue, synsets)


if __name__ == "__main__":
    unittest.main()
