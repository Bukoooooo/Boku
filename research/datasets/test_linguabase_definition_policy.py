import unittest
from research.datasets.linguabase_definition_policy import classify_definition_group

class DefinitionGroupPolicyTests(unittest.TestCase):
    def test_unique_definition(self):
        result=classify_definition_group(["A short definition."])
        self.assertEqual(result["classification"],"unique")
        self.assertEqual(result["row_count"],1)

    def test_exact_repeated_payload(self):
        result=classify_definition_group(["same","same","same"])
        self.assertEqual(result["classification"],"exact_repeated_payload")
        self.assertEqual(result["distinct_payload_count"],1)
        self.assertEqual(result["row_count"],3)

    def test_distinct_definitions_are_preserved_as_unresolved(self):
        result=classify_definition_group(["meaning one","meaning two"])
        self.assertEqual(result["classification"],"multiple_distinct_payloads")
        self.assertEqual(result["distinct_payload_count"],2)
        self.assertTrue(all(len(x)==64 for x in result["payload_hashes"]))

    def test_empty_payloads_do_not_create_definition_hashes(self):
        result=classify_definition_group(["",None,"  "])
        self.assertEqual(result["classification"],"unique")
        self.assertEqual(result["row_count"],0)
        self.assertEqual(result["payload_hashes"],[])

if __name__=="__main__":
    unittest.main()
