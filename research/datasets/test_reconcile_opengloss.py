"""Unit tests for OpenGloss candidate extraction policies."""
import unittest

from research.datasets.reconcile_opengloss import (
    WORD_RE, collect_definitions, collect_pos, collect_relation_words,
    collect_typed_derivation_edges, normalize_morphynet_pos, norm, pair_key,
    is_nonlemma_form,
)


class OpenGlossExtractionTests(unittest.TestCase):
    def test_single_word_policy(self):
        self.assertTrue(WORD_RE.fullmatch("beautiful"))
        self.assertTrue(WORD_RE.fullmatch("can't"))
        self.assertFalse(WORD_RE.fullmatch("ice cream"))
        self.assertFalse(WORD_RE.fullmatch("well-being"))

    def test_definition_extraction_handles_nested_senses(self):
        record = {
            "senses": [{"definition": "A clear explanation."}],
            "all_definitions": ["A clear explanation.", "A second meaning."],
        }
        self.assertEqual(
            collect_definitions(record),
            {"A clear explanation.", "A second meaning."},
        )

    def test_pos_is_normalized_and_restricted(self):
        record = {
            "parts_of_speech": ["noun", "proper_noun", "adjetivo", "verb"],
            "senses": [{"part_of_speech": "adjective"}],
        }
        self.assertEqual(collect_pos(record), {"noun", "verb", "adjective"})

    def test_derivations_are_extracted_as_candidate_words(self):
        record = {"derivations": [{"word": "runner"}, {"derived": "running"}]}
        self.assertEqual(
            collect_relation_words(record, {"derivations"}),
            {"runner", "running"},
        )

    def test_opengloss_flattened_derivations_and_inflections(self):
        record = {
            "all_derivations": ["runner", "running"],
            "all_inflections": ["runs", "ran"],
        }
        self.assertEqual(
            collect_relation_words(record, {"all_derivations"}),
            {"runner", "running"},
        )
        self.assertEqual(
            collect_relation_words(record, {"all_inflections"}),
            {"runs", "ran"},
        )

    def test_typed_derivation_edges(self):
        record = {
            "edges": [
                {"relationship_type": "derivation_noun", "target_word": "runner"},
                {"relationship_type": "synonym", "target_word": "jogger"},
                {"relationship_type": "inflection", "target_word": "ran"},
            ]
        }
        self.assertEqual(
            collect_relation_words(record, {"all_derivations"}),
            {"runner"},
        )
        self.assertEqual(
            collect_relation_words(record, {"all_inflections"}),
            {"ran"},
        )

    def test_morphynet_pos_normalization(self):
        self.assertEqual(normalize_morphynet_pos("noun"), "noun")
        self.assertEqual(normalize_morphynet_pos("J"), "adjective")
        self.assertEqual(normalize_morphynet_pos("R"), "adverb")
        self.assertEqual(normalize_morphynet_pos("unknown"), "")

    def test_typed_derivation_requires_direction_and_endpoint_pos(self):
        record = {
            "word": "runner",
            "parts_of_speech": ["noun"],
            "edges": [
                {
                    "source_word": "run",
                    "target_word": "runner",
                    "relationship_type": "derivation_noun",
                    "source_pos": "verb",
                },
                {
                    "source_word": "runner",
                    "target_word": "run",
                    "relationship_type": "synonym",
                    "source_pos": "noun",
                },
                {
                    "source_word": "run",
                    "target_word": "runner",
                    "relationship_type": "derivation_noun",
                },
            ],
        }
        self.assertEqual(
            collect_typed_derivation_edges(record),
            {("run", "runner", "verb", "noun")},
        )

    def test_explicit_base_form_or_lemma_excludes_nonlemma_record(self):
        self.assertTrue(is_nonlemma_form({"word": "ran", "base_form": "run"}))
        self.assertTrue(is_nonlemma_form({"word": "better", "lemma": "good"}))
        self.assertFalse(is_nonlemma_form({"word": "run", "base_form": "run"}))
        self.assertFalse(is_nonlemma_form({"word": "runner"}))

    def test_normalization(self):
        self.assertEqual(norm("  HELLO   World  "), "hello world")

    def test_pair_key_is_undirected_and_normalized(self):
        self.assertEqual(pair_key(" Runner ", "run"), ("run", "runner"))
        self.assertEqual(pair_key("run", "RUNNER"), pair_key("RUNNER", "run"))
        self.assertIsNone(pair_key("same", "same"))
        self.assertIsNone(pair_key("", "word"))


if __name__ == "__main__":
    unittest.main()
