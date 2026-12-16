#!/usr/bin/env python3
"""Derive upstream dependency requirements and separate review conditions from pinned registers."""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result


def strict_json_loads(value: str):
    return json.loads(value, object_pairs_hook=reject_duplicate_keys)


DEPENDENCY_CONDITION_TERMS = re.compile(
    r"(?i)(embedded material|source asset|morph_candidates|source-specific rights|"
    r"underlying .* source|directly derived from|built from)"
)
SOURCE_REGISTER_KEYS = {
    "catvar": "CatVar",
    "fixie": "English-Morpheme-Segmentation",
    "etymology_db": "Etymology-DB",
    "linguabase": "Linguabase",
    "morphoseg": "MorphoSeg-English",
    "morphynet": "MorphyNet",
    "open_english_wordnet": "Open-English-WordNet",
    "unimorph": "UniMorph",
}
DEPENDENCY_COMPONENT_PATTERNS = (
    ("WordNet 1.6", r"\bWordNet\s+1\.6\b"),
    ("Princeton WordNet", r"\bPrinceton WordNet\b"),
    ("WordNet", r"\bWordNet\b"),
    ("Brown Corpus", r"\bBrown Corpus\b"),
    ("ENGLEX", r"\bENGLEX\b"),
    ("NOMLEX", r"\bNOMLEX\b"),
    ("LCS Verb Lexicon", r"\bLCS(?: Verb Lexicon)?\b"),
    ("LDOCE", r"\bLDOCE\b"),
    ("Roget's Thesaurus", r"\bRoget['’]s Thesaurus\b"),
    ("NASA Thesaurus", r"\bNASA Thesaurus\b"),
    ("Library of Congress classifications", r"\bLibrary of Congress classifications\b"),
    ("MorphyNet English derivation export", r"\bMorphyNet English derivation export\b"),
    ("MorphyNet English", r"\bMorphyNet English\b"),
    ("UniMorph English inflection source", r"\bUniMorph English inflection(?: and segmentation)? sources?\b"),
    ("UniMorph English segmentation source", r"\b(?:UniMorph English )?segmentation sources?\b"),
    ("MorphoLex", r"\bMorphoLex\b"),
    ("morph_candidates.json", r"\bmorph_candidates\.json\b"),
)


def matched_dependency_components(label):
    matches = [
        name for name, pattern in DEPENDENCY_COMPONENT_PATTERNS
        if re.search(pattern, label, flags=re.IGNORECASE)
    ]
    if "WordNet 1.6" in matches or "Princeton WordNet" in matches:
        matches = [name for name in matches if name != "WordNet"]
    if "MorphyNet English derivation export" in matches:
        matches = [name for name in matches if name != "MorphyNet English"]
    return matches


def split_dependency_components(label):
    """Split explicitly named upstream materials without guessing unnamed sources.

    A single match preserves the complete original context. Multiple matches
    become separate review requirements while retaining the original text as
    dependency_contexts on each generated requirement.
    """
    matches = matched_dependency_components(label)
    return matches if len(matches) > 1 else [label]


def dependency_resolution_gate(contexts):
    text = " ".join(contexts).casefold()
    if ("not enumerated" in text or "does not map those inputs to individual tables or rows" in text):
        return "component_enumeration_required"
    if ("not proven" in text or "unproven" in text or "exact build-input release" in text):
        return "source_provenance_required"
    return "none"


def condition_type(label):
    lower = label.casefold()
    if any(term in lower for term in ("credit", "attribution", "share alike", "share adapted", "licence", "license", "non-commercial", "noncommercial", "cc by-sa", "cc-by-sa", "osl 1.1", "preserve notices")):
        return "attribution_or_license_obligation"
    if ("do not treat" in lower or "independent evidence" in lower or "shared lineage" in lower
            or ("lineage" in lower and "share" in lower)):
        return "lineage_independence_caution"
    if any(term in lower for term in ("not proven", "does not map", "row-level", "3%", "do not describe", "not byte-identical", "historical inputs", "verify provenance", "provenance separately")):
        return "provenance_or_scope_caution"
    return "rights_or_scope_hold"


def build_requirements(manifest, license_register):
    entries = {}
    review_conditions = []
    source_rows = manifest.get("sources", [])
    if not isinstance(source_rows, list) or any(not isinstance(row, dict) or not isinstance(row.get("id"), str) for row in source_rows):
        raise ValueError("source manifest entries must be objects with dataset IDs")
    source_ids = [row["id"] for row in source_rows]
    if len(source_ids) != len(set(source_ids)):
        raise ValueError("source manifest contains duplicate dataset IDs")
    for source in source_rows:
        dataset_id = source["id"]
        labels = []
        for label in source.get("upstream_data_dependencies", []):
            labels.append((label, "source_manifest", label))
        existing_text = [label for label, _, _ in labels]
        for dependency in source.get("upstream_dependencies", []):
            dep_id, version = dependency.get("id"), dependency.get("version")
            label = " ".join(filter(None, [dep_id, version]))
            if label and not any(
                dep_id and version and dep_id.casefold() in item.casefold() and version.casefold() in item.casefold()
                for item in existing_text
            ):
                labels.append((label, "source_manifest_structured", label))
        register_key = SOURCE_REGISTER_KEYS.get(dataset_id)
        if not register_key:
            raise ValueError("source dataset has no source-license-register mapping")
        register_entry = license_register.get("datasets", {}).get(register_key)
        if not isinstance(register_entry, dict):
            raise ValueError("source-license-register entry is missing")
        conditions = register_entry.get("conditions")
        if not isinstance(conditions, list):
            raise ValueError("source-license-register conditions must be an array")
        for condition in conditions:
            # Preserve every source-register condition. Keyword filtering could silently
            # omit obligations or scope cautions that use unexpected wording.
            ordinal = sum(1 for item in review_conditions if item["dataset_id"] == dataset_id) + 1
            review_conditions.append({
                "condition_id": f"cond:{dataset_id}:{ordinal:03d}",
                "dataset_id": dataset_id,
                "condition": condition,
                "condition_type": condition_type(condition),
                "review_status": "requires_rights_or_editorial_review",
            })
            if DEPENDENCY_CONDITION_TERMS.search(condition):
                matches = matched_dependency_components(condition)
                if not matches:
                    continue
                components = matches if len(matches) > 1 else [condition]
                for component in components:
                    if not any(component.casefold() in label.casefold() for label, _, _ in labels):
                        labels.append((component, "source_license_register", condition))

        for label, declared_by, context in labels:
            clean = label.strip()
            components = split_dependency_components(clean)
            for component in components:
                component = component.strip()
                key = (dataset_id, component)
                if key not in entries:
                    ordinal = sum(1 for existing_dataset, _ in entries if existing_dataset == dataset_id) + 1
                    entries[key] = {
                        "requirement_id": f"req:{dataset_id}:{ordinal:03d}",
                        "dependent_dataset_id": dataset_id,
                        "dependency_label": component,
                        "dependency_contexts": [],
                        "resolution_gate": "none",
                        "declared_by": [],
                        "review_status": "requires_lineage_review",
                    }
                if context not in entries[key]["dependency_contexts"]:
                    entries[key]["dependency_contexts"].append(context)
                gate = dependency_resolution_gate(entries[key]["dependency_contexts"])
                if gate == "component_enumeration_required" or (
                    gate == "source_provenance_required" and entries[key]["resolution_gate"] == "none"
                ):
                    entries[key]["resolution_gate"] = gate
                if declared_by not in entries[key]["declared_by"]:
                    entries[key]["declared_by"].append(declared_by)

    requirements = sorted(entries.values(), key=lambda item: (item["dependent_dataset_id"], item["requirement_id"]))
    review_conditions.sort(key=lambda item: (item["dataset_id"], item["condition_id"]))
    sources = []
    for source in sorted(manifest.get("sources", []), key=lambda item: item["id"]):
        dataset_id = source["id"]
        requirement_ids = [
            item["requirement_id"] for item in requirements
            if item["dependent_dataset_id"] == dataset_id
        ]
        condition_ids = [
            item["condition_id"] for item in review_conditions
            if item["dataset_id"] == dataset_id
        ]
        sources.append({
            "dataset_id": dataset_id,
            "requirement_ids": requirement_ids,
            "review_condition_ids": condition_ids,
            "no_dependencies_declared_in_registers": not requirement_ids,
            "human_no_dependency_confirmation_still_required": not requirement_ids,
        })
    return {
        "schema_version": "1.0.0",
        "generator_version": "lineage-requirements-v4",
        "source_manifest_file": "data/research/dataset_source_manifest_2026-12-12.json",
        "source_license_register_file": "research/datasets/source_license_register.json",
        "requirements": requirements,
        "review_conditions": review_conditions,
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
        manifest = strict_json_loads(args.manifest.read_text(encoding="utf-8"))
        license_register = strict_json_loads(args.license_register.read_text(encoding="utf-8"))
        generated = build_requirements(manifest, license_register)
        payload = json.dumps(generated, ensure_ascii=False, indent=2) + "\n"
        if args.check:
            if not args.output.exists() or args.output.read_text(encoding="utf-8") != payload:
                parser.error("lineage dependency requirements inventory is missing or stale")
            print(json.dumps({
                "requirements_count": len(generated["requirements"]),
                "review_conditions_count": len(generated["review_conditions"]),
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
            "review_conditions_count": len(generated["review_conditions"]),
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
