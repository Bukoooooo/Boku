#!/usr/bin/env python3
"""Create a sanitized, non-publishable public export draft from an inspected private candidate."""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import tempfile
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

try:
    from research.datasets.inspect_private_candidate_package import inspect_package
    from research.datasets.scan_public_package_privacy import scan_tree
except ModuleNotFoundError:
    from inspect_private_candidate_package import inspect_package
    from scan_public_package_privacy import scan_tree

def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def strict_json_loads(value: str):
    return json.loads(value, object_pairs_hook=reject_duplicate_keys)


SUBJECT_FIELDS = ("form", "normalized_form", "language", "boku_pos", "sense_id", "synset_id")
RELATION_FIELDS = ("relation_type", "direction", "affix_surface", "affix_canonical", "feature_bundle", "semantic_label")
NOTICE_FIELDS = (
    "dataset_name", "source_partition", "licence_id", "licence_url", "source_notice_url",
    "licence_display", "attribution", "source_references", "upstream_dependency_references",
    "review_condition_ids", "licence_conditions", "integration_status",
    "source_cautions", "upstream_dependency_notes",
)


def allowlisted(source, fields):
    if not isinstance(source, dict):
        return {}
    return {key: source[key] for key in fields if key in source}


def public_record(assertion, notice_ref):
    result = {
        "assertion_kind": assertion["assertion_kind"],
        "subject": allowlisted(assertion["subject"], SUBJECT_FIELDS),
        "source_notice_ref": notice_ref,
    }
    if isinstance(assertion.get("object"), dict):
        result["object"] = allowlisted(assertion["object"], SUBJECT_FIELDS)
    if isinstance(assertion.get("relation"), dict):
        result["relation"] = allowlisted(assertion["relation"], RELATION_FIELDS)
    for field, allowed in (
        ("morpheme", ("role", "canonical_form")),
        ("segmentation", ("surface_segments", "underlying_segments")),
        ("definition", ("text", "language", "sense_id")),
        ("etymology", ("language_code", "historical_form", "attested_period", "path", "etymology_note")),
        ("sense_label", ("label", "ordinal", "source_language")),
    ):
        if isinstance(assertion.get(field), dict):
            result[field] = allowlisted(assertion[field], allowed)
    segmentation = assertion.get("segmentation")
    if isinstance(segmentation, dict):
        public_segmentation = allowlisted(segmentation, ("surface_segments", "underlying_segments"))
        for segment_field in ("surface_segments", "underlying_segments"):
            if segment_field in public_segmentation:
                values = public_segmentation[segment_field]
                if not isinstance(values, list) or any(not isinstance(item, dict) for item in values):
                    raise ValueError("segmentation contains an invalid segment record")
                public_segmentation[segment_field] = [
                    allowlisted(item, ("form", "normalized_form", "role")) for item in values
                ]
        result["segmentation"] = public_segmentation
    return result


def build_public_draft(private_package, assertion_schema, public_root, output_name, lineage_requirements, source_manifest, license_register, public_schema=None):
    inspection = inspect_package(private_package, assertion_schema, lineage_requirements, source_manifest, license_register)
    if not inspection["private_candidate_package_valid"]:
        raise ValueError("private candidate package failed structural inspection")

    root = Path(public_root).expanduser().resolve()
    repository_root = Path(__file__).resolve().parents[2]
    if root == repository_root or repository_root in root.parents:
        raise ValueError("public draft root must be outside the repository")
    root.mkdir(parents=True, exist_ok=True)

    raw_output = root / output_name
    if raw_output.is_symlink():
        raise ValueError("public draft output must not be a symlink")
    output = raw_output.resolve()
    if not output.is_relative_to(root) or output == root:
        raise ValueError("public draft output must remain inside the configured root")
    if output.exists():
        raise ValueError("public draft output must be a new file")
    if not output.parent.resolve().is_relative_to(root):
        raise ValueError("public draft output parent escaped the configured root")
    if output.parent.exists() and any(output.parent.iterdir()):
        raise ValueError("public draft output directory must be empty for privacy scanning")
    output.parent.mkdir(parents=True, exist_ok=True)
    if not output.parent.resolve().is_relative_to(root):
        raise ValueError("public draft output parent escaped the configured root")

    notices = private_package["source_notices"]
    source_index = {
        source["id"]: source for source in source_manifest.get("sources", [])
        if isinstance(source, dict) and isinstance(source.get("id"), str)
    }
    notice_keys = sorted({
        (row["dataset_id"], row["dataset_version"], row["source_partition"], row["source_snapshot_sha256"], row["transformation_id"])
        for row in notices
    })
    notice_refs = {key: f"notice-{index:04d}" for index, key in enumerate(notice_keys, 1)}
    public_notices = []
    for notice in sorted(notices, key=lambda row: (
        row["dataset_id"], row["dataset_version"], row["source_partition"], row["source_snapshot_sha256"], row["transformation_id"]
    )):
        key = (notice["dataset_id"], notice["dataset_version"], notice["source_partition"], notice["source_snapshot_sha256"], notice["transformation_id"])
        source_meta = source_index.get(notice["dataset_id"])
        if source_meta is None:
            raise ValueError("source notice dataset is absent from the pinned source manifest")
        source_release = source_meta.get("upstream_release") or source_meta.get("version")
        source_revision = source_meta.get("upstream_commit")
        if not source_release and not source_revision:
            raise ValueError("source notice has no public upstream version or revision evidence")
        public_notices.append({
            "notice_ref": notice_refs[key],
            **{field: notice[field] for field in NOTICE_FIELDS if field in notice},
            "source_release": source_release,
            "source_revision": source_revision,
            "private_dataset_snapshot_version_exported": False,
            "private_source_snapshot_digest_exported": False,
            "notice_review_status": "requires_qualified_rights_review",
            "rights_cleared": False,
        })

    public_rows = []
    for record in private_package["records"]:
        assertion = record["assertion"]
        source = assertion["source"]
        key = (source["dataset_id"], source["dataset_version"], source["source_file"], source["source_snapshot_sha256"], source["transformation_id"])
        public_rows.append(public_record(assertion, notice_refs[key]))
    public_rows.sort(key=lambda row: json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
    records = [
        {"record_id": f"record-{index:06d}", **row}
        for index, row in enumerate(public_rows, 1)
    ]

    public_package_scope = allowlisted(
        private_package["package_scope"],
        ("output_channel", "distribution_model", "commercial_use", "jurisdiction"),
    )
    public_identity_payload = {
        "package_schema_version": "1.0.0",
        "package_type": "sanitized_public_export_draft",
        "package_version": "draft-1",
        "package_scope": public_package_scope,
        "source_notices": public_notices,
        "records": records,
    }
    public_package_id = "public-draft-" + hashlib.sha256(
        json.dumps(public_identity_payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()[:24]
    draft = {
        **public_identity_payload,
        "package_id": public_package_id,
        "draft_only": True,
        "privacy_scan_passed": True,
        "independent_privacy_review_complete": False,
        "source_notices_reviewed": False,
        "release_ready": False,
        "production_authorized": False,
        "record_count": len(records),
        "source_notice_count": len(public_notices),
        "source_notices": public_notices,
        "records": records,
    }
    if public_schema is None:
        schema_path = Path(__file__).resolve().parents[2] / "schemas/public-export-draft.schema.json"
        public_schema = strict_json_loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(public_schema)
    public_validator = Draft202012Validator(public_schema, format_checker=FormatChecker())
    if list(public_validator.iter_errors(draft)):
        raise ValueError("sanitized public draft failed public export schema validation")
    payload = json.dumps(draft, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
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
        raise ValueError("public draft appeared during build; refusing to overwrite")
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)

    privacy = scan_tree(output.parent)
    if not privacy["public_package_privacy_pass"]:
        output.unlink(missing_ok=True)
        raise ValueError("sanitized public draft failed automated privacy scanning")
    return {
        "output": str(output),
        "record_count": len(records),
        "source_notice_count": len(public_notices),
        "privacy_scan_passed": True,
        "independent_privacy_review_complete": False,
        "source_notices_reviewed": False,
        "release_ready": False,
        "production_authorized": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--private-package", type=Path, required=True)
    parser.add_argument("--output-name", required=True, help="Relative path beneath BOKU_PUBLIC_DRAFT_ROOT")
    parser.add_argument("--assertion-schema", type=Path, default=Path("schemas/dataset-assertion.schema.json"))
    parser.add_argument("--lineage-requirements", type=Path, default=Path("data/research/lineage_dependency_requirements_2026-12-15.json"))
    parser.add_argument("--manifest", type=Path, default=Path("data/research/dataset_source_manifest_2026-12-12.json"))
    parser.add_argument("--license-register", type=Path, default=Path("research/datasets/source_license_register.json"))
    parser.add_argument("--public-schema", type=Path, default=Path("schemas/public-export-draft.schema.json"))
    args = parser.parse_args()
    public_root = os.environ.get("BOKU_PUBLIC_DRAFT_ROOT")
    if not public_root:
        parser.error("BOKU_PUBLIC_DRAFT_ROOT must point outside the repository to draft storage")
    try:
        private_package = strict_json_loads(args.private_package.read_text(encoding="utf-8"))
        schema = strict_json_loads(args.assertion_schema.read_text(encoding="utf-8"))
        lineage_requirements = strict_json_loads(args.lineage_requirements.read_text(encoding="utf-8"))
        source_manifest = strict_json_loads(args.manifest.read_text(encoding="utf-8"))
        license_register = strict_json_loads(args.license_register.read_text(encoding="utf-8"))
        public_schema = strict_json_loads(args.public_schema.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        Draft202012Validator.check_schema(public_schema)
        result = build_public_draft(
            private_package, schema, public_root, args.output_name,
            lineage_requirements, source_manifest, license_register, public_schema,
        )
        print(json.dumps({"public_draft_built": True, **result,
                          "raw_private_provenance_exported": False}, indent=2))
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError):
        parser.error("public export draft not built")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
