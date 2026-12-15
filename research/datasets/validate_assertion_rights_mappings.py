#!/usr/bin/env python3
"""Validate private assertion-to-rights-decision mappings; emit aggregate-only output."""
from __future__ import annotations
import argparse
import json
from collections import Counter
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

SCOPE_FIELDS = (
    "dataset_id", "dataset_version", "source_snapshot_sha256", "source_partition",
    "transformation_id", "output_channel", "distribution_model", "commercial_use",
    "jurisdiction",
)
SOURCE_FIELDS = (
    "dataset_id", "dataset_version", "source_file", "source_record_locator", "source_record_hash",
)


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
        except (ValueError, json.JSONDecodeError):
            records.append(None)
            parse_errors += 1
    return records, parse_errors


def identity_from_assertion(assertion):
    source = assertion.get("source", {})
    return {field: source.get(field) for field in SOURCE_FIELDS}


def validate(assertions, decisions, mappings, schema):
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = Counter()
    assertion_index = {}
    decision_index = {}
    for item in assertions:
        if isinstance(item, dict) and isinstance(item.get("assertion_id"), str):
            if item["assertion_id"] in assertion_index:
                errors["duplicate_assertion_id"] += 1
            else:
                assertion_index[item["assertion_id"]] = item
    for item in decisions:
        if isinstance(item, dict) and isinstance(item.get("decision_id"), str):
            if item["decision_id"] in decision_index:
                errors["duplicate_rights_decision_id"] += 1
            else:
                decision_index[item["decision_id"]] = item

    seen_mappings = set()
    mapped_assertions = set()
    for line, mapping in enumerate(mappings, 1):
        if not isinstance(mapping, dict):
            errors["mapping_not_object"] += 1
            continue
        issues = list(validator.iter_errors(mapping))
        if issues:
            errors["mapping_schema_invalid"] += 1
            continue
        mapping_id = mapping["mapping_id"]
        if mapping_id in seen_mappings:
            errors["duplicate_mapping_id"] += 1
            continue
        seen_mappings.add(mapping_id)
        assertion_id = mapping["assertion_id"]
        if assertion_id in mapped_assertions:
            errors["assertion_has_multiple_rights_mappings"] += 1
            continue
        mapped_assertions.add(assertion_id)
        assertion = assertion_index.get(assertion_id)
        if assertion is None:
            errors["assertion_not_found"] += 1
            continue
        if mapping["assertion_source_identity"] != identity_from_assertion(assertion):
            errors["assertion_source_identity_mismatch"] += 1
            continue
        decision = decision_index.get(mapping["rights_decision_id"])
        if decision is None:
            errors["rights_decision_not_found"] += 1
            continue
        if decision.get("status") != "cleared_for_scope":
            errors["rights_decision_not_cleared"] += 1
            continue
        decision_scope = decision.get("scope")
        if not isinstance(decision_scope, dict) or mapping["scope"] != decision_scope:
            errors["rights_scope_mismatch"] += 1
            continue
        source = assertion.get("source", {})
        if (source.get("dataset_id") != mapping["scope"]["dataset_id"]
                or source.get("dataset_version") != mapping["scope"]["dataset_version"]):
            errors["assertion_dataset_scope_mismatch"] += 1
            continue

    summary = {
        "assertions_seen": len(assertions),
        "rights_decisions_seen": len(decisions),
        "mapping_records_seen": len(mappings),
        "distinct_assertions_indexed": len(assertion_index),
        "distinct_rights_decisions_indexed": len(decision_index),
        "valid_mappings": len(mapped_assertions) - sum(errors.values()),
        "unmapped_assertions": max(0, len(assertion_index) - len(mapped_assertions)),
        "error_count": sum(errors.values()),
        "error_categories": dict(sorted(errors.items())),
        "raw_assertions_exported": False,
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
    parser.add_argument("--mappings", type=Path, required=True)
    parser.add_argument("--schema", type=Path, default=Path("schemas/assertion-rights-mapping.schema.json"))
    args = parser.parse_args()
    try:
        schema = json.loads(args.schema.read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)
        Draft202012Validator.check_schema(schema)
        assertions, assertion_parse_errors = read_jsonl(args.assertions)
        decisions, decision_parse_errors = read_jsonl(args.rights_decisions)
        mappings, mapping_parse_errors = read_jsonl(args.mappings)
        summary = validate(assertions, decisions, mappings, schema)
        summary["invalid_json_lines"] = assertion_parse_errors + decision_parse_errors + mapping_parse_errors
        summary["error_count"] += summary["invalid_json_lines"]
        if summary["invalid_json_lines"]:
            summary["error_categories"]["invalid_json_line"] = summary["invalid_json_lines"]
        print(json.dumps(summary, indent=2))
        return 1 if summary["error_count"] else 0
    except (OSError, ValueError, json.JSONDecodeError):
        parser.error("invalid input or schema")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
