#!/usr/bin/env python3
"""Require every manifest-declared upstream dependency to have a scoped lineage disposition."""
from __future__ import annotations
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

SCOPE_FIELDS = (
    "dataset_id", "dataset_version", "source_snapshot_sha256", "source_partition",
    "transformation_id", "output_channel", "distribution_model", "commercial_use",
    "jurisdiction",
)


def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def read_jsonl(path):
    rows, errors = [], 0
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line, object_pairs_hook=reject_duplicate_keys))
        except ValueError:
            rows.append(None)
            errors += 1
    return rows, errors


def scope_key(scope):
    return json.dumps({key: scope[key] for key in SCOPE_FIELDS}, sort_keys=True, separators=(",", ":"))


def validate_coverage(decisions, attestations, requirements_manifest, rights_schema, attestation_schema):
    rights_validator = Draft202012Validator(rights_schema, format_checker=FormatChecker())
    attestation_validator = Draft202012Validator(attestation_schema, format_checker=FormatChecker())
    errors = Counter()
    source_requirements = {}
    requirement_index = {}
    requirement_gate_index = {}
    invalid_source_datasets = set()
    if not isinstance(requirements_manifest, dict):
        return {
            "rights_decisions_seen": len(decisions),
            "lineage_attestations_seen": len(attestations),
            "manifest_sources_seen": 0,
            "manifest_requirements_seen": 0,
            "cleared_scopes_seen": 0,
            "cleared_scopes_with_complete_dependency_coverage": 0,
            "error_count": 1,
            "error_categories": {"requirements_manifest_invalid": 1},
            "dependency_labels_exported": False,
            "reviewer_refs_exported": False,
            "source_locators_exported": False,
            "production_authorized": False,
        }
    source_rows = requirements_manifest.get("sources", [])
    requirement_rows = requirements_manifest.get("requirements", [])
    if not isinstance(source_rows, list):
        errors["requirements_sources_invalid"] += 1
        source_rows = []
    if not isinstance(requirement_rows, list):
        errors["requirements_list_invalid"] += 1
        requirement_rows = []
    source_id_counts = Counter(
        row.get("dataset_id") for row in source_rows
        if isinstance(row, dict) and isinstance(row.get("dataset_id"), str)
    )
    duplicate_source_ids = {key for key, count in source_id_counts.items() if count > 1}
    requirement_id_counts = Counter(
        row.get("requirement_id") for row in requirement_rows
        if isinstance(row, dict) and isinstance(row.get("requirement_id"), str)
    )
    duplicate_requirement_ids = {key for key, count in requirement_id_counts.items() if count > 1}

    if requirements_manifest.get("requirements_are_clearance") is not False or requirements_manifest.get("production_authorized") is not False:
        errors["requirements_manifest_overstates_authority"] += 1
    for source in source_rows:
        if not isinstance(source, dict) or not isinstance(source.get("dataset_id"), str):
            errors["requirements_source_invalid"] += 1
            continue
        dataset_id = source["dataset_id"]
        if dataset_id in duplicate_source_ids:
            errors["duplicate_requirements_source"] += 1
            invalid_source_datasets.add(dataset_id)
            continue
        ids = source.get("requirement_ids")
        if not isinstance(ids, list) or not all(isinstance(item, str) for item in ids) or len(ids) != len(set(ids)):
            errors["requirements_source_ids_invalid"] += 1
            invalid_source_datasets.add(dataset_id)
            continue
        source_requirements[dataset_id] = set(ids)

    for requirement in requirement_rows:
        if not isinstance(requirement, dict):
            errors["requirement_invalid"] += 1
            continue
        rid, dataset_id = requirement.get("requirement_id"), requirement.get("dependent_dataset_id")
        if not isinstance(rid, str) or not isinstance(dataset_id, str):
            errors["requirement_invalid"] += 1
            if isinstance(dataset_id, str):
                invalid_source_datasets.add(dataset_id)
            continue
        if rid in duplicate_requirement_ids:
            errors["duplicate_requirement_id"] += 1
            invalid_source_datasets.add(dataset_id)
            continue
        gate = requirement.get("resolution_gate")
        if gate not in {"none", "source_provenance_required", "component_enumeration_required"}:
            errors["requirement_resolution_gate_invalid"] += 1
            invalid_source_datasets.add(dataset_id)
            continue
        requirement_index[rid] = dataset_id
        requirement_gate_index[rid] = gate
        if dataset_id not in source_requirements:
            errors["requirement_inventory_inconsistent"] += 1
        elif rid not in source_requirements[dataset_id]:
            errors["requirement_inventory_inconsistent"] += 1
            invalid_source_datasets.add(dataset_id)

    for dataset_id, ids in source_requirements.items():
        for rid in ids:
            if requirement_index.get(rid) != dataset_id:
                errors["source_requirement_reference_invalid"] += 1
                invalid_source_datasets.add(dataset_id)

    decision_by_scope = {}
    decision_id_counts = Counter(
        item.get("decision_id") for item in decisions
        if isinstance(item, dict) and isinstance(item.get("decision_id"), str)
    )
    duplicate_decision_ids = {key for key, count in decision_id_counts.items() if count > 1}
    decision_scope_counts = Counter(
        scope_key(item["scope"]) for item in decisions
        if isinstance(item, dict) and isinstance(item.get("scope"), dict)
        and all(field in item["scope"] for field in SCOPE_FIELDS)
    )
    duplicate_decision_scopes = {key for key, count in decision_scope_counts.items() if count > 1}
    for decision in decisions:
        if not isinstance(decision, dict) or list(rights_validator.iter_errors(decision)):
            errors["rights_decision_invalid"] += 1
            continue
        key = scope_key(decision["scope"])
        if decision["decision_id"] in duplicate_decision_ids:
            errors["duplicate_rights_decision_id"] += 1
            continue
        if key in duplicate_decision_scopes:
            errors["ambiguous_rights_decision_scope"] += 1
            continue
        decision_by_scope[key] = decision

    by_scope = defaultdict(list)
    attestation_id_counts = Counter(
        item.get("attestation_id") for item in attestations
        if isinstance(item, dict) and isinstance(item.get("attestation_id"), str)
    )
    duplicate_attestation_ids = {key for key, count in attestation_id_counts.items() if count > 1}
    for attestation in attestations:
        if not isinstance(attestation, dict) or list(attestation_validator.iter_errors(attestation)):
            errors["lineage_attestation_invalid"] += 1
            continue
        aid = attestation["attestation_id"]
        if aid in duplicate_attestation_ids:
            errors["duplicate_lineage_attestation_id"] += 1
            continue
        by_scope[scope_key(attestation["dependent_scope"])].append(attestation)

    duplicate_requirement_attestations = {}
    for scope_id, rows in by_scope.items():
        requirement_counts = Counter(
            requirement_id
            for row in rows
            for requirement_id in row.get("dependency_requirement_ids", [])
        )
        duplicates = {requirement_id for requirement_id, count in requirement_counts.items() if count > 1}
        if duplicates:
            errors["duplicate_requirement_attestation"] += sum(
                requirement_counts[requirement_id] for requirement_id in duplicates
            )
            duplicate_requirement_attestations[scope_id] = duplicates

    complete_scopes = 0
    cleared_scopes = [decision for decision in decision_by_scope.values()
                      if decision["status"] == "cleared_for_scope"]
    for decision in cleared_scopes:
        scope = decision["scope"]
        key = scope_key(scope)
        dataset_id = scope["dataset_id"]
        if dataset_id in invalid_source_datasets:
            errors["requirements_inventory_inconsistent_for_dataset"] += 1
            continue
        if dataset_id not in source_requirements:
            errors["dataset_missing_from_requirements_inventory"] += 1
            continue
        expected = source_requirements[dataset_id]
        rows = by_scope.get(key, [])
        if not rows:
            errors["cleared_scope_missing_dependency_dispositions"] += 1
            continue
        statuses = [row["dependency_status"] for row in rows]
        if not expected:
            if len(rows) != 1 or statuses != ["no_dependencies_confirmed"]:
                errors["no_dependency_confirmation_required"] += 1
            elif rows[0]["reviewer_role"] != "qualified_lineage_reviewer":
                errors["no_dependency_confirmation_not_qualified"] += 1
            else:
                complete_scopes += 1
            continue

        if "no_dependencies_confirmed" in statuses:
            errors["no_dependency_claim_conflicts_with_manifest"] += 1
        covered = set()
        duplicate_ids = duplicate_requirement_attestations.get(key, set())
        for row in rows:
            if row["dependency_status"] == "no_dependencies_confirmed":
                continue
            ids = set(row.get("dependency_requirement_ids", []))
            unknown = ids - expected
            if unknown:
                errors["attestation_references_unknown_requirement"] += len(unknown)
            eligible_ids = (ids & expected) - duplicate_ids
            if row["dependency_status"] == "resolved_dependency":
                gated_ids = {
                    requirement_id for requirement_id in eligible_ids
                    if requirement_gate_index.get(requirement_id) != "none"
                }
                if gated_ids:
                    errors["dependency_resolution_gate_unmet"] += len(gated_ids)
                covered.update(eligible_ids - gated_ids)
            if row["dependency_status"] == "unresolved_dependency":
                errors["manifest_dependency_unresolved"] += 1
        missing = expected - covered
        if missing:
            errors["manifest_dependencies_missing_attestation"] += len(missing)
        elif "unresolved_dependency" not in statuses and "no_dependencies_confirmed" not in statuses:
            complete_scopes += 1

    for key in by_scope:
        if key not in decision_by_scope:
            errors["attestation_scope_has_no_rights_decision"] += 1

    return {
        "rights_decisions_seen": len(decisions),
        "lineage_attestations_seen": len(attestations),
        "manifest_sources_seen": len(source_requirements),
        "manifest_requirements_seen": len(requirement_index),
        "cleared_scopes_seen": len(cleared_scopes),
        "cleared_scopes_with_complete_dependency_coverage": complete_scopes,
        "error_count": sum(errors.values()),
        "error_categories": dict(sorted(errors.items())),
        "dependency_labels_exported": False,
        "reviewer_refs_exported": False,
        "source_locators_exported": False,
        "production_authorized": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rights-decisions", type=Path, required=True)
    parser.add_argument("--attestations", type=Path, required=True)
    parser.add_argument("--requirements", type=Path, default=Path("data/research/lineage_dependency_requirements_2026-12-15.json"))
    parser.add_argument("--rights-schema", type=Path, default=Path("schemas/rights-decision.schema.json"))
    parser.add_argument("--attestation-schema", type=Path, default=Path("schemas/lineage-dependency-attestation.schema.json"))
    args = parser.parse_args()
    try:
        requirements = json.loads(args.requirements.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
        rights_schema = json.loads(args.rights_schema.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
        attestation_schema = json.loads(args.attestation_schema.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
        Draft202012Validator.check_schema(rights_schema)
        Draft202012Validator.check_schema(attestation_schema)
        decisions, d_errors = read_jsonl(args.rights_decisions)
        attestations, a_errors = read_jsonl(args.attestations)
        summary = validate_coverage(decisions, attestations, requirements, rights_schema, attestation_schema)
        parse_errors = d_errors + a_errors
        summary["invalid_json_lines"] = parse_errors
        summary["error_count"] += parse_errors
        if parse_errors:
            summary["error_categories"]["invalid_json_line"] = parse_errors
        print(json.dumps(summary, indent=2))
        return 1 if summary["error_count"] else 0
    except (OSError, ValueError, json.JSONDecodeError):
        parser.error("invalid requirements, decision ledger or schema")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
