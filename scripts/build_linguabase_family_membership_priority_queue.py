#!/usr/bin/env python3
"""Build an evidence-tiered, provenance-preserving Linguabase family review queue.

The source relations remain undirected. This script does not infer derivation,
approve memberships, or create all-to-all links between family members.
"""
import argparse
import csv
import gzip
import json
import sqlite3
import tempfile
from collections import Counter
from pathlib import Path

ACTIVE = "corroborated_by_active_morphynet_edge"
QUARANTINED = "present_only_as_quarantined_morphynet_edge"
MIXED = "present_as_active_and_quarantined_morphynet_edges"


def pair_key(row):
    left = row["headword"].casefold()
    right = row["relative"].casefold()
    return "\x1f".join(sorted((left, right)))


def priority_for(row):
    left = row["headword_in_boku"].lower() == "true"
    right = row["relative_in_boku"].lower() == "true"
    status = row["morphynet_pair_status"]
    active = status in {ACTIVE, MIXED}
    if left and right:
        return "P1_both_endpoints_in_boku", 1
    if left or right:
        if active:
            return "P2_one_boku_endpoint_active_morphynet", 2
        return "P3_one_boku_endpoint_no_active_morphynet", 3
    if active:
        return "P4_no_boku_endpoint_active_morphynet", 4
    return "P5_no_boku_endpoint_no_active_morphynet", 5


def truth(row, key):
    return row.get(key, "").lower() == "true"


def build_queue(args):
    args.output.parent.mkdir(parents=True, exist_ok=True)
    stats = Counter()
    required = {
        "headword", "relative", "source_row_id", "headword_in_boku",
        "relative_in_boku", "morphynet_pair_status", "headword_is_multiword",
        "relative_is_multiword", "headword_affix_like", "relative_affix_like",
        "directionality", "human_decision", "approved",
    }

    with tempfile.TemporaryDirectory(prefix="boku-family-queue-") as tmp:
        db = sqlite3.connect(str(Path(tmp) / "pairs.sqlite"))
        db.execute("CREATE TABLE pairs (pair_key TEXT PRIMARY KEY, occurrences INTEGER NOT NULL)")
        with gzip.open(args.input, "rt", encoding="utf-8", newline="") as source:
            reader = csv.DictReader(source, delimiter="\t")
            missing = required - set(reader.fieldnames or [])
            if missing:
                raise ValueError(f"Input is missing columns: {sorted(missing)}")
            for row in reader:
                key = pair_key(row)
                db.execute(
                    "INSERT INTO pairs(pair_key, occurrences) VALUES (?, 1) "
                    "ON CONFLICT(pair_key) DO UPDATE SET occurrences=occurrences+1",
                    (key,),
                )
                stats["source_membership_rows"] += 1
        db.commit()
        stats["unique_undirected_pairs"] = db.execute("SELECT COUNT(*) FROM pairs").fetchone()[0]
        stats["duplicate_pair_membership_rows"] = (
            stats["source_membership_rows"] - stats["unique_undirected_pairs"]
        )

        with gzip.open(args.input, "rt", encoding="utf-8", newline="") as source, \
             gzip.open(args.output, "wt", encoding="utf-8", newline="") as target:
            reader = csv.DictReader(source, delimiter="\t")
            fields = list(reader.fieldnames) + [
                "review_priority", "review_priority_rank", "undirected_pair_membership_count",
                "has_active_morphynet_corroboration", "has_quarantined_morphynet_match",
                "requires_multiword_review", "has_affix_like_endpoint",
            ]
            writer = csv.DictWriter(target, fieldnames=fields, delimiter="\t", lineterminator="\n")
            writer.writeheader()
            for row in reader:
                label, rank = priority_for(row)
                occurrences = db.execute(
                    "SELECT occurrences FROM pairs WHERE pair_key=?", (pair_key(row),)
                ).fetchone()[0]
                active = row["morphynet_pair_status"] in {ACTIVE, MIXED}
                quarantined = row["morphynet_pair_status"] in {QUARANTINED, MIXED}
                multiword = truth(row, "headword_is_multiword") or truth(row, "relative_is_multiword")
                affix_like = truth(row, "headword_affix_like") or truth(row, "relative_affix_like")
                stats[label] += 1
                stats["active_morphynet_corroborated_rows"] += int(active)
                stats["quarantined_morphynet_match_rows"] += int(quarantined)
                stats["rows_with_multiword_endpoint"] += int(multiword)
                stats["rows_with_affix_like_endpoint"] += int(affix_like)
                stats["rows_with_both_boku_endpoints"] += int(
                    truth(row, "headword_in_boku") and truth(row, "relative_in_boku")
                )
                stats["rows_with_one_boku_endpoint"] += int(
                    truth(row, "headword_in_boku") != truth(row, "relative_in_boku")
                )
                stats["rows_with_no_boku_endpoints"] += int(
                    not truth(row, "headword_in_boku") and not truth(row, "relative_in_boku")
                )
                out = dict(row)
                out.update({
                    "review_priority": label,
                    "review_priority_rank": rank,
                    "undirected_pair_membership_count": occurrences,
                    "has_active_morphynet_corroboration": str(active).lower(),
                    "has_quarantined_morphynet_match": str(quarantined).lower(),
                    "requires_multiword_review": str(multiword).lower(),
                    "has_affix_like_endpoint": str(affix_like).lower(),
                })
                writer.writerow(out)

        db.close()

    stats["human_approvals"] = 0
    stats["production_approvals"] = 0
    summary = {
        "schema_version": 2,
        "generated_by": "scripts/build_linguabase_family_membership_priority_queue.py",
        "source": "build/linguabase-family-memberships.tsv.gz",
        "policy": {
            "prioritization_only": True,
            "relations_remain_undirected": True,
            "no_derivational_direction_inferred": True,
            "no_all_to_all_links_created": True,
            "all_source_membership_rows_preserved": True,
            "duplicate_pairs_retained_with_occurrence_count": True,
            "no_membership_approved": True,
            "mixed_active_and_quarantined_matches_flag_both": True,
            "quarantined_only_matches_do_not_count_as_active": True,
        },
        "priority_definitions": {
            "P1_both_endpoints_in_boku": "Both endpoints already occur in Boku; review as high-value anchor memberships.",
            "P2_one_boku_endpoint_active_morphynet": "One Boku endpoint plus an active MorphyNet pair match.",
            "P3_one_boku_endpoint_no_active_morphynet": "One Boku endpoint without active MorphyNet pair corroboration.",
            "P4_no_boku_endpoint_active_morphynet": "No Boku endpoints, but an active MorphyNet pair match exists.",
            "P5_no_boku_endpoint_no_active_morphynet": "No Boku endpoints and no active MorphyNet pair match.",
        },
        "stats": dict(stats),
    }
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Linguabase family-membership review priority queue", "",
        "This queue prioritizes review only. Linguabase memberships remain undirected and may represent derivation, inflection, or historical/etymological kinship. No direction or approval is inferred.", "",
        "## Priority tiers", "",
        "| Tier | Meaning |", "|---|---|",
        "| P1 | Both endpoints in Boku |",
        "| P2 | One Boku endpoint + active MorphyNet pair |",
        "| P3 | One Boku endpoint, no active MorphyNet pair |",
        "| P4 | No Boku endpoint + active MorphyNet pair |",
        "| P5 | No Boku endpoint, no active MorphyNet pair |", "",
        "Every source membership row is retained with its source row ID. Repeated undirected pairs are not discarded; their occurrence count is attached. Mixed active/quarantined matches carry both evidence flags, while quarantined-only matches never count as active corroboration. Multiword and affix-like endpoints are flagged for review, not automatically excluded.", "",
        "## Counts", "",
    ]
    lines.extend(f"- **{key.replace('_', ' ')}:** {value:,}" for key, value in sorted(stats.items()))
    lines += ["", "Human approvals: **0**", "Production approvals: **0**", ""]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("build/linguabase-family-membership-priority-queue.tsv.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/linguabase-family-membership-priority-queue.json"))
    parser.add_argument("--report", type=Path, default=Path("build/linguabase-family-membership-priority-queue.md"))
    build_queue(parser.parse_args())


if __name__ == "__main__":
    main()
