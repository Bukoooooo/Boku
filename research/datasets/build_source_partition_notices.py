#!/usr/bin/env python3
"""Build source-partition attribution/condition notices without declaring rights clearance."""
from __future__ import annotations
import argparse
import hashlib
import json
from collections import defaultdict
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

try:
    from research.datasets.build_lineage_dependency_requirements import build_requirements
except ModuleNotFoundError:
    from build_lineage_dependency_requirements import build_requirements

try:
    from research.datasets.source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID
except ModuleNotFoundError:
    from source_snapshot_identity import build_snapshot_digest_index, build_dataset_version_index, TRANSFORMATION_ID

def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def strict_json_loads(value: str):
    return json.loads(value, object_pairs_hook=reject_duplicate_keys)


LICENSE_REGISTER_KEYS = {
    "catvar": "CatVar",
    "fixie": "English-Morpheme-Segmentation",
    "etymology_db": "Etymology-DB",
    "linguabase": "Linguabase",
    "morphoseg": "MorphoSeg-English",
    "morphynet": "MorphyNet",
    "open_english_wordnet": "Open-English-WordNet",
    "oewn": "Open-English-WordNet",
    "unimorph": "UniMorph",
}


def validate_license_register(license_register):
    schema_path = Path(__file__).resolve().parents[2] / "schemas/source-license-register.schema.json"
    schema = strict_json_loads(schema_path.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = list(validator.iter_errors(license_register))
    if errors:
        categories = sorted({
            "/".join(str(part) for part in error.absolute_path) + ":" + str(error.validator)
            for error in errors
        })
        raise ValueError("source-license-register schema validation failed: " + ";".join(categories[:20]))


def source_references(source):
    references = []
    for key in ("upstream_repository", "publisher_dataset_page",
                "processed_dataset_repository", "related_words_release_repository"):
        value = source.get(key)
        if isinstance(value, str) and value.startswith("https://"):
            references.append({"label": key, "value": value})
    for key in ("upstream_doi", "upstream_zenodo_concept_doi"):
        value = source.get(key)
        if isinstance(value, str) and value.strip():
            references.append({"label": key, "value": value})
    return references


def upstream_dependency_references(register_entry):
    dependencies = register_entry.get("upstream_dependencies", {})
    if not isinstance(dependencies, dict):
        return []
    references = []
    for name, dependency in sorted(dependencies.items()):
        if not isinstance(dependency, dict):
            continue
        reference = {
            "name": name,
            "version": dependency.get("version"),
            "license_display": dependency.get("license"),
            "licence_url": dependency.get("license_url"),
            "source_url": dependency.get("repository"),
            "role": dependency.get("role"),
            "exact_release_status": dependency.get("exact_historical_release_used_by_morphynet"),
        }
        references.append({key: value for key, value in reference.items() if value is not None})
    return references


def build_notices(assertions, manifest, license_register, requirements_manifest):
    validate_license_register(license_register)
    expected_inventory = build_requirements(manifest, license_register)
    canonical = lambda value: json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    if canonical(requirements_manifest) != canonical(expected_inventory):
        raise ValueError("lineage requirement and review-condition inventory does not match the pinned source registers")
    source_index = {source["id"]: source for source in manifest.get("sources", [])}
    snapshot_digests = build_snapshot_digest_index(manifest)
    dataset_versions = build_dataset_version_index(manifest)
    register = license_register.get("datasets", {})
    review_condition_index = {
        row["dataset_id"]: row.get("review_condition_ids", [])
        for row in (requirements_manifest or {}).get("sources", [])
        if isinstance(row, dict) and isinstance(row.get("dataset_id"), str)
    }
    groups = defaultdict(set)
    for assertion in assertions:
        if not isinstance(assertion, dict) or not isinstance(assertion.get("source"), dict):
            raise ValueError("invalid assertion source metadata")
        source = assertion["source"]
        dataset_id = source.get("dataset_id")
        if dataset_id not in source_index:
            raise ValueError("assertion dataset is absent from pinned source manifest")
        declared = source_index[dataset_id]
        if source.get("licence_id") != declared.get("licence_id"):
            raise ValueError("assertion licence ID does not match source manifest")
        if source.get("attribution_id") != declared.get("attribution"):
            raise ValueError("assertion attribution does not match source manifest")
        if not source.get("dataset_version") or not source.get("source_file"):
            raise ValueError("assertion source version or partition is missing")
        if source.get("source_snapshot_sha256") != snapshot_digests.get(dataset_id):
            raise ValueError("assertion snapshot digest does not match pinned source manifest")
        if source.get("dataset_version") != dataset_versions.get(dataset_id):
            raise ValueError("assertion dataset version does not match pinned source manifest")
        if source.get("transformation_id") != TRANSFORMATION_ID:
            raise ValueError("assertion transformation ID does not match pinned policy")
        groups[(dataset_id, source["dataset_version"], source["source_file"], source["source_snapshot_sha256"], source["transformation_id"])].add(
            (source["licence_id"], source["attribution_id"])
        )

    notices = []
    for (dataset_id, version, source_file, snapshot_sha256, transformation_id), identities in sorted(groups.items()):
        if len(identities) != 1:
            raise ValueError("source partition contains conflicting licence or attribution identities")
        licence_id, attribution = next(iter(identities))
        source = source_index[dataset_id]
        register_key = LICENSE_REGISTER_KEYS.get(dataset_id)
        register_entry = register.get(register_key) if register_key else None
        if not isinstance(register_entry, dict):
            raise ValueError("source has no matching source-license-register entry")
        if not (register_entry.get("license_url") or register_entry.get("data_license_url")):
            raise ValueError("source has no canonical data licence URL in the source-license register")
        identity = "|".join((dataset_id, version, source_file, snapshot_sha256, transformation_id, licence_id, attribution))
        notice_id = hashlib.sha256(identity.encode("utf-8")).hexdigest()[:32]
        notices.append({
            "notice_id": notice_id,
            "dataset_id": dataset_id,
            "dataset_name": source["name"],
            "dataset_version": version,
            "source_partition": source_file,
            "source_snapshot_sha256": snapshot_sha256,
            "transformation_id": transformation_id,
            "licence_id": licence_id,
            "licence_display": source["licence"],
            "licence_url": register_entry.get("license_url") or register_entry.get("data_license_url"),
            "source_notice_url": register_entry.get("source_notice_url") or source.get("license_url"),
            "attribution": attribution,
            "source_references": source_references(source),
            "upstream_dependency_references": upstream_dependency_references(register_entry),
            "review_condition_ids": review_condition_index.get(dataset_id, []),
            "licence_conditions": register_entry.get("conditions", []),
            "integration_status": register_entry.get("integration_status", source.get("status", "review_required")),
            "source_cautions": source.get("cautions", []),
            "upstream_dependency_notes": source.get("upstream_data_dependencies", []),
            "notice_review_status": "requires_qualified_rights_review",
            "rights_cleared": False,
            "production_authorized": False,
        })
    return notices


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assertions", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, default=Path("data/research/dataset_source_manifest_2026-12-12.json"))
    parser.add_argument("--license-register", type=Path, default=Path("research/datasets/source_license_register.json"))
    parser.add_argument("--lineage-requirements", type=Path, default=Path("data/research/lineage_dependency_requirements_2026-12-15.json"))
    args = parser.parse_args()
    try:
        assertions = [strict_json_loads(line) for line in args.assertions.read_text(encoding="utf-8").splitlines() if line.strip()]
        manifest = strict_json_loads(args.manifest.read_text(encoding="utf-8"))
        license_register = strict_json_loads(args.license_register.read_text(encoding="utf-8"))
        requirements_manifest = strict_json_loads(args.lineage_requirements.read_text(encoding="utf-8"))
        notices = build_notices(assertions, manifest, license_register, requirements_manifest)
        print(json.dumps({
            "notice_count": len(notices),
            "notices": notices,
            "rights_cleared": False,
            "production_authorized": False,
            "source_locators_exported": False,
            "source_record_hashes_exported": False,
        }, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError):
        parser.error("invalid assertions, source manifest or license register")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
