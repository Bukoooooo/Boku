import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_word_family_candidate_index import build


class WordFamilyCandidateIndexTests(unittest.TestCase):
    def test_index_preserves_pos_shared_membership_and_pending_status(self):
        graph = {
            "nodes": [
                {"node_id": "base#noun", "lemma": "base", "normalized_lemma": "base", "pos": "noun", "boku_status": "in_boku_vocabulary", "lexical_evidence": {}},
                {"node_id": "base#verb", "lemma": "base", "normalized_lemma": "base", "pos": "verb", "boku_status": "in_boku_vocabulary", "lexical_evidence": {}},
                {"node_id": "shared#noun", "lemma": "shared", "normalized_lemma": "shared", "pos": "noun", "boku_status": "source_attested_not_in_boku", "lexical_evidence": {"validation_status": "supported_by_both_sources"}},
                {"node_id": "orphan#noun", "lemma": "orphan", "normalized_lemma": "orphan", "pos": "noun", "boku_status": "source_attested_not_in_boku", "lexical_evidence": {}},
            ]
        }
        atlas = {
            "anchor_neighborhoods": [
                {"anchor_node_id": "base#noun", "candidate_member_node_ids": ["shared#noun"], "candidate_edge_ids": ["e1"], "cluster_id": "cluster:1:0"},
                {"anchor_node_id": "base#verb", "candidate_member_node_ids": ["shared#noun"], "candidate_edge_ids": ["e2"], "cluster_id": "cluster:1:0"},
            ],
            "source_root_neighborhoods": [],
            "uncovered_source_nodes": [{"node_id": "orphan#noun"}],
        }
        out = build(graph, atlas)
        self.assertEqual(out["lemma_index"]["base"], ["base#noun", "base#verb"])
        self.assertEqual(out["stats"]["lemmas_with_multiple_pos_nodes"], 1)
        self.assertEqual(len(out["node_index"]["shared#noun"]["candidate_neighborhood_ids"]), 2)
        self.assertIn("uncovered_cycle_or_directionality_candidate", out["node_index"]["orphan#noun"]["roles"])
        self.assertEqual(out["stats"]["approved_neighborhoods"], 0)
        self.assertTrue(all(not item["approved"] for item in out["neighborhoods"].values()))
        self.assertEqual(out["stats"]["candidate_edges_indexed"], 2)
        edge = out["candidate_edge_index"]["e1"]
        self.assertEqual(edge["source"]["lemma"], "base")
        self.assertEqual(edge["target"]["lemma"], "shared")
        self.assertEqual(edge["source_evidence"], {})
        self.assertFalse(edge["approved"])
        self.assertEqual(out["stats"]["approved_candidate_edges"], 0)


if __name__ == "__main__":
    unittest.main()
