import unittest, hashlib, json
from research.datasets.linguabase_duplicate_payload_logic import analyze_duplicate_group

def rows(*payloads):
    return [{"row":i+1,"row_hash":str(i+1).zfill(64),"payload":payload}
            for i,payload in enumerate(payloads)]

class LinguabaseDuplicatePayloadLogicTests(unittest.TestCase):
    def analyze(self,name,payloads,fields):
        return analyze_duplicate_group(name,"fixture.parquet",["word"],("bank",),rows(*payloads),fields)

    def test_identical_payloads_are_classified_without_dropping_rows(self):
        result=self.analyze("senses",[{"labels":["one"]},{"labels":["one"]}],["labels"])
        self.assertEqual(result["classification"],"identical_payload")
        self.assertEqual(result["queue"][0]["duplicate_payload_class"],"identical_payload")
        self.assertEqual(result["queue"][0]["differing_payload_fields"],[])
        self.assertEqual(len(result["queue"]),2)
        self.assertEqual(result["differing_fields"],[])

    def test_list_conflicts_report_intersection_and_union(self):
        result=self.analyze("associations",[{"items":["a","b"]},{"items":["b","c"]}],["items"])
        self.assertEqual(result["classification"],"list_only_conflict")
        self.assertEqual(result["queue"][0]["duplicate_payload_class"],"list_only_conflict")
        self.assertEqual(result["queue"][0]["differing_payload_fields"],["items"])
        self.assertEqual(result["list_metrics"]["items_shared_items_total"],1)
        self.assertEqual(result["list_metrics"]["items_union_items_total"],3)
        self.assertEqual(len(result["queue"]),2)

    def test_scalar_conflicts_are_not_averaged(self):
        result=self.analyze("vocabulary",[{"score":1},{"score":2}],["score"])
        self.assertEqual(result["classification"],"scalar_only_conflict")
        self.assertEqual(result["scalar_metrics"]["score_groups_differ"],1)

    def test_mixed_conflicts_are_separated(self):
        result=self.analyze("scores",[{"labels":["a"],"score":1},{"labels":["b"],"score":2}],["labels","score"])
        self.assertEqual(result["classification"],"mixed_conflict")
        self.assertIn("labels",result["differing_fields"])
        self.assertIn("score",result["differing_fields"])

    def test_type_conflict_is_mixed_even_when_first_row_is_a_list(self):
        result=self.analyze("associations",[{"items":["a"]},{"items":"a"}],["items"])
        self.assertEqual(result["classification"],"mixed_conflict")

    def test_type_conflict_is_mixed_even_when_first_row_is_a_scalar(self):
        result=self.analyze("associations",[{"items":"a"},{"items":["a"]}],["items"])
        self.assertEqual(result["classification"],"mixed_conflict")

    def test_topics_are_preserved_as_distinct_group_candidates(self):
        result=self.analyze("topics",[{"members":["a"]},{"members":["b"]}],["members"])
        self.assertIn("preserve each source row as a separate group candidate",result["queue"][0]["reason"])

    def test_duplicate_key_hash_is_stable_and_key_only(self):
        result=self.analyze("vocabulary",[{"score":1},{"score":2}],["score"])
        expected=hashlib.sha256(json.dumps({"key_columns":["word"],"key":("bank",)},
            ensure_ascii=False,sort_keys=True,default=str,separators=(",",":")).encode("utf-8")).hexdigest()
        self.assertEqual(result["queue"][0]["duplicate_key_hash"],expected)

    def test_queue_has_no_raw_payload_or_key_values(self):
        result=self.analyze("associations",[{"items":["secret-word"]},{"items":["other-secret"]}],["items"])
        encoded=str(result["queue"])
        self.assertNotIn("secret-word",encoded)
        self.assertNotIn("other-secret",encoded)
        self.assertNotIn("bank",encoded)
        self.assertIn("source_record_hash",encoded)
        self.assertIn("duplicate_group_hash",encoded)

if __name__=="__main__":
    unittest.main()
