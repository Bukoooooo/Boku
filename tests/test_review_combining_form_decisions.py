import unittest
from scripts.review_combining_form_decisions import validate_and_compile, render_report


class DecisionLedgerTests(unittest.TestCase):
    def setUp(self):
        self.queue = {"stats": {"selected_edge_records": 1}, "edges": [{
            "edge_id": "edge:1", "form": "auto",
            "source": {"lemma": "biography", "pos": "noun"},
            "target": {"lemma": "autobiography", "pos": "noun"},
            "source_rows": [42],
        }]}
        self.entry = {
            "edge_id": "edge:1", "form": "auto",
            "source": "biography", "target": "autobiography", "source_rows": [42],
            "preliminary_assessment": "likely_valid_combining_form_compound",
            "assessment_confidence": "medium",
            "assessment_rationale": "Gloss evidence supports self-biography.",
            "human_review_status": "pending", "human_decision": "pending",
            "human_reviewer": None, "human_review_date": None, "human_notes": "",
            "edge_approved": False, "production_approved": False,
        }
        self.ledger = {"entries": [self.entry]}

    def test_compiles_pending_record_without_approving(self):
        result = validate_and_compile(self.queue, self.ledger)
        self.assertEqual(result["stats"]["edge_records"], 1)
        self.assertEqual(result["stats"]["edge_approved_count"], 0)
        self.assertFalse(result["production_approved"])
        self.assertIn("not human decisions", render_report(result))

    def test_rejects_provenance_mismatch(self):
        self.entry["source_rows"] = [43]
        with self.assertRaises(ValueError):
            validate_and_compile(self.queue, self.ledger)

    def test_rejects_source_or_target_identity_mismatch(self):
        self.entry["source"] = "biographic"
        with self.assertRaises(ValueError):
            validate_and_compile(self.queue, self.ledger)

    def test_unrecorded_edges_default_to_pending(self):
        result = validate_and_compile(self.queue, {"entries": []})
        self.assertEqual(result["stats"]["preliminary_assessments"], {"pending": 1})
        self.assertEqual(result["stats"]["human_decisions"], {"pending": 1})

    def test_rejects_stale_edge_id(self):
        self.entry["edge_id"] = "edge:stale"
        with self.assertRaises(ValueError):
            validate_and_compile(self.queue, self.ledger)

    def test_rejects_approval_without_completed_review(self):
        self.entry["human_decision"] = "approve_as_direct_combining_form_formation"
        with self.assertRaises(ValueError):
            validate_and_compile(self.queue, self.ledger)

    def test_rejects_production_approval(self):
        self.entry["production_approved"] = True
        with self.assertRaises(ValueError):
            validate_and_compile(self.queue, self.ledger)


if __name__ == "__main__":
    unittest.main()
