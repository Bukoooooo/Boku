import unittest

from research.datasets.export_opengloss_review_candidates import (
    classify_overlap, collect_candidate_links, definition_quality_flags, lexical_quality_flags,
    partition_candidates_by_relationship_evidence, partition_relationship_evidence, assess_relationship_evidence, priority,
)


class CandidateExportTests(unittest.TestCase):
    def test_overlap_bands(self):
        self.assertEqual(classify_overlap(0.25), "higher_token_overlap_triage")
        self.assertEqual(classify_overlap(0.10), "moderate_token_overlap_triage")
        self.assertEqual(classify_overlap(0.09), "weak_or_no_token_overlap")

    def test_definition_quality_flags_obvious_placeholder(self):
        result = definition_quality_flags(["Not applicable"])
        self.assertIn("placeholder_or_missing_definition", result["flags"])
        self.assertIn("all_definitions_flagged", result["flags"])
        self.assertEqual(result["status"], "flagged_for_definition_review")

    def test_definition_quality_flags_mixed_definitions_without_deleting_text(self):
        definitions = ["A person who subscribes.", "This word is not a noun."]
        result = definition_quality_flags(definitions)
        self.assertIn("part_of_speech_disclaimer_text", result["flags"])
        self.assertIn("mixed_flagged_and_unflagged_definitions", result["flags"])
        self.assertEqual(result["definition_count"], 2)
        self.assertEqual(len(result["per_definition"]), 2)

    def test_definition_quality_flags_etymology_lead(self):
        result = definition_quality_flags(["Derived from an older English form."])
        self.assertIn("etymology_led_definition_review", result["flags"])

    def test_normal_definition_has_no_obvious_text_pattern_flag(self):
        result = definition_quality_flags(["A person who writes books."])
        self.assertEqual(result["flags"], [])
        self.assertEqual(result["status"], "no_obvious_text_pattern_flag")

    def test_placeholder_phrase_inside_definition_is_flagged(self):
        result = definition_quality_flags(["A generic placeholder name used in examples."])
        self.assertIn("placeholder_phrase_in_definition", result["flags"])

    def test_positive_pos_statement_is_not_mislabelled_as_disclaimer(self):
        result = definition_quality_flags(["This word is a noun."])
        self.assertNotIn("part_of_speech_disclaimer_text", result["flags"])

    def test_short_headword_is_flagged_but_retained_for_review(self):
        result = lexical_quality_flags("var", ["noun"])
        self.assertIn("short_headword_review", result["flags"])

    def test_unusually_broad_pos_set_is_flagged(self):
        result = lexical_quality_flags(
            "subscriber",
            ["adjective", "adverb", "conjunction", "determiner", "interjection", "noun"],
        )
        self.assertIn("unusually_broad_pos_set_review", result["flags"])

    def test_ordinary_headword_and_pos_set_has_no_lexical_flag(self):
        result = lexical_quality_flags("writer", ["noun"])
        self.assertEqual(result["flags"], [])

    def test_relationship_strength_prefers_typed_morphynet_match_and_preserves_other_signals(self):
        result = assess_relationship_evidence([
            {"evidence": "exact_direction_and_endpoint_pos"},
            {"evidence": "OpenGloss_and_MorphyNet_undirected_pair_overlap"},
            {"evidence": "OpenGloss_typed_edge_only"},
        ])
        self.assertEqual(result["strength"], "morphynet_direction_and_endpoint_pos_match")
        self.assertTrue(result["has_direction_and_endpoint_pos_morphynet_match"])
        self.assertTrue(result["has_undirected_morphynet_pair_overlap"])
        self.assertTrue(result["has_opengloss_typed_edge_only"])

    def test_relationship_strength_identifies_undirected_only(self):
        result = assess_relationship_evidence([
            {"evidence": "OpenGloss_and_MorphyNet_undirected_pair_overlap"},
        ])
        self.assertEqual(result["strength"], "morphynet_undirected_pair_overlap_only")
        self.assertFalse(result["has_direction_and_endpoint_pos_morphynet_match"])

    def test_relationship_strength_identifies_opengloss_only(self):
        result = assess_relationship_evidence([
            {"evidence": "OpenGloss_typed_edge_only"},
        ])
        self.assertEqual(result["strength"], "opengloss_typed_edge_only")

    def test_relationship_strength_identifies_no_evidence(self):
        result = assess_relationship_evidence([])
        self.assertEqual(result["strength"], "no_relationship_evidence")

    def test_relationship_evidence_is_split_by_direction_and_target_class_without_loss(self):
        links = [
            {"relationship": "derivation_candidate", "evidence": "exact_direction_and_endpoint_pos", "related_boku_word": "write"},
            {"relationship": "derivation_candidate", "evidence": "reverse_direction_and_endpoint_pos", "related_boku_word": "writer"},
            {"relationship": "curated_family_derivation_candidate", "evidence": "exact_direction_and_endpoint_pos", "related_boku_word": "rewrite"},
            {"relationship": "curated_family_derivation_candidate", "evidence": "reverse_direction_and_endpoint_pos", "related_boku_word": "writing"},
            {"relationship": "derivation_candidate", "evidence": "OpenGloss_and_MorphyNet_undirected_pair_overlap", "related_boku_word": "written"},
            {"relationship": "derivation_candidate", "evidence": "OpenGloss_typed_edge_only", "related_boku_word": "writerly"},
        ]
        grouped = partition_relationship_evidence(links)
        self.assertEqual(len(grouped["exact_direction_boku_vocabulary"]), 1)
        self.assertEqual(len(grouped["reverse_direction_boku_vocabulary"]), 1)
        self.assertEqual(len(grouped["exact_direction_curated_family"]), 1)
        self.assertEqual(len(grouped["reverse_direction_curated_family"]), 1)
        self.assertEqual(len(grouped["undirected_or_opengloss_only"]), 2)
        flattened = [item for bucket in grouped.values() for item in bucket]
        self.assertCountEqual(flattened, links)

    def test_partition_keeps_unlinked_candidates_out_of_family_evidence_batch(self):
        linked = {"word": "writer", "relationship_evidence": [{"related_boku_word": "write"}]}
        standalone = {"word": "cloud", "relationship_evidence": []}
        linked_batch, standalone_batch = partition_candidates_by_relationship_evidence(
            [linked, standalone]
        )
        self.assertEqual(linked_batch, [linked])
        self.assertEqual(standalone_batch, [standalone])
        self.assertTrue(all(item["relationship_evidence"] for item in linked_batch))
        self.assertTrue(all(not item["relationship_evidence"] for item in standalone_batch))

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
            {"newword": {}}, {pair}, set(), set(), set(), {pair}, set()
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
