import unittest

from research.datasets.screen_opengloss_definition_quality import informative_tokens, overlap_score


class DefinitionQualityScreenTests(unittest.TestCase):
    def test_stopwords_are_removed(self):
        self.assertEqual(informative_tokens("A thing in the house"), {"thing", "house"})

    def test_overlap_is_jaccard(self):
        self.assertAlmostEqual(overlap_score("a small red bird", "small red animal"), 2 / 3)

    def test_unrelated_definitions_have_zero_overlap(self):
        self.assertEqual(overlap_score("a musical instrument", "a financial agreement"), 0.0)


if __name__ == "__main__":
    unittest.main()
