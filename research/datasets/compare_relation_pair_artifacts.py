#!/usr/bin/env python3
"""Compare hash-only relation-pair artifacts from the general and Etymology-DB pipelines.

No lexical forms, definitions, or raw assertions are read or emitted.
"""
from __future__ import annotations
import argparse, hashlib, json, re
from pathlib import Path

HEX64 = re.compile(r"^[0-9a-f]{64}$")

def load_hashes(value, label):
    if not isinstance(value, list):
        raise ValueError(f"{label} must be a list.")
    if any(not isinstance(x, str) or not HEX64.fullmatch(x) for x in value):
        raise ValueError(f"{label} contains a non-SHA-256 value.")
    if len(value) != len(set(value)):
        raise ValueError(f"{label} contains duplicate hashes.")
    return set(value)

def compare(general, etymology):
    if general.get("hash_algorithm") != "sha256" or etymology.get("hash_algorithm") != "sha256":
        raise ValueError("Both artifacts must declare sha256.")
    if etymology.get("english_to_english_only") is not True:
        raise ValueError("Etymology artifact must explicitly be English-to-English only.")
    general_sources = general.get("typed_pair_hashes_by_source")
    general_endpoints = general.get("endpoint_pair_hashes_by_source")
    general_unordered = general.get("unordered_endpoint_pair_hashes_by_source")
    lineage_by_source = general.get("lineage_group_by_source")
    if not isinstance(general_sources, dict) or not isinstance(general_endpoints, dict) or not isinstance(general_unordered, dict):
        raise ValueError("General artifact is missing source-keyed hash maps.")
    if not isinstance(lineage_by_source, dict):
        raise ValueError("General artifact is missing source-to-lineage mapping.")
    typed_by_status = etymology.get("typed_pair_hashes_by_validation_status")
    endpoints_by_status = etymology.get("endpoint_pair_hashes_by_validation_status")
    unordered_by_status = etymology.get("unordered_endpoint_pair_hashes_by_validation_status")
    if not isinstance(typed_by_status, dict) or not isinstance(endpoints_by_status, dict) or not isinstance(unordered_by_status, dict):
        raise ValueError("Etymology artifact must separate relation hashes by validation status.")
    ety_typed_by_status = {k:load_hashes(v, f"Etymology typed hashes ({k})")
                           for k,v in typed_by_status.items()}
    ety_endpoints_by_status = {k:load_hashes(v, f"Etymology endpoint hashes ({k})")
                               for k,v in endpoints_by_status.items()}
    ety_unordered_by_status = {k:load_hashes(v, f"Etymology unordered endpoint hashes ({k})")
                               for k,v in unordered_by_status.items()}
    ety_typed = ety_typed_by_status.get("candidate", set())
    ety_endpoints = ety_endpoints_by_status.get("candidate", set())
    ety_unordered = ety_unordered_by_status.get("candidate", set())
    ety_review_typed = set().union(*(v for k,v in ety_typed_by_status.items() if k != "candidate")) - ety_typed
    ety_review_endpoints = set().union(*(v for k,v in ety_endpoints_by_status.items() if k != "candidate")) - ety_endpoints
    ety_review_unordered = set().union(*(v for k,v in ety_unordered_by_status.items() if k != "candidate")) - ety_unordered
    typed_by_source = {}
    endpoints_by_source = {}
    unordered_by_source = {}
    rows = {}
    for source in sorted(general_sources):
        typed = load_hashes(general_sources[source], f"{source} typed hashes")
        endpoints = load_hashes(general_endpoints.get(source), f"{source} endpoint hashes")
        unordered = load_hashes(general_unordered.get(source), f"{source} unordered endpoint hashes")
        typed_by_source[source] = typed
        endpoints_by_source[source] = endpoints
        unordered_by_source[source] = unordered
        typed_overlap = typed & ety_typed
        endpoint_overlap = endpoints & ety_endpoints
        unordered_overlap = unordered & ety_unordered
        review_unordered_overlap = unordered & ety_review_unordered
        union = len(endpoints | ety_endpoints)
        rows[source] = {
            "general_typed_pairs": len(typed),
            "etymology_typed_pairs": len(ety_typed),
            "typed_pair_overlap": len(typed_overlap),
            "general_endpoint_pairs": len(endpoints),
            "etymology_endpoint_pairs": len(ety_endpoints),
            "endpoint_pair_overlap": len(endpoint_overlap),
            "endpoint_pair_jaccard": round(len(endpoint_overlap) / union, 8) if union else 0.0,
            "review_only_typed_pair_overlap": len(typed & ety_review_typed),
            "review_only_endpoint_pair_overlap": len(endpoints & ety_review_endpoints),
            "unordered_endpoint_pair_overlap": len(unordered_overlap),
            "review_only_unordered_endpoint_pair_overlap": len(review_unordered_overlap),
        }
    cross_general = {}
    sources = sorted(typed_by_source)
    for index, left in enumerate(sources):
        for right in sources[index + 1:]:
            typed_overlap = typed_by_source[left] & typed_by_source[right]
            endpoint_overlap = endpoints_by_source[left] & endpoints_by_source[right]
            unordered_overlap = unordered_by_source[left] & unordered_by_source[right]
            union = len(endpoints_by_source[left] | endpoints_by_source[right])
            left_lineage = lineage_by_source.get(left)
            right_lineage = lineage_by_source.get(right)
            cross_general[left + "|" + right] = {
                "typed_pair_overlap": len(typed_overlap),
                "endpoint_pair_overlap": len(endpoint_overlap),
                "unordered_endpoint_pair_overlap": len(unordered_overlap),
                "endpoint_pair_jaccard": round(len(endpoint_overlap) / union, 8) if union else 0.0,
                "same_lineage": bool(left_lineage and left_lineage == right_lineage),
                "shared_lineage_group": left_lineage if left_lineage and left_lineage == right_lineage else None,
            }
    return {
        "schema_version": "1.0.0",
        "hash_algorithm": "sha256",
        "general_source_revision": general.get("source_revision"),
        "etymology_source_commit": etymology.get("source_commit"),
        "etymology_language_scope": "English-to-English only",
        "general_lineage_group_by_source": dict(sorted(lineage_by_source.items())),
        "etymology_candidate_typed_pairs": len(ety_typed),
        "etymology_candidate_endpoint_pairs": len(ety_endpoints),
        "etymology_candidate_unordered_endpoint_pairs": len(ety_unordered),
        "etymology_review_typed_pairs": len(ety_review_typed),
        "etymology_review_endpoint_pairs": len(ety_review_endpoints),
        "etymology_review_unordered_endpoint_pairs": len(ety_review_unordered),
        "comparison_by_general_source": rows,
        "cross_general_source_overlap": cross_general,
        "interpretation": [
            "Typed-pair overlap requires matching endpoint hashes, endpoint languages, relation label, direction, POS, and available sense identifiers.",
            "Endpoint-pair overlap ignores relation label, POS, and sense identifiers but preserves endpoint languages and source direction.",
            "Primary Etymology overlaps include only validation status candidate. Conflict and insufficient-evidence overlaps are reported separately as review-only.",
            "Ordered endpoint-pair overlap preserves direction; unordered endpoint-pair overlap ignores direction and is a broader manual-review lead only.",
            "Neither ordered nor unordered endpoint-pair overlap proves relation-label equivalence or semantic direction.",
            "Endpoint-pair overlap is only a manual review lead, not proof that two labels have equivalent meanings.",
            "No source lineage is treated as independent corroboration merely because it appears under multiple dataset IDs.",
            "No candidate is approved, merged, or imported into Boku."
        ]
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--general", required=True)
    ap.add_argument("--etymology", required=True)
    ap.add_argument("--output", default="relation-pair-reconciliation.json")
    args = ap.parse_args()
    output_path=Path(args.output).resolve()
    protected_paths={Path(args.general).resolve(),Path(args.etymology).resolve()}
    path_collision=output_path in protected_paths
    if not path_collision and output_path.exists():
        path_collision=any(p.exists() and output_path.samefile(p) for p in protected_paths)
    if path_collision:
        ap.error("--output must not point to either input artifact")
    general = json.loads(Path(args.general).read_text(encoding="utf-8"))
    etymology = json.loads(Path(args.etymology).read_text(encoding="utf-8"))
    report = compare(general, etymology)
    Path(args.output).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
