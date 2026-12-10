import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_morphynet_oewn_review_queue import build

class MorphyNetOewnReviewQueueTests(unittest.TestCase):
    def test_complete_coverage_and_three_review_tiers(self):
        graph = {"edges": [
            {"edge_id":"e1","relation_kind":"derivation","source_lemma":"root","source_pos":"noun","target_lemma":"rooted","target_pos":"adjective","approved":False,"source_evidence":{"rows":[1]}},
            {"edge_id":"e2","relation_kind":"derivation","source_lemma":"plain","source_pos":"noun","target_lemma":"plainly","target_pos":"adverb"},
            {"edge_id":"e3","relation_kind":"derivation","source_lemma":"unknown","source_pos":"unknown","target_lemma":"thing","target_pos":"noun"},
            {"edge_id":"semantic","relation_kind":"semantic","source_lemma":"x","source_pos":"noun","target_lemma":"y","target_pos":"noun"},
        ]}
        overlap = {"matches":[{"edge_id":"e1","source_lemma":"ROOT","source_pos":"noun","target_lemma":"rooted","target_pos":"adjective","oewn_derivation_records":[{"sense":"s1"},{"sense":"s2"}]}]}
        result = build(graph, overlap)
        self.assertEqual(len(result["records"]), 3)
        self.assertEqual(result["stats"]["T1_exact_directed_oewn_corroboration"], 1)
        self.assertEqual(result["stats"]["T2_no_exact_oewn_pair_match"], 1)
        self.assertEqual(result["stats"]["T3_unresolved_lemma_or_pos"], 1)
        self.assertEqual(result["stats"]["oewn_records_attached"], 2)
        self.assertFalse(result["records"][0]["production_approved"])
        self.assertEqual(result["records"][0]["human_decision"], "pending")

    def test_pair_mismatch_is_rejected(self):
        graph = {"edges":[{"edge_id":"e1","relation_kind":"derivation","source_lemma":"root","source_pos":"noun","target_lemma":"rooted","target_pos":"adjective"}]}
        overlap = {"matches":[{"edge_id":"e1","source_lemma":"root","source_pos":"noun","target_lemma":"other","target_pos":"adjective"}]}
        with self.assertRaises(ValueError):
            build(graph, overlap)

    def test_stale_overlap_edge_is_rejected(self):
        graph = {"edges":[]}
        overlap = {"matches":[{"edge_id":"stale"}]}
        with self.assertRaises(ValueError):
            build(graph, overlap)

if __name__ == "__main__":
    unittest.main()
