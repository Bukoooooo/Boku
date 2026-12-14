import unittest

from research.datasets.oewn_vocabulary_impact import (
    compare_boku_entries,
    compare_boku_synsets,
    build_boku_impact_review_queue,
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

    def test_compares_only_synsets_linked_from_boku_entries(self):
        words = {"alpha", "beta"}
        official_entries = {
            "alpha": {"n": {"sense": [{"synset": "s1"}]}},
            "beta": {"n": {"sense": [{"synset": "s2"}]}},
            "outside": {"n": {"sense": [{"synset": "s3"}]}},
        }
        private_entries = {
            "alpha": {"n": {"sense": [{"synset": "s1"}]}},
            "beta": {"n": {"sense": [{"synset": "s2"}]}},
        }
        official_synsets = {"s1": {"definition": "new"}, "s2": {"definition": "same"}}
        private_synsets = {"s1": {"definition": "old"}, "s2": {"definition": "same"}}
        result = compare_boku_synsets(
            words, official_entries, private_entries, official_synsets, private_synsets
        )
        self.assertEqual(result["boku_terms_with_synset_links_in_both"], 2)
        self.assertEqual(result["boku_terms_with_synset_link_set_changes"], 0)
        self.assertEqual(result["boku_terms_with_linked_synset_payload_changes"], 1)
        self.assertEqual(result["boku_shared_linked_synsets"], 2)
        self.assertEqual(result["boku_shared_linked_synset_payload_matches"], 1)
        self.assertEqual(result["boku_shared_linked_synset_payload_differences"], 1)
        self.assertEqual(result["boku_shared_linked_synset_changed_field_path_counts"], {"definition": 1})
        self.assertEqual(result["boku_shared_linked_synsets_missing_from_either_payload_map"], 0)

    def test_builds_hash_only_review_queue_without_source_values(self):
        words = {"alpha", "beta"}
        official_entries = {
            "alpha": {"n": {"sense": [{"synset": "s1"}]}},
            "beta": {"n": {"sense": [{"synset": "s2"}]}},
        }
        private_entries = {
            "alpha": {"n": {"sense": [{"synset": "s1"}]}},
            "beta": {"n": {"sense": [{"synset": "s3"}]}},
        }
        official_synsets = {"s1": {"definition": "new"}, "s2": {"definition": "same"}}
        private_synsets = {"s1": {"definition": "old"}, "s3": {"definition": "same"}}
        queue = build_boku_impact_review_queue(
            words, official_entries, private_entries, official_synsets, private_synsets
        )
        self.assertEqual(queue["summary"]["entry_review_rows"], 1)
        self.assertEqual(queue["summary"]["synset_review_rows"], 3)
        self.assertEqual(queue["summary"]["synset_link_set_review_rows"], 1)
        serialized = str(queue)
        for raw_value in ("alpha", "beta", "s1", "s2", "s3", "new", "old"):
            self.assertNotIn(raw_value, serialized)
        self.assertTrue(all(
            row["review_status"] == "needs_review"
            for name in ("entry_review_rows", "synset_review_rows", "synset_link_set_review_rows")
            for row in queue[name]
        ))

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
        self.assertEqual(result["boku_shared_entry_changed_field_path_counts"], {"senses": 1})


if __name__ == "__main__":
    unittest.main()
