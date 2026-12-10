#!/usr/bin/env python3
"""Verify boundary proposal provenance against exact pinned MorphyNet TSV rows."""
import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

POS = {"N": "noun", "V": "verb", "J": "adjective", "R": "adverb", "U": "unknown"}


def read_source(path):
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    rows = {}
    for line_number, line in enumerate(raw.decode("utf-8").splitlines(), 1):
        fields = line.split("\t")
        if len(fields) != 6:
            continue
        rows[line_number] = {
            "source_lemma": fields[0], "target_lemma": fields[1],
            "source_pos_code": fields[2], "target_pos_code": fields[3],
            "source_pos": POS.get(fields[2], fields[2]),
            "target_pos": POS.get(fields[3], fields[3]),
            "morpheme": fields[4], "morpheme_type": fields[5],
            "raw_tsv_line": line,
        }
    return digest, rows


def build(component_review, source_rows, source_sha256, expected_sha256=None):
    if expected_sha256 and source_sha256 != expected_sha256:
        raise ValueError(f"MorphyNet source SHA-256 mismatch: expected {expected_sha256}, got {source_sha256}")
    verified, seen_edges, seen_source_rows = [], set(), Counter()
    for edge in component_review.get("edge_records", []):
        edge_id = edge.get("edge_id")
        if not edge_id or edge_id in seen_edges:
            raise ValueError(f"Missing or duplicate edge ID: {edge_id!r}")
        seen_edges.add(edge_id)
        rows = edge.get("provenance", {}).get("source_rows", [])
        row_results = []
        if not rows:
            row_results.append({"status": "missing_source_row_reference"})
        for row_number in rows:
            seen_source_rows[row_number] += 1
            source = source_rows.get(row_number)
            if source is None:
                row_results.append({"source_row": row_number, "status": "source_row_not_found"})
                continue
            rel = edge.get("relationship", {})
            comparisons = {
                "source_lemma": (source["source_lemma"], edge.get("source", {}).get("lemma")),
                "target_lemma": (source["target_lemma"], edge.get("target", {}).get("lemma")),
                "source_pos": (source["source_pos"], rel.get("source_pos")),
                "target_pos": (source["target_pos"], rel.get("target_pos")),
                "morpheme": (source["morpheme"], rel.get("morpheme")),
                "morpheme_type": (source["morpheme_type"], rel.get("morpheme_type")),
            }
            mismatches = {k: {"source": a, "proposal": b} for k, (a, b) in comparisons.items() if a != b}
            normalized_mismatches = {}
            case_only_fields = []
            pos_enrichment_fields = []
            for field, values in mismatches.items():
                source_value, proposal_value = values["source"], values["proposal"]
                if field.endswith("_lemma") and isinstance(source_value, str) and isinstance(proposal_value, str) and source_value.casefold() == proposal_value.casefold():
                    case_only_fields.append(field)
                elif field.endswith("_pos") and source.get(field + "_code") == "U" and proposal_value == "unknown":
                    continue
                elif field.endswith("_pos") and source.get(field + "_code") == "U" and proposal_value in {"noun", "verb", "adjective", "adverb"}:
                    pos_enrichment_fields.append(field)
                else:
                    normalized_mismatches[field] = values
            placeholder_source = bool(edge.get("source", {}).get("placeholder"))
            if not mismatches:
                row_status = "exact_match"
            elif not normalized_mismatches and not pos_enrichment_fields:
                row_status = "normalized_match"
            elif placeholder_source and set(normalized_mismatches) == {"source_lemma"} and not pos_enrichment_fields:
                row_status = "placeholder_endpoint_unresolved"
            elif not normalized_mismatches and pos_enrichment_fields:
                row_status = "pos_enrichment_review"
            else:
                row_status = "field_mismatch"
            row_results.append({
                "source_row": row_number, "status": row_status,
                "mismatches": mismatches, "normalized_mismatches": normalized_mismatches,
                "case_only_fields": case_only_fields,
                "pos_enrichment_fields": pos_enrichment_fields,
                "source_endpoint_placeholder": placeholder_source,
                "source_record": source,
            })
        row_statuses = {x["status"] for x in row_results}
        if row_statuses == {"exact_match"}:
            status = "exact_match"
        elif row_statuses <= {"exact_match", "normalized_match"} and "normalized_match" in row_statuses:
            status = "normalized_match"
        elif row_statuses <= {"exact_match", "placeholder_endpoint_unresolved"} and "placeholder_endpoint_unresolved" in row_statuses:
            status = "placeholder_endpoint_unresolved"
        elif row_statuses <= {"exact_match", "pos_enrichment_review"} and "pos_enrichment_review" in row_statuses:
            status = "pos_enrichment_review"
        elif "field_mismatch" in row_statuses:
            status = "field_mismatch"
        else:
            status = "unverified"
        verified.append({
            "edge_id": edge_id, "source_lemma": edge.get("source", {}).get("lemma"),
            "target_lemma": edge.get("target", {}).get("lemma"),
            "source_pos": edge.get("relationship", {}).get("source_pos"),
            "target_pos": edge.get("relationship", {}).get("target_pos"),
            "component": edge.get("partition", {}).get("source_component_index"),
            "component_priority": edge.get("component_review_priority"),
            "human_decision": edge.get("human_decision", "pending"),
            "approved": edge.get("approved", False),
            "source_rows": row_results, "verification_status": status,
        })
    counts = Counter(x["verification_status"] for x in verified)
    stats = {
        "proposal_count": len(verified), "exact_source_row_matches": counts["exact_match"],
        "normalized_matches": counts["normalized_match"],
        "pos_enrichment_review": counts["pos_enrichment_review"],
        "placeholder_endpoint_unresolved": counts["placeholder_endpoint_unresolved"],
        "field_mismatches": counts["field_mismatch"], "unverified_proposals": counts["unverified"],
        "unique_source_rows_referenced": len(seen_source_rows),
        "source_rows_referenced_more_than_once": sum(n > 1 for n in seen_source_rows.values()),
        "pending_decisions": sum(x["human_decision"] == "pending" for x in verified),
        "existing_approvals_preserved": sum(x["approved"] is True for x in verified),
        "new_approvals_created": 0,
    }
    return {
        "schema_version": 1, "generated_by": "scripts/verify_family_boundary_morphynet_source_rows.py",
        "source": {
            "name": "MorphyNet English derivational morphology v1",
            "url": "https://github.com/kbatsuren/MorphyNet/blob/378144f64df58c78db5245af19d16a511ccecf3a/eng/eng.derivational.v1.tsv",
            "sha256": source_sha256, "expected_sha256": expected_sha256,
        },
        "policy": {
            "source_row_line_numbers_verified_against_pinned_file": True,
            "all_six_tsv_fields_compared": True, "source_direction_preserved": True,
            "verification_does_not_validate_linguistic_correctness": True,
            "absence_of_oewn_match_is_not_rejection_evidence": True,
            "no_approval_or_rejection_created": True,
        },
        "stats": stats, "records": verified,
    }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--component-review", type=Path, required=True)
    p.add_argument("--expected-sha256", required=True)
    p.add_argument("--out-json", type=Path, required=True)
    p.add_argument("--report", type=Path, required=True)
    a = p.parse_args()
    digest, rows = read_source(a.source)
    result = build(json.loads(a.component_review.read_text(encoding="utf-8")), rows, digest, a.expected_sha256)
    a.out_json.parent.mkdir(parents=True, exist_ok=True)
    a.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    s = result["stats"]
    lines = [
        "# MorphyNet source-row verification for split-boundary proposals", "",
        "This audit resolves each source-row reference against the pinned MorphyNet TSV. It distinguishes exact matches, case-normalized lemma matches, POS enrichment requiring review, unresolved placeholder endpoints, and substantive field mismatches. It verifies provenance alignment, not linguistic correctness.", "",
        f"- Proposals: **{s['proposal_count']:,}**",
        f"- Exact source-row matches: **{s['exact_source_row_matches']:,}**",
        f"- Case/POS-normalized matches: **{s['normalized_matches']:,}**",
        f"- POS enrichment requiring review: **{s['pos_enrichment_review']:,}**",
        f"- Unresolved placeholder endpoints: **{s['placeholder_endpoint_unresolved']:,}**",
        f"- Substantive field mismatches: **{s['field_mismatches']:,}**",
        f"- Unverified proposals: **{s['unverified_proposals']:,}**",
        f"- Unique source rows: **{s['unique_source_rows_referenced']:,}**",
        f"- Source SHA-256: {digest}", "",
        "| Source row | Relationship | Verification |", "|---:|---|---|",
    ]
    for item in result["records"]:
        relation = f"{item['source_lemma']} ({item['source_pos']}) → {item['target_lemma']} ({item['target_pos']})"
        for row in item["source_rows"]:
            lines.append(f"| {row.get('source_row', 'missing')} | {relation} | {row['status']} |")
    lines += ["", "Original review decisions are preserved. No approvals or rejections are created.", ""]
    a.report.parent.mkdir(parents=True, exist_ok=True)
    a.report.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"morphynet_source_row_verification": s}, sort_keys=True))


if __name__ == "__main__":
    main()
