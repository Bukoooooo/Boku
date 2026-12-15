"""Synthetic tests for exact-scope rights decision validation."""
import unittest
from research.datasets.validate_rights_decisions import SCOPE_FIELDS, validate

SCHEMA = {
    "$schema":"https://json-schema.org/draft/2020-12/schema",
    "type":"object","additionalProperties":False,
    "required":["decision_id","scope","status","reviewer_role","reviewer_ref","rationale","evidence_refs","conditions","reviewed_at_utc","policy_version"],
    "properties":{
        "decision_id":{"type":"string","pattern":"^[a-f0-9]{32,64}$"},
        "scope":{"type":"object","additionalProperties":False,"required":list(SCOPE_FIELDS),"properties":{
            "dataset_id":{"type":"string"},"dataset_version":{"type":"string"},
            "source_snapshot_sha256":{"type":"string","pattern":"^[a-f0-9]{64}$"},
            "source_partition":{"type":"string"},"transformation_id":{"type":"string"},
            "output_channel":{"enum":["private_research","public_repository","web_application","mobile_application","public_download","internal_service"]},
            "distribution_model":{"enum":["noncommercial","commercial","mixed","undecided"]},
            "commercial_use":{"enum":["yes","no","unknown"]},"jurisdiction":{"type":"string"}}},
        "status":{"enum":["cleared_for_scope","blocked","conditional","needs_review","not_applicable"]},
        "reviewer_role":{"enum":["qualified_rights_reviewer","source_maintainer","project_owner","technical_reviewer"]},
        "reviewer_ref":{"type":"string","minLength":1},"rationale":{"type":"string","minLength":1},
        "evidence_refs":{"type":"array","minItems":1,"items":{"type":"string"}},
        "conditions":{"type":"array","items":{"type":"string"}},
        "reviewed_at_utc":{"type":"string","format":"date-time","pattern":"^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}Z$"},
        "policy_version":{"type":"string","minLength":1}}}
SCOPE = {
    "dataset_id":"sample","dataset_version":"v1","source_snapshot_sha256":"a"*64,
    "source_partition":"english-derivation","transformation_id":"normalizer-v1",
    "output_channel":"web_application","distribution_model":"noncommercial",
    "commercial_use":"no","jurisdiction":"US"
}
def decision(**changes):
    row={"decision_id":"b"*32,"scope":dict(SCOPE),"status":"cleared_for_scope",
         "reviewer_role":"qualified_rights_reviewer","reviewer_ref":"reviewer-01",
         "rationale":"Synthetic fixture only.","evidence_refs":["evidence:fixture"],
         "conditions":[],"reviewed_at_utc":"2026-12-15T00:00:00Z","policy_version":"rights-v1"}
    row.update(changes)
    return row

class RightsDecisionTests(unittest.TestCase):
    def test_valid_exact_scope_clearance(self):
        summary, errors=validate([decision()],SCHEMA,SCOPE)
        self.assertEqual(summary["valid_decisions"],1)
        self.assertFalse(errors)
    def test_scope_mismatch_fails_closed(self):
        row=decision(); row["scope"]["source_partition"]="other"
        _,errors=validate([row],SCHEMA,SCOPE)
        self.assertEqual(errors[0]["category"],"exact_scope_mismatch")
    def test_clearance_requires_qualified_reviewer(self):
        row=decision(reviewer_role="project_owner")
        _,errors=validate([row],SCHEMA,SCOPE)
        self.assertEqual(errors[0]["category"],"clearance_requires_qualified_rights_reviewer")
    def test_undecided_distribution_cannot_be_cleared(self):
        scope=dict(SCOPE,distribution_model="undecided")
        row=decision(scope=scope)
        _,errors=validate([row],SCHEMA,scope)
        self.assertEqual(errors[0]["category"],"cannot_clear_undecided_distribution_model")
    def test_unknown_commercial_use_cannot_be_cleared(self):
        scope=dict(SCOPE,commercial_use="unknown")
        row=decision(scope=scope)
        _,errors=validate([row],SCHEMA,scope)
        self.assertEqual(errors[0]["category"],"cannot_clear_unknown_commercial_use")
    def test_conditional_requires_conditions(self):
        row=decision(status="conditional")
        _,errors=validate([row],SCHEMA,SCOPE)
        self.assertEqual(errors[0]["category"],"conditional_decision_requires_conditions")
    def test_duplicate_decision_ids_fail(self):
        _,errors=validate([decision(),decision()],SCHEMA,SCOPE)
        self.assertEqual(errors[0]["category"],"duplicate_decision_id")
    def test_scope_must_be_exactly_nine_fields(self):
        self.assertEqual(len(SCOPE_FIELDS),9)

if __name__=="__main__":
    unittest.main()
