import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_boundary_relationship_shape_diagnostics import build, classify


def edge(edge_id, source, target, morpheme="un", source_pos="noun",
         target_pos="adjective", triage_category="prefix_plus_exact_base",
         reasons=None, source_placeholder=False, target_placeholder=False,
         priority="P1_both_endpoints_exact_pos_attested", decision="pending",
         approved=False):
    return {
        "edge_id": edge_id,
        "source": {"lemma": source, "pos": source_pos, "placeholder": source_placeholder},
        "target": {"lemma": target, "pos": target_pos, "placeholder": target_placeholder},
        "relationship": {"morpheme": morpheme, "source_pos": source_pos, "target_pos": target_pos},
        "provenance": {"source_rows": [12]},
        "validation": {"review_reasons": reasons or []},
        "triage": {"label": "near_base_variant_review",
                   "shape_triage": {"category": triage_category},
                   "validation_review_reasons": []},
        "component_review_priority": priority,
        "human_decision": decision,
        "approved": approved,
        "production_approved": False,
    }


class BoundaryRelationshipShapeDiagnosticsTests(unittest.TestCase):
    def test_labels_parallel_layered_technical_and_unresolved_shapes(self):
        records = [
            edge("parallel", "inflate", "deflate", "de"),
            edge("layered", "capsule", "encapsulation", "en"),
            edge("technical", "enzyme", "lysozyme", "lyso"),
            edge("placeholder", None, "target", source_placeholder=True),
            edge("pos", "twain", "between", "be", source_pos="adjective",
                 target_pos="noun", reasons=["edge_pos_not_supported_by_wordnet"]),
            edge("pos-review", "gather", "together", "to", source_pos="verb",
                 target_pos="adverb", reasons=["endpoint_pos_evidence_needs_review"]),
        ]
        result = build({"edge_records": records})
        by_id = {item["edge_id"]: item["shape_category"] for item in result["records"]}
        self.assertEqual(by_id["parallel"], "possible_parallel_or_analogical_formation")
        self.assertEqual(by_id["layered"], "possible_layered_derivation")
        self.assertEqual(by_id["technical"], "technical_combining_form_candidate")
        self.assertEqual(by_id["placeholder"], "unresolved_placeholder_endpoint")
        self.assertEqual(by_id["pos"], "pos_evidence_not_supported_by_wordnet")
        self.assertEqual(by_id["pos-review"], "pos_evidence_needs_review")

    def test_placeholder_rationale_allows_lexical_lemma_with_missing_pos_node(self):
        result = classify(edge("missing-pos-node", "till", "until", "un",
                               target_pos="unknown", target_placeholder=True))
        self.assertEqual(result["shape_category"], "unresolved_placeholder_endpoint")
        self.assertIn("POS-specific node", result["rationale"])

    def test_curated_pair_categories_do_not_overlap(self):
        from build_boundary_relationship_shape_diagnostics import (
            COMPOUND_OR_LEXICALIZED_PAIRS, PARALLEL_FORMATION_PAIRS,
        )
        self.assertFalse(PARALLEL_FORMATION_PAIRS & COMPOUND_OR_LEXICALIZED_PAIRS)
        transport = classify(edge("transportation-teleportation", "transportation",
                                   "teleportation", "tele"))
        multiversity = classify(edge("university-multiversity", "university",
                                     "multiversity", "multi"))
        self.assertEqual(transport["shape_category"],
                         "compound_or_lexicalized_form_candidate")
        self.assertEqual(multiversity["shape_category"],
                         "compound_or_lexicalized_form_candidate")

    def test_schema_version_tracks_category_semantics(self):
        result = build({"edge_records": [edge("one", "root", "unrooted")]})
        self.assertEqual(result["schema_version"], 2)

    def test_surface_alignment_is_explicitly_not_proof(self):
        result = classify(edge("surface", "happy", "unhappy"))
        self.assertEqual(result["shape_category"], "surface_alignment_only")
        self.assertIn("not morphological proof", result["rationale"])

    def test_preserves_decisions_and_never_approves(self):
        original = {
            "edge_records": [
                edge("pending", "root", "unrooted", decision="reviewer_hold"),
                edge("accepted", "root", "rooted", decision="accepted_for_research",
                     approved=True),
            ]
        }
        before = copy.deepcopy(original)
        result = build(original)
        self.assertEqual(original, before)
        output = {item["edge_id"]: item for item in result["records"]}
        self.assertEqual(output["pending"]["human_decision"], "reviewer_hold")
        self.assertEqual(output["accepted"]["human_decision"], "accepted_for_research")
        self.assertTrue(output["accepted"]["approved"])
        self.assertEqual(result["stats"]["approved_proposals"], 1)
        self.assertEqual(result["stats"]["production_approvals"], 0)

    def test_rejects_duplicate_or_missing_edge_ids(self):
        with self.assertRaises(ValueError):
            build({"edge_records": [edge("same", "a", "b"), edge("same", "c", "d")]})
        with self.assertRaises(ValueError):
            build({"edge_records": [{"source": {}, "target": {}}]})


if __name__ == "__main__":
    unittest.main()
