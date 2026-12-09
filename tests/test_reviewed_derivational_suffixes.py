import json
import unittest
from pathlib import Path


class ReviewedDerivationalSuffixesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path("data/research/derivational_suffixes_reviewed.json")
        cls.data = json.loads(path.read_text(encoding="utf-8"))

    def test_expected_high_frequency_suffix_inventory_is_present(self):
        records = self.data["records"]
        self.assertEqual(len(records), 63)
        ids = {record["affix_id"] for record in records}
        for suffix in (
            "ly", "ness", "er", "able", "less", "like", "ing", "y",
            "ist", "ism", "eth", "ity", "est", "ed", "al", "ize",
            "ic", "ally", "ish", "ation", "ful", "ability", "ization",
            "ship", "ment", "ion", "ian", "or", "ive", "ee", "hood",
            "ate", "ward", "proof", "istic", "ify", "ery", "ification",
            "oid", "ary", "head", "ware", "isation", "ry", "cy", "ial",
            "ese", "ette", "scape", "worthy", "esque", "ance", "ine",
            "ant", "wards", "ence", "ible", "ory", "ster", "ase", "th",
            "itis", "ome",
        ):
            self.assertIn("suffix:" + suffix, ids)

    def test_second_batch_distinguishes_bound_suffixes_from_compound_elements(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["suffix:ase"]["classification"], "technical_enzyme_suffix")
        self.assertEqual(by_id["suffix:ome"]["classification"], "technical_complete_set_suffix")
        self.assertEqual(by_id["suffix:itis"]["classification"], "medical_suffix")
        self.assertEqual(by_id["suffix:proof"]["classification"], "protective_suffix")
        self.assertEqual(by_id["suffix:head"]["classification"], "historical_derivational_suffix")
        self.assertEqual(by_id["suffix:ware"]["classification"], "multisense_suffix_or_compound_element")
        self.assertEqual(by_id["suffix:ification"]["classification"], "layered_nominal_suffix")
        self.assertEqual(by_id["suffix:ward"]["classification"], "directional_suffix")

    def test_every_classification_has_evidence_and_no_edge_approval(self):
        self.assertTrue(self.data["shared_sources"])
        for record in self.data["records"]:
            self.assertTrue(record["rationale"])
            self.assertTrue(record["source_ids"])
            self.assertTrue(all(0 <= source_id < len(self.data["shared_sources"]) for source_id in record["source_ids"]))
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])

    def test_inflectional_and_mixed_suffixes_are_not_silently_derivational(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["suffix:eth"]["classification"], "inflectional_suffix")
        self.assertEqual(by_id["suffix:est"]["classification"], "inflectional_suffix")
        self.assertEqual(
            by_id["suffix:ing"]["classification"],
            "mixed_derivational_inflectional_suffix",
        )
        self.assertEqual(
            by_id["suffix:ed"]["classification"],
            "mixed_inflectional_and_lexicalized_suffix",
        )
        self.assertEqual(
            by_id["suffix:er"]["classification"],
            "homonymous_or_multisense_suffix",
        )


if __name__ == "__main__":
    unittest.main()
