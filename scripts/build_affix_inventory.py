#!/usr/bin/env python3
"""Build an evidence-preserving inventory of MorphyNet derivational affix labels.

The inventory groups source edges by their exact annotated affix. It does not
decide whether an annotation is a productive affix, a combining form, a bound
root, a clipping, or an error. All classifications remain pending.
"""
import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def build_inventory(candidates, reviewed_suffixes=None, reviewed_combining_forms=None, reviewed_prefixes=None):
    groups = {}
    edge_count = 0
    for group in candidates.get("groups", []):
        for edge in group.get("relationships", []):
            edge_type = str(edge.get("type", "")).strip().lower()
            if edge_type not in {"prefix", "suffix"}:
                continue
            morpheme = str(edge.get("morpheme", "")).strip()
            if not morpheme:
                continue
            key = (edge_type, morpheme)
            item = groups.setdefault(key, {
                "affix_type": edge_type,
                "morpheme": morpheme,
                "edge_count": 0,
                "source_rows": set(),
                "pos_transitions": Counter(),
                "source_pos_counts": Counter(),
                "target_pos_counts": Counter(),
                "examples": [],
            })
            item["edge_count"] += 1
            edge_count += 1
            item["source_rows"].update(edge.get("source_rows", []))
            source_pos = edge.get("source_pos", "unknown")
            target_pos = edge.get("target_pos", "unknown")
            item["pos_transitions"][(source_pos, target_pos)] += 1
            item["source_pos_counts"][source_pos] += 1
            item["target_pos_counts"][target_pos] += 1
            example = {
                "source": edge.get("source"),
                "target": edge.get("target"),
                "source_pos": source_pos,
                "target_pos": target_pos,
                "source_rows": sorted(edge.get("source_rows", [])),
            }
            if len(item["examples"]) < 12:
                item["examples"].append(example)

    records = []
    for key in sorted(groups):
        item = groups[key]
        examples = sorted(
            item["examples"],
            key=lambda x: (x["source"] or "", x["target"] or "", x["source_rows"]),
        )
        records.append({
            "affix_id": "%s:%s" % key,
            "affix_type": item["affix_type"],
            "morpheme": item["morpheme"],
            "edge_count": item["edge_count"],
            "source_row_count": len(item["source_rows"]),
            "source_rows": sorted(item["source_rows"]),
            "pos_transitions": [
                {"source_pos": src, "target_pos": tgt, "count": count}
                for (src, tgt), count in sorted(item["pos_transitions"].items())
            ],
            "source_pos_counts": dict(sorted(item["source_pos_counts"].items())),
            "target_pos_counts": dict(sorted(item["target_pos_counts"].items())),
            "examples": examples,
            "classification": None,
            "classification_confidence": None,
            "classification_rationale": "",
            "classification_sources": [],
            "human_review_status": "pending",
            "production_approved": False,
        })

    if reviewed_suffixes:
        source_records = reviewed_suffixes.get("shared_sources", [])
        reviewed = {item["affix_id"]: item for item in reviewed_suffixes.get("records", [])}
        for record in records:
            overlay = reviewed.get(record["affix_id"])
            if not overlay:
                continue
            record["classification"] = overlay.get("classification")
            record["classification_confidence"] = overlay.get("confidence")
            record["classification_rationale"] = overlay.get("rationale", "")
            record["classification_sources"] = [
                source_records[index]
                for index in overlay.get("source_ids", [])
                if isinstance(index, int) and 0 <= index < len(source_records)
            ]
            record["classification_source"] = "data/research/derivational_suffixes_reviewed.json"

    if reviewed_prefixes:
        source_records = reviewed_prefixes.get("shared_sources", [])
        reviewed = {item["affix_id"]: item for item in reviewed_prefixes.get("records", [])}
        for record in records:
            if record["affix_type"] != "prefix":
                continue
            overlay = reviewed.get(record["affix_id"])
            if not overlay:
                continue
            record["classification"] = overlay.get("reviewed_class")
            record["classification_confidence"] = overlay.get("confidence")
            record["classification_rationale"] = overlay.get("rationale", "")
            record["classification_sources"] = [
                source_records[index]
                for index in overlay.get("source_ids", [])
                if isinstance(index, int) and 0 <= index < len(source_records)
            ]
            record["classification_source"] = "data/research/derivational_prefixes_reviewed.json"

    if reviewed_combining_forms:
        for overlay in reviewed_combining_forms.get("records", []):
            form = str(overlay.get("form", "")).strip()
            positions = overlay.get("position", [])
            affix_types = set()
            if "initial" in positions:
                affix_types.add("prefix")
            if "final" in positions:
                affix_types.add("suffix")
            for affix_type in affix_types:
                affix_id = affix_type + ":" + form
                record = next((item for item in records if item["affix_id"] == affix_id), None)
                if record is None:
                    continue
                record["classification"] = overlay.get("reviewed_class")
                record["classification_confidence"] = overlay.get("confidence")
                record["classification_rationale"] = " ".join(
                    [sense.get("meaning", "") for sense in overlay.get("senses", [])] +
                    overlay.get("caveats", [])
                ).strip()
                record["classification_sources"] = overlay.get("sources", [])
                record["classification_source"] = "data/research/combining_forms_reviewed.json"
                record["classification_senses"] = overlay.get("senses", [])

    stats = {
        "unique_affix_labels": len(records),
        "prefix_labels": sum(r["affix_type"] == "prefix" for r in records),
        "suffix_labels": sum(r["affix_type"] == "suffix" for r in records),
        "edge_records": edge_count,
        "prefix_edge_records": sum(r["edge_count"] for r in records if r["affix_type"] == "prefix"),
        "suffix_edge_records": sum(r["edge_count"] for r in records if r["affix_type"] == "suffix"),
        "classified_affix_labels": sum(r["classification"] is not None for r in records),
        "unclassified_affix_labels": sum(r["classification"] is None for r in records),
    }
    return records, stats


def render_report(records, stats, source_sha):
    lines = [
        "# MorphyNet derivational affix inventory candidates",
        "",
        "Research inventory only. Exact source labels are preserved; no affix classification or edge approval is implied.",
        "",
        "## Provenance",
        "",
        "- Candidate input SHA-256: `%s`" % source_sha,
        "- MorphyNet source: https://github.com/kbatsuren/MorphyNet",
        "- Source scope: English derivational relationships only.",
        "",
        "## Inventory counts",
        "",
    ]
    for key, value in stats.items():
        lines.append("- **%s:** %s" % (key.replace("_", " "), format(value, ",")))
    for affix_type in ("prefix", "suffix"):
        subset = [r for r in records if r["affix_type"] == affix_type]
        lines.extend(["", "## Top %s labels by edge count" % affix_type, ""])
        for record in sorted(subset, key=lambda r: (-r["edge_count"], r["morpheme"]))[:100]:
            lines.append("- `%s`: %s edges; %s source rows" % (
                record["morpheme"], format(record["edge_count"], ","),
                format(record["source_row_count"], ","),
            ))
    lines.extend([
        "",
        "## Classification safeguards",
        "",
        "- Form-level classifications are not edge approvals; every matching source edge remains pending individual review.\n- Unclassified labels remain pending classification.",
        "- Frequency is a workload-prioritization signal, not proof of affix validity or productivity.",
        "- MorphyNet labels may represent productive affixes, combining forms, bound roots, compound elements, clippings, spelling variants, or questionable analyses.",
        "- Prefix and suffix labels are kept separate even when their strings match.",
        "- All contributing source row IDs are preserved for traceability.",
        "- The inventory does not create, remove, approve, or alter any word-family edge.",
        "- No production vocabulary or application files are modified.",
        "",
    ])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidates", required=True, type=Path)
    parser.add_argument("--out-json", required=True, type=Path)
    parser.add_argument("--report", required=True, type=Path)
    parser.add_argument("--reviewed-suffixes", type=Path)
    parser.add_argument("--reviewed-combining-forms", type=Path)
    parser.add_argument("--reviewed-prefixes", type=Path)
    args = parser.parse_args()

    raw = args.candidates.read_bytes()
    candidates = json.loads(raw.decode("utf-8"))
    reviewed_suffixes = None
    if args.reviewed_suffixes:
        reviewed_suffixes = json.loads(args.reviewed_suffixes.read_text(encoding="utf-8"))
    reviewed_combining_forms = None
    if args.reviewed_combining_forms:
        reviewed_combining_forms = json.loads(args.reviewed_combining_forms.read_text(encoding="utf-8"))
    reviewed_prefixes = None
    if args.reviewed_prefixes:
        reviewed_prefixes = json.loads(args.reviewed_prefixes.read_text(encoding="utf-8"))
    records, stats = build_inventory(candidates, reviewed_suffixes, reviewed_combining_forms, reviewed_prefixes)
    source_sha = hashlib.sha256(raw).hexdigest()
    payload = {
        "schema_version": 1,
        "generated_by": "scripts/build_affix_inventory.py",
        "policy": {
            "classification_is_pending": True,
            "frequency_is_not_validity_evidence": True,
            "production_approved": False,
            "source_rows_preserved": True,
        },
        "source": candidates.get("source", {}),
        "candidate_input_sha256": source_sha,
        "reviewed_suffixes_path": str(args.reviewed_suffixes) if args.reviewed_suffixes else None,
        "reviewed_suffixes_sha256": sha256(args.reviewed_suffixes) if args.reviewed_suffixes else None,
        "reviewed_combining_forms_path": str(args.reviewed_combining_forms) if args.reviewed_combining_forms else None,
        "reviewed_combining_forms_sha256": sha256(args.reviewed_combining_forms) if args.reviewed_combining_forms else None,
        "reviewed_prefixes_path": str(args.reviewed_prefixes) if args.reviewed_prefixes else None,
        "reviewed_prefixes_sha256": sha256(args.reviewed_prefixes) if args.reviewed_prefixes else None,
        "stats": stats,
        "affixes": records,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.report.write_text(render_report(records, stats, source_sha), encoding="utf-8")
    print(json.dumps(stats, sort_keys=True))


if __name__ == "__main__":
    main()
