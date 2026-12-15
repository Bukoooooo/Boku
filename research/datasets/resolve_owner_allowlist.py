#!/usr/bin/env python3
"""Resolve an explicit owner allowlist only after assertion, rights and lineage gates pass."""
from __future__ import annotations
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

try:
    from research.datasets.validate_assertion_rights_mappings import validate as validate_mappings
    from research.datasets.validate_rights_dependency_closure import validate as validate_dependency_closure
    from research.datasets.validate_lineage_requirement_coverage import validate_coverage as validate_requirement_coverage
except ModuleNotFoundError:
    from validate_assertion_rights_mappings import validate as validate_mappings
    from validate_rights_dependency_closure import validate as validate_dependency_closure
    from validate_lineage_requirement_coverage import validate_coverage as validate_requirement_coverage

try:
    from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index
except ModuleNotFoundError:
    from source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index


def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def read_jsonl(path):
    records, parse_errors = [], 0
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            records.append(json.loads(line, object_pairs_hook=reject_duplicate_keys))
        except ValueError:
            records.append(None)
            parse_errors += 1
    return records, parse_errors


def assertion_digest(assertion):
    payload = json.dumps(assertion, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def resolve(assertions, rights_decisions, mappings, attestations, owner_decisions, human_decisions, lineage_requirements,
            assertion_schema, rights_schema, mapping_schema, attestation_schema, owner_schema, human_schema,
            snapshot_digest_index=None, dataset_version_index=None):
    errors = Counter()
    assertion_validator = Draft202012Validator(assertion_schema, format_checker=FormatChecker())
    owner_validator = Draft202012Validator(owner_schema, format_checker=FormatChecker())

    assertion_index = {}
    for assertion in assertions:
        if not isinstance(assertion, dict) or list(assertion_validator.iter_errors(assertion)):
            errors["assertion_invalid"] += 1
            continue
        aid = assertion["assertion_id"]
        if aid in assertion_index:
            errors["duplicate_assertion_id"] += 1
        else:
            assertion_index[aid] = assertion

    mapping_summary = validate_mappings(
        assertions, rights_decisions, mappings, human_decisions,
        mapping_schema, assertion_schema, rights_schema, human_schema, snapshot_digest_index, dataset_version_index
    )
    closure_summary = validate_dependency_closure(
        rights_decisions, attestations, rights_schema, attestation_schema
    )
    requirement_summary = validate_requirement_coverage(
        rights_decisions, attestations, lineage_requirements, rights_schema, attestation_schema
    )
    if mapping_summary["error_count"]:
        errors["assertion_rights_mapping_gate_failed"] += mapping_summary["error_count"]
    if closure_summary["error_count"]:
        errors["rights_dependency_closure_gate_failed"] += closure_summary["error_count"]
    if requirement_summary["error_count"]:
        errors["lineage_requirement_coverage_gate_failed"] += requirement_summary["error_count"]

    mapping_index = {}
    for mapping in mappings:
        if isinstance(mapping, dict) and isinstance(mapping.get("assertion_id"), str):
            if mapping["assertion_id"] in mapping_index:
                errors["duplicate_mapping_for_owner_resolution"] += 1
            else:
                mapping_index[mapping["assertion_id"]] = mapping

    decision_index = {}
    for decision in rights_decisions:
        if isinstance(decision, dict) and isinstance(decision.get("decision_id"), str):
            decision_index[decision["decision_id"]] = decision

    seen_approval_ids, seen_assertion_ids = set(), set()
    status_counts = Counter()
    owner_approved = 0
    for owner_decision in owner_decisions:
        if not isinstance(owner_decision, dict) or list(owner_validator.iter_errors(owner_decision)):
            errors["owner_decision_invalid"] += 1
            continue
        approval_id = owner_decision["approval_id"]
        assertion_id = owner_decision["assertion_id"]
        if approval_id in seen_approval_ids:
            errors["duplicate_owner_approval_id"] += 1
            continue
        seen_approval_ids.add(approval_id)
        if assertion_id in seen_assertion_ids:
            errors["multiple_owner_decisions_for_assertion"] += 1
            continue
        seen_assertion_ids.add(assertion_id)
        status_counts[owner_decision["status"]] += 1

        assertion = assertion_index.get(assertion_id)
        if assertion is None:
            errors["owner_decision_assertion_not_found"] += 1
            continue
        if assertion_digest(assertion) != owner_decision["assertion_content_sha256"]:
            errors["owner_decision_assertion_revision_mismatch"] += 1
            continue
        if owner_decision["status"] != "approved_for_candidate_package":
            continue

        mapping = mapping_index.get(assertion_id)
        if mapping is None:
            errors["owner_approval_missing_rights_mapping"] += 1
            continue
        scope = mapping["scope"]
        package = owner_decision["package_scope"]
        for field in ("output_channel", "distribution_model", "commercial_use", "jurisdiction"):
            if package[field] != scope[field]:
                errors["owner_package_scope_mismatch"] += 1
                break
        else:
            owner_approved += 1

    gate_errors = sum(errors.values())
    eligible = owner_approved if gate_errors == 0 else 0
    return {
        "assertions_seen": len(assertions),
        "rights_decisions_seen": len(rights_decisions),
        "assertion_rights_mappings_seen": len(mappings),
        "lineage_attestations_seen": len(attestations),
        "owner_decisions_seen": len(owner_decisions),
        "human_review_decisions_seen": len(human_decisions),
        "lineage_requirements_seen": requirement_summary["manifest_requirements_seen"],
        "owner_decision_status_counts": dict(sorted(status_counts.items())),
        "owner_approved_assertions_before_global_gates": owner_approved,
        "eligible_owner_approvals": eligible,
        "global_gate_error_count": gate_errors,
        "error_categories": dict(sorted(errors.items())),
        "candidate_package_created": False,
        "production_authorized": False,
        "raw_assertions_exported": False,
        "source_locators_exported": False,
        "source_hashes_exported": False,
        "reviewer_refs_exported": False,
        "owner_decision_records_exported": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assertions", type=Path, required=True)
    parser.add_argument("--rights-decisions", type=Path, required=True)
    parser.add_argument("--mappings", type=Path, required=True)
    parser.add_argument("--attestations", type=Path, required=True)
    parser.add_argument("--owner-decisions", type=Path, required=True)
    parser.add_argument("--human-decisions", type=Path, required=True)
    parser.add_argument("--lineage-requirements", type=Path, default=Path("data/research/lineage_dependency_requirements_2026-12-15.json"))
    parser.add_argument("--manifest", type=Path, default=Path("data/research/dataset_source_manifest_2026-12-12.json"))
    parser.add_argument("--assertion-schema", type=Path, default=Path("schemas/dataset-assertion.schema.json"))
    parser.add_argument("--rights-schema", type=Path, default=Path("schemas/rights-decision.schema.json"))
    parser.add_argument("--mapping-schema", type=Path, default=Path("schemas/assertion-rights-mapping.schema.json"))
    parser.add_argument("--attestation-schema", type=Path, default=Path("schemas/lineage-dependency-attestation.schema.json"))
    parser.add_argument("--owner-schema", type=Path, default=Path("schemas/owner-allowlist-decision.schema.json"))
    parser.add_argument("--human-schema", type=Path, default=Path("schemas/human-review-decision.schema.json"))
    args = parser.parse_args()
    try:
        schema_paths = [args.assertion_schema, args.rights_schema, args.mapping_schema,
                        args.attestation_schema, args.owner_schema, args.human_schema]
        schemas = [json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
                   for path in schema_paths]
        for schema in schemas:
            Draft202012Validator.check_schema(schema)
        lineage_requirements = json.loads(args.lineage_requirements.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
        source_manifest = json.loads(args.manifest.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
        snapshot_digest_index = build_snapshot_digest_index(source_manifest)
        dataset_version_index = build_dataset_version_index(source_manifest)
        inputs = [args.assertions, args.rights_decisions, args.mappings,
                  args.attestations, args.owner_decisions, args.human_decisions]
        records, parse_errors = [], 0
        for path in inputs:
            rows, count = read_jsonl(path)
            records.append(rows)
            parse_errors += count
        summary = resolve(*records, lineage_requirements, *schemas, snapshot_digest_index, dataset_version_index)
        summary["invalid_json_lines"] = parse_errors
        summary["global_gate_error_count"] += parse_errors
        if parse_errors:
            summary["error_categories"]["invalid_json_line"] = parse_errors
            summary["eligible_owner_approvals"] = 0
        print(json.dumps(summary, indent=2))
        return 1 if summary["global_gate_error_count"] else 0
    except (OSError, ValueError, json.JSONDecodeError):
        parser.error("invalid input or schema")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
