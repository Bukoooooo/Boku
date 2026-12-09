import copy
import gzip
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_compact_word_family_index import compact, validate_compact


class CompactWordFamilyIndexTests(unittest.TestCase):
    def test_compact_index_preserves_pos_provenance_and_decisions(self):
        index = {
            "policy": {"no_edges_or_families_are_approved": True},
            "stats": {"candidate_edges_indexed": 1},
            "node_index": {
                "root#noun": {"node_id": "root#noun", "lemma": "root", "normalized_lemma": "root", "pos": "noun",
                              "boku_status": "in_boku_vocabulary", "candidate_neighborhood_ids": ["boku_anchor:root#noun"]},
                "root#verb": {"node_id": "root#verb", "lemma": "root", "normalized_lemma": "root", "pos": "verb",
                              "boku_status": "in_boku_vocabulary", "candidate_neighborhood_ids": ["boku_anchor:root#verb"]},
                "root#unknown": {"node_id": "root#unknown", "lemma": "root", "normalized_lemma": "root", "pos": "unknown",
                                 "candidate_pos": ["noun", "verb"], "placeholder": True, "placeholder_reason": "ambiguous_pos",
                                 "boku_status": "in_boku_vocabulary", "candidate_neighborhood_ids": []},
            },
            "lemma_index": {"root": ["root#noun", "root#verb"]},
            "multi_pos_lemmas": {"root": ["root#noun", "root#verb"]},
            "shared_nodes": [{"node_id": "shared#noun", "lemma": "shared", "pos": "noun", "candidate_neighborhood_ids": ["boku_anchor:root#noun", "boku_anchor:root#verb"]}],
            "neighborhoods": {
                "boku_anchor:root#noun": {"neighborhood_id": "boku_anchor:root#noun", "neighborhood_type": "boku_anchor",
                                          "start_node_id": "root#noun", "cluster_id": "cluster:1:0",
                                          "candidate_member_count": 1, "candidate_edge_ids": ["e1"],
                                          "reachable_other_boku_anchor_node_ids": [], "review_reason_counts": {},
                                          "human_decision": "pending", "approved": False},
                "boku_anchor:root#verb": {"neighborhood_id": "boku_anchor:root#verb", "neighborhood_type": "boku_anchor",
                                          "start_node_id": "root#verb", "cluster_id": "cluster:1:0",
                                          "candidate_member_count": 0, "candidate_edge_ids": [],
                                          "reachable_other_boku_anchor_node_ids": [], "review_reason_counts": {},
                                          "human_decision": "pending", "approved": False}
            },
            "candidate_edge_index": {
                "e1": {
                    "edge_id": "e1", "present_in_graph": True, "source_node_id": "root#noun", "target_node_id": "rooted#noun",
                    "source": {"lemma": "root", "pos": "noun", "boku_status": "in_boku_vocabulary", "lexical_validation_status": "existing_boku_entry"},
                    "target": {"lemma": "rooted", "pos": "noun", "boku_status": "source_attested_not_in_boku", "lexical_validation_status": "supported_by_both_sources"},
                    "relationship": {"relation_kind": "derivation", "morpheme_type": "suffix", "morpheme": "ed",
                                     "source_pos": "noun", "target_pos": "noun",
                                     "source_pos_original": "noun", "target_pos_original": "noun",
                                     "source_pos_resolution": "source_annotation", "target_pos_resolution": "source_annotation",
                                     "partition_status": "connected", "source_component_index": 1,
                                     "source_cluster_index": 0, "target_cluster_index": 0},
                    "source_evidence": {"dataset": "MorphyNet", "source_url": "https://example.test/data",
                                        "license": "CC BY-SA 3.0", "source_sha256": "abc", "source_rows": [12, 13]},
                    "validation": {"status": "review_required", "review_required": True, "review_reasons": ["needs_review"], "extra_audit_field": {"source_pos_conflict": True}},
                    "reviewed_morpheme_classification": None, "human_decision": "pending", "approved": False,
                }
            },
            "boku_anchors_without_neighborhood": [],
            "ambiguous_pos_boku_placeholder_node_ids": ["root#unknown"],
            "uncovered_source_node_ids": [],
        }
        out = compact(index)
        self.assertEqual(out["lemma_index"]["root"], ["root#noun", "root#verb"])
        self.assertEqual(out["shared_nodes"][0]["node_id"], "shared#noun")
        self.assertEqual(out["ambiguous_pos_boku_placeholder_node_ids"], ["root#unknown"])
        self.assertEqual(out["nodes"][0][out["node_fields"].index("pos")], "noun")
        edge = out["edges"][0]
        values = dict(zip(out["edge_fields"], edge))
        self.assertEqual(values["source_rows"], [12, 13])
        self.assertEqual(values["validation_review_reasons"], ["needs_review"])
        self.assertEqual(values["validation"]["extra_audit_field"], {"source_pos_conflict": True})
        self.assertEqual(values["relationship_source_pos"], "noun")
        self.assertEqual(values["source_pos_original"], "noun")
        source = out["source_registry"][values["source_registry_id"]]
        self.assertEqual(source["license"], "CC BY-SA 3.0")
        self.assertEqual(values["human_decision"], "pending")
        self.assertEqual(values["approved"], False)
        self.assertFalse(values["approved"])
        integrity = validate_compact(out)
        self.assertEqual(out["schema_version"], 3)
        self.assertEqual(integrity["status"], "passed")
        self.assertEqual(integrity["edge_references_resolved"], 1)
        raw = json.dumps(out, separators=(",", ":")).encode("utf-8")
        self.assertEqual(json.loads(gzip.decompress(gzip.compress(raw))), out)

    def test_compact_validation_rejects_missing_edge_references(self):
        index = {
            "node_index": {},
            "lemma_index": {},
            "multi_pos_lemmas": {},
            "neighborhoods": {
                "n": {"neighborhood_id": "n", "neighborhood_type": "boku_anchor", "start_node_id": "root#noun",
                      "cluster_id": "cluster:1:0", "candidate_member_count": 0, "candidate_edge_ids": ["missing"],
                      "reachable_other_boku_anchor_node_ids": [], "review_reason_counts": {},
                      "human_decision": "pending", "approved": False}
            },
            "candidate_edge_index": {},
            "boku_anchors_without_neighborhood": [],
            "uncovered_source_node_ids": [],
        }
        compact_index = compact(index)
        with self.assertRaisesRegex(ValueError, "references do not match"):
            validate_compact(compact_index)


if __name__ == "__main__":
    unittest.main()
