import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_morphynet_oewn_review_queue import build

class MorphyNetOewnReviewQueueTests(unittest.TestCase):
    def test_complete_exported_graph_coverage_and_three_review_tiers(self):
        graph = {"edges": [
            {"edge_id":"e1","relation_kind":"derivation","source_lemma":"root","source_pos":"noun","source_pos_original":"noun","source_pos_resolution":"source_annotation","target_lemma":"rooted","target_pos":"adjective","target_pos_original":"adjective","target_pos_resolution":"source_annotation","approved":False,"source_evidence":{"rows":[1]},"validation":{"status":"lexically_supported_candidate","review_required":False,"review_reasons":[]}},
            {"edge_id":"e2","relation_kind":"derivation","source_lemma":"plain","source_pos":"noun","source_pos_original":"noun","source_pos_resolution":"source_annotation","target_lemma":"plainly","target_pos":"adverb","target_pos_original":"adverb","target_pos_resolution":"source_annotation","validation":{"status":"review_required","review_required":True,"review_reasons":["endpoint_pos_evidence_needs_review"]}},
            {"edge_id":"e3","relation_kind":"derivation","source_lemma":"unknown","source_pos":"unknown","source_pos_original":"unknown","source_pos_resolution":"no_pos_evidence","target_lemma":"thing","target_pos":"noun","target_pos_original":"noun","target_pos_resolution":"source_annotation"},
            {"edge_id":"semantic","relation_kind":"semantic","source_lemma":"x","source_pos":"noun","target_lemma":"y","target_pos":"noun"},
        ]}
        overlap = {"matches":[{"edge_id":"e1","source_lemma":"ROOT","source_pos":"noun","target_lemma":"rooted","target_pos":"adjective","oewn_derivation_records":[{"sense":"s1","target_resolved":"true"},{"sense":"s2","target_resolved":"true"}]}]}
        result = build(graph, overlap)
        self.assertEqual(len(result["records"]), 3)
        self.assertTrue(result["policy"]["complete_exported_graph_derivation_edge_coverage"])
        self.assertFalse(result["policy"]["complete_morphynet_source_dataset_coverage"])
        self.assertIn("Boku-anchored", result["policy"]["source_graph_scope"])
        self.assertEqual(result["stats"]["T1_exact_directed_oewn_corroboration"], 1)
        self.assertEqual(result["stats"]["T2_no_exact_oewn_pair_match"], 1)
        self.assertEqual(result["stats"]["T3_unresolved_lemma_or_pos"], 1)
        self.assertEqual(result["stats"]["oewn_records_attached"], 2)
        self.assertEqual(result["records"][0]["morphynet_validation_status"], "lexically_supported_candidate")
        self.assertEqual(result["records"][0]["pos_provenance_status"], "both_source_annotations")
        self.assertEqual(result["records"][0]["oewn_sense_resolution_status"], "all_target_senses_resolved")
        self.assertEqual(result["records"][0]["oewn_resolved_target_sense_record_count"], 2)
        self.assertEqual(result["records"][0]["oewn_unresolved_target_sense_record_count"], 0)
        self.assertFalse(result["records"][0]["morphynet_validation_review_required"])
        self.assertEqual(result["records"][1]["morphynet_validation_status"], "review_required")
        self.assertTrue(result["records"][1]["morphynet_validation_review_required"])
        self.assertEqual(result["records"][1]["morphynet_validation_review_reasons"], ["endpoint_pos_evidence_needs_review"])
        self.assertEqual(result["stats"]["morphynet_validation_status:lexically_supported_candidate"], 1)
        self.assertEqual(result["stats"]["morphynet_validation_status:review_required"], 1)
        self.assertFalse(result["records"][0]["production_approved"])
        self.assertEqual(result["records"][0]["human_decision"], "pending")

    def test_placeholder_graph_endpoint_is_t3_even_if_raw_pair_matches_oewn(self):
        graph = {
            "nodes": [
                {"node_id": "unresolved-source:e1", "placeholder": True, "boku_status": "not_a_lexical_item"},
                {"node_id": "target#noun", "lemma": "target", "pos": "noun", "placeholder": False,
                 "boku_status": "source_attested_not_in_boku"},
            ],
            "edges": [{
                "edge_id": "e1", "relation_kind": "derivation",
                "source_node_id": "unresolved-source:e1", "target_node_id": "target#noun",
                "source_lemma": "prefix", "source_pos": "noun",
                "target_lemma": "target", "target_pos": "noun",
            }],
        }
        overlap = {"matches": [{
            "edge_id": "e1", "source_lemma": "prefix", "source_pos": "noun",
            "target_lemma": "target", "target_pos": "noun",
            "oewn_derivation_records": [{"sense": "evidence-only"}],
        }]}
        result = build(graph, overlap)
        record = result["records"][0]
        self.assertEqual(record["cross_source_review_tier"], "T3_unresolved_lemma_or_pos")
        self.assertEqual(record["source_endpoint_resolution"], "placeholder_node")
        self.assertEqual(record["source_lemma"], "prefix")
        self.assertEqual(record["cross_source_match_status"], "exact_pair_record_present_but_endpoint_unresolved")
        self.assertEqual(record["oewn_derivation_record_count"], 1)
        self.assertEqual(result["stats"]["T1_exact_directed_oewn_corroboration"], 0)
        self.assertEqual(result["stats"]["T3_unresolved_lemma_or_pos"], 1)
        self.assertEqual(result["stats"]["edges_with_placeholder_endpoint"], 1)
        self.assertEqual(record["human_decision"], "pending")
        self.assertFalse(record["production_approved"])

    def test_member_pos_fallback_and_unresolved_oewn_target_are_not_overstated(self):
        graph = {"edges": [{
            "edge_id": "fallback", "relation_kind": "derivation",
            "source_lemma": "root", "source_pos": "noun",
            "source_pos_original": "unknown",
            "source_pos_resolution": "single_member_pos_fallback",
            "target_lemma": "rooted", "target_pos": "adjective",
            "target_pos_original": "adjective",
            "target_pos_resolution": "source_annotation",
        }]}
        overlap = {"matches": [{
            "edge_id": "fallback", "source_lemma": "root", "source_pos": "noun",
            "target_lemma": "rooted", "target_pos": "adjective",
            "oewn_derivation_records": [{"target_resolved": "false"}],
        }]}
        result = build(graph, overlap)
        record = result["records"][0]
        self.assertEqual(record["cross_source_review_tier"], "T1_exact_directed_oewn_corroboration")
        self.assertEqual(record["source_endpoint_resolution"], "single_member_pos_fallback")
        self.assertEqual(record["pos_provenance_status"], "member_pos_fallback_present")
        self.assertEqual(record["oewn_sense_resolution_status"], "unresolved_target_senses_only")
        self.assertEqual(record["oewn_resolved_target_sense_record_count"], 0)
        self.assertEqual(record["oewn_unresolved_target_sense_record_count"], 1)
        self.assertEqual(result["stats"]["edges_with_unresolved_oewn_targets_only"], 1)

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
