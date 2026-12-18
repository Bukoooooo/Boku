"""Regression checks for the human-verified Webster Light location fixture."""
from pathlib import Path
import unittest

FIXTURE = Path(__file__).with_name("LIGHT_VERIFIED_ENTRY_LOCATION_FIXTURE_2026-12-19.md")


class LightEntryLocationFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = FIXTURE.read_text(encoding="utf-8")

    def test_fixture_is_explicitly_research_only(self):
        self.assertIn("does not reproduce source definitions", self.text)
        self.assertIn("No source definitions are imported", self.text)

    def test_complete_1886_has_four_pos_blocks(self):
        self.assertIn("Complete (1886) | 850 | 772 | 3 (right) | Light, noun", self.text)
        self.assertIn("Complete (1886) | 851 | 773 | 1 (left) | Light, adjective", self.text)
        self.assertIn("Complete (1886) | 851 | 773 | 2 (middle) | Light, adverb", self.text)
        self.assertIn("Complete (1886) | 851 | 773 | 1 (left), continuing into 2 (middle) | Light, verb", self.text)

    def test_international_1907_pos_blocks_are_page_separated(self):
        self.assertIn("International, Vol. I (1907) | 957 | 851 | 3 (right) | Light, noun", self.text)
        self.assertIn("International, Vol. I (1907) | 957 | 851 | 3 (right) | Light, adjective", self.text)
        self.assertIn("International, Vol. I (1907) | 958 | 852 | 1 (left) | Light, adverb", self.text)
        self.assertIn("International, Vol. I (1907) | 958 | 852 | 1 (left) | Light, verb", self.text)

    def test_unresolved_reliable_column_is_not_guessed(self):
        self.assertIn("Not reliably exposed by text-layer block geometry", self.text)
        self.assertIn("column unresolved", self.text)

    def test_regression_rules_include_continuation_and_compounds(self):
        self.assertIn("Preserve the 1886 verb continuation", self.text)
        self.assertIn("Avoid treating nearby compounds", self.text)
        self.assertIn("Numbered senses belong to their parent POS entry", self.text)


if __name__ == "__main__":
    unittest.main()
