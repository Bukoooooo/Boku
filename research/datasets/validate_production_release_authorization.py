#!/usr/bin/env python3
"""Validate an explicit production release authorization without executing a deployment."""
from __future__ import annotations
import argparse
import json
from collections import Counter
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

REQUIRED_ROLES = {
    "project_owner", "qualified_rights_reviewer",
    "independent_privacy_reviewer", "technical_release_reviewer",
}
def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def strict_json_loads(value: str):
    return json.loads(value, object_pairs_hook=reject_duplicate_keys)


TARGET_CHANNELS = {
    "production_web_application": "web_application",
    "production_mobile_application": "mobile_application",
    "public_repository": "public_repository",
    "public_download": "public_download",
}


def validate(record, schema):
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = Counter()
    if not isinstance(record, dict):
        return {"authorization_records_seen": 1, "valid_authorizations": 0,
                "error_count": 1, "error_categories": {"record_not_object": 1},
                "production_authorized": False}
    if list(validator.iter_errors(record)):
        errors["schema_validation"] += 1
    approvals = record.get("approvals", [])
    roles = [item.get("reviewer_role") for item in approvals if isinstance(item, dict)]
    role_counts = Counter(roles)
    if any(count > 1 for count in role_counts.values()):
        errors["duplicate_approval_role"] += 1
    reviewer_refs = [item.get("reviewer_ref") for item in approvals if isinstance(item, dict)]
    if len(reviewer_refs) != len(set(reviewer_refs)):
        errors["production_approval_reviewers_not_independent"] += 1
    if record.get("status") == "authorized_for_production":
        if set(roles) != REQUIRED_ROLES or any(
            item.get("status") != "approved" for item in approvals if isinstance(item, dict)
        ):
            errors["required_independent_approvals_missing_or_rejected"] += 1
        if record.get("output_channel") != TARGET_CHANNELS.get(record.get("target_environment")):
            errors["target_environment_channel_mismatch"] += 1
        gates = record.get("gate_results", {})
        if not isinstance(gates, dict) or not gates or not all(value is True for value in gates.values()):
            errors["release_gate_not_passed"] += 1
        distribution = record.get("distribution_model")
        commercial = record.get("commercial_use")
        if (distribution == "noncommercial" and commercial == "yes") or (
            distribution in {"commercial", "mixed"} and commercial == "no"
        ):
            errors["distribution_commercial_use_mismatch"] += 1
    valid = not errors
    return {
        "authorization_records_seen": 1,
        "valid_authorizations": 1 if valid else 0,
        "approval_roles_present": len(set(roles)),
        "error_count": sum(errors.values()),
        "error_categories": dict(sorted(errors.items())),
        "production_authorized": bool(valid and record.get("status") == "authorized_for_production"),
        "deployment_executed": False,
        "reviewer_refs_exported": False,
        "evidence_refs_exported": False,
        "package_digest_exported": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("authorization", type=Path)
    parser.add_argument("--schema", type=Path, default=Path("schemas/production-release-authorization.schema.json"))
    args = parser.parse_args()
    try:
        record = strict_json_loads(args.authorization.read_text(encoding="utf-8"))
        schema = strict_json_loads(args.schema.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        summary = validate(record, schema)
        print(json.dumps(summary, indent=2))
        return 0 if summary["valid_authorizations"] else 1
    except (OSError, ValueError, json.JSONDecodeError):
        parser.error("invalid authorization record or schema")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
