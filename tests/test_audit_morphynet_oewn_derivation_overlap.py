import csv
import gzip
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from audit_morphynet_oewn_derivation_overlap import build


def write_relations(path, rows):
    fields = [
        "source_dataset", "source_revision", "source_entry_id", "source_sense_id",
        "source_lemma", "source_pos", "source_synset_id", "target_entry_id",
        "target_sense_id", "target_lemma", "target_pos", "target_synset_id",
        "relation_type", "relation_direction", "family_review_scope",
        "target_resolved", "human_decision", "approved",
    ]
    with gzip.open(path, "wt", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\\t")
        writer.writeheader()
        writer.writerows(rows)


class MorphyNetOewnOverlapTests(unittest.TestCase):
    def test_exact_directed_pair_with_pos_code_mapping_is_diagnostic_only(self):
        with tempfile.TemporaryDirectory() as td:
            relations = Path(td) / "relations.tsv.gz"
            write_relations(relations, [{
                "source_dataset": "Open English WordNet",
                "source_revision": "2025:test",
                "source_entry_id": "root-n",
                "source_sense_id": "sense-root",
                "source_lemma": "Root",
                "source_pos": "n",
                "source_synset_id": "syn-root",
                "target_entry_id": "rooted-a",
                "target_sense_id": "sense-rooted",
                "target_lemma": "rooted",
                "target_pos": "a",
                "target_synset_id": "syn-rooted",
                "relation_type": "derivation",
                "relation_direction": "source_to_target_as_encoded",
                "family_review_scope": "candidate_family_evidence",
                "target_resolved": "true",
                "human_decision": "pending",
                "approved": "false",
            }])
            graph = {"edges": [{
                "edge_id": "morphy-1",
                "source_node_id": "root#noun",
                "target_node_id": "rooted#adjective",
                "source_lemma": "root",
                "source_pos": "noun",
                "target_lemma": "rooted",
                "target_pos": "adjective",
                "relation_kind": "derivation",
                "review_status": "candidate",
                "approved": False,
                "source_evidence": {"dataset": "MorphyNet", "source_rows": [12]},
            }]}
            result = build(graph, relations)
            self.assertEqual(result["stats"]["matched_morphynet_edges"], 1)
            self.assertEqual(result["stats"]["matched_unique_directed_lemma_pos_pairs"], 1)
            match = result["matches"][0]
            self.assertEqual(match["edge_id"], "morphy-1")
            self.assertEqual(match["oewn_derivation_records"][0]["source_pos_normalized"], "noun")
            self.assertEqual(match["oewn_derivation_records"][0]["target_pos_normalized"], "adjective")
            self.assertEqual(match["oewn_derivation_records"][0]["relation_direction"], "source_to_target_as_encoded")
            self.assertFalse(match["morphynet_approved"])
            self.assertEqual(result["stats"]["human_approvals"], 0)
            self.assertTrue(result["policy"]["diagnostic_only"])

    def test_reverse_direction_does_not_match(self):
        with tempfile.TemporaryDirectory() as td:
            relations = Path(td) / "relations.tsv.gz"
            write_relations(relations, [{
                "source_lemma": "rooted", "source_pos": "a",
                "target_lemma": "root", "target_pos": "n",
                "relation_type": "derivation",
                "relation_direction": "source_to_target_as_encoded",
                "family_review_scope": "candidate_family_evidence",
            }])
            graph = {"edges": [{
                "edge_id": "morphy-2", "source_lemma": "root", "source_pos": "noun",
                "target_lemma": "rooted", "target_pos": "adjective",
                "relation_kind": "derivation",
            }]}
            result = build(graph, relations)
            self.assertEqual(result["stats"]["matched_morphynet_edges"], 0)
            self.assertEqual(result["stats"]["unmatched_morphynet_derivation_edges"], 1)

    def test_non_derivation_and_non_candidate_scope_rows_are_excluded(self):
        with tempfile.TemporaryDirectory() as td:
            relations = Path(td) / "relations.tsv.gz"
            write_relations(relations, [
                {"source_lemma": "root", "source_pos": "n", "target_lemma": "rooted",
                 "target_pos": "a", "relation_type": "pertainym",
                 "family_review_scope": "related_lexeme_evidence"},
                {"source_lemma": "root", "source_pos": "n", "target_lemma": "rooted",
                 "target_pos": "a", "relation_type": "derivation",
                 "family_review_scope": "other_sense_relation"},
            ])
            graph = {"edges": [{
                "edge_id": "morphy-3", "source_lemma": "root", "source_pos": "noun",
                "target_lemma": "rooted", "target_pos": "adjective",
                "relation_kind": "derivation",
            }]}
            result = build(graph, relations)
            self.assertEqual(result["stats"]["matched_morphynet_edges"], 0)
            self.assertEqual(result["stats"]["oewn_derivation_rows_outside_candidate_family_scope"], 1)


if __name__ == "__main__":
    unittest.main()
