import unittest

from scripts.review_combining_form_edges import collect_records, render_report


class ReviewCombiningFormEdgesTests(unittest.TestCase):
    def setUp(self):
        self.graph = {
            "stats": {"nodes": 2},
            "nodes": [
                {
                    "node_id": "bio#noun",
                    "lemma": "bio",
                    "lexical_evidence": {
                        "boku_status": "in_boku_vocabulary",
                        "scowl_attested": True,
                        "wordnet_pos": ["noun"],
                        "wordnet_senses": [{"pos": "noun", "synset_offset": "1", "lemmas": ["bio"], "gloss": "a short biography"}],
                        "validation_status": "existing_boku_entry",
                    },
                },
                {
                    "node_id": "biography#noun",
                    "lemma": "biography",
                    "lexical_evidence": {
                        "boku_status": "source_attested_not_in_boku",
                        "scowl_attested": True,
                        "wordnet_pos": ["noun"],
                        "wordnet_senses": [{"pos": "noun", "synset_offset": "2", "lemmas": ["biography"], "gloss": "an account of someone's life"}],
                        "validation_status": "supported_by_both_sources",
                    },
                },
            ],
            "edges": [
                {
                    "edge_id": "edge:good",
                    "source_node_id": "bio#noun",
                    "target_node_id": "biography#noun",
                    "source_lemma": "bio",
                    "target_lemma": "biography",
                    "source_pos": "noun",
                    "target_pos": "noun",
                    "relation_kind": "derivation",
                    "morpheme_type": "prefix",
                    "morpheme": "bio",
                    "source_evidence": {"source_rows": [12]},
                    "validation": {"review_required": False, "review_reasons": []},
                    "reviewed_morpheme_classification": {
                        "form": "bio",
                        "reviewed_class": "combining_form",
                        "senses": [{"meaning": "life"}],
                        "edge_approved": False,
                    },
                    "approved": False,
                    "partition_status": "connected",
                },
                {
                    "edge_id": "edge:warning",
                    "source_node_id": "bio#noun",
                    "target_node_id": "biography#noun",
                    "validation": {"review_required": True, "review_reasons": ["endpoint_lacks_external_lexical_support"]},
                    "reviewed_morpheme_classification": {"form": "bio", "edge_approved": False},
                },
                {
                    "edge_id": "edge:approved",
                    "source_node_id": "bio#noun",
                    "target_node_id": "biography#noun",
                    "validation": {"review_required": False, "review_reasons": []},
                    "reviewed_morpheme_classification": {"form": "bio", "edge_approved": True},
                    "approved": True,
                },
            ],
        }

    def test_selects_only_clean_unapproved_edges_and_preserves_evidence(self):
        records = collect_records(self.graph)
        self.assertEqual(len(records), 1)
        record = records[0]
        self.assertEqual(record["edge_id"], "edge:good")
        self.assertEqual(record["source_rows"], [12])
        self.assertEqual(record["target"]["lexical_evidence"]["wordnet_senses"][0]["gloss"], "an account of someone's life")
        self.assertFalse(record["edge_approved"])
        self.assertEqual(record["human_review_status"], "pending")

    def test_report_is_explicitly_review_only(self):
        report = render_report(collect_records(self.graph), self.graph["stats"])
        self.assertIn("does not prove", report)
        self.assertIn("Human review: pending; edge approved: false", report)
        self.assertIn("Mor\-phyNet", report.replace("MorphyNet", "Mor\-phyNet") if False else report)

    def test_missing_endpoint_is_not_silently_ignored(self):
        graph = dict(self.graph)
        graph["edges"] = [dict(self.graph["edges"][0], target_node_id="missing#noun")]
        with self.assertRaises(ValueError):
            collect_records(graph)


if __name__ == "__main__":
    unittest.main()
