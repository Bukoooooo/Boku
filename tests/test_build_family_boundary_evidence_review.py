import gzip
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from build_family_boundary_evidence_review import build


def write_jsonl(path, records):
    with gzip.open(path, "wt", encoding="utf-8") as stream:
        for item in records:
            stream.write(json.dumps(item) + "\n")


class FamilyBoundaryEvidenceReviewTests(unittest.TestCase):
    def test_joins_t2_and_t3_without_approving_or_dropping_proposals(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            queue = tmp / "queue.jsonl.gz"
            near = tmp / "near.jsonl.gz"
            proposals = {
                "proposals": [
                    {
                        "edge_id": "t2",
                        "source": {"lemma": "root", "pos": "noun", "placeholder": False},
                        "target": {"lemma": "rooted", "pos": "adjective", "placeholder": False},
                        "triage": {"label": "near_base_variant_review"},
                        "oewn_2025_evidence": {
                            "source_endpoint": {"status": "attested_exact_pos"},
                            "target_endpoint": {"status": "attested_exact_pos"},
                        },
                        "human_decision": "pending", "approved": False,
                    },
                    {
                        "edge_id": "t3",
                        "source": {"lemma": None, "pos": None, "placeholder": True},
                        "target": {"lemma": "target", "pos": "noun", "placeholder": False},
                        "triage": {"label": "unresolved_endpoint_review"},
                        "oewn_2025_evidence": {
                            "source_endpoint": {"status": "unresolved_placeholder"},
                            "target_endpoint": {"status": "not_attested"},
                        },
                        "human_decision": "reviewer_requested_source_check", "approved": False,
                    },
                ]
            }
            write_jsonl(queue, [
                {"edge_id": "t2", "cross_source_review_tier": "T2_no_exact_oewn_pair_match",
                 "source_lemma": "root", "source_pos": "noun", "target_lemma": "rooted",
                 "target_pos": "adjective", "oewn_derivation_record_count": 0},
                {"edge_id": "t3", "cross_source_review_tier": "T3_unresolved_lemma_or_pos",
                 "source_lemma": None, "source_pos": None, "target_lemma": "target",
                 "target_pos": "noun", "oewn_derivation_record_count": 0},
            ])
            write_jsonl(near, [
                {"edge_id": "t2", "cross_source_review_tier": "T2_no_exact_oewn_pair_match",
                 "alternative_match_categories": ["no_directed_or_reverse_lemma_pair"],
                 "alternative_oewn_relation_record_count": 0},
            ])
            result = build(proposals, queue, near)
            self.assertEqual(result["stats"]["proposals"], 2)
            self.assertEqual(result["tier_counts"]["T2_no_exact_oewn_pair_match"], 1)
            self.assertEqual(result["tier_counts"]["T3_unresolved_lemma_or_pos"], 1)
            self.assertEqual(result["stats"]["proposals_with_both_endpoints_exact_pos_attested"], 1)
            self.assertEqual(result["stats"]["proposals_with_placeholder_endpoint"], 1)
            self.assertEqual(result["records"][0]["cross_source_boundary_evidence"]["near_match_categories"],
                             ["no_directed_or_reverse_lemma_pair"])
            self.assertEqual(result["records"][1]["cross_source_boundary_evidence"]["review_tier"],
                             "T3_unresolved_lemma_or_pos")
            self.assertEqual(result["records"][1]["human_decision"], "reviewer_requested_source_check")
            self.assertEqual(result["records"][0]["human_decision"], "pending")
            self.assertEqual(result["records"][1]["human_decision"], "reviewer_requested_source_check")
            self.assertTrue(all(not x["approved"] for x in result["records"]))
            self.assertEqual(result["stats"]["production_approvals"], 0)

    def test_rejects_missing_queue_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            queue, near = tmp / "q.gz", tmp / "n.gz"
            write_jsonl(queue, [])
            write_jsonl(near, [])
            with self.assertRaises(ValueError):
                build({"proposals": [{"edge_id": "missing"}]}, queue, near)

    def test_rejects_t2_without_near_match_audit_record(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            queue, near = tmp / "q.gz", tmp / "n.gz"
            write_jsonl(queue, [{"edge_id": "t2", "cross_source_review_tier": "T2_no_exact_oewn_pair_match"}])
            write_jsonl(near, [])
            with self.assertRaises(ValueError):
                build({"proposals": [{"edge_id": "t2"}]}, queue, near)


if __name__ == "__main__":
    unittest.main()
