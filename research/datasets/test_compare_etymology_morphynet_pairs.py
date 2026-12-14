import csv
import gzip
import tempfile
import unittest
from pathlib import Path

from compare_etymology_morphynet_pairs import compare_pairs


FIELDS = [
    "term_id", "lang", "term", "reltype", "related_term_id",
    "related_lang", "related_term", "position", "group_tag",
    "parent_tag", "parent_position",
]


class EtymologyMorphyNetComparisonTests(unittest.TestCase):
    def test_undirected_pair_comparison_separates_relation_categories(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            etymology = root / "etymology.csv.gz"
            rows = [
                ["1", "English", "react", "has_prefix_with_root", "2", "English", "act", "0", "", "", ""],
                ["2", "English", "rewrite", "has_prefix", "5", "English", "re-", "0", "", "", ""],
                ["3", "English", "teacher", "compound_of", "4", "English", "teach", "0", "", "", ""],
                ["5", "English", "colour", "derived_from", "6", "English", "color", "0", "", "", ""],
                ["7", "French", "couleur", "borrowed_from", "8", "English", "color", "0", "", "", ""],
            ]
            with gzip.open(etymology, "wt", encoding="utf-8", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(FIELDS)
                writer.writerows(rows)

            morphynet = root / "morphynet.tsv"
            morphynet.write_text(
                "act\treact\tN\tV\t re- \tprefix\n"
                "teach\tteacher\tV\tN\t-er\tsuffix\n"
                "color\tcolorful\tN\tJ\t-ful\tsuffix\n",
                encoding="utf-8",
            )
            codes = root / "codes.csv"
            codes.write_text("en,English\nfr,French\n", encoding="utf-8")

            result = compare_pairs(etymology, morphynet, codes)
            self.assertEqual(result["morphynet_unique_undirected_pairs"], 3)
            self.assertEqual(result["affix_component_relations"]["unique_component_edges"], 1)
            self.assertEqual(result["lexeme_derivation_pairs"]["etymology_db_unique_pairs"], 1)
            self.assertEqual(result["lexeme_derivation_pairs"]["shared_undirected_pairs_with_morphynet"], 1)
            self.assertEqual(result["word_formation"]["etymology_db_unique_pairs"], 1)
            self.assertEqual(result["word_formation"]["shared_undirected_pairs_with_morphynet"], 1)
            self.assertEqual(result["derived_from_requires_review"]["etymology_db_unique_pairs"], 1)
            self.assertEqual(result["all_comparable_lexical_pairs"]["etymology_db_unique_pairs"], 3)
            self.assertFalse(result["automatic_import"])


if __name__ == "__main__":
    unittest.main()
