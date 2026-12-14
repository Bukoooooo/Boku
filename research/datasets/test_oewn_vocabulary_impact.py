import unittest

from research.datasets.oewn_vocabulary_impact import (
    compare_boku_entries,
    load_boku_vocabulary_words,
)


class OewnVocabularyImpactTests(unittest.TestCase):
    def test_loads_normalized_vocabulary_terms(self):
        self.assertEqual(
            load_boku_vocabulary_words([[" Alpha ", 1], ["two  words", 2], ["alpha", 3]]),
            {"alpha", "two words"},
        )

    def test_rejects_malformed_vocabulary_rows(self):
        for value in (None, {}, ["alpha"], [[""]], [[1, 2]]):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    load_boku_vocabulary_words(value)

    def test_normalizes_oewn_multiword_lemma_underscores(self):
        result = compare_boku_entries(
            {"two words"},
            {"two_words": {"lemma": "two_words"}},
            {"two_words": {"lemma": "two_words"}},
        )
        self.assertEqual(result["boku_terms_with_entries_in_both"], 1)
        self.assertEqual(result["boku_shared_entry_payload_matches"], 1)

    def test_counts_only_boku_lemma_entry_changes(self):
        words = {"alpha", "beta", "gamma", "missing"}
        official = {
            "alpha%1:00:00::": {"lemma": "alpha", "senses": [{"synset": "a"}]},
            "beta%1:00:00::": {"lemma": "beta", "senses": [{"synset": "b"}]},
            "outside%1:00:00::": {"lemma": "outside"},
        }
        private = {
            "alpha%1:00:00::": {"lemma": "alpha", "senses": [{"synset": "changed"}]},
            "gamma%1:00:00::": {"lemma": "gamma"},
            "outside%1:00:00::": {"lemma": "outside"},
        }
        result = compare_boku_entries(words, official, private)
        self.assertEqual(result["boku_vocabulary_unique_words"], 4)
        self.assertEqual(result["boku_terms_with_official_oewn_entries"], 2)
        self.assertEqual(result["boku_terms_with_private_oewn_entries"], 2)
        self.assertEqual(result["boku_terms_with_entries_in_both"], 1)
        self.assertEqual(result["boku_terms_without_oewn_entries_in_either"], 1)
        self.assertEqual(result["boku_terms_official_only"], 1)
        self.assertEqual(result["boku_terms_private_only"], 1)
        self.assertEqual(result["boku_terms_with_entry_key_set_changes"], 0)
        self.assertEqual(result["boku_terms_with_shared_entry_payload_changes"], 1)
        self.assertEqual(result["boku_shared_entry_keys"], 1)
        self.assertEqual(result["boku_shared_entry_payload_matches"], 0)
        self.assertEqual(result["boku_shared_entry_payload_differences"], 1)


if __name__ == "__main__":
    unittest.main()
