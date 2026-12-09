import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from audit_unclassified_affix_surface_alignment import build, classify_surface


class AffixSurfaceAlignmentTests(unittest.TestCase):
    def test_exact_hyphenated_casefold_and_nonmatching_patterns(self):
        prefix = {"affix_type": "prefix", "morpheme": "Afro"}
        self.assertEqual(classify_surface(prefix, {"source": "american", "target": "Afroamerican"}), "exact_attachment")
        self.assertEqual(classify_surface(prefix, {"source": "american", "target": "Afro-american"}), "hyphenated_attachment")
        self.assertEqual(classify_surface(prefix, {"source": "american", "target": "afroAmerican"}), "casefold_attachment")
        self.assertEqual(classify_surface(prefix, {"source": "argentine", "target": "Afroargentine"}), "exact_attachment")
        self.assertEqual(classify_surface(prefix, {"source": "american", "target": "Afrodescendant"}), "boundary_match_remainder_differs")
        self.assertEqual(classify_surface(prefix, {"source": "american", "target": "African-American"}), "no_exact_boundary_match")

    def test_suffix_alignment_and_unclassified_preservation(self):
        suffix = {"affix_type": "suffix", "morpheme": "ic"}
        self.assertEqual(classify_surface(suffix, {"source": "atom", "target": "atomic"}), "exact_attachment")
        candidates = {"groups": [{"relationships": [
            {"type": "suffix", "morpheme": "ic", "source": "atom", "target": "atomic", "source_rows": [4], "source_pos": "noun", "target_pos": "adjective"},
            {"type": "suffix", "morpheme": "ic", "source": "atom", "target": "atomic-like", "source_rows": [5]},
        ]}]}
        inventory = {"affixes": [{"affix_id": "suffix:ic", "affix_type": "suffix", "morpheme": "ic",
                                  "edge_count": 2, "classification": None, "human_review_status": "pending"}]}
        result = build(candidates, inventory)
        item = result["affixes"][0]
        self.assertEqual(item["surface_alignment_counts"]["exact_attachment"], 1)
        self.assertEqual(item["surface_alignment_counts"]["boundary_match_remainder_differs"], 1)
        self.assertEqual(item["source_rows"], [4, 5])
        self.assertIsNone(item["classification"])
        self.assertFalse(item["production_approved"])
        self.assertEqual(result["stats"]["production_approved_labels"], 0)

    def test_count_mismatch_is_visible(self):
        result = build({"groups": []}, {"affixes": [{"affix_id": "prefix:pre", "affix_type": "prefix",
            "morpheme": "pre", "edge_count": 1, "classification": None}]})
        self.assertEqual(result["stats"]["labels_with_inventory_count_mismatch"], 1)


if __name__ == "__main__":
    unittest.main()
