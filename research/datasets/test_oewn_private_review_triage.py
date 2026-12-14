import unittest
from research.datasets.oewn_private_review_triage import build_triage, endpoint_kind, endpoint_pos

class PrivateReviewTriageTests(unittest.TestCase):
    def test_endpoint_classification(self):
        self.assertEqual(endpoint_kind({"record_type":"sense"}), "sense")
        self.assertEqual(endpoint_kind({"record_type":"synset"}), "synset")
        self.assertEqual(endpoint_kind({"record_type":"unresolved"}), "unresolved")
        self.assertEqual(endpoint_pos({"associated_synset":{"part_of_speech":"n"}}), "n")

    def test_aggregate_counts_only_and_pending(self):
        queue = {"review_rows":[
            {"relation_type":"exemplifies","change":"removed","graph_level":"sense",
             "source":{"record_type":"sense","part_of_speech":"n"},
             "target":{"record_type":"synset","part_of_speech":"n"},
             "affected_boku_terms":["masked"],"review_status":"needs_review"},
            {"relation_type":"hypernym","change":"added","graph_level":"synset",
             "source":{"record_type":"synset","part_of_speech":"v"},
             "target":{"record_type":"synset","part_of_speech":"v"},
             "affected_boku_terms":["masked","masked2"],"review_status":"needs_review"},
        ]}
        result = build_triage(queue)
        self.assertEqual(result["summary"]["total_rows"], 2)
        self.assertTrue(result["summary"]["all_rows_pending"])
        self.assertEqual(result["dimensions"]["by_relation"]["exemplifies"], 1)
        self.assertEqual(result["dimensions"]["by_relation_change"]["hypernym|added"], 1)
        self.assertEqual(result["coverage"]["affected_term_memberships"], 3)
        self.assertFalse(result["privacy"]["contains_lexical_forms"])
        self.assertFalse(result["privacy"]["contains_record_ids"])

    def test_non_pending_status_is_flagged(self):
        result = build_triage({"review_rows":[
            {"relation_type":"similar","change":"added","graph_level":"sense",
             "review_status":"accepted"}
        ]})
        self.assertFalse(result["summary"]["all_rows_pending"])
        self.assertEqual(result["data_quality_flags"]["non_pending_status"], 1)

if __name__ == "__main__":
    unittest.main()
