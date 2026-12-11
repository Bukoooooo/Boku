import copy
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_boundary_proposal_interpretation_sidecar import build, read_research_notes


def fixture():
    proposal = {
        "schema_version": 2,
        "proposals": [{
            "edge_id": "edge-1",
            "source": {"lemma": "root", "display_lemma": "root", "placeholder": False},
            "target": {"lemma": "unrooted", "display_lemma": "unrooted", "placeholder": False},
            "relationship": {"source_pos": "noun", "target_pos": "adjective"},
            "provenance": {
                "dataset": "MorphyNet", "source_url": "https://example.test",
                "license": "CC BY-SA 3.0", "source_sha256": "abc",
                "source_rows": [12],
            },
            "human_decision": "pending", "approved": False,
        }],
    }
    audit = {"schema_version": 1, "records": [{
        "edge_id": "edge-1", "verification_status": "pos_enrichment_review",
        "component_priority": "P1", "source_rows": [{
            "source_row": 12, "source_record": {
                "source_lemma": "root", "source_pos": "noun",
                "target_lemma": "unrooted", "target_pos": "unknown",
                "raw_tsv_line": "root\tunrooted\tN\tU\tun\tprefix"
            }
        }],
        "human_decision": "pending", "approved": False,
    }]}
    shape = {"schema_version": 2, "records": [{
        "edge_id": "edge-1", "triage_label": "near_base_variant_review",
        "shape_category": "surface_alignment_only",
        "rationale": "String alignment only.",
        "human_decision": "pending", "approved": False,
    }]}
    return proposal, audit, shape


class InterpretationSidecarTests(unittest.TestCase):
    def test_outputs_are_read_only_and_do_not_copy_decision_fields(self):
        proposal, audit, shape = fixture()
        before = copy.deepcopy((proposal, audit, shape))
        result = build(proposal, audit, shape)
        self.assertEqual((proposal, audit, shape), before)
        self.assertEqual(result["stats"]["proposal_count"], 1)
        self.assertEqual(result["stats"]["human_adjudications_created"], 0)
        self.assertEqual(result["stats"]["production_edges_created"], 0)
        self.assertEqual(result["records"][0]["research_interpretation"]["primary_class"], "UNRESOLVED")
        self.assertEqual(result["records"][0]["research_interpretation"]["evidence_level"], "E0_UNRESOLVED")
        self.assertEqual(result["records"][0]["research_interpretation"]["candidate_classes_for_human_review"], ["DIRECT_AFFIXATION"])
        serialized = str(result)
        for forbidden in ('"human_decision"', '"approved"', '"rejected"', '"production_approved"'):
            self.assertNotIn(forbidden, serialized)

    def test_placeholder_and_unresolved_source_rows_route_as_source_anomaly(self):
        proposal, audit, shape = fixture()
        proposal["proposals"][0]["source"] = {
            "lemma": None, "display_lemma": "[unresolved source]", "placeholder": True
        }
        audit["records"][0]["verification_status"] = "placeholder_endpoint_unresolved"
        result = build(proposal, audit, shape)
        record = result["records"][0]
        self.assertEqual(record["research_interpretation"]["primary_class"], "SOURCE_ANOMALY")
        self.assertEqual(record["research_interpretation"]["candidate_classes_for_human_review"], ["SOURCE_ANOMALY"])

    def test_all_three_inputs_must_cover_same_unique_edge_ids(self):
        proposal, audit, shape = fixture()
        shape["records"][0]["edge_id"] = "different"
        with self.assertRaises(ValueError):
            build(proposal, audit, shape)
        audit["records"].append(copy.deepcopy(audit["records"][0]))
        with self.assertRaises(ValueError):
            build(proposal, audit, shape)

    def test_research_notes_link_by_exact_pair_and_keep_links_unverified(self):
        proposal, audit, shape = fixture()
        with TemporaryDirectory() as tmp:
            note = Path(tmp) / "P2_INDEPENDENT_ETYMOLOGY_SPOT_CHECK.md"
            note.write_text(
                "| root#noun → unrooted#adjective | [Etymology](https://example.test/word) confirms a formation. | Direct formation. |\n",
                encoding="utf-8",
            )
            notes = read_research_notes([note])
            result = build(proposal, audit, shape, notes)
        record = result["records"][0]
        self.assertEqual(len(record["research_note_links"]), 1)
        self.assertEqual(record["research_note_links"][0]["source_links_as_recorded"][0]["url"], "https://example.test/word")
        self.assertFalse(record["research_note_links"][0]["source_links_independently_verified"])
        self.assertEqual(result["stats"]["proposals_with_linked_research_notes"], 1)

    def test_unknown_raw_source_pos_note_links_using_review_overlay_pos(self):
        proposal, audit, shape = fixture()
        proposal["proposals"][0]["edge_id"] = "edge-could-chud"
        proposal["proposals"][0]["source"]["lemma"] = "could"
        proposal["proposals"][0]["target"]["lemma"] = "chud"
        proposal["proposals"][0]["relationship"] = {
            "source_pos": "verb", "target_pos": "verb"
        }
        audit["records"][0]["edge_id"] = "edge-could-chud"
        audit["records"][0]["source_rows"][0]["source_record"] = {
            "source_lemma": "could", "source_pos": "verb",
            "target_lemma": "chud", "target_pos": "unknown",
            "raw_tsv_line": "could\tchud\tV\tU\tch\tprefix",
        }
        shape["records"][0]["edge_id"] = "edge-could-chud"
        with TemporaryDirectory() as tmp:
            note = Path(tmp) / "UNLINKED_BOUNDARY_PROPOSAL_REVIEW.md"
            note.write_text(
                "| could#verb → chud#verb | [Dictionary](https://example.test/chud) records the dialectal contraction. | Not direct derivation. |\n",
                encoding="utf-8",
            )
            result = build(proposal, audit, shape, read_research_notes([note]))
        self.assertEqual(result["stats"]["proposals_with_linked_research_notes"], 1)
        self.assertEqual(result["records"][0]["research_note_links"][0]["recorded_pair"],
                         "could#verb → chud#unknown")
        self.assertEqual(result["records"][0]["endpoints"]["target_pos_as_proposed"], "verb")
        self.assertEqual(result["records"][0]["source_snapshot"]["audit_source_rows"][0]["source_record"]["target_pos"], "unknown")

    def test_source_row_snapshot_is_retained_verbatim(self):
        proposal, audit, shape = fixture()
        result = build(proposal, audit, shape)
        self.assertEqual(
            result["records"][0]["source_snapshot"]["audit_source_rows"][0]["source_record"]["raw_tsv_line"],
            "root\tunrooted\tN\tU\tun\tprefix",
        )


if __name__ == "__main__":
    unittest.main()
