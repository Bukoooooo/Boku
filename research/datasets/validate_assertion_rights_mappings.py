#!/usr/bin/env python3
"""Validate private assertion mappings to accepted linguistic, audience and rights decisions."""
from __future__ import annotations
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

try:
    from research.datasets.validate_private_review_decisions import validate_decisions
except ModuleNotFoundError:
    from validate_private_review_decisions import validate_decisions

try:
    from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID
except ModuleNotFoundError:
    from source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index

SCOPE_FIELDS = (
    "dataset_id", "dataset_version", "source_snapshot_sha256", "source_partition",
    "transformation_id", "output_channel", "distribution_model", "commercial_use",
    "jurisdiction",
)
SOURCE_FIELDS = (
    "dataset_id", "dataset_version", "source_file", "source_record_locator", "source_record_hash", "source_snapshot_sha256", "transformation_id",
)
LINGUISTIC_ROLES = {"linguistic_reviewer", "editorial_reviewer"}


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


def record_digest(record):
    payload = json.dumps(record, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def identity_from_assertion(assertion):
    source = assertion.get("source", {})
    return {field: source.get(field) for field in SOURCE_FIELDS}


def identity_from_human_decision(decision):
    return {field: decision.get(field) for field in SOURCE_FIELDS}


def validate(assertions, decisions, mappings, human_decisions,
             mapping_schema, assertion_schema, rights_schema, human_schema, snapshot_digest_index=None, dataset_version_index=None):
    mapping_validator = Draft202012Validator(mapping_schema, format_checker=FormatChecker())
    assertion_validator = Draft202012Validator(assertion_schema, format_checker=FormatChecker())
    rights_validator = Draft202012Validator(rights_schema, format_checker=FormatChecker())
    human_validator = Draft202012Validator(human_schema, format_checker=FormatChecker())
    errors = Counter()
    assertion_index, rights_index, human_index = {}, {}, {}
    assertion_id_counts = Counter(
        item.get("assertion_id") for item in assertions
        if isinstance(item, dict) and isinstance(item.get("assertion_id"), str)
    )
    duplicate_assertion_ids = {key for key, count in assertion_id_counts.items() if count > 1}
    rights_id_counts = Counter(
        item.get("decision_id") for item in decisions
        if isinstance(item, dict) and isinstance(item.get("decision_id"), str)
    )
    duplicate_rights_ids = {key for key, count in rights_id_counts.items() if count > 1}
    mapping_id_counts = Counter(
        item.get("mapping_id") for item in mappings
        if isinstance(item, dict) and isinstance(item.get("mapping_id"), str)
    )
    duplicate_mapping_ids = {key for key, count in mapping_id_counts.items() if count > 1}
    mapping_assertion_counts = Counter(
        item.get("assertion_id") for item in mappings
        if isinstance(item, dict) and isinstance(item.get("assertion_id"), str)
    )
    multiply_mapped_assertion_ids = {key for key, count in mapping_assertion_counts.items() if count > 1}

    for item in assertions:
        if not isinstance(item, dict) or list(assertion_validator.iter_errors(item)):
            errors["assertion_invalid"] += 1
            continue
        key = item["assertion_id"]
        if key in duplicate_assertion_ids:
            errors["duplicate_assertion_id"] += 1
        else:
            assertion_index[key] = item

    for item in decisions:
        if not isinstance(item, dict) or list(rights_validator.iter_errors(item)):
            errors["rights_decision_invalid"] += 1
            continue
        key = item["decision_id"]
        if key in duplicate_rights_ids:
            errors["duplicate_rights_decision_id"] += 1
        else:
            rights_index[key] = item

    human_summary, human_errors = validate_decisions(human_decisions, human_schema)
    invalid_human_indexes = {error["line_number"] - 1 for error in human_errors}
    for error in human_errors:
        errors["human_ledger_" + error["category"]] += 1
    for index, item in enumerate(human_decisions):
        if index in invalid_human_indexes or not isinstance(item, dict) or list(human_validator.iter_errors(item)):
            errors["human_review_decision_invalid"] += 1
            continue
        key = record_digest(item)
        if key in human_index:
            errors["duplicate_human_review_decision"] += 1
        else:
            human_index[key] = item

    valid_mappings = 0
    for mapping in mappings:
        if not isinstance(mapping, dict) or list(mapping_validator.iter_errors(mapping)):
            errors["mapping_schema_invalid"] += 1
            continue
        mapping_id = mapping["mapping_id"]
        if mapping_id in duplicate_mapping_ids:
            errors["duplicate_mapping_id"] += 1
            continue
        assertion_id = mapping["assertion_id"]
        if assertion_id in multiply_mapped_assertion_ids:
            errors["assertion_has_multiple_rights_mappings"] += 1
            continue

        assertion = assertion_index.get(assertion_id)
        if assertion is None:
            errors["assertion_not_found"] += 1
            continue
        source_identity = identity_from_assertion(assertion)
        if mapping["assertion_source_identity"] != source_identity:
            errors["assertion_source_identity_mismatch"] += 1
            continue

        linguistic = human_index.get(mapping["linguistic_decision_sha256"])
        audience = human_index.get(mapping["audience_decision_sha256"])
        if linguistic is None:
            errors["linguistic_decision_not_found"] += 1
            continue
        if audience is None:
            errors["audience_decision_not_found"] += 1
            continue
        if linguistic["status"] != "accepted":
            errors["linguistic_decision_not_accepted"] += 1
            continue
        if linguistic["reviewer_role"] not in LINGUISTIC_ROLES:
            errors["linguistic_reviewer_role_invalid"] += 1
            continue
        if audience["status"] != "accepted":
            errors["audience_decision_not_accepted"] += 1
            continue
        if audience["reviewer_role"] != "audience_reviewer":
            errors["audience_reviewer_role_invalid"] += 1
            continue
        if linguistic["reviewer_ref"] == audience["reviewer_ref"]:
            errors["linguistic_and_audience_reviewers_not_independent"] += 1
            continue
        if identity_from_human_decision(linguistic) != source_identity:
            errors["linguistic_decision_source_mismatch"] += 1
            continue
        if identity_from_human_decision(audience) != source_identity:
            errors["audience_decision_source_mismatch"] += 1
            continue

        decision = rights_index.get(mapping["rights_decision_id"])
        if decision is None:
            errors["rights_decision_not_found"] += 1
            continue
        if decision["status"] != "cleared_for_scope":
            errors["rights_decision_not_cleared"] += 1
            continue
        if decision["reviewer_role"] != "qualified_rights_reviewer":
            errors["rights_decision_reviewer_not_qualified"] += 1
            continue
        scope = decision["scope"]
        if set(scope) != set(SCOPE_FIELDS) or mapping["scope"] != scope:
            errors["rights_scope_mismatch"] += 1
            continue
        if scope["distribution_model"] == "undecided" or scope["commercial_use"] == "unknown":
            errors["rights_scope_incomplete"] += 1
            continue
        if source_identity["dataset_id"] != scope["dataset_id"] or source_identity["dataset_version"] != scope["dataset_version"]:
            errors["assertion_dataset_scope_mismatch"] += 1
            continue
        if source_identity["source_file"] != scope["source_partition"]:
            errors["assertion_source_partition_scope_mismatch"] += 1
            continue
        if source_identity["source_snapshot_sha256"] != scope["source_snapshot_sha256"]:
            errors["assertion_source_snapshot_scope_mismatch"] += 1
            continue
        if snapshot_digest_index is not None:
            expected_snapshot = snapshot_digest_index.get(source_identity["dataset_id"])
            if expected_snapshot is None or source_identity["source_snapshot_sha256"] != expected_snapshot:
                errors["assertion_source_snapshot_not_manifest_pinned"] += 1
                continue
        if dataset_version_index is not None:
            expected_version = dataset_version_index.get(source_identity["dataset_id"])
            if expected_version is None or source_identity["dataset_version"] != expected_version:
                errors["assertion_dataset_version_not_manifest_pinned"] += 1
                continue
        if source_identity["transformation_id"] != scope["transformation_id"] or source_identity["transformation_id"] != TRANSFORMATION_ID:
            errors["assertion_transformation_scope_mismatch"] += 1
            continue
        valid_mappings += 1

    summary = {
        "assertions_seen": len(assertions),
        "rights_decisions_seen": len(decisions),
        "human_review_decisions_seen": len(human_decisions),
        "mapping_records_seen": len(mappings),
        "valid_assertions_indexed": len(assertion_index),
        "valid_rights_decisions_indexed": len(rights_index),
        "valid_human_decisions_indexed": len(human_index),
        "human_ledger_duplicate_identities": human_summary["duplicate_decision_identities"],
        "valid_mappings": valid_mappings,
        "unmapped_valid_assertions": max(0, len(assertion_index) - valid_mappings),
        "error_count": sum(errors.values()),
        "error_categories": dict(sorted(errors.items())),
        "raw_assertions_exported": False,
        "human_decisions_exported": False,
        "rights_decisions_exported": False,
        "source_locators_exported": False,
        "source_hashes_exported": False,
        "mapping_records_exported": False,
    }
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assertions", type=Path, required=True)
    parser.add_argument("--rights-decisions", type=Path, required=True)
    parser.add_argument("--human-decisions", type=Path, required=True)
    parser.add_argument("--mappings", type=Path, required=True)
    parser.add_argument("--schema", type=Path, default=Path("schemas/assertion-rights-mapping.schema.json"))
    parser.add_argument("--assertion-schema", type=Path, default=Path("schemas/dataset-assertion.schema.json"))
    parser.add_argument("--rights-schema", type=Path, default=Path("schemas/rights-decision.schema.json"))
    parser.add_argument("--human-schema", type=Path, default=Path("schemas/human-review-decision.schema.json"))
    parser.add_argument("--manifest", type=Path, default=Path("data/research/dataset_source_manifest_2026-12-12.json"))
    args = parser.parse_args()
    try:
        schemas = [
            json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
            for path in (args.schema, args.assertion_schema, args.rights_schema, args.human_schema)
        ]
        for schema in schemas:
            Draft202012Validator.check_schema(schema)
        assertions, a_errors = read_jsonl(args.assertions)
        decisions, d_errors = read_jsonl(args.rights_decisions)
        human_decisions, h_errors = read_jsonl(args.human_decisions)
        mappings, m_errors = read_jsonl(args.mappings)
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
        snapshot_digest_index = build_snapshot_digest_index(manifest)
        dataset_version_index = build_dataset_version_index(manifest)
        summary = validate(assertions, decisions, mappings, human_decisions, *schemas, snapshot_digest_index, dataset_version_index)
        parse_errors = a_errors + d_errors + h_errors + m_errors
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
