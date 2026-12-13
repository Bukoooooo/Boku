#!/usr/bin/env python3
"""Create hash-only relation-pair fingerprints from normalized assertion JSONL.\nFingerprints are stable and potentially guessable, not anonymization or confidentiality controls.

The input is optional local/CI output from the two normalization pipelines.
The output contains only SHA-256 fingerprints and aggregate counts, never forms.
"""
from __future__ import annotations
import argparse, hashlib, json
from collections import defaultdict
from pathlib import Path

def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def language_key(value):
    raw = str(value or "unknown").strip().casefold()
    return "en" if raw in {"en", "eng", "english"} else raw

def norm_hash(endpoint):
    if not isinstance(endpoint, dict):
        return None
    value = endpoint.get("normalized_form")
    return digest(str(value)) if value else None

def pair_record(a):
    rel = a.get("relation") or {}
    direction = rel.get("direction", "unknown")
    subject = norm_hash(a.get("subject"))
    obj = norm_hash(a.get("object"))
    if not subject or not obj or direction == "none":
        return None
    subject_obj, object_obj = a.get("subject") or {}, a.get("object") or {}
    subject_meta = (subject, language_key(subject_obj.get("language")),
                    sorted(subject_obj.get("source_pos") or []),
                    digest(str(subject_obj.get("sense_id"))) if subject_obj.get("sense_id") else None)
    object_meta = (obj, language_key(object_obj.get("language")),
                   sorted(object_obj.get("source_pos") or []),
                   digest(str(object_obj.get("sense_id"))) if object_obj.get("sense_id") else None)
    if direction == "symmetric":
        left_meta, right_meta = sorted((subject_meta, object_meta), key=lambda x: json.dumps(x, sort_keys=True))
    else:
        left_meta, right_meta = subject_meta, object_meta
    left, right = left_meta[0], right_meta[0]
    source = a.get("source") or {}
    pair = {
        "left": left, "right": right,
        "relation_type": rel.get("relation_type", "unknown"),
        "direction": direction,
        "left_language": left_meta[1], "right_language": right_meta[1],
        "left_pos": left_meta[2], "right_pos": right_meta[2],
        "left_sense": left_meta[3], "right_sense": right_meta[3],
    }
    pair_hash = digest(json.dumps(pair, sort_keys=True, separators=(",", ":")))
    pair_only_hash = digest(json.dumps({"left":left,"right":right,"direction":direction,
                                        "left_language":left_meta[1],"right_language":right_meta[1]},
                                       sort_keys=True,separators=(",",":")))
    unordered_endpoints = sorted(
        [(subject_meta[0], subject_meta[1]), (object_meta[0], object_meta[1])],
        key=lambda x: json.dumps(x, sort_keys=True)
    )
    unordered_pair_hash = digest(json.dumps({"endpoints":unordered_endpoints},
                                            sort_keys=True,separators=(",",":")))
    return {
        "source_id": source.get("dataset_id", "unknown"),
        "lineage_group": source.get("lineage_group", source.get("dataset_id", "unknown")),
        "assertion_kind": a.get("assertion_kind", "unknown"),
        "pair_hash": pair_hash,
        "pair_only_hash": pair_only_hash,
        "unordered_pair_hash": unordered_pair_hash,
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", action="append", required=True,
                    help="Normalized assertion JSONL input; repeat for multiple sources.")
    ap.add_argument("--output", default="relation-pair-hash-audit.json")
    args = ap.parse_args()
    output_path=Path(args.output).resolve()
    protected_paths={Path(name).resolve() for name in args.input}
    path_collision=output_path in protected_paths
    if not path_collision and output_path.exists():
        path_collision=any(p.exists() and output_path.samefile(p) for p in protected_paths)
    if path_collision:
        ap.error("--output must not point to any input JSONL file")
    by_source, by_lineage, pair_only_by_source = defaultdict(set), defaultdict(set), defaultdict(set)
    counts = defaultdict(int)
    for name in args.input:
        with Path(name).open(encoding="utf-8") as f:
            for line_no, line in enumerate(f, 1):
                if not line.strip():
                    continue
                a = json.loads(line)
                r = pair_record(a)
                if r is None:
                    counts["non_pair_or_structural_skipped"] += 1
                    continue
                source, lineage = r["source_id"], r["lineage_group"]
                by_source[source].add(r["pair_hash"])
                by_lineage[lineage].add(r["pair_hash"])
                pair_only_by_source[source].add(r["pair_only_hash"])
                counts[source + ":" + r["assertion_kind"]] += 1
    sources = sorted(by_source)
    overlaps = {}
    for i, left in enumerate(sources):
        for right in sources[i+1:]:
            overlaps[left + "|" + right] = {
                "typed_pair_hash_overlap": len(by_source[left] & by_source[right]),
                "endpoint_pair_overlap": len(pair_only_by_source[left] & pair_only_by_source[right]),
            }
    report = {
        "schema_version": "1.0.0",
        "hash_algorithm": "sha256",
        "inputs": [{"path_name_only":Path(p).name} for p in args.input],
        "assertion_counts": dict(sorted(counts.items())),
        "unique_typed_relation_pairs_by_source": {k:len(v) for k,v in sorted(by_source.items())},
        "unique_typed_relation_pairs_by_lineage": {k:len(v) for k,v in sorted(by_lineage.items())},
        "cross_source_pair_overlap": overlaps,
        "interpretation": [
            "Only endpoint, sense, and relation fingerprints are emitted; no lexical forms or definitions are exported.",
            "Typed-pair overlap requires matching relation label, direction, POS, and available sense identifiers.",
            "Endpoint-pair overlap ignores relation label but preserves direction; it is a candidate for manual semantic reconciliation, not proof of equivalence.",
            "Symmetric relations are canonicalized by sorting endpoint hashes; directional relations retain source orientation.",
            "Lineage groups are reported separately so derivative datasets are not counted as independent corroboration.",
            "Assertions remain candidates. Hash overlap does not authorize merging, approval, or production import.",
        ],
    }
    Path(args.output).write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
