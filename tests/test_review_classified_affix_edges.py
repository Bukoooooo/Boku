import unittest

from scripts.review_classified_affix_edges import collect_records


class ClassifiedAffixEdgeQueueTests(unittest.TestCase):
    def test_selects_only_clean_classified_unapproved_edges(self):
        graph = {
            "nodes": [
                {"node_id": "kind#adjective", "lemma": "kind", "pos": "adjective",
                 "lexical_evidence": {"validation_status": "supported_by_both_sources"}},
                {"node_id": "kindness#noun", "lemma": "kindness", "pos": "noun",
                 "lexical_evidence": {"validation_status": "supported_by_both_sources"}},
                {"node_id": "unkind#adjective", "lemma": "unkind", "pos": "adjective",
                 "lexical_evidence": {"validation_status": "supported_by_both_sources"}},
            ],
            "edges": [
                {"edge_id": "e1", "source_node_id": "kind#adjective", "target_node_id": "kindness#noun",
                 "source_lemma": "kind", "target_lemma": "kindness", "source_pos": "adjective",
                 "target_pos": "noun", "morpheme_type": "suffix", "morpheme": "ness",
                 "relation_kind": "derivation", "source_evidence": {"source_rows": [10]},
                 "validation": {"review_required": False, "review_reasons": []}, "approved": False},
                {"edge_id": "e2", "source_node_id": "kind#adjective", "target_node_id": "unkind#adjective",
                 "source_lemma": "kind", "target_lemma": "unkind", "source_pos": "adjective",
                 "target_pos": "adjective", "morpheme_type": "prefix", "morpheme": "un",
                 "relation_kind": "derivation", "source_evidence": {"source_rows": [11]},
                 "validation": {"review_required": True, "review_reasons": ["shape_warning"]}, "approved": False},
            ],
        }
        inventory = {"affixes": [
            {"affix_id": "suffix:ness", "classification": "derivational_suffix",
             "classification_confidence": "high", "classification_rationale": "Quality noun",
             "classification_sources": [{"name": "dictionary"}]},
            {"affix_id": "prefix:un", "classification": "prefix", "classification_confidence": "high"},
        ]}
        records, skipped = collect_records(graph, inventory)
        self.assertEqual([item["edge_id"] for item in records], ["e1"])
        self.assertEqual(records[0]["source_rows"], [10])
        self.assertEqual(records[0]["affix_classification"], "derivational_suffix")
        self.assertFalse(records[0]["edge_approved"])
        self.assertFalse(records[0]["production_approved"])
        self.assertEqual(skipped["edge_validation_requires_separate_review"], 1)

    def test_excluded_edge_queue_ids_are_not_duplicated(self):
        graph = {
            "nodes": [
                {"node_id": "a#noun", "lemma": "a", "pos": "noun"},
                {"node_id": "b#noun", "lemma": "b", "pos": "noun"},
            ],
            "edges": [{
                "edge_id": "e1", "source_node_id": "a#noun", "target_node_id": "b#noun",
                "source_lemma": "a", "target_lemma": "b", "source_pos": "noun",
                "target_pos": "noun", "morpheme_type": "prefix", "morpheme": "bio",
                "relation_kind": "derivation", "source_evidence": {"source_rows": [5]},
                "validation": {"review_required": False, "review_reasons": []}, "approved": False,
            }],
        }
        inventory = {"affixes": [{"affix_id": "prefix:bio", "classification": "combining_form"}]}
        records, skipped = collect_records(graph, inventory, {"e1"})
        self.assertEqual(records, [])
        self.assertEqual(skipped["already_in_other_review_queue"], 1)


if __name__ == "__main__":
    unittest.main()
