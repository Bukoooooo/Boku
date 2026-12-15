#!/usr/bin/env python3
"""Derive a machine-readable upstream dependency requirement inventory from pinned public registers."""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from pathlib import Path

DEPENDENCY_TERMS = re.compile(
    r"(?i)(WordNet|Wiktionary|CogNet|Princeton|Roget|NASA Thesaurus|"
    r"Library of Congress|Brown Corpus|ENGLEX|NOMLEX|LCS|LDOCE|"
    r"MorphoLex|morph_candidates|source-assets|UniMorph|MorphyNet)"
)


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def build_requirements(manifest, license_register, manifest_bytes, license_bytes):
    entries = {}
    for source in manifest.get("sources", []):
        dataset_id = source["id"]
        labels = []
        for label in source.get("upstream_data_dependencies", []):
            labels.append((label, "source_manifest"))
        for dependency in source.get("upstream_dependencies", []):
            label = " ".join(filter(None, [dependency.get("id"), dependency.get("version")]))
            if label:
                labels.append((label, "source_manifest_structured"))
        register_key = {
            "catvar": "CatVar",
            "fixie": "English-Morpheme-Segmentation",
            "etymology_db": "Etymology-DB",
            "linguabase": "Linguabase",
            "morphoseg": "MorphoSeg-English",
            "morphynet": "MorphyNet",
            "open_english_wordnet": "Open-English-WordNet",
            "unimorph": "UniMorph",
        }.get(dataset_id)
        conditions = license_register.get("datasets", {}).get(register_key, {}).get("conditions", [])
        for condition in conditions:
            if DEPENDENCY_TERMS.search(condition):
                labels.append((condition, "source_license_register"))
        for label, declared_by in labels:
            key = (dataset_id, label.strip())
            if key not in entries:
                requirement_id = hashlib.sha256(
                    (dataset_id + "\n" + label.strip()).encode("utf-8")
                ).hexdigest()[:32]
                entries[key] = {
                    "requirement_id": requirement_id,
                    "dependent_dataset_id": dataset_id,
                    "dependency_label": label.strip(),
                    "declared_by": [],
                    "review_status": "requires_lineage_review",
                }
            if declared_by not in entries[key]["declared_by"]:
                entries[key]["declared_by"].append(declared_by)

    requirements = sorted(entries.values(), key=lambda item: (item["dependent_dataset_id"], item["requirement_id"]))
    sources = []
    for source in sorted(manifest.get("sources", []), key=lambda item: item["id"]):
        dataset_id = source["id"]
        sources.append({
            "dataset_id": dataset_id,
            "requirement_ids": [
                item["requirement_id"] for item in requirements
                if item["dependent_dataset_id"] == dataset_id
            ],
            "no_dependencies_declared_in_registers": not any(
                item["dependent_dataset_id"] == dataset_id for item in requirements
            ),
            "human_no_dependency_confirmation_still_required": not any(
                item["dependent_dataset_id"] == dataset_id for item in requirements
            ),
        })
    return {
        "schema_version": "1.0.0",
        "generator_version": "lineage-requirements-v1",
        "source_manifest_sha256": sha256_bytes(manifest_bytes),
        "source_license_register_sha256": sha256_bytes(license_bytes),
        "requirements": requirements,
        "sources": sources,
        "requirements_are_clearance": False,
        "production_authorized": False,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=Path("data/research/dataset_source_manifest_2026-12-12.json"))
    parser.add_argument("--license-register", type=Path, default=Path("research/datasets/source_license_register.json"))
    parser.add_argument("--output", type=Path, default=Path("data/research/lineage_dependency_requirements_2026-12-15.json"))
    parser.add_argument("--check", action="store_true", help="Fail if the committed requirements inventory is stale")
    args = parser.parse_args()
    try:
        manifest_bytes = args.manifest.read_bytes()
        license_bytes = args.license_register.read_bytes()
        manifest = json.loads(manifest_bytes)
        license_register = json.loads(license_bytes)
        generated = build_requirements(manifest, license_register, manifest_bytes, license_bytes)
        payload = json.dumps(generated, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
        if args.check:
            if not args.output.exists() or args.output.read_text(encoding="utf-8") != payload:
                parser.error("lineage dependency requirements inventory is missing or stale")
            print(json.dumps({
                "requirements_count": len(generated["requirements"]),
                "source_count": len(generated["sources"]),
                "inventory_current": True,
                "raw_source_rows_exported": False,
            }, indent=2))
            return 0
        args.output.parent.mkdir(parents=True, exist_ok=True)
        if args.output.exists() or args.output.is_symlink():
            parser.error("output must be a new file; refusing to overwrite")
        args.output.write_text(payload, encoding="utf-8")
        print(json.dumps({
            "requirements_count": len(generated["requirements"]),
            "source_count": len(generated["sources"]),
            "inventory_created": True,
            "rights_cleared": False,
            "production_authorized": False,
        }, indent=2))
        return 0
    except (OSError, ValueError, KeyError, json.JSONDecodeError):
        parser.error("invalid source manifest or licence register")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
