import unittest
from research.datasets.promote_reviewed_assertions import promote

class PromotionTests(unittest.TestCase):
    def setUp(self):
        self.assertion={"assertion_id":"assertion:0000001","assertion_kind":"derivation",
          "source":{"dataset_id":"morphynet","dataset_version":"v1","source_file":"x.tsv","source_record_locator":"row:1",
            "source_record_hash":"a"*64,"source_snapshot_sha256":"b"*64,
            "transformation_id":"boku-dataset-assertion-normalization-v1","licence_id":"CC-BY-SA-3.0","attribution_id":"attr-1"},
          "subject":{"form":"teach","language":"en","boku_pos":["verb"]},
          "object":{"form":"teacher","language":"en","boku_pos":["noun"]},
          "relation":{"relation_type":"agent_noun","direction":"subject_to_object"},
          "validation":{"status":"candidate"}}
        self.decision={"assertion_id":"assertion:0000001","decision_id":"review-1","status":"accepted",
          "reviewer_ref":"reviewer-1","reviewed_at":"2026-12-22T10:00:00Z","rationale":"Clear derivational relation",
          "evidence_refs":["private-review:row-1"],"source_partition":"derivations"}
        self.rights={"status":"cleared_for_this_distribution","decision_id":"rights-1","dataset_id":"morphynet",
          "dataset_version":"v1","source_snapshot_sha256":"b"*64,"source_partition":"derivations",
          "transformation_id":"boku-dataset-assertion-normalization-v1","output_channel":"web_application",
          "distribution_model":"noncommercial","commercial_use":"no","jurisdiction":"SA"}
        self.scope=dict(output_channel="web_application",distribution_model="noncommercial",commercial_use="no",jurisdiction="SA")
    def test_valid_explicit_review_and_rights(self):
        result,summary=promote([self.assertion],[self.decision],[self.rights],**self.scope)
        self.assertEqual(summary["promoted"],1)
        self.assertFalse(result["production_authorized"])
        self.assertEqual(result["relationships"][0]["subject"]["form"],"teach")
    def test_unreviewed_is_not_promoted(self):
        d={**self.decision,"status":"defer"}
        result,summary=promote([self.assertion],[d],[self.rights],**self.scope)
        self.assertEqual(result["relationships"],[])
    def test_missing_exact_rights_fails(self):
        with self.assertRaisesRegex(ValueError,"exact-scope"):
            promote([self.assertion],[self.decision],[],**self.scope)
    def test_rights_for_other_channel_fails(self):
        r={**self.rights,"output_channel":"public_repository"}
        with self.assertRaisesRegex(ValueError,"exact-scope"):
            promote([self.assertion],[self.decision],[r],**self.scope)
    def test_duplicate_decisions_fail(self):
        with self.assertRaisesRegex(ValueError,"duplicates/conflicts"):
            promote([self.assertion],[self.decision,self.decision],[self.rights],**self.scope)
    def test_missing_pos_fails(self):
        a={**self.assertion,"subject":{**self.assertion["subject"],"boku_pos":["unknown"]}}
        with self.assertRaisesRegex(ValueError,"POS"):
            promote([a],[self.decision],[self.rights],**self.scope)
    def test_unsupported_kind_fails(self):
        a={**self.assertion,"assertion_kind":"family_candidate"}
        with self.assertRaisesRegex(ValueError,"not promotable"):
            promote([a],[self.decision],[self.rights],**self.scope)

if __name__=="__main__": unittest.main()
