#!/usr/bin/env python3
"""Independently inspect private candidate package structure, provenance and notice coverage."""
from __future__ import annotations
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

try:
    from research.datasets.build_lineage_dependency_requirements import build_requirements
except ModuleNotFoundError:
    from build_lineage_dependency_requirements import build_requirements

try:
    from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID
except ModuleNotFoundError:
    from source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index


def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def strict_json_loads(value: str):
    return json.loads(value, object_pairs_hook=reject_duplicate_keys)


def canonical_digest(value):
    payload = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def inspect_package(package, assertion_schema, lineage_requirements, source_manifest, license_register):
    validator = Draft202012Validator(assertion_schema, format_checker=FormatChecker())
    errors = Counter()
    if not isinstance(package, dict):
        return {"records_seen": 0, "notices_seen": 0, "error_count": 1,
                "error_categories": {"package_not_object": 1},
                "private_candidate_package_valid": False,
                "production_authorized": False}
    if package.get("package_type") != "private_research_candidate" or package.get("candidate_only") is not True:
        errors["package_not_private_candidate"] += 1
    if package.get("production_authorized") is not False:
        errors["production_authorization_flag_must_be_false"] += 1
    if package.get("source_notices_generated") is not True:
        errors["source_notices_not_generated"] += 1
    if package.get("source_notices_reviewed") is not False or package.get("source_notices_complete") is not False:
        errors["source_notice_review_state_invalid"] += 1
    if package.get("independent_privacy_inspection_complete") is not False:
        errors["privacy_inspection_flag_must_remain_false"] += 1

    records = package.get("records")
    notices = package.get("source_notices")
    if not isinstance(records, list):
        records = []
        errors["records_not_array"] += 1
    if not isinstance(notices, list):
        notices = []
        errors["source_notices_not_array"] += 1
    if package.get("assertion_count") != len(records):
        errors["assertion_count_mismatch"] += 1

    expected_conditions = {}
    try:
        expected_snapshot_digests = build_snapshot_digest_index(source_manifest)
        expected_dataset_versions = build_dataset_version_index(source_manifest)
    except (KeyError, TypeError, ValueError):
        expected_snapshot_digests = {}
        expected_dataset_versions = {}
        errors["source_manifest_snapshot_invalid"] += 1
    try:
        expected_inventory = build_requirements(source_manifest, license_register)
        canonical = lambda value: json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        if canonical(lineage_requirements) != canonical(expected_inventory):
            errors["lineage_inventory_not_canonical"] += 1
    except (KeyError, TypeError, ValueError):
        errors["lineage_inventory_invalid"] += 1
    inventory_sources = lineage_requirements.get("sources", []) if isinstance(lineage_requirements, dict) else []
    for source_row in inventory_sources:
        if not isinstance(source_row, dict) or not isinstance(source_row.get("dataset_id"), str):
            errors["lineage_inventory_source_invalid"] += 1
            continue
        dataset_id = source_row["dataset_id"]
        if dataset_id in expected_conditions:
            errors["lineage_inventory_dataset_duplicated"] += 1
            continue
        ids = source_row.get("review_condition_ids")
        if (not isinstance(ids, list) or any(not isinstance(item, str) for item in ids)
                or len(ids) != len(set(ids))):
            errors["lineage_inventory_condition_ids_invalid"] += 1
            continue
        expected_conditions[dataset_id] = ids

    assertion_ids, expected_notices = set(), set()
    record_order = []
    for record in records:
        if not isinstance(record, dict) or not isinstance(record.get("assertion"), dict):
            errors["package_record_invalid"] += 1
            continue
        assertion = record["assertion"]
        if list(validator.iter_errors(assertion)):
            errors["assertion_schema_invalid"] += 1
            continue
        aid = assertion["assertion_id"]
        record_order.append(aid)
        if aid in assertion_ids:
            errors["duplicate_assertion_id"] += 1
        assertion_ids.add(aid)
        if record.get("assertion_content_sha256") != canonical_digest(assertion):
            errors["assertion_content_digest_mismatch"] += 1
        if not isinstance(record.get("owner_approval_id"), str) or not isinstance(record.get("rights_decision_id"), str):
            errors["approval_or_rights_reference_missing"] += 1
        for field in ("linguistic_decision_sha256", "audience_decision_sha256"):
            value = record.get(field)
            if not isinstance(value, str) or len(value) != 64 or any(ch not in "0123456789abcdef" for ch in value):
                errors["human_review_reference_missing_or_invalid"] += 1
        source = assertion["source"]
        expected_notices.add((source["dataset_id"], source["dataset_version"], source["source_file"], source["source_snapshot_sha256"], source["transformation_id"]))
        scope = record.get("rights_scope")
        if not isinstance(scope, dict):
            errors["rights_scope_missing"] += 1
            continue
        if scope.get("dataset_id") != source["dataset_id"] or scope.get("dataset_version") != source["dataset_version"]:
            errors["rights_scope_source_mismatch"] += 1
        if scope.get("source_partition") != source["source_file"]:
            errors["rights_scope_partition_mismatch"] += 1
        if scope.get("source_snapshot_sha256") != source["source_snapshot_sha256"]:
            errors["rights_scope_snapshot_mismatch"] += 1
        if scope.get("transformation_id") != source["transformation_id"] or source["transformation_id"] != TRANSFORMATION_ID:
            errors["rights_scope_transformation_mismatch"] += 1
        expected_snapshot = expected_snapshot_digests.get(source["dataset_id"])
        if expected_snapshot is None or source["source_snapshot_sha256"] != expected_snapshot:
            errors["assertion_snapshot_descriptor_not_manifest_pinned"] += 1
        expected_version = expected_dataset_versions.get(source["dataset_id"])
        if expected_version is None or source["dataset_version"] != expected_version:
            errors["assertion_dataset_version_not_manifest_pinned"] += 1
        package_scope = package.get("package_scope", {})
        for field in ("output_channel", "distribution_model", "commercial_use", "jurisdiction"):
            if scope.get(field) != package_scope.get(field):
                errors["rights_scope_package_context_mismatch"] += 1
                break
    if record_order != sorted(record_order):
        errors["records_not_deterministically_sorted"] += 1

    notice_keys, notice_ids = set(), set()
    for notice in notices:
        if not isinstance(notice, dict):
            errors["notice_invalid"] += 1
            continue
        key = (notice.get("dataset_id"), notice.get("dataset_version"), notice.get("source_partition"), notice.get("source_snapshot_sha256"), notice.get("transformation_id"))
        if key in notice_keys:
            errors["duplicate_source_notice"] += 1
        notice_keys.add(key)
        notice_id = notice.get("notice_id")
        if notice_id in notice_ids:
            errors["duplicate_notice_id"] += 1
        notice_ids.add(notice_id)
        if notice.get("rights_cleared") is not False or notice.get("production_authorized") is not False:
            errors["notice_overstates_rights_or_authorization"] += 1
        if notice.get("notice_review_status") != "requires_qualified_rights_review":
            errors["notice_review_status_invalid"] += 1
        review_ids = notice.get("review_condition_ids")
        if (not isinstance(review_ids, list)
                or any(not isinstance(item, str) for item in review_ids)
                or len(review_ids) != len(set(review_ids))):
            errors["notice_review_condition_references_invalid"] += 1
        elif notice.get("dataset_id") not in expected_conditions:
            errors["notice_dataset_missing_from_lineage_inventory"] += 1
        elif review_ids != expected_conditions[notice["dataset_id"]]:
            errors["notice_review_condition_inventory_mismatch"] += 1
    if notice_keys != expected_notices:
        errors["source_notice_coverage_mismatch"] += 1

    return {
        "records_seen": len(records),
        "notices_seen": len(notices),
        "distinct_assertions": len(assertion_ids),
        "distinct_source_partitions": len(expected_notices),
        "error_count": sum(errors.values()),
        "error_categories": dict(sorted(errors.items())),
        "private_candidate_package_valid": not errors,
        "production_authorized": False,
        "record_values_exported": False,
        "source_locators_exported": False,
        "source_hashes_exported": False,
        "reviewer_refs_exported": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("package", type=Path)
    parser.add_argument("--assertion-schema", type=Path, default=Path("schemas/dataset-assertion.schema.json"))
    parser.add_argument("--lineage-requirements", type=Path, default=Path("data/research/lineage_dependency_requirements_2026-12-15.json"))
    parser.add_argument("--manifest", type=Path, default=Path("data/research/dataset_source_manifest_2026-12-12.json"))
    parser.add_argument("--license-register", type=Path, default=Path("research/datasets/source_license_register.json"))
    args = parser.parse_args()
    try:
        package = strict_json_loads(args.package.read_text(encoding="utf-8"))
        schema = strict_json_loads(args.assertion_schema.read_text(encoding="utf-8"))
        lineage_requirements = strict_json_loads(args.lineage_requirements.read_text(encoding="utf-8"))
        source_manifest = strict_json_loads(args.manifest.read_text(encoding="utf-8"))
        license_register = strict_json_loads(args.license_register.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        summary = inspect_package(package, schema, lineage_requirements, source_manifest, license_register)
        print(json.dumps(summary, indent=2))
        return 0 if summary["private_candidate_package_valid"] else 1
    except (OSError, ValueError, json.JSONDecodeError):
        parser.error("invalid candidate package or assertion schema")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
