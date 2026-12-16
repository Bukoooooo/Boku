"""Synthetic-only tests for complete coverage of source-manifest dependency requirements."""
import unittest
import json
from pathlib import Path

from research.datasets.validate_lineage_requirement_coverage import validate_coverage
from research.datasets.test_rights_dependency_closure import scope, decision, attestation

ROOT = Path(__file__).resolve().parents[2]
RIGHTS_SCHEMA = json.loads((ROOT / "schemas/rights-decision.schema.json").read_text())
ATTESTATION_SCHEMA = json.loads((ROOT / "schemas/lineage-dependency-attestation.schema.json").read_text())

REQ1 = "req:downstream:001"
REQ2 = "req:downstream:002"


def requirements(ids=(REQ1, REQ2)):
    rows = [{"requirement_id": rid, "dependent_dataset_id": "downstream",
             "dependency_label": "Synthetic declared dependency", "resolution_gate": "none", "declared_by": ["fixture"],
             "review_status": "requires_lineage_review"} for rid in ids]
    return {
        "requirements": rows,
        "sources": [
            {"dataset_id": "downstream", "requirement_ids": list(ids),
             "no_dependencies_declared_in_registers": False,
             "human_no_dependency_confirmation_still_required": False},
            {"dataset_id": "upstream", "requirement_ids": [],
             "no_dependencies_declared_in_registers": True,
             "human_no_dependency_confirmation_still_required": True},
        ],
        "requirements_are_clearance": False,
        "production_authorized": False,
    }


def fixtures(requirement_ids=(REQ1, REQ2)):
    parent, upstream = scope("downstream", suffix="1"), scope("upstream", suffix="2")
    rights = [decision(parent), decision(upstream, did="b" * 32)]
    attestations = [
        attestation(parent, status="resolved_dependency",
                    dependency=scope(f"upstream-{index}", suffix=str(index + 2)),
                    requirement_ids=[rid], aid=f"{index + 1:032x}")
        for index, rid in enumerate(requirement_ids)
    ]
    attestations.append(attestation(upstream))
    return rights, attestations


def run(rights, attestations, inventory=None):
    return validate_coverage(rights, attestations, inventory if inventory is not None else requirements(),
                             RIGHTS_SCHEMA, ATTESTATION_SCHEMA)


class LineageRequirementCoverageTests(unittest.TestCase):
    def test_complete_manifest_requirement_coverage_passes(self):
        rights, attestations = fixtures()
        result = run(rights, attestations)
        self.assertEqual(result["error_count"], 0)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 2)

    def test_missing_or_unknown_resolution_gate_invalidates_source_inventory(self):
        inventory = requirements()
        del inventory["requirements"][0]["resolution_gate"]
        rights, attestations = fixtures()
        result = run(rights, attestations, inventory)
        self.assertEqual(result["error_categories"]["requirement_resolution_gate_invalid"], 1)
        self.assertEqual(result["error_categories"]["requirements_inventory_inconsistent_for_dataset"], 1)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 1)

    def test_resolved_attestation_cannot_clear_open_component_enumeration_gate(self):
        inventory = requirements()
        inventory["requirements"][0]["resolution_gate"] = "component_enumeration_required"
        rights, attestations = fixtures()
        result = run(rights, attestations, inventory)
        self.assertEqual(result["error_categories"]["dependency_resolution_gate_unmet"], 1)
        self.assertEqual(result["error_categories"]["manifest_dependencies_missing_attestation"], 1)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 1)

    def test_missing_requirement_attestation_fails(self):
        rights, attestations = fixtures([REQ1])
        result = run(rights, attestations)
        self.assertEqual(result["error_categories"]["manifest_dependencies_missing_attestation"], 1)

    def test_unknown_requirement_reference_fails(self):
        rights, attestations = fixtures()
        attestations[0]["dependency_requirement_ids"] = ["req:downstream:999"]
        result = run(rights, attestations)
        self.assertEqual(result["error_categories"]["attestation_references_unknown_requirement"], 1)

    def test_one_attestation_cannot_cover_multiple_upstream_requirements(self):
        rights, attestations = fixtures()
        attestations[0]["dependency_requirement_ids"] = [REQ1, REQ2]
        result = run(rights, attestations)
        self.assertEqual(result["error_categories"]["lineage_attestation_invalid"], 1)
        self.assertEqual(result["error_categories"]["manifest_dependencies_missing_attestation"], 1)

    def test_duplicate_attestations_for_one_requirement_invalidate_every_occurrence(self):
        rights, attestations = fixtures()
        duplicate = dict(attestations[0])
        duplicate["attestation_id"] = "f" * 32
        attestations.append(duplicate)
        result = run(rights, attestations)
        self.assertEqual(result["error_categories"]["duplicate_requirement_attestation"], 2)
        self.assertEqual(result["error_categories"]["manifest_dependencies_missing_attestation"], 1)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 1)

    def test_unresolved_manifest_dependency_blocks_coverage(self):
        rights, attestations = fixtures()
        attestations[0] = attestation(
            rights[0]["scope"], status="unresolved_dependency",
            reviewer="source_maintainer", requirement_ids=[REQ1], aid="e" * 32,
        )
        result = run(rights, attestations)
        self.assertEqual(result["error_categories"]["manifest_dependency_unresolved"], 1)

    def test_duplicate_rights_decision_ids_invalidate_every_scope(self):
        rights, attestations = fixtures()
        rights[1]["decision_id"] = rights[0]["decision_id"]
        result = run(rights, attestations)
        self.assertEqual(result["error_categories"]["duplicate_rights_decision_id"], 2)
        self.assertEqual(result["cleared_scopes_seen"], 0)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 0)

    def test_duplicate_rights_scopes_invalidate_every_decision(self):
        parent = scope("downstream", suffix="1")
        rights = [decision(parent), decision(parent, did="b" * 32)]
        attestations = [attestation(parent, status="no_dependencies_confirmed")]
        result = run(rights, attestations, requirements(()))
        self.assertEqual(result["error_categories"]["ambiguous_rights_decision_scope"], 2)
        self.assertEqual(result["cleared_scopes_seen"], 0)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 0)

    def test_duplicate_attestation_ids_invalidate_every_occurrence(self):
        rights, attestations = fixtures()
        duplicate = dict(attestations[0])
        attestations.append(duplicate)
        result = run(rights, attestations)
        self.assertEqual(result["error_categories"]["duplicate_lineage_attestation_id"], 2)
        self.assertEqual(result["error_categories"]["manifest_dependencies_missing_attestation"], 1)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 1)

    def test_no_dependency_source_requires_qualified_confirmation(self):
        upstream = scope("upstream", suffix="2")
        result = run([decision(upstream, did="b" * 32)], [attestation(upstream)],
                     requirements(( )))
        self.assertEqual(result["error_count"], 0)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 1)

    def test_no_dependency_claim_conflicts_with_declared_requirements(self):
        rights, attestations = fixtures()
        attestations[0] = attestation(rights[0]["scope"])
        result = run(rights, attestations)
        self.assertEqual(result["error_categories"]["no_dependency_claim_conflicts_with_manifest"], 1)

    def test_missing_no_dependency_confirmation_fails(self):
        upstream = scope("upstream", suffix="2")
        result = run([decision(upstream, did="b" * 32)], [], requirements(()))
        self.assertEqual(result["error_categories"]["cleared_scope_missing_dependency_dispositions"], 1)

    def test_duplicate_requirement_id_fails_closed_for_affected_dataset(self):
        inventory = requirements()
        inventory["requirements"].append(dict(inventory["requirements"][0]))
        rights, attestations = fixtures()
        result = run(rights, attestations, inventory)
        self.assertEqual(result["error_categories"]["duplicate_requirement_id"], 2)
        self.assertEqual(result["error_categories"]["requirements_inventory_inconsistent_for_dataset"], 1)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 1)

    def test_duplicate_source_inventory_ids_invalidate_every_source_row(self):
        inventory = requirements()
        inventory["sources"].append(dict(inventory["sources"][0]))
        rights, attestations = fixtures()
        result = run(rights, attestations, inventory)
        self.assertEqual(result["error_categories"]["duplicate_requirements_source"], 2)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 1)

    def test_malformed_source_requirement_ids_fail_closed_without_crashing(self):
        inventory = requirements()
        inventory["sources"][0]["requirement_ids"] = [REQ1, {"unexpected": "not a string ID"}]
        rights, attestations = fixtures()
        result = run(rights, attestations, inventory)
        self.assertEqual(result["error_categories"]["requirements_source_ids_invalid"], 1)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 1)

    def test_non_object_requirements_manifest_fails_closed(self):
        rights, attestations = fixtures()
        result = run(rights, attestations, [])
        self.assertEqual(result["error_categories"]["requirements_manifest_invalid"], 1)
        self.assertEqual(result["cleared_scopes_with_complete_dependency_coverage"], 0)

    def test_missing_source_inventory_entry_fails(self):
        inventory = requirements()
        inventory["sources"] = [row for row in inventory["sources"] if row["dataset_id"] != "downstream"]
        rights, attestations = fixtures()
        result = run(rights, attestations, inventory)
        self.assertEqual(result["error_categories"]["dataset_missing_from_requirements_inventory"], 1)


if __name__ == "__main__":
    unittest.main()
