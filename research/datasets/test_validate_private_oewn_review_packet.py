import unittest
from research.datasets.validate_private_oewn_review_packet import build_public_summary

class PrivateReviewValidationSummaryTests(unittest.TestCase):
    def test_public_summary_contains_aggregates_only(self):
        packet = {"review_items":[
            {"review_category":"new_derivation_candidate","review_decision":None,"review_status":"needs_review",
             "lemma":"secretword","source":{"record_id":"private-id"},"reviewer":"private-reviewer"},
            {"review_category":"relation_schema_exception","review_decision":"reject","review_status":"reviewed",
             "review_notes":"Not supported.","evidence_refs":["https://example.org"],"reviewer":"private-reviewer",
             "lemma":"anotherword","target":{"record_id":"private-id-2"}}
        ]}
        result = build_public_summary(packet)
        self.assertEqual(result["summary"]["total_items"], 2)
        self.assertEqual(result["summary"]["decisions"]["pending"], 1)
        self.assertEqual(result["summary"]["decisions"]["reject"], 1)
        self.assertTrue(result["privacy"]["contains_lexical_forms"] is False)
        self.assertTrue(result["privacy"]["contains_record_ids"] is False)
        self.assertNotIn("secretword", str(result))
        self.assertNotIn("private-id", str(result))
        self.assertNotIn("private-reviewer", str(result))

if __name__ == "__main__":
    unittest.main()
