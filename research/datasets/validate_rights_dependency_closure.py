#!/usr/bin/env python3
"""Fail-closed check that every cleared rights scope has a resolved upstream lineage closure."""
from __future__ import annotations
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

try:
    from research.datasets.validate_lineage_requirement_coverage import validate_coverage
except ModuleNotFoundError:
    from validate_lineage_requirement_coverage import validate_coverage

SCOPE_FIELDS = (
    "dataset_id", "dataset_version", "source_snapshot_sha256", "source_partition",
    "transformation_id", "output_channel", "distribution_model", "commercial_use",
    "jurisdiction",
)
CONTEXT_FIELDS = ("output_channel", "distribution_model", "commercial_use", "jurisdiction")


def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def read_jsonl(path):
    records, errors = [], 0
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        try:
            records.append(json.loads(line, object_pairs_hook=reject_duplicate_keys))
        except ValueError:
            records.append(None)
            errors += 1
    return records, errors


def scope_key(scope):
    return json.dumps({k: scope[k] for k in SCOPE_FIELDS}, sort_keys=True, separators=(",", ":"))


def validate(decisions, attestations, rights_schema, attestation_schema):
    rights_validator = Draft202012Validator(rights_schema, format_checker=FormatChecker())
    attestation_validator = Draft202012Validator(attestation_schema, format_checker=FormatChecker())
    errors = Counter()
    decision_by_scope = {}
    decision_by_id = {}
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
    attestation_id_counts = Counter(
        item.get("attestation_id") for item in attestations
        if isinstance(item, dict) and isinstance(item.get("attestation_id"), str)
    )
    duplicate_attestation_ids = {key for key, count in attestation_id_counts.items() if count > 1}

    for decision in decisions:
        if not isinstance(decision, dict) or list(rights_validator.iter_errors(decision)):
            errors["rights_decision_invalid"] += 1
            continue
        did = decision["decision_id"]
        key = scope_key(decision["scope"])
        if did in duplicate_decision_ids:
            errors["duplicate_rights_decision_id"] += 1
            continue
        if key in duplicate_decision_scopes:
            errors["ambiguous_rights_decision_scope"] += 1
            continue
        decision_by_id[did] = decision
        decision_by_scope[key] = decision

    by_dependent = defaultdict(list)
    for attestation in attestations:
        if not isinstance(attestation, dict) or list(attestation_validator.iter_errors(attestation)):
            errors["attestation_invalid"] += 1
            continue
        aid = attestation["attestation_id"]
        if aid in duplicate_attestation_ids:
            errors["duplicate_attestation_id"] += 1
            continue
        by_dependent[scope_key(attestation["dependent_scope"])].append(attestation)

    graph = defaultdict(set)
    checked_scopes = set()
    cleared_count = 0
    for key, decision in decision_by_scope.items():
        if decision["status"] != "cleared_for_scope":
            continue
        cleared_count += 1
        attestations_for_scope = by_dependent.get(key, [])
        if not attestations_for_scope:
            errors["cleared_scope_missing_lineage_attestation"] += 1
            continue
        statuses = [a["dependency_status"] for a in attestations_for_scope]
        if "unresolved_dependency" in statuses:
            errors["cleared_scope_has_unresolved_dependency"] += 1
            continue
        if "no_dependencies_confirmed" in statuses:
            if len(attestations_for_scope) != 1 or statuses != ["no_dependencies_confirmed"]:
                errors["conflicting_no_dependency_attestations"] += 1
            elif attestations_for_scope[0]["reviewer_role"] != "qualified_lineage_reviewer":
                errors["no_dependency_claim_not_qualified"] += 1
            else:
                checked_scopes.add(key)
            continue

        dependency_keys = set()
        scope_failed = False
        for attestation in attestations_for_scope:
            if attestation["dependency_status"] != "resolved_dependency":
                scope_failed = True
                continue
            dep_scope = attestation["dependency_scope"]
            dep_key = scope_key(dep_scope)
            if dep_key in dependency_keys:
                errors["duplicate_dependency_scope"] += 1
                scope_failed = True
                continue
            dependency_keys.add(dep_key)
            if any(dep_scope[field] != decision["scope"][field] for field in CONTEXT_FIELDS):
                errors["dependency_distribution_context_mismatch"] += 1
                scope_failed = True
                continue
            dep_decision = decision_by_scope.get(dep_key)
            if dep_decision is None:
                errors["dependency_rights_decision_missing"] += 1
                scope_failed = True
                continue
            if dep_decision["status"] != "cleared_for_scope":
                errors["dependency_rights_decision_not_cleared"] += 1
                scope_failed = True
                continue
            if dep_decision["reviewer_role"] != "qualified_rights_reviewer":
                errors["dependency_rights_reviewer_not_qualified"] += 1
                scope_failed = True
                continue
            graph[key].add(dep_key)
        if not scope_failed:
            checked_scopes.add(key)

    for key in by_dependent:
        if key not in decision_by_scope:
            errors["attestation_dependent_scope_has_no_rights_decision"] += 1

    # A dependency cycle cannot establish a valid provenance root.
    visiting, visited = set(), set()
    def visit(node):
        if node in visiting:
            return True
        if node in visited:
            return False
        visiting.add(node)
        for child in graph.get(node, ()):
            if visit(child):
                return True
        visiting.remove(node)
        visited.add(node)
        return False
    if any(visit(node) for node in list(graph) if node not in visited):
        errors["lineage_dependency_cycle"] += 1

    summary = {
        "rights_decisions_seen": len(decisions),
        "lineage_attestations_seen": len(attestations),
        "valid_rights_decisions_indexed": len(decision_by_id),
        "cleared_scopes_seen": cleared_count,
        "cleared_scopes_with_resolved_closure": len(checked_scopes),
        "error_count": sum(errors.values()),
        "error_categories": dict(sorted(errors.items())),
        "raw_decisions_exported": False,
        "dependency_scopes_exported": False,
        "reviewer_refs_exported": False,
        "evidence_refs_exported": False,
    }
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rights-decisions", type=Path, required=True)
    parser.add_argument("--attestations", type=Path, required=True)
    parser.add_argument("--requirements", type=Path, default=Path("data/research/lineage_dependency_requirements_2026-12-15.json"))
    parser.add_argument("--rights-schema", type=Path, default=Path("schemas/rights-decision.schema.json"))
    parser.add_argument("--attestation-schema", type=Path, default=Path("schemas/lineage-dependency-attestation.schema.json"))
    args = parser.parse_args()
    try:
        requirements_manifest = json.loads(args.requirements.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
        rights_schema = json.loads(args.rights_schema.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
        attestation_schema = json.loads(args.attestation_schema.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
        Draft202012Validator.check_schema(rights_schema)
        Draft202012Validator.check_schema(attestation_schema)
        decisions, decision_parse_errors = read_jsonl(args.rights_decisions)
        attestations, attestation_parse_errors = read_jsonl(args.attestations)
        summary = validate(decisions, attestations, rights_schema, attestation_schema)
        requirement_summary = validate_coverage(
            decisions, attestations, requirements_manifest, rights_schema, attestation_schema
        )
        summary["requirement_coverage_error_count"] = requirement_summary["error_count"]
        summary["cleared_scopes_with_complete_requirement_coverage"] = requirement_summary["cleared_scopes_with_complete_dependency_coverage"]
        summary["error_count"] += requirement_summary["error_count"]
        for category, count in requirement_summary["error_categories"].items():
            summary["error_categories"]["requirement_" + category] = count
        parse_errors = decision_parse_errors + attestation_parse_errors
        summary["invalid_json_lines"] = parse_errors
        summary["error_count"] += parse_errors
        if parse_errors:
            summary["error_categories"]["invalid_json_line"] = parse_errors
        print(json.dumps(summary, indent=2))
        return 1 if summary["error_count"] else 0
    except (OSError, ValueError, json.JSONDecodeError):
        parser.error("invalid input or schema")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
