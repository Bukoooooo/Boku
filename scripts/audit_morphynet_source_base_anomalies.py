#!/usr/bin/env python3
"""Flag possible MorphyNet source-base anomalies for manual review."""
import argparse
import csv
import gzip
import json
from collections import Counter, defaultdict
from pathlib import Path


def read_oewn_lemmas(path):
    lemmas = defaultdict(set)
    metadata = {}
    with gzip.open(path, "rt", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        for row in reader:
            if not metadata:
                metadata = {
                    "source_dataset": row.get("source_dataset"),
                    "source_revision": row.get("source_revision"),
                }
            lemma = row.get("lemma", "")
            if lemma:
                lemmas[lemma.casefold()].add(row.get("pos_label", "unknown"))
    return lemmas, metadata


def build(source_audit, oewn_lemmas, oewn_metadata=None):
    records = []
    seen_edges = set()
    seen_rows = set()
    for item in source_audit.get("records", []):
        edge_id = item.get("edge_id")
        if not edge_id or edge_id in seen_edges:
            raise ValueError(f"Missing or duplicate edge ID: {edge_id!r}")
        seen_edges.add(edge_id)
        for row in item.get("source_rows", []):
            source_record = row.get("source_record") or {}
            source = source_record.get("source_lemma") or ""
            target = source_record.get("target_lemma") or ""
            prefix = source_record.get("morpheme") or ""
            if source_record.get("morpheme_type") != "prefix" or not prefix:
                continue
            if not target.casefold().startswith(prefix.casefold()):
                continue
            candidate_base = target[len(prefix):]
            if not candidate_base:
                continue
            if source.casefold() == "prefix":
                anomaly_type = "generic_prefix_placeholder"
            elif source.casefold() == (candidate_base + target).casefold():
                anomaly_type = "source_lemma_target_concatenation"
            else:
                continue
            source_row = row.get("source_row")
            row_key = (edge_id, source_row)
            if row_key in seen_rows:
                raise ValueError(f"Duplicate source-row reference: {row_key!r}")
            seen_rows.add(row_key)
            records.append({
                "edge_id": edge_id,
                "source_row": source_row,
                "anomaly_type": anomaly_type,
                "recorded_source_lemma": source,
                "target_lemma": target,
                "prefix": prefix,
                "candidate_base": candidate_base,
                "candidate_base_oewn_pos": sorted(oewn_lemmas.get(candidate_base.casefold(), set())),
                "recorded_source_oewn_pos": (
                    [] if source.casefold() == "prefix"
                    else sorted(oewn_lemmas.get(source.casefold(), set()))
                ),
                "target_oewn_pos": sorted(oewn_lemmas.get(target.casefold(), set())),
                "source_pos_code": source_record.get("source_pos_code"),
                "target_pos_code": source_record.get("target_pos_code"),
                "source_row_status": row.get("status"),
                "raw_tsv_line": source_record.get("raw_tsv_line"),
                "human_decision": item.get("human_decision", "pending"),
                "approved": item.get("approved", False),
                "production_approved": item.get("production_approved", False),
            })
    records.sort(key=lambda x: (x["source_row"] or 0, x["edge_id"]))
    type_counts = Counter(x["anomaly_type"] for x in records)
    stats = {
        "candidate_count": len(records),
        "source_lemma_target_concatenation_count": type_counts["source_lemma_target_concatenation"],
        "generic_prefix_placeholder_count": type_counts["generic_prefix_placeholder"],
        "candidate_bases_attested_in_oewn": sum(bool(x["candidate_base_oewn_pos"]) for x in records),
        "candidate_bases_not_attested_in_oewn": sum(not x["candidate_base_oewn_pos"] for x in records),
        "nonplaceholder_recorded_source_lemmas_attested_in_oewn": sum(
            x["recorded_source_lemma"].casefold() != "prefix" and bool(x["recorded_source_oewn_pos"])
            for x in records
        ),
        "source_rows_with_both_pos_codes_unknown": sum(
            x["source_pos_code"] == "U" and x["target_pos_code"] == "U" for x in records
        ),
        "pending_decisions": sum(x["human_decision"] == "pending" for x in records),
        "approved_proposals": sum(x["approved"] is True for x in records),
        "production_approvals": sum(x["production_approved"] is True for x in records),
    }
    return {
        "schema_version": 1,
        "generated_by": "scripts/audit_morphynet_source_base_anomalies.py",
        "policy": {
            "diagnostic_only": True,
            "candidate_base_is_not_an_automatic_correction": True,
            "source_rows_are_not_modified": True,
            "human_decisions_preserved": True,
            "no_approvals_or_rejections_created": True,
            "absence_from_oewn_is_not_rejection_evidence": True,
        },
        "sources": {
            "morphynet": source_audit.get("source", {}),
            "oewn_lexical_entries": oewn_metadata or {},
        },
        "stats": stats,
        "records": records,
    }


def render_report(result):
    stats = result["stats"]
    lines = [
        "# MorphyNet source-base anomaly review",
        "",
        "This report flags two source-row patterns for manual review: literal generic source token prefix, and source lemmas that exactly equal the candidate base remainder followed by the complete target. The candidate base is derived from the target after removing the recorded prefix; this is a review hypothesis, not an automatic correction.",
        "",
        f"- Candidate rows: **{stats['candidate_count']:,}**",
        f"- Source-lemma/target concatenation patterns: **{stats['source_lemma_target_concatenation_count']:,}**",
        f"- Generic prefix source placeholders: **{stats['generic_prefix_placeholder_count']:,}**",
        f"- Candidate bases attested in OEWN 2025: **{stats['candidate_bases_attested_in_oewn']:,}**",
        f"- Candidate bases not attested in OEWN 2025: **{stats['candidate_bases_not_attested_in_oewn']:,}**",
        f"- Non-placeholder recorded source lemmas attested in OEWN 2025: **{stats['nonplaceholder_recorded_source_lemmas_attested_in_oewn']:,}**",
        f"- Rows with both MorphyNet POS codes unknown: **{stats['source_rows_with_both_pos_codes_unknown']:,}**",
        f"- Pending decisions: **{stats['pending_decisions']:,}**",
        f"- Approved proposals: **{stats['approved_proposals']:,}**",
        f"- Production approvals: **{stats['production_approvals']:,}**",
        "",
        "| Source row | Pattern | Recorded source | Target | Prefix | Candidate base | OEWN POS for base | Source-row status |",
        "|---:|---|---|---|---|---|---|---|",
    ]
    for item in result["records"]:
        pos = ", ".join(item["candidate_base_oewn_pos"]) or "not attested"
        lines.append(
            f"| {item['source_row']} | {item['anomaly_type']} | {item['recorded_source_lemma']} | "
            f"{item['target_lemma']} | {item['prefix']} | {item['candidate_base']} | "
            f"{pos} | {item['source_row_status']} |"
        )
    lines += [
        "",
        "OEWN attestation supports lexical existence only. It does not validate the proposed derivational relationship. Absence from OEWN is not rejection evidence, especially for technical combining forms, historical forms, and inflections. All raw MorphyNet source rows and existing decision fields are preserved.",
        "",
    ]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-audit", type=Path, required=True)
    parser.add_argument("--oewn-entries", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    lexical_lemmas, oewn_metadata = read_oewn_lemmas(args.oewn_entries)
    result = build(
        json.loads(args.source_audit.read_text(encoding="utf-8")),
        lexical_lemmas,
        oewn_metadata,
    )
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(render_report(result), encoding="utf-8")
    print(json.dumps({"morphynet_source_base_anomalies": result["stats"]}, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
