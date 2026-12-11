#!/usr/bin/env python3
"""Build a deterministic, evidence-tiered review queue for unanchored MorphyNet components.

Priority bands allocate reviewer attention only. They are not confidence scores,
word-family decisions, or learner-facing approvals. Every source edge and member
is preserved in the component-level JSONL queue.
"""
import argparse
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path


def read_jsonl_gzip(path):
    with gzip.open(path, "rt", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                yield json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSONL at line {line_number}: {exc}") from exc


def stable_rank(component_id, seed):
    return hashlib.sha256(f"{seed}\0{component_id}".encode("utf-8")).hexdigest()


def classify(record):
    words = record.get("words", [])
    edges = record.get("edges", [])
    word_count = int(record.get("word_count", len(words)))
    coverage = float(record.get("lexical_coverage", 0.0))
    conflicts = int(record.get("oewn_pos_conflict_word_count", 0))
    supported = int(record.get("lexically_supported_word_count", 0))
    if not 0.0 <= coverage <= 1.0:
        raise ValueError(f"Invalid lexical_coverage for {record.get('component_id')}: {coverage}")
    if word_count < 2:
        band = "P4_low_coverage_or_insufficient_neighborhood"
        reason = "singleton_or_insufficient_neighborhood"
    elif coverage >= 0.8 and word_count <= 25 and conflicts == 0:
        band = "P1_compact_high_lexical_coverage"
        reason = "at_least_80pct_lexical_coverage_size_2_to_25_no_oewn_pos_conflicts"
    elif coverage >= 0.5 and word_count <= 25 and conflicts == 0:
        band = "P2_compact_moderate_lexical_coverage"
        reason = "at_least_50pct_lexical_coverage_size_2_to_25_no_oewn_pos_conflicts"
    elif coverage >= 0.5:
        band = "P3_large_or_pos_conflict_review"
        reason = "at_least_50pct_coverage_but_large_component_or_oewn_pos_conflict"
    else:
        band = "P4_low_coverage_or_insufficient_neighborhood"
        reason = "below_50pct_combined_scowl_oewn_pos_coverage"
    pilot_edges = sum(
        1 for edge in edges
        if (edge.get("morpheme_type"), edge.get("morpheme")) in {
            ("prefix", "un"), ("prefix", "re"), ("prefix", "pre"), ("prefix", "dis"),
            ("suffix", "ness"), ("suffix", "ment"), ("suffix", "able"),
            ("suffix", "less"), ("suffix", "ful"), ("suffix", "tion"),
        }
    )
    pos_ambiguous_words = sum(1 for word in words if len(word.get("pos", [])) > 1)
    unresolved_pos_edges = sum(
        1 for edge in edges
        if edge.get("source_pos_resolution") in {"ambiguous_member_pos", "no_pos_evidence"}
        or edge.get("target_pos_resolution") in {"ambiguous_member_pos", "no_pos_evidence"}
    )
    return {
        "priority_band": band,
        "priority_reason": reason,
        "lexically_supported_word_count": supported,
        "oewn_pos_conflict_word_count": conflicts,
        "multi_pos_word_count": pos_ambiguous_words,
        "unresolved_pos_edge_count": unresolved_pos_edges,
        "pilot_affix_edge_count": pilot_edges,
    }


def build_queue(records, seed="boku-unanchored-component-review-2026-12-11-v1"):
    seen = set()
    queue = []
    counts = Counter()
    totals = Counter()
    for record in records:
        component_id = record.get("component_id")
        if not component_id or component_id in seen:
            raise ValueError(f"Missing or duplicate component_id: {component_id!r}")
        seen.add(component_id)
        enriched = dict(record)
        triage = classify(record)
        enriched.update(triage)
        enriched["review_rank_sha256"] = stable_rank(component_id, seed)
        enriched["review_unit"] = "unanchored_source_component_candidate_not_word_family"
        enriched["human_decision"] = "pending"
        enriched["learner_facing_approved"] = False
        enriched["production_approved"] = False
        queue.append(enriched)
        counts[triage["priority_band"]] += 1
        totals["words"] += int(record.get("word_count", len(record.get("words", []))))
        totals["edges"] += int(record.get("edge_count", len(record.get("edges", []))))
        totals["lexically_supported_words"] += triage["lexically_supported_word_count"]
        totals["pilot_affix_edges"] += triage["pilot_affix_edge_count"]

    queue.sort(key=lambda item: (
        item["priority_band"],
        item["review_rank_sha256"],
        item["component_id"],
    ))
    summary = {
        "schema_version": 1,
        "generated_by": "scripts/build_unanchored_component_review_queue.py",
        "policy": {
            "priority_bands_are_review_triage_not_confidence_or_validity": True,
            "component_is_not_a_word_family": True,
            "all_component_members_and_source_edges_preserved": True,
            "no_edges_or_memberships_are_approved": True,
            "human_decisions_added": 0,
            "learner_facing_approvals_added": 0,
            "production_approvals_added": 0,
        },
        "sampling": {
            "seed": seed,
            "ordering": "priority band, then SHA-256(seed + NUL + component_id)",
            "unit": "unanchored source component candidate",
        },
        "stats": {
            "component_count": len(queue),
            "word_count": totals["words"],
            "edge_count": totals["edges"],
            "lexically_supported_word_count": totals["lexically_supported_words"],
            "pilot_affix_edge_count": totals["pilot_affix_edges"],
            "priority_band_counts": dict(sorted(counts.items())),
        },
        "priority_preview": [{
            "component_id": item["component_id"],
            "priority_band": item["priority_band"],
            "priority_reason": item["priority_reason"],
            "word_count": item["word_count"],
            "edge_count": item["edge_count"],
            "lexically_supported_word_count": item["lexically_supported_word_count"],
            "lexical_coverage": item["lexical_coverage"],
            "oewn_pos_conflict_word_count": item["oewn_pos_conflict_word_count"],
            "pilot_affix_edge_count": item["pilot_affix_edge_count"],
            "sample_words": [w["lemma"] for w in item.get("words", [])[:12]],
        } for item in queue[:100]],
    }
    return summary, queue


def render_report(summary):
    stats = summary["stats"]
    lines = [
        "# Unanchored MorphyNet component review queue", "",
        "Priority bands allocate review attention only. They are not confidence scores, family decisions, or approvals.", "",
        f"- Unanchored component candidates: **{stats['component_count']:,}**",
        f"- Preserved member records: **{stats['word_count']:,}**",
        f"- Preserved directed MorphyNet edge records: **{stats['edge_count']:,}**",
        f"- Lexically supported member records (SCOWL or exact OEWN POS): **{stats['lexically_supported_word_count']:,}**",
        f"- Ten-affix pilot edge records: **{stats['pilot_affix_edge_count']:,}**", "",
        "| Review band | Components |", "|---|---:|",
    ]
    for band, count in summary["stats"]["priority_band_counts"].items():
        lines.append(f"| {band} | {count:,} |")
    lines.extend(["", "## Highest-priority component candidates", "",
                  "| Component | Words | Edges | Lexical support | Coverage | POS conflicts | Pilot edges | Sample members |",
                  "|---|---:|---:|---:|---:|---:|---:|---|"])
    for item in summary["priority_preview"][:50]:
        lines.append(
            f"| `{item['component_id']}` | {item['word_count']:,} | {item['edge_count']:,} | "
            f"{item['lexically_supported_word_count']:,} | {item['lexical_coverage']:.1%} | "
            f"{item['oewn_pos_conflict_word_count']:,} | {item['pilot_affix_edge_count']:,} | "
            f"{', '.join(item['sample_words'])} |"
        )
    lines.extend(["", "## Priority rules", "",
        "- P1: 80% or greater combined lexical coverage, 2–25 members, and no OEWN POS conflicts.",
        "- P2: 50% or greater coverage, 2–25 members, and no OEWN POS conflicts.",
        "- P3: 50% or greater coverage, but the component is larger than 25 members or has OEWN POS conflicts.",
        "- P4: below 50% coverage or an insufficient neighborhood.",
        "- SCOWL/OEWN coverage supports lexical existence and POS only, not a proposed derivation or family boundary.",
        "- Specialist vocabulary may be underrepresented by SCOWL; P4 is not rejection.",
        "- Every directed edge and every learner-facing membership requires independent review.",
        "- The full JSONL queue retains every member and source edge; this Markdown preview is not the complete queue.",
        "- No human, learner-facing, or production approvals are created.", ""])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--out-gzip", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--seed", default="boku-unanchored-component-review-2026-12-11-v1")
    args = parser.parse_args()
    summary, queue = build_queue(read_jsonl_gzip(args.input), args.seed)
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_gzip.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with args.out_gzip.open("wb") as raw:
        with gzip.GzipFile(fileobj=raw, mode="wb", mtime=0) as compressed:
            import io
            with io.TextIOWrapper(compressed, encoding="utf-8", newline="\n") as stream:
                for item in queue:
                    stream.write(json.dumps(item, ensure_ascii=False, separators=(",", ":")) + "\n")
    args.report.write_text(render_report(summary), encoding="utf-8")


if __name__ == "__main__":
    main()
