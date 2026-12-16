#!/usr/bin/env python3
"""Build a deterministic private-only candidate package after all approval gates pass."""
from __future__ import annotations
import argparse
import json
import os
import tempfile
from pathlib import Path

from jsonschema import Draft202012Validator

try:
    from research.datasets.resolve_owner_allowlist import (
        assertion_digest, read_jsonl, resolve,
    )
except ModuleNotFoundError:
    from resolve_owner_allowlist import assertion_digest, read_jsonl, resolve

try:
    from research.datasets.build_source_partition_notices import build_notices
except ModuleNotFoundError:
    from build_source_partition_notices import build_notices

try:
    from research.datasets.build_lineage_dependency_requirements import build_requirements
except ModuleNotFoundError:
    from build_lineage_dependency_requirements import build_requirements

try:
    from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index
except ModuleNotFoundError:
    from source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index, build_dataset_version_index


def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def strict_json_loads(value: str):
    return json.loads(value, object_pairs_hook=reject_duplicate_keys)


def load_schema(path):
    schema = strict_json_loads(Path(path).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return schema


def build_package(assertions, rights_decisions, mappings, attestations, owner_decisions, human_decisions,
                  lineage_requirements, schemas, private_root, output_name, source_manifest, license_register):
    root = Path(private_root).expanduser().resolve()
    repository_root = Path(__file__).resolve().parents[2]
    if root == repository_root or repository_root in root.parents:
        raise ValueError("private package root must be outside the repository")
    root.mkdir(parents=True, exist_ok=True)

    raw_output = root / output_name
    if raw_output.is_symlink():
        raise ValueError("candidate package output must not be a symlink")
    output = raw_output.resolve()
    if not output.is_relative_to(root) or output == root:
        raise ValueError("output must remain inside the private package root")
    if not output.parent.resolve().is_relative_to(root):
        raise ValueError("output parent escaped the private package root")
    if output.exists():
        raise ValueError("candidate package output must be a new file")
    output.parent.mkdir(parents=True, exist_ok=True)
    if not output.parent.resolve().is_relative_to(root):
        raise ValueError("output parent escaped the private package root")

    expected_requirements = build_requirements(source_manifest, license_register)
    canonical = lambda value: json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    if canonical(lineage_requirements) != canonical(expected_requirements):
        raise ValueError("lineage requirement and review-condition inventory does not match the pinned source registers")

    assertion_schema, rights_schema, mapping_schema, attestation_schema, owner_schema, human_schema = schemas
    summary = resolve(
        assertions, rights_decisions, mappings, attestations, owner_decisions, human_decisions, lineage_requirements,
        assertion_schema, rights_schema, mapping_schema, attestation_schema, owner_schema, human_schema,
        build_snapshot_digest_index(source_manifest),
        build_dataset_version_index(source_manifest),
    )
    if summary["global_gate_error_count"] or not summary["eligible_owner_approvals"]:
        raise ValueError("approval gates failed or no owner-approved assertions are available")

    assertion_index = {row["assertion_id"]: row for row in assertions if isinstance(row, dict)}
    mapping_index = {row["assertion_id"]: row for row in mappings if isinstance(row, dict)}
    approved = [row for row in owner_decisions
                if isinstance(row, dict) and row.get("status") == "approved_for_candidate_package"]
    package_scopes = {
        json.dumps(row["package_scope"], sort_keys=True, separators=(",", ":"))
        for row in approved
    }
    if len(package_scopes) != 1:
        raise ValueError("all owner approvals must target exactly one candidate package scope")
    package_scope = approved[0]["package_scope"]
    records = []
    for owner in approved:
        assertion = assertion_index[owner["assertion_id"]]
        mapping = mapping_index[owner["assertion_id"]]
        if assertion_digest(assertion) != owner["assertion_content_sha256"]:
            raise ValueError("owner decision no longer matches assertion content")
        records.append({
            "assertion": assertion,
            "assertion_content_sha256": owner["assertion_content_sha256"],
            "owner_approval_id": owner["approval_id"],
            "rights_decision_id": mapping["rights_decision_id"],
            "linguistic_decision_sha256": mapping["linguistic_decision_sha256"],
            "audience_decision_sha256": mapping["audience_decision_sha256"],
            "rights_scope": mapping["scope"],
        })
    records.sort(key=lambda row: row["assertion"]["assertion_id"])
    source_notices = build_notices([row["assertion"] for row in records], source_manifest, license_register, lineage_requirements)
    package = {
        "package_schema_version": "1.0.0",
        "package_type": "private_research_candidate",
        "package_id": package_scope["package_id"],
        "package_version": package_scope["package_version"],
        "package_scope": package_scope,
        "candidate_only": True,
        "source_notices_generated": True,
        "source_notices_reviewed": False,
        "source_notices_complete": False,
        "source_notices": source_notices,
        "independent_privacy_inspection_complete": False,
        "production_authorized": False,
        "assertion_count": len(records),
        "records": records,
    }
    payload = json.dumps(package, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=output.parent,
            prefix=f".{output.name}.", suffix=".tmp", delete=False
        ) as handle:
            temporary = Path(handle.name)
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.link(temporary, output)
    except FileExistsError:
        raise ValueError("candidate package appeared during build; refusing to overwrite")
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
    return {"output": str(output), "assertion_count": len(records),
            "candidate_only": True, "production_authorized": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assertions", type=Path, required=True)
    parser.add_argument("--rights-decisions", type=Path, required=True)
    parser.add_argument("--mappings", type=Path, required=True)
    parser.add_argument("--attestations", type=Path, required=True)
    parser.add_argument("--owner-decisions", type=Path, required=True)
    parser.add_argument("--human-decisions", type=Path, required=True)
    parser.add_argument("--lineage-requirements", type=Path, default=Path("data/research/lineage_dependency_requirements_2026-12-15.json"))
    parser.add_argument("--output-name", required=True, help="Relative path beneath BOKU_PRIVATE_PACKAGE_ROOT")
    parser.add_argument("--manifest", type=Path, default=Path("data/research/dataset_source_manifest_2026-12-12.json"))
    parser.add_argument("--license-register", type=Path, default=Path("research/datasets/source_license_register.json"))
    parser.add_argument("--human-schema", type=Path, default=Path("schemas/human-review-decision.schema.json"))
    args = parser.parse_args()
    private_root = os.environ.get("BOKU_PRIVATE_PACKAGE_ROOT")
    if not private_root:
        parser.error("BOKU_PRIVATE_PACKAGE_ROOT must point outside the repository to private storage")
    try:
        schemas = [
            load_schema("schemas/dataset-assertion.schema.json"),
            load_schema("schemas/rights-decision.schema.json"),
            load_schema("schemas/assertion-rights-mapping.schema.json"),
            load_schema("schemas/lineage-dependency-attestation.schema.json"),
            load_schema("schemas/owner-allowlist-decision.schema.json"),
            load_schema(args.human_schema),
        ]
        inputs = [args.assertions, args.rights_decisions, args.mappings,
                  args.attestations, args.owner_decisions, args.human_decisions]
        rows, parse_errors = [], 0
        for path in inputs:
            records, count = read_jsonl(path)
            rows.append(records)
            parse_errors += count
        if parse_errors:
            parser.error("input contains invalid JSONL records")
        lineage_requirements = strict_json_loads(args.lineage_requirements.read_text(encoding="utf-8"))
        source_manifest = strict_json_loads(args.manifest.read_text(encoding="utf-8"))
        license_register = strict_json_loads(args.license_register.read_text(encoding="utf-8"))
        result = build_package(*rows, lineage_requirements, schemas, private_root, args.output_name,
                               source_manifest, license_register)
        print(json.dumps({"package_built": True, **result,
                          "raw_package_contents_exported": False}, indent=2))
        return 0
    except (OSError, ValueError, KeyError) as exc:
        parser.error(f"candidate package not built: {type(exc).__name__}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
