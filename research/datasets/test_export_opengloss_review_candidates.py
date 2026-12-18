import unittest

from research.datasets.export_opengloss_review_candidates import (
    classify_overlap, collect_candidate_links, priority,
)


class CandidateExportTests(unittest.TestCase):
    def test_overlap_bands(self):
        self.assertEqual(classify_overlap(0.25), "higher_token_overlap_triage")
        self.assertEqual(classify_overlap(0.10), "moderate_token_overlap_triage")
        self.assertEqual(classify_overlap(0.09), "weak_or_no_token_overlap")

    def test_exact_family_evidence_has_highest_priority(self):
        record = {
            "relationship_evidence": [{
                "relationship": "curated_family_derivation_candidate",
                "evidence": "exact_direction_and_endpoint_pos",
            }],
            "oewn_exact_pos": True,
            "best_definition_gloss_overlap": 0.8,
            "word": "testword",
        }
        self.assertEqual(priority(record)[0], 0)

    def test_reverse_direction_is_separate(self):
        record = {
            "relationship_evidence": [{
                "relationship": "derivation_candidate",
                "evidence": "reverse_direction_and_endpoint_pos",
            }],
            "oewn_exact_pos": True,
            "best_definition_gloss_overlap": 0.8,
            "word": "testword",
        }
        self.assertEqual(priority(record)[0], 3)

    def test_family_link_keeps_exact_direction_and_pos_evidence(self):
        typed = {("writer", "write", "noun", "verb")}
        links = collect_candidate_links(
            {"writer": {}},
            set(),
            {("write", "writer")},
            set(),
            typed,
            set(),
            typed,
        )
        self.assertTrue(any(
            link["relationship"] == "curated_family_derivation_candidate"
            and link["evidence"] == "exact_direction_and_endpoint_pos"
            and link["source"] == "writer"
            and link["target"] == "write"
            for link in links["writer"]
        ))

    def test_undirected_pair_requires_morphynet_corroboration(self):
        pair = ("known", "newword")
        links = collect_candidate_links(
            {"newword": {}}, {pair}, set(), set(), set(), set(), set()
        )
        self.assertFalse(any(
            link["evidence"] == "OpenGloss_and_MorphyNet_undirected_pair_overlap"
            for link in links["newword"]
        ))

    def test_corroborated_undirected_pair_is_labelled(self):
        pair = ("known", "newword")
        links = collect_candidate_links(
            {"newword": {}}, {pair}, set(), set(), {pair}, set(), set()
        )
        self.assertTrue(any(
            link["related_boku_word"] == "known"
            and link["evidence"] == "OpenGloss_and_MorphyNet_undirected_pair_overlap"
            for link in links["newword"]
        ))

    def test_typed_opengloss_edge_without_morphynet_match_is_retained(self):
        edge = ("newword", "known", "noun", "verb")
        links = collect_candidate_links(
            {"newword": {}}, set(), set(), {edge}, set(), set(), set()
        )
        self.assertTrue(any(
            link["related_boku_word"] == "known"
            and link["evidence"] == "OpenGloss_typed_edge_only"
            and link["source"] == "newword"
            and link["target"] == "known"
            for link in links["newword"]
        ))


if __name__ == "__main__":
    unittest.main()
