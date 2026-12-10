import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from audit_morphynet_source_base_anomalies import build, render_report


def audit_record(edge_id, source, target, prefix, status="pos_enrichment_review",
                 decision="pending", approved=False, source_pos="U", target_pos="U",
                 production_approved=False):
    return {
        "edge_id": edge_id,
        "human_decision": decision,
        "approved": approved,
        "production_approved": production_approved,
        "source_rows": [{
            "source_row": 10,
            "status": status,
            "source_record": {
                "source_lemma": source,
                "target_lemma": target,
                "source_pos_code": source_pos,
                "target_pos_code": target_pos,
                "morpheme": prefix,
                "morpheme_type": "prefix",
                "raw_tsv_line": f"{source}\t{target}\t{source_pos}\t{target_pos}\t{prefix}\tprefix",
            },
        }],
    }


class MorphyNetSourceBaseAnomalyTests(unittest.TestCase):
    def test_detects_concatenated_source_lemma_and_candidate_base(self):
        result = build(
            {"records": [audit_record("edge-1", "criticismautocriticism",
                                      "autocriticism", "auto")]},
            {"criticism": {"noun"}},
        )
        self.assertEqual(result["stats"]["source_lemma_target_concatenation_count"], 1)
        record = result["records"][0]
        self.assertEqual(record["anomaly_type"], "source_lemma_target_concatenation")
        self.assertEqual(record["candidate_base"], "criticism")
        self.assertEqual(record["candidate_base_oewn_pos"], ["noun"])

    def test_detects_generic_prefix_placeholder_without_replacing_it(self):
        result = build(
            {"records": [audit_record("edge-1", "prefix", "unforget", "un",
                                      status="placeholder_endpoint_unresolved")]},
            {"forget": {"verb"}},
        )
        record = result["records"][0]
        self.assertEqual(record["anomaly_type"], "generic_prefix_placeholder")
        self.assertEqual(record["recorded_source_lemma"], "prefix")
        self.assertEqual(record["recorded_source_oewn_pos"], [])
        self.assertEqual(record["candidate_base"], "forget")
        self.assertEqual(result["stats"]["generic_prefix_placeholder_count"], 1)

    def test_keeps_unattested_candidate_as_review_not_rejection(self):
        result = build(
            {"records": [audit_record("edge-1", "prefix", "heterodont", "hetero")]},
            {},
        )
        self.assertEqual(result["stats"]["candidate_bases_not_attested_in_oewn"], 1)
        self.assertTrue(result["policy"]["absence_from_oewn_is_not_rejection_evidence"])

    def test_ignores_nonmatching_source_and_nonprefix_rows(self):
        mismatch = audit_record("edge-1", "wrongsource", "autocriticism", "auto")
        suffix = audit_record("edge-2", "criticismautocriticism", "autocriticism", "ism")
        result = build({"records": [mismatch, suffix]}, {"criticism": {"noun"}})
        self.assertEqual(result["stats"]["candidate_count"], 0)

    def test_preserves_existing_decisions_and_approvals(self):
        result = build(
            {"records": [audit_record("edge-1", "criticismautocriticism",
                                      "autocriticism", "auto",
                                      decision="reviewer_hold", approved=True,
                                      production_approved=True)]},
            {"criticism": {"noun"}},
        )
        record = result["records"][0]
        self.assertEqual(record["human_decision"], "reviewer_hold")
        self.assertTrue(record["approved"])
        self.assertTrue(record["production_approved"])
        self.assertEqual(result["stats"]["approved_proposals"], 1)
        self.assertEqual(result["stats"]["production_approvals"], 1)

    def test_rejects_duplicate_edge_ids(self):
        row = audit_record("same", "criticismautocriticism", "autocriticism", "auto")
        with self.assertRaises(ValueError):
            build({"records": [row, row]}, {"criticism": {"noun"}})

    def test_report_states_that_candidates_are_not_corrections(self):
        result = build(
            {"records": [audit_record("edge-1", "criticismautocriticism",
                                      "autocriticism", "auto")]},
            {"criticism": {"noun"}},
        )
        report = render_report(result)
        self.assertIn("not an automatic correction", report)
        self.assertIn("source_lemma_target_concatenation", report)


if __name__ == "__main__":
    unittest.main()
