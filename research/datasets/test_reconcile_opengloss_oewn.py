import unittest

from research.datasets.reconcile_opengloss_oewn import POS_MAP, norm, simple_headword


class OEWNReconciliationTests(unittest.TestCase):
    def test_normalization(self):
        self.assertEqual(norm("  CHILDREN’S   BOOK  "), "children's book")

    def test_simple_headword_policy(self):
        self.assertEqual(simple_headword("Book"), "book")
        self.assertEqual(simple_headword("mother's"), "mother's")
        self.assertEqual(simple_headword("ice cream"), "")
        self.assertEqual(simple_headword("well-known"), "")
        self.assertEqual(simple_headword("New_York"), "")

    def test_oewn_pos_mapping_is_limited_to_regular_edition_scope(self):
        self.assertEqual(POS_MAP, {
            "n": "noun", "v": "verb", "a": "adjective",
            "s": "adjective", "r": "adverb",
        })


if __name__ == "__main__":
    unittest.main()
