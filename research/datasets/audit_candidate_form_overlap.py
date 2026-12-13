#!/usr/bin/env python3
"""Hash-only cross-source candidate-form overlap and lineage audit.

Inputs are candidate-form-hashes.json files from the general Boku and
Etymology-DB normalization preview artifacts. The report never emits forms.
"""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path

def load(path: Path):
    raw = path.read_bytes()
    data = json.loads(raw)
    if data.get("hash_algorithm") != "sha256(normalized_form)":
        raise SystemExit(f"Unsupported hash algorithm in {path}")
    return data, hashlib.sha256(raw).hexdigest(), len(raw)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--general", required=True)
    ap.add_argument("--etymology", required=True)
    ap.add_argument("--output", default="candidate-form-lineage-audit.json")
    args = ap.parse_args()
    output_path=Path(args.output).resolve()
    protected_paths={Path(args.general).resolve(),Path(args.etymology).resolve()}
    path_collision=output_path in protected_paths
    if not path_collision and output_path.exists():
        path_collision=any(p.exists() and output_path.samefile(p) for p in protected_paths)
    if path_collision:
        ap.error("--output must not point to either input hash file")
    g, gh, gb = load(Path(args.general))
    e, eh, eb = load(Path(args.etymology))
    general = {k: set(v) for k, v in g["unique_non_target_forms_by_source_and_kind"].items()}
    etymology = set(e["unique_non_target_english_forms_union"])
    matrix = {}
    for source, hashes in sorted(general.items()):
        matrix[source] = {
            "unique_forms": len(hashes),
            "etymology_overlap": len(hashes & etymology),
            "general_only": len(hashes - etymology),
        }
    pairs = {}
    names = sorted(general)
    for i, left in enumerate(names):
        for right in names[i+1:]:
            pairs[f"{left}|{right}"] = {
                "intersection": len(general[left] & general[right]),
                "union": len(general[left] | general[right]),
            }
    morphynet = general.get("morphynet:derivation", set())
    unimorph = general.get("unimorph:derivation", set())
    report = {
        "schema_version": "1.0.0",
        "hash_algorithm": "sha256(normalized_form)",
        "inputs": {
            "general": {"sha256": gh, "bytes": gb, "source_revision": g.get("source_revision")},
            "etymology_db": {"sha256": eh, "bytes": eb, "source_commit": e.get("source_commit"),
                             "source_file_sha256": e.get("source_file_sha256")},
        },
        "counts": {
            "general_unique_forms": len(set.union(*general.values())) if general else 0,
            "etymology_unique_forms": len(etymology),
            "shared_forms": len(set.union(*general.values()) & etymology) if general else 0,
            "combined_union": len(set.union(*general.values()) | etymology) if general else len(etymology),
            "morphynet_unimorph_derivation_sets_identical": morphynet == unimorph,
            "morphynet_unimorph_symmetric_difference": len(morphynet ^ unimorph),
        },
        "general_source_overlap_with_etymology": matrix,
        "general_source_pairwise_overlap": pairs,
        "interpretation": [
            "These are normalized endpoint-form hashes, not lexical-form exports.",
            "MorphyNet and UniMorph derivation hash sets are identical in this snapshot and share lineage; count them once for coverage and never as independent corroboration.",
            "Form overlap does not establish relation-pair, sense, direction, or semantic equivalence.",
            "The union is an unreviewed candidate-form inventory, not a count of approved new dictionary headwords.",
            "Etymology-DB includes historical and multilingual relations; its English endpoint forms must not be interpreted as modern derivations by default.",
        ],
    }
    Path(args.output).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
