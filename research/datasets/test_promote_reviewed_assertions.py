import unittest
import json
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker
from research.datasets.promote_reviewed_assertions import promote

class PromotionTests(unittest.TestCase):
    def setUp(self):
        self.assertion={"assertion_id":"assertion:0000001","assertion_kind":"derivation",
          "source":{"dataset_id":"morphynet","dataset_version":"v1","source_file":"x.tsv","source_record_locator":"row:1",
            "source_record_hash":"a"*64,"source_snapshot_sha256":"b"*64,
            "transformation_id":"boku-dataset-assertion-normalization-v1","licence_id":"CC-BY-SA-3.0","attribution_id":"attr-1"},
          "subject":{"form":"teach","language":"en","boku_pos":["verb"]},
          "object":{"form":"teacher","language":"en","boku_pos":["noun"]},
          "relation":{"relation_type":"agent_noun","direction":"subject_to_object","affix_surface":"-er","affix_canonical":"-er","feature_bundle":["agent","noun-forming"],"semantic_label":"agent noun"},
          "validation":{"status":"candidate"}}
        self.decision={"assertion_id":"assertion:0000001","decision_id":"c"*32,"status":"accepted",
          "reviewer_ref":"reviewer-1","reviewed_at":"2026-12-22T10:00:00Z","rationale":"Clear derivational relation",
          "evidence_refs":["private-review:row-1"],"source_partition":"x.tsv"}
        self.rights={"status":"cleared_for_this_distribution","decision_id":"d"*32,"dataset_id":"morphynet",
          "dataset_version":"v1","source_snapshot_sha256":"b"*64,"source_partition":"x.tsv",
          "transformation_id":"boku-dataset-assertion-normalization-v1","output_channel":"web_application",
          "distribution_model":"noncommercial","commercial_use":"no","jurisdiction":"SA"}
        self.scope=dict(output_channel="web_application",distribution_model="noncommercial",commercial_use="no",jurisdiction="SA")
    def test_valid_explicit_review_and_rights(self):
        result,summary=promote([self.assertion],[self.decision],[self.rights],**self.scope)
        self.assertEqual(summary["promoted"],1)
        self.assertFalse(result["production_authorized"])
        self.assertEqual(result["relationships"][0]["subject"]["form"],"teach")
        relation = result["relationships"][0]["relation"]
        self.assertEqual(relation["affix_surface"], "-er")
        self.assertEqual(relation["affix_canonical"], "-er")
        self.assertEqual(relation["feature_bundle"], ["agent", "noun-forming"])
        self.assertEqual(relation["semantic_label"], "agent noun")
    def test_output_conforms_to_staging_schema(self):
        result, _ = promote([self.assertion],[self.decision],[self.rights],**self.scope)
        schema = json.loads(Path("schemas/word-relationship-index.schema.json").read_text(encoding="utf-8"))
        errors = list(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(result))
        self.assertEqual(errors, [])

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
    def test_reviewer_cannot_override_source_partition(self):
        d={**self.decision,"source_partition":"other.tsv"}
        with self.assertRaisesRegex(ValueError,"exactly match assertion source_file"):
            promote([self.assertion],[d],[self.rights],**self.scope)

    def test_malformed_source_hash_fails(self):
        a={**self.assertion,"source":{**self.assertion["source"],"source_record_hash":"not-a-hash"}}
        with self.assertRaisesRegex(ValueError,"SHA-256"):
            promote([a],[self.decision],[self.rights],**self.scope)
    def test_missing_pos_fails(self):
        a={**self.assertion,"subject":{**self.assertion["subject"],"boku_pos":["unknown"]}}
        with self.assertRaisesRegex(ValueError,"POS"):
            promote([a],[self.decision],[self.rights],**self.scope)
    def test_unsupported_kind_fails(self):
        a={**self.assertion,"assertion_kind":"family_candidate"}
        with self.assertRaisesRegex(ValueError,"not promotable"):
            promote([a],[self.decision],[self.rights],**self.scope)

if __name__=="__main__": unittest.main()
