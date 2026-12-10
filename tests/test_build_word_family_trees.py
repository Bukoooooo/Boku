import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_word_family_trees import build


def fixture():
    nodes = [
        {"node_id": "root#noun", "lemma": "root", "pos": "noun", "placeholder": False},
        {"node_id": "branch#noun", "lemma": "branch", "pos": "noun", "placeholder": False},
        {"node_id": "leaf#noun", "lemma": "leaf", "pos": "noun", "placeholder": False},
        {"node_id": "side#noun", "lemma": "side", "pos": "noun", "placeholder": False},
    ]
    edges = [
        {"edge_id": "e1", "source_node_id": "root#noun", "target_node_id": "branch#noun",
         "relation_kind": "derivation", "morpheme_type": "suffix", "source_pos": "noun", "target_pos": "noun", "source_evidence": {"dataset": "test", "source_url": "https://example.test/source", "license": "CC0", "source_rows": [1]}},
        {"edge_id": "e2", "source_node_id": "branch#noun", "target_node_id": "leaf#noun",
         "relation_kind": "derivation", "morpheme_type": "suffix", "source_pos": "noun", "target_pos": "noun", "source_evidence": {"dataset": "test", "source_url": "https://example.test/source", "license": "CC0", "source_rows": [1]}},
        {"edge_id": "e3", "source_node_id": "root#noun", "target_node_id": "leaf#noun",
         "relation_kind": "derivation", "morpheme_type": "prefix", "source_pos": "noun", "target_pos": "noun", "source_evidence": {"dataset": "test", "source_url": "https://example.test/source", "license": "CC0", "source_rows": [1]}},
        {"edge_id": "e4", "source_node_id": "root#noun", "target_node_id": "side#noun",
         "relation_kind": "derivation", "morpheme_type": "prefix", "source_pos": "noun", "target_pos": "noun", "source_evidence": {"dataset": "test", "source_url": "https://example.test/source", "license": "CC0", "source_rows": [1]}},
    ]
    family = {
        "family_id": "root-family", "display_name": "root",
        "boundary_status": "approved", "approved": True,
        "family_membership_basis": "derivational_network",
        "anchor_node_ids": ["root#noun"],
        "member_node_ids": ["root#noun", "branch#noun", "leaf#noun"],
        "accepted_edge_ids": ["e1", "e2", "e3"],
    }
    return {"nodes": nodes, "edges": edges}, {"families": [family]}


class DirectedWordFamilyTreeTests(unittest.TestCase):
    def test_blocks_edges_with_incomplete_source_provenance(self):
        graph, ledger = fixture()
        graph["edges"][0]["source_evidence"] = {"dataset": "test", "source_rows": [1]}
        result = build(graph, ledger)
        self.assertEqual(result["stats"]["approved_families_emitted"], 0)
        self.assertIn("incomplete_edge_source_evidence:e1", result["blocked_families"][0]["errors"])

    def test_blocks_edge_node_pos_mismatch(self):
        graph, ledger = fixture()
        graph["edges"][0]["target_pos"] = "verb"
        result = build(graph, ledger)
        self.assertEqual(result["stats"]["approved_families_emitted"], 0)
        self.assertIn("edge_node_pos_mismatch:e1", result["blocked_families"][0]["errors"])

    def test_blocks_unsupported_relation_kinds(self):
        graph, ledger = fixture()
        graph["edges"][0]["relation_kind"] = "similar_spelling"
        result = build(graph, ledger)
        self.assertEqual(result["stats"]["approved_families_emitted"], 0)
        self.assertIn("unsupported_relation_kind:e1", result["blocked_families"][0]["errors"])

    def test_empty_ledger_emits_no_families(self):
        graph, _ = fixture()
        result = build(graph, {"families": []})
        self.assertEqual(result["stats"]["approved_families_emitted"], 0)

    def test_emits_only_approved_members_and_edges(self):
        graph, ledger = fixture()
        result = build(graph, ledger)
        self.assertEqual(result["stats"]["approved_families_emitted"], 1)
        family = result["families"][0]
        self.assertEqual(family["member_node_ids"], ["branch#noun", "leaf#noun", "root#noun"])
        self.assertEqual({edge["edge_id"] for edge in family["accepted_edges"]}, {"e1", "e2", "e3"})
        self.assertNotIn("e4", {edge["edge_id"] for edge in family["accepted_edges"]})

    def test_preserves_multiple_parent_paths(self):
        graph, ledger = fixture()
        result = build(graph, ledger)
        self.assertEqual(result["families"][0]["alternate_parent_node_ids"], ["leaf#noun"])
        self.assertEqual(set(result["families"][0]["outgoing_edge_ids_by_node"]["root#noun"]), {"e1", "e3"})

    def test_blocks_disconnected_member_even_when_boundary_is_approved(self):
        graph, ledger = fixture()
        ledger["families"][0]["member_node_ids"].append("side#noun")
        result = build(graph, ledger)
        self.assertEqual(result["stats"]["approved_families_emitted"], 0)
        self.assertTrue(any(error.startswith("unreachable_family_members:side#noun")
                            for error in result["blocked_families"][0]["errors"]))

    def test_blocks_cycles_without_deleting_edges(self):
        graph, ledger = fixture()
        graph["edges"].append({
            "edge_id": "cycle", "source_node_id": "leaf#noun", "target_node_id": "root#noun",
            "relation_kind": "derivation", "morpheme_type": "suffix", "source_pos": "noun", "target_pos": "noun",
            "source_evidence": {"dataset": "test", "source_url": "https://example.test/source", "license": "CC0", "source_rows": [1]},
        })
        ledger["families"][0]["accepted_edge_ids"].append("cycle")
        result = build(graph, ledger)
        self.assertEqual(result["stats"]["approved_families_emitted"], 0)
        self.assertTrue(any(error.startswith("cycle_detected:") for error in result["blocked_families"][0]["errors"]))
        self.assertEqual(len(graph["edges"]), 5)

    def test_excludes_inflectional_edges(self):
        graph, ledger = fixture()
        graph["edges"][0]["relation_kind"] = "inflection"
        result = build(graph, ledger)
        self.assertEqual(result["stats"]["approved_families_emitted"], 0)
        self.assertIn("inflection_edge_excluded:e1", result["blocked_families"][0]["errors"])

    def test_shared_etymological_base_allows_multiple_anchors_but_requires_evidence(self):
        graph, ledger = fixture()
        family = ledger["families"][0]
        family["family_membership_basis"] = "shared_etymological_base"
        family["anchor_node_ids"] = ["root#noun", "branch#noun"]
        family["etymological_base"] = {
            "form": "example", "language": "Latin",
            "source_evidence": [{"url": "https://example.test/source", "claim": "supports shared root"}],
        }
        result = build(graph, ledger)
        self.assertEqual(result["stats"]["approved_families_emitted"], 1)
        family["etymological_base"]["source_evidence"] = []
        result = build(graph, ledger)
        self.assertEqual(result["stats"]["approved_families_emitted"], 0)
        self.assertIn("missing_etymological_source_evidence", result["blocked_families"][0]["errors"])

    def test_blocks_placeholder_members(self):
        graph, ledger = fixture()
        graph["nodes"][1]["placeholder"] = True
        result = build(graph, ledger)
        self.assertEqual(result["stats"]["approved_families_emitted"], 0)
        self.assertIn("placeholder_member_not_eligible", result["blocked_families"][0]["errors"])

    def test_blocks_duplicate_member_and_anchor_ids(self):
        graph, ledger = fixture()
        ledger["families"][0]["member_node_ids"].append("root#noun")
        ledger["families"][0]["anchor_node_ids"].append("root#noun")
        result = build(graph, ledger)
        errors = result["blocked_families"][0]["errors"]
        self.assertIn("duplicate_member_node_id", errors)
        self.assertIn("duplicate_anchor_node_id", errors)


if __name__ == "__main__":
    unittest.main()
