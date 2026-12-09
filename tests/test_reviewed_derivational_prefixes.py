import json
import unittest
from pathlib import Path


class ReviewedDerivationalPrefixesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = Path("data/research/derivational_prefixes_reviewed.json")
        cls.data = json.loads(path.read_text(encoding="utf-8"))

    def test_expected_prefixes_and_initial_position(self):
        records = self.data["records"]
        self.assertEqual(len(records), 31)
        ids = {record["affix_id"] for record in records}
        self.assertEqual(len(ids), len(records))
        for record in records:
            self.assertIn("initial", record["position"])
            self.assertTrue(record["rationale"])
            self.assertTrue(record["source_ids"])
            self.assertTrue(all(0 <= source_id < len(self.data["shared_sources"]) for source_id in record["source_ids"]))
            self.assertEqual(record["edge_review_status"], "pending")
            self.assertFalse(record["edge_approved"])
            self.assertFalse(record["production_approved"])

    def test_multisense_and_allomorphic_forms_remain_explicit(self):
        by_id = {record["affix_id"]: record for record in self.data["records"]}
        self.assertEqual(by_id["prefix:un"]["reviewed_class"], "multisense_prefix")
        self.assertEqual(by_id["prefix:in"]["reviewed_class"], "homonymous_and_allomorphic_prefix")
        self.assertIn("il-", by_id["prefix:in"]["rationale"])
        self.assertEqual(by_id["prefix:over"]["reviewed_class"], "multisense_prefix")


if __name__ == "__main__":
    unittest.main()
