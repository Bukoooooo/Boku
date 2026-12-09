import unittest

from scripts.build_affix_inventory import build_inventory, render_report


class AffixInventoryTests(unittest.TestCase):
    def test_groups_exact_prefix_and_suffix_labels_separately(self):
        candidates = {"groups": [{"relationships": [
            {"source": "happy", "target": "unhappy", "source_pos": "adjective",
             "target_pos": "adjective", "morpheme": "un", "type": "prefix",
             "source_rows": [2]},
            {"source": "happy", "target": "happiness", "source_pos": "adjective",
             "target_pos": "noun", "morpheme": "ness", "type": "suffix",
             "source_rows": [3]},
            {"source": "happy", "target": "happily", "source_pos": "adjective",
             "target_pos": "adverb", "morpheme": "ly", "type": "suffix",
             "source_rows": [4]},
            {"source": "one", "target": "two", "source_pos": "noun",
             "target_pos": "noun", "morpheme": "un", "type": "suffix",
             "source_rows": [5]},
            {"source": "curated", "target": "curatedly", "source_pos": "adjective",
             "target_pos": "adverb", "morpheme": "ly", "type": "curated_seed",
             "source_rows": [6]},
        ]}]}
        records, stats = build_inventory(candidates)
        by_id = {record["affix_id"]: record for record in records}
        self.assertEqual(stats["unique_affix_labels"], 4)
        self.assertEqual(stats["prefix_labels"], 1)
        self.assertEqual(stats["suffix_labels"], 3)
        self.assertEqual(stats["edge_records"], 4)
        self.assertEqual(by_id["prefix:un"]["source_rows"], [2])
        self.assertEqual(by_id["suffix:un"]["source_rows"], [5])
        self.assertEqual(by_id["suffix:ly"]["source_rows"], [4])
        self.assertIsNone(by_id["suffix:ly"]["classification"])
        self.assertEqual(by_id["suffix:ly"]["human_review_status"], "pending")
        self.assertFalse(by_id["suffix:ly"]["production_approved"])

    def test_merges_duplicate_source_rows_and_counts_pos_transitions(self):
        candidates = {"groups": [
            {"relationships": [
                {"source": "kind", "target": "kindness", "source_pos": "adjective",
                 "target_pos": "noun", "morpheme": "ness", "type": "suffix",
                 "source_rows": [10]},
            ]},
            {"relationships": [
                {"source": "dark", "target": "darkness", "source_pos": "adjective",
                 "target_pos": "noun", "morpheme": "ness", "type": "suffix",
                 "source_rows": [11, 12]},
            ]},
        ]}
        records, stats = build_inventory(candidates)
        record = records[0]
        self.assertEqual(stats["edge_records"], 2)
        self.assertEqual(record["edge_count"], 2)
        self.assertEqual(record["source_row_count"], 3)
        self.assertEqual(record["source_rows"], [10, 11, 12])
        self.assertEqual(record["pos_transitions"], [
            {"source_pos": "adjective", "target_pos": "noun", "count": 2}
        ])

    def test_reviewed_suffix_overlay_is_applied_without_approving_edges(self):
        candidates = {"groups": [{"relationships": [
            {"source": "kind", "target": "kindness", "source_pos": "adjective",
             "target_pos": "noun", "morpheme": "ness", "type": "suffix",
             "source_rows": [10]},
        ]}]}
        reviewed = {
            "shared_sources": [{"name": "Dictionary", "url": "https://example.org"}],
            "records": [{
                "affix_id": "suffix:ness",
                "classification": "derivational_suffix",
                "confidence": "high",
                "rationale": "Forms abstract nouns.",
                "source_ids": [0],
            }],
        }
        records, _ = build_inventory(candidates, reviewed)
        record = records[0]
        self.assertEqual(record["classification"], "derivational_suffix")
        self.assertEqual(record["classification_sources"][0]["name"], "Dictionary")
        self.assertEqual(record["human_review_status"], "pending")
        self.assertFalse(record["production_approved"])

    def test_reviewed_combining_form_overlay_respects_initial_and_final_position(self):
        candidates = {"groups": [{"relationships": [
            {"source": "biology", "target": "astrobiology", "source_pos": "noun",
             "target_pos": "noun", "morpheme": "astro", "type": "prefix",
             "source_rows": [20]},
            {"source": "biology", "target": "biologyist", "source_pos": "noun",
             "target_pos": "noun", "morpheme": "astro", "type": "suffix",
             "source_rows": [21]},
            {"source": "oxygen", "target": "oxygenogen", "source_pos": "noun",
             "target_pos": "noun", "morpheme": "gen", "type": "suffix",
             "source_rows": [22]},
        ]}]}
        reviewed = {"records": [
            {
                "form": "astro", "reviewed_class": "combining_form",
                "position": ["initial"], "confidence": "high",
                "senses": [{"meaning": "stars or outer space"}],
                "caveats": ["The matching edges remain individually unreviewed."],
                "sources": [{"name": "Dictionary", "url": "https://example.org"}],
            },
            {
                "form": "gen", "reviewed_class": "final_combining_form",
                "position": ["final"], "confidence": "medium",
                "senses": [{"meaning": "that which produces"}],
                "caveats": [],
                "sources": [{"name": "Dictionary", "url": "https://example.org/gen"}],
            },
        ]}
        records, _ = build_inventory(candidates, reviewed_combining_forms=reviewed)
        by_id = {record["affix_id"]: record for record in records}
        self.assertEqual(by_id["prefix:astro"]["classification"], "combining_form")
        self.assertIsNone(by_id["suffix:astro"]["classification"])
        self.assertEqual(by_id["suffix:gen"]["classification"], "final_combining_form")
        self.assertEqual(by_id["suffix:gen"]["classification_senses"][0]["meaning"], "that which produces")
        self.assertFalse(by_id["prefix:astro"]["production_approved"])
        self.assertEqual(sum(item["classification"] is not None for item in records), 2)
        report = render_report(records, {"classified_affix_labels": 2, "unclassified_affix_labels": 1}, "abc")
        self.assertIn("Form-level classifications are not edge approvals", report)
        self.assertIn("Unclassified labels remain pending classification", report)


    def test_reviewed_ordinary_prefix_overlay_is_applied(self):
        candidates = {"groups": [{"relationships": [
            {"source": "payment", "target": "nonpayment", "source_pos": "noun",
             "target_pos": "noun", "morpheme": "non", "type": "prefix",
             "source_rows": [30]},
        ]}]}
        reviewed = {
            "shared_sources": [{"name": "Cambridge", "url": "https://example.org/prefixes"}],
            "records": [{
                "affix_id": "prefix:non",
                "reviewed_class": "negative_prefix",
                "confidence": "high",
                "rationale": "Expresses negation.",
                "source_ids": [0],
            }],
        }
        records, stats = build_inventory(candidates, reviewed_prefixes=reviewed)
        self.assertEqual(records[0]["classification"], "negative_prefix")
        self.assertEqual(records[0]["classification_sources"][0]["name"], "Cambridge")
        self.assertEqual(stats["classified_affix_labels"], 1)
        self.assertEqual(stats["unclassified_affix_labels"], 0)
        self.assertFalse(records[0]["production_approved"])

    def test_empty_morpheme_is_not_an_inventory_item(self):
        candidates = {"groups": [{"relationships": [
            {"source": "x", "target": "y", "morpheme": "", "type": "prefix",
             "source_rows": [1]},
        ]}]}
        records, stats = build_inventory(candidates)
        self.assertEqual(records, [])
        self.assertEqual(stats["unique_affix_labels"], 0)


if __name__ == "__main__":
    unittest.main()
