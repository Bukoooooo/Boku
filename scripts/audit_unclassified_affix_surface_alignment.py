#!/usr/bin/env python3
"""Audit exact surface attachment of MorphyNet affix labels without approving edges."""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path


def classify_surface(record, edge):
    source = str(edge.get("source") or "")
    target = str(edge.get("target") or "")
    morpheme = str(record.get("morpheme") or "")
    kind = record.get("affix_type")
    if not source or not target or not morpheme:
        return "missing_surface_form"
    if kind == "prefix":
        exact, hyphenated = morpheme + source, morpheme + "-" + source
        boundary = target.startswith(morpheme) or target.startswith(morpheme + "-")
    else:
        exact, hyphenated = source + morpheme, source + "-" + morpheme
        boundary = target.endswith(morpheme) or target.endswith("-" + morpheme)
    if target == exact:
        return "exact_attachment"
    if target == hyphenated:
        return "hyphenated_attachment"
    if target.casefold() == exact.casefold():
        return "casefold_attachment"
    if target.casefold() == hyphenated.casefold():
        return "casefold_hyphenated_attachment"
    if boundary:
        return "boundary_match_remainder_differs"
    return "no_exact_boundary_match"


def build(candidates, inventory):
    grouped = defaultdict(list)
    for group in candidates.get("groups", []):
        for edge in group.get("relationships", []):
            kind = str(edge.get("type", "")).strip().lower()
            morpheme = str(edge.get("morpheme", "")).strip()
            if kind in {"prefix", "suffix"} and morpheme:
                grouped[kind + ":" + morpheme].append(edge)

    records = []
    overall = Counter()
    unclassified = Counter()
    for affix in inventory.get("affixes", []):
        affix_id = affix["affix_id"]
        edges = grouped.get(affix_id, [])
        counts = Counter()
        examples = defaultdict(list)
        source_rows = set()
        for edge in edges:
            category = classify_surface(affix, edge)
            counts[category] += 1
            overall[category] += 1
            if not affix.get("classification"):
                unclassified[category] += 1
            source_rows.update(edge.get("source_rows", []))
            if len(examples[category]) < 12:
                examples[category].append({
                    "source": edge.get("source"), "target": edge.get("target"),
                    "source_pos": edge.get("source_pos"), "target_pos": edge.get("target_pos"),
                    "source_rows": sorted(edge.get("source_rows", [])),
                })
        ordered = sorted(edges, key=lambda e: (e.get("source") or "", e.get("target") or "", e.get("source_rows", [])))
        records.append({
            "affix_id": affix_id, "affix_type": affix.get("affix_type"),
            "morpheme": affix.get("morpheme"), "classification": affix.get("classification"),
            "human_review_status": affix.get("human_review_status", "pending"),
            "production_approved": False,
            "inventory_edge_count": affix.get("edge_count", 0),
            "observed_edge_count": len(edges),
            "source_row_count": len(source_rows), "source_rows": sorted(source_rows),
            "surface_alignment_counts": dict(sorted(counts.items())),
            "examples_by_alignment": {key: examples[key] for key in sorted(examples)},
            "pos_transitions": affix.get("pos_transitions", []),
            "warning": "Surface alignment is descriptive evidence only. It does not establish a morpheme sense, semantic relationship, lexical validity, derivational status, or approval.",
        })
    records.sort(key=lambda r: (-r["observed_edge_count"], r["affix_id"]))
    unclassified_records = [r for r in records if not r["classification"]]
    return {
        "schema_version": 1,
        "generated_by": "scripts/audit_unclassified_affix_surface_alignment.py",
        "policy": {
            "surface_alignment_is_not_morphological_proof": True,
            "no_spelling_similarity_edges_created": True,
            "no_affix_classifications_added": True,
            "no_edge_decisions_or_approvals_created": True,
            "all_unclassified_labels_remain_unclassified": True,
            "inflectional_and_derivational_status_requires_separate_review": True,
        },
        "stats": {
            "inventory_affix_labels": len(records),
            "labels_with_source_edges": sum(r["observed_edge_count"] > 0 for r in records),
            "unclassified_affix_labels": len(unclassified_records),
            "unclassified_edge_records": sum(r["observed_edge_count"] for r in unclassified_records),
            "labels_with_inventory_count_mismatch": sum(r["inventory_edge_count"] != r["observed_edge_count"] for r in records),
            "overall_surface_alignment_counts": dict(sorted(overall.items())),
            "unclassified_surface_alignment_counts": dict(sorted(unclassified.items())),
            "production_approved_labels": sum(r["production_approved"] for r in records),
        },
        "affixes": records,
        "unclassified_affixes": unclassified_records,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidates", type=Path, required=True)
    parser.add_argument("--inventory", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-affix-surface-alignment.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-affix-surface-alignment.md"))
    args = parser.parse_args()
    result = build(json.loads(args.candidates.read_text(encoding="utf-8")),
                   json.loads(args.inventory.read_text(encoding="utf-8")))
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# MorphyNet affix surface-alignment audit", "",
        "This is an evidence-organizing audit, not a morphological classifier. Exact concatenation does not prove a valid derivational relationship; non-exact forms may involve spelling changes or source-analysis errors.", "",
        "## Summary", "",
    ]
    for key, value in result["stats"].items():
        if isinstance(value, dict):
            continue
        lines.append(f"- {key.replace('_', ' ')}: **{value:,}**")
    lines += ["", "## Unclassified label surface patterns", "", "| Alignment category | Edge records |", "|---|---:|"]
    lines += [f"| {key} | {value:,} |" for key, value in result["stats"]["unclassified_surface_alignment_counts"].items()]
    lines += ["", "## Highest-volume unclassified labels", "",
              "| Label | Edges | Exact | Hyphenated | Casefold | Remainder differs | No boundary match |",
              "|---|---:|---:|---:|---:|---:|---:|"]
    for record in sorted(result["unclassified_affixes"], key=lambda r: (-r["observed_edge_count"], r["affix_id"]))[:250]:
        c = record["surface_alignment_counts"]
        exact = c.get("exact_attachment", 0)
        hyphen = c.get("hyphenated_attachment", 0)
        casefold = c.get("casefold_attachment", 0) + c.get("casefold_hyphenated_attachment", 0)
        mismatch = c.get("boundary_match_remainder_differs", 0)
        none = c.get("no_exact_boundary_match", 0)
        lines.append(f"| {record['affix_id']} | {record['observed_edge_count']:,} | {exact:,} | {hyphen:,} | {casefold:,} | {mismatch:,} | {none:,} |")
    lines += ["", "## Review cautions", "",
              "- Prefix/suffix labels may be free words, clippings, combining forms, bound roots, compound elements, spelling fragments, or annotation errors.",
              "- Some apparently exact attachments may be inflectional or semantically unrelated; inspect POS, meaning, lexical evidence, and source rows.",
              "- This report does not classify any label and does not approve any edge.",
              "- Source-row identifiers are retained in the JSON for traceability."]
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
