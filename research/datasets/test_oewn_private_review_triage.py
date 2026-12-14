import unittest
import json
from research.datasets.oewn_private_review_triage import build_triage, endpoint_kind, endpoint_pos, compare_exemplifies_target_synsets, audit_inverse_pair_consistency, audit_derivation_against_curated_families, audit_relation_schema_consistency, build_priority_review_packet, validate_review_decisions, serialize_json_payload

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

    def test_exemplifies_migration_compares_old_sense_synset_to_new_synset(self):
        rows = [
            {"relation_type":"exemplifies","graph_level":"sense","change":"removed",
             "source":{"record_id":"source-1"},
             "target":{"record_type":"sense","associated_synset":{"record_id":"synset-A"}}},
            {"relation_type":"exemplifies","graph_level":"sense","change":"added",
             "source":{"record_id":"source-1"},
             "target":{"record_type":"synset","record_id":"synset-A"}},
            {"relation_type":"exemplifies","graph_level":"sense","change":"removed",
             "source":{"record_id":"source-2"},
             "target":{"record_type":"sense","associated_synset":{"record_id":"synset-B"}}},
            {"relation_type":"exemplifies","graph_level":"sense","change":"added",
             "source":{"record_id":"source-2"},
             "target":{"record_type":"synset","record_id":"synset-C"}},
        ]
        result = compare_exemplifies_target_synsets(rows)
        self.assertEqual(result["source_senses_with_old_and_new_targets"], 2)
        self.assertEqual(result["identical_target_synset_sets"], 1)
        self.assertEqual(result["disjoint_target_synset_sets"], 1)

    def test_inverse_pair_audit_deduplicates_hypernym_and_hyponym(self):
        rows = [
            {"relation_type":"hypernym","change":"added","source":{"record_id":"child"},"target":{"record_id":"parent"}},
            {"relation_type":"hyponym","change":"added","source":{"record_id":"parent"},"target":{"record_id":"child"}},
            {"relation_type":"hypernym","change":"removed","source":{"record_id":"child2"},"target":{"record_id":"parent2"}},
        ]
        result = audit_inverse_pair_consistency(rows)["hypernym_hyponym"]
        self.assertEqual(result["added|unique_semantic_pairs"], 1)
        self.assertEqual(result["added|both_inverse_directions_present"], 1)
        self.assertEqual(result["removed|unique_semantic_pairs"], 1)
        self.assertEqual(result["removed|one_direction_only"], 1)

    def test_symmetric_relation_audit_deduplicates_reverse_edges(self):
        rows = [
            {"relation_type":"similar","change":"removed","source":{"record_id":"a"},"target":{"record_id":"b"}},
            {"relation_type":"similar","change":"removed","source":{"record_id":"b"},"target":{"record_id":"a"}},
            {"relation_type":"similar","change":"added","source":{"record_id":"c"},"target":{"record_id":"d"}},
        ]
        result = audit_inverse_pair_consistency(rows)["symmetric_relations"]
        self.assertEqual(result["similar|removed|unique_pairs"], 1)
        self.assertEqual(result["similar|removed|both_directions_present"], 1)
        self.assertEqual(result["similar|added|unique_pairs"], 1)
        self.assertEqual(result["similar|added|both_directions_present"], 0)

    def test_derivation_crosscheck_matches_curated_family(self):
        rows = [{
            "relation_type":"derivation","change":"removed",
            "source":{"record_id":"sense-a","associated_synset":{"members":["create"]}},
            "target":{"record_id":"sense-b","associated_synset":{"members":["creation"]}},
            "affected_boku_terms":["create"]
        },{
            "relation_type":"derivation","change":"removed",
            "source":{"record_id":"sense-b","associated_synset":{"members":["creation"]}},
            "target":{"record_id":"sense-a","associated_synset":{"members":["create"]}},
            "affected_boku_terms":["create"]
        }]
        families = {"groups":[{"base":"create","words":["create","creation","creative"]}]}
        result = audit_derivation_against_curated_families(rows, families)
        self.assertEqual(result["counts"]["unique_derivation_pairs"], 1)
        self.assertEqual(result["counts"]["pairs_matching_existing_curated_family"], 1)

    def test_relation_schema_audit_flags_unusual_pos_without_calling_it_invalid(self):
        rows = [
            {"relation_type":"similar","graph_level":"synset","source":{"record_type":"synset","part_of_speech":"v"},"target":{"record_type":"synset","part_of_speech":"v"}},
            {"relation_type":"hypernym","graph_level":"synset","source":{"record_type":"synset","part_of_speech":"n"},"target":{"record_type":"synset","part_of_speech":"n"}},
        ]
        result = audit_relation_schema_consistency(rows)
        self.assertEqual(result["review_flags"]["similar|unexpected_pos_pair|v->v"], 1)
        self.assertEqual(result["review_flags"], {"similar|unexpected_pos_pair|v->v": 1})
        self.assertIn("not declared invalid", result["note"])
    def test_priority_packet_selects_only_review_leads_and_keeps_decisions_blank(self):
        rows = [
            {"relation_type":"derivation","change":"added","graph_level":"sense",
             "source":{"record_type":"sense","record_id":"s1","part_of_speech":"v","associated_synset":{"members":["create"]}},
             "target":{"record_type":"sense","record_id":"s2","part_of_speech":"n","associated_synset":{"members":["creation"]}},
             "affected_boku_terms":["create"],"review_status":"needs_review"},
            {"relation_type":"similar","change":"added","graph_level":"synset",
             "source":{"record_type":"synset","record_id":"s3","part_of_speech":"v"},
             "target":{"record_type":"synset","record_id":"s4","part_of_speech":"v"},
             "affected_boku_terms":["run"],"review_status":"needs_review"},
            {"relation_type":"hypernym","change":"added","graph_level":"synset",
             "source":{"record_type":"synset","record_id":"s5","part_of_speech":"n"},
             "target":{"record_type":"synset","record_id":"s6","part_of_speech":"n"},
             "affected_boku_terms":["animal"],"review_status":"needs_review"},
        ]
        packet = build_priority_review_packet(rows, {"groups":[]})
        self.assertEqual(packet["summary"]["total_items"], 2)
        self.assertEqual(packet["summary"]["by_category"]["new_derivation_candidate"], 1)
        self.assertEqual(packet["summary"]["by_category"]["relation_schema_exception"], 1)
        self.assertTrue(packet["summary"]["all_pending"])
        self.assertTrue(all(x["review_decision"] is None for x in packet["review_items"]))
    def test_review_decision_validator_requires_evidence_for_acceptance(self):
        blank = {"review_items":[{"review_decision":None,"review_status":"needs_review"}]}
        self.assertTrue(validate_review_decisions(blank)["valid"])
        incomplete = {"review_items":[{"review_decision":"accept","review_notes":"Seems related.","evidence_refs":[],"reviewer":"reviewer","reviewed_at":"2026-12-14"}]}
        result = validate_review_decisions(incomplete)
        self.assertFalse(result["valid"])
        self.assertIn("accept_requires_evidence_refs", [x["issue"] for x in result["issues"]])
        complete = {"review_items":[{"review_decision":"accept","review_notes":"Direct derivation supported by source evidence.","evidence_refs":["https://example.org/source"],"reviewer":"reviewer","reviewed_at":"2026-12-14"}]}
        self.assertTrue(validate_review_decisions(complete)["valid"])
    def test_priority_packet_serialization_is_valid_json(self):
        packet = {"review_items":[{"review_decision":None,"review_status":"needs_review"}]}
        encoded = serialize_json_payload(packet)
        self.assertEqual(json.loads(encoded.decode("utf-8")), packet)
    def test_non_pending_status_is_flagged(self):
        result = build_triage({"review_rows":[
            {"relation_type":"similar","change":"added","graph_level":"sense",
             "review_status":"accepted"}
        ]})
        self.assertFalse(result["summary"]["all_rows_pending"])
        self.assertEqual(result["data_quality_flags"]["non_pending_status"], 1)

if __name__ == "__main__":
    unittest.main()
