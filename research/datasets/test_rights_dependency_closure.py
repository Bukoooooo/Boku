from research.datasets.source_snapshot_identity import TRANSFORMATION_ID
"""Synthetic-only tests for complete upstream rights dependency closure."""
import copy
import unittest
from pathlib import Path
import json

from research.datasets.validate_rights_dependency_closure import validate

ROOT = Path(__file__).resolve().parents[2]
RIGHTS_SCHEMA = json.loads((ROOT / "schemas/rights-decision.schema.json").read_text())
ATTESTATION_SCHEMA = json.loads((ROOT / "schemas/lineage-dependency-attestation.schema.json").read_text())

def scope(dataset="downstream", version="v1", suffix="1"):
    return {
        "dataset_id": dataset,
        "dataset_version": version,
        "source_snapshot_sha256": suffix * 64,
        "source_partition": "synthetic-partition",
        "transformation_id": TRANSFORMATION_ID,
        "output_channel": "web_application",
        "distribution_model": "noncommercial",
        "commercial_use": "no",
        "jurisdiction": "US",
    }

def decision(sc, status="cleared_for_scope", reviewer="qualified_rights_reviewer", did=None):
    return {
        "decision_id": did or ("a" if sc["dataset_id"] == "downstream" else "b") * 32,
        "scope": dict(sc),
        "status": status,
        "reviewer_role": reviewer,
        "reviewer_ref": "synthetic-reviewer",
        "rationale": "Synthetic fixture only; not a real clearance.",
        "evidence_refs": ["fixture:evidence"],
        "conditions": [],
        "reviewed_at_utc": "2026-12-15T00:00:00Z",
        "policy_version": "synthetic-rights-v1",
    }

def attestation(dependent, status="no_dependencies_confirmed", dependency=None, reviewer="qualified_lineage_reviewer", aid=None, requirement_ids=None):
    row = {
        "attestation_id": aid or ("c" if dependent["dataset_id"] == "downstream" else "d") * 32,
        "dependent_scope": dict(dependent),
        "dependency_status": status,
        "reviewer_role": reviewer,
        "reviewer_ref": "synthetic-lineage-reviewer",
        "rationale": "Synthetic fixture only; not a real lineage finding.",
        "evidence_refs": ["fixture:lineage"],
    }
    if dependency is not None:
        row["dependency_scope"] = dict(dependency)
    if status in {"resolved_dependency", "unresolved_dependency"}:
        row["dependency_requirement_ids"] = requirement_ids or ["req:synthetic:001"]
    return row

def run(decisions, attestations):
    return validate(decisions, attestations, RIGHTS_SCHEMA, ATTESTATION_SCHEMA)

class RightsDependencyClosureTests(unittest.TestCase):
    def test_confirmed_no_dependencies_passes(self):
        sc = scope()
        result = run([decision(sc)], [attestation(sc)])
        self.assertEqual(result["error_count"], 0)
        self.assertEqual(result["cleared_scopes_with_resolved_closure"], 1)

    def test_missing_attestation_fails(self):
        sc = scope()
        result = run([decision(sc)], [])
        self.assertEqual(result["error_categories"]["cleared_scope_missing_lineage_attestation"], 1)

    def test_unresolved_dependency_blocks_clearance(self):
        sc = scope()
        result = run([decision(sc)], [attestation(sc, status="unresolved_dependency", reviewer="source_maintainer")])
        self.assertEqual(result["error_categories"]["cleared_scope_has_unresolved_dependency"], 1)

    def test_resolved_dependency_requires_its_own_closure(self):
        parent, dep = scope("downstream", suffix="1"), scope("upstream", suffix="2")
        result = run(
            [decision(parent), decision(dep, did="b" * 32)],
            [attestation(parent, status="resolved_dependency", dependency=dep),
             attestation(dep)],
        )
        self.assertEqual(result["error_count"], 0)
        self.assertEqual(result["cleared_scopes_with_resolved_closure"], 2)

    def test_missing_dependency_rights_decision_fails(self):
        parent, dep = scope("downstream", suffix="1"), scope("upstream", suffix="2")
        result = run([decision(parent)], [attestation(parent, status="resolved_dependency", dependency=dep)])
        self.assertEqual(result["error_categories"]["dependency_rights_decision_missing"], 1)

    def test_noncleared_dependency_fails(self):
        parent, dep = scope("downstream", suffix="1"), scope("upstream", suffix="2")
        result = run(
            [decision(parent), decision(dep, status="needs_review", did="b" * 32)],
            [attestation(parent, status="resolved_dependency", dependency=dep)],
        )
        self.assertEqual(result["error_categories"]["dependency_rights_decision_not_cleared"], 1)

    def test_distribution_context_mismatch_fails(self):
        parent, dep = scope("downstream", suffix="1"), scope("upstream", suffix="2")
        dep["commercial_use"] = "yes"
        result = run(
            [decision(parent), decision(dep, did="b" * 32)],
            [attestation(parent, status="resolved_dependency", dependency=dep)],
        )
        self.assertEqual(result["error_categories"]["dependency_distribution_context_mismatch"], 1)


    def test_resolved_dependency_requires_qualified_lineage_reviewer(self):
        parent, dep = scope("downstream", suffix="1"), scope("upstream", suffix="2")
        result = run(
            [decision(parent), decision(dep, did="b" * 32)],
            [attestation(parent, status="resolved_dependency", dependency=dep, reviewer="technical_reviewer"),
             attestation(dep)],
        )
        self.assertEqual(result["error_categories"]["attestation_invalid"], 1)

    def test_duplicate_rights_decision_ids_invalidate_every_record(self):
        parent, dep = scope("downstream", suffix="1"), scope("upstream", suffix="2")
        first = decision(parent)
        second = decision(dep, did=first["decision_id"])
        result = run([first, second], [attestation(parent), attestation(dep)])
        self.assertEqual(result["valid_rights_decisions_indexed"], 0)
        self.assertEqual(result["error_categories"]["duplicate_rights_decision_id"], 2)
        self.assertEqual(result["cleared_scopes_seen"], 0)

    def test_duplicate_rights_scopes_invalidate_every_decision(self):
        sc = scope()
        first = decision(sc)
        second = decision(sc, did="b" * 32)
        result = run([first, second], [attestation(sc)])
        self.assertEqual(result["valid_rights_decisions_indexed"], 0)
        self.assertEqual(result["error_categories"]["ambiguous_rights_decision_scope"], 2)
        self.assertEqual(result["cleared_scopes_seen"], 0)

    def test_duplicate_attestation_ids_invalidate_every_attestation(self):
        sc = scope()
        first = attestation(sc)
        second = copy.deepcopy(first)
        result = run([decision(sc)], [first, second])
        self.assertEqual(result["error_categories"]["duplicate_attestation_id"], 2)
        self.assertEqual(result["error_categories"]["cleared_scope_missing_lineage_attestation"], 1)
        self.assertEqual(result["cleared_scopes_with_resolved_closure"], 0)

    def test_dependency_cycle_fails(self):
        a, b = scope("downstream", suffix="1"), scope("upstream", suffix="2")
        result = run(
            [decision(a), decision(b, did="b" * 32)],
            [attestation(a, status="resolved_dependency", dependency=b),
             attestation(b, status="resolved_dependency", dependency=a)],
        )
        self.assertEqual(result["error_categories"]["lineage_dependency_cycle"], 1)

    def test_dependency_free_claim_requires_qualified_reviewer(self):
        sc = scope()
        result = run([decision(sc)], [attestation(sc, reviewer="technical_reviewer")])
        self.assertEqual(result["error_categories"]["attestation_invalid"], 1)

if __name__ == "__main__":
    unittest.main()
