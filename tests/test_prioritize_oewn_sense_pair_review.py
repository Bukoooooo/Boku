import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from prioritize_oewn_sense_pair_review import build, write_prioritized_jsonl_gzip


class OewnSensePairReviewPriorityTests(unittest.TestCase):
    def write_queue(self, path, records):
        with gzip.open(path, "wt", encoding="utf-8", newline="\n") as stream:
            for record in records:
                stream.write(json.dumps(record) + "\n")

    def test_prioritizes_multiplicity_without_approving(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp) / "queue.jsonl.gz"
            self.write_queue(queue, [
                {
                    "edge_id": "single",
                    "cross_source_review_tier": "T1_exact_directed_oewn_corroboration",
                    "source_node_id": "root#noun", "target_node_id": "rooted#adjective",
                    "source_lemma": "root", "source_pos": "noun",
                    "target_lemma": "rooted", "target_pos": "adjective",
                    "unique_source_sense_ids": ["s1"], "unique_target_sense_ids": ["t1"],
                    "oewn_relation_records_with_sense_context": [{"id": 1}],
                    "source_synset_contexts": [{"synset_id": "ss", "definitions": [{"text": "root"}], "examples": []}],
                    "target_synset_contexts": [{"synset_id": "ts", "definitions": [{"text": "rooted"}], "examples": [{"text": "example"}]}],
                    "sense_context_status": "complete",
                },
                {
                    "edge_id": "multi",
                    "cross_source_review_tier": "T1_exact_directed_oewn_corroboration",
                    "source_node_id": "act#verb", "target_node_id": "action#noun",
                    "source_lemma": "act", "source_pos": "verb",
                    "target_lemma": "action", "target_pos": "noun",
                    "unique_source_sense_ids": ["s1", "s2"], "unique_target_sense_ids": ["t1", "t2"],
                    "oewn_relation_records_with_sense_context": [{"id": 1}, {"id": 2}, {"id": 3}],
                    "source_synset_contexts": [{"synset_id": "ss1", "definitions": [{}], "examples": [{}]}, {"synset_id": "ss2", "definitions": [{}], "examples": []}],
                    "target_synset_contexts": [{"synset_id": "ts1", "definitions": [{}], "examples": [{}]}, {"synset_id": "ts2", "definitions": [{}], "examples": [{}]}],
                    "sense_context_status": "complete",
                },
                {"edge_id": "t2", "cross_source_review_tier": "T2_no_exact_oewn_pair_match"},
            ])
            result = build(queue)
            self.assertEqual(result["stats"]["t1_edges"], 2)
            self.assertEqual(result["stats"]["unique_queue_edge_ids"], 3)
            self.assertEqual(result["records"][0]["edge_id"], "multi")
            self.assertEqual(result["records"][0]["sense_ambiguity_class"], "multiple_source_and_target_senses")
            self.assertEqual(result["records"][0]["review_priority_order"], 1)
            self.assertEqual(result["records"][0]["example_coverage_class"], "examples_on_both_endpoints")
            self.assertEqual(result["records"][0]["human_decision"], "pending")
            self.assertFalse(result["records"][0]["production_approved"])
            self.assertEqual(result["stats"]["production_approvals"], 0)

    def test_writes_complete_prioritized_records_as_gzip_jsonl(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "priorities.jsonl.gz"
            records = [
                {"edge_id": "first", "review_priority_order": 1, "human_decision": "pending"},
                {"edge_id": "second", "review_priority_order": 2, "human_decision": "pending"},
            ]
            write_prioritized_jsonl_gzip(records, path)
            with gzip.open(path, "rt", encoding="utf-8") as stream:
                actual = [json.loads(line) for line in stream]
            self.assertEqual(actual, records)
            self.assertTrue(all(item["human_decision"] == "pending" for item in actual))

    def test_rejects_t1_without_sense_pair_records(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp) / "queue.jsonl.gz"
            self.write_queue(queue, [{
                "edge_id": "bad", "cross_source_review_tier": "T1_exact_directed_oewn_corroboration",
                "unique_source_sense_ids": ["s1"], "unique_target_sense_ids": ["t1"],
                "oewn_relation_records_with_sense_context": [],
            }])
            with self.assertRaises(ValueError):
                build(queue)

    def test_rejects_duplicate_edge_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            queue = Path(tmp) / "queue.jsonl.gz"
            self.write_queue(queue, [{"edge_id": "same"}, {"edge_id": "same"}])
            with self.assertRaises(ValueError):
                build(queue)


if __name__ == "__main__":
    unittest.main()
