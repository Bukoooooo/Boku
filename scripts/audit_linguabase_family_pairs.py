#!/usr/bin/env python3
"""Aggregate Linguabase family memberships into undirected, evidence-labelled pairs.

This is an audit export, not a derivational classifier. Source rows are retained
in the existing membership queue; this output groups them without discarding
their counts or source-row identifiers.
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


def truth(row, field):
    return row.get(field, "").strip().lower() == "true"


def pair_key(row):
    a, b = sorted((row["headword"].casefold(), row["relative"].casefold()))
    return a + "\x1f" + b, a, b


def audit(args):
    required = {
        "headword", "relative", "source_row_id", "source_tier",
        "morphynet_pair_status", "headword_in_boku", "relative_in_boku",
        "headword_is_multiword", "relative_is_multiword",
        "headword_affix_like", "relative_affix_like",
    }
    stats = Counter()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="boku-family-pair-audit-") as tmp:
        db = sqlite3.connect(str(Path(tmp) / "pairs.sqlite"))
        db.execute("""
            CREATE TABLE pairs (
                pair_key TEXT PRIMARY KEY, endpoint_a TEXT, endpoint_b TEXT,
                membership_rows INTEGER NOT NULL, source_row_ids TEXT NOT NULL,
                core_rows INTEGER NOT NULL, full_rows INTEGER NOT NULL,
                active_rows INTEGER NOT NULL, quarantined_rows INTEGER NOT NULL,
                boku_both_rows INTEGER NOT NULL, boku_one_rows INTEGER NOT NULL,
                boku_none_rows INTEGER NOT NULL, multiword_rows INTEGER NOT NULL,
                affix_rows INTEGER NOT NULL,
                morph_both INTEGER NOT NULL, morph_forward INTEGER NOT NULL,
                morph_reverse INTEGER NOT NULL, morph_none INTEGER NOT NULL
            )
        """)
        with gzip.open(args.input, "rt", encoding="utf-8", newline="") as source:
            reader = csv.DictReader(source, delimiter="\t")
            missing = required - set(reader.fieldnames or [])
            if missing:
                raise ValueError(f"Input is missing columns: {sorted(missing)}")
            for row in reader:
                key, a, b = pair_key(row)
                active = row["morphynet_pair_status"] == ACTIVE
                quarantined = row["morphynet_pair_status"] == QUARANTINED
                left, right = truth(row, "headword_in_boku"), truth(row, "relative_in_boku")
                db.execute("""
                    INSERT INTO pairs VALUES (?, ?, ?, 1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(pair_key) DO UPDATE SET
                      membership_rows=membership_rows+1,
                      source_row_ids=source_row_ids || '|' || excluded.source_row_ids,
                      core_rows=core_rows+excluded.core_rows,
                      full_rows=full_rows+excluded.full_rows,
                      active_rows=active_rows+excluded.active_rows,
                      quarantined_rows=quarantined_rows+excluded.quarantined_rows,
                      boku_both_rows=boku_both_rows+excluded.boku_both_rows,
                      boku_one_rows=boku_one_rows+excluded.boku_one_rows,
                      boku_none_rows=boku_none_rows+excluded.boku_none_rows,
                      multiword_rows=multiword_rows+excluded.multiword_rows,
                      affix_rows=affix_rows+excluded.affix_rows
                """, (
                    key, a, b, row["source_row_id"],
                    int(row.get("source_tier") == "core"),
                    int(row.get("source_tier") != "core"),
                    int(active), int(quarantined),
                    int(left and right), int(left != right), int(not left and not right),
                    int(truth(row, "headword_is_multiword") or truth(row, "relative_is_multiword")),
                    int(truth(row, "headword_affix_like") or truth(row, "relative_affix_like")),
                ))
                stats["source_membership_rows"] += 1
        db.commit()
        stats["unique_undirected_pairs"] = db.execute("SELECT COUNT(*) FROM pairs").fetchone()[0]
        stats["duplicate_membership_rows"] = stats["source_membership_rows"] - stats["unique_undirected_pairs"]
        fields = [
            "endpoint_a_casefold", "endpoint_b_casefold", "membership_rows",
            "source_row_ids", "core_membership_rows", "full_membership_rows",
            "active_morphynet_rows", "quarantined_morphynet_rows",
            "morphynet_evidence_status", "boku_both_endpoint_rows",
            "boku_one_endpoint_rows", "boku_no_endpoint_rows",
            "multiword_endpoint_rows", "affix_like_endpoint_rows",
            "relation_semantics", "directionality", "human_decision", "approved",
        ]
        with gzip.open(args.output, "wt", encoding="utf-8", newline="") as target:
            writer = csv.DictWriter(target, fieldnames=fields, delimiter="\t", lineterminator="\n")
            writer.writeheader()
            cursor = db.execute("SELECT * FROM pairs ORDER BY endpoint_a, endpoint_b")
            for record in cursor:
                (key, a, b, count, ids, core, full, active, quarantined,
                 both, one, none, multiword, affix, morph_both, morph_forward, morph_reverse, morph_none) = record
                if active and quarantined:
                    evidence = "mixed_active_and_quarantined_morphynet_evidence"
                elif active:
                    evidence = "active_morphynet_pair_corroboration"
                elif quarantined:
                    evidence = "quarantined_morphynet_match_only"
                else:
                    evidence = "no_morphynet_pair_match"
                stats[evidence] += 1
                stats["pairs_with_duplicate_memberships"] += int(count > 1)
                stats["pairs_with_multiword_endpoint"] += int(multiword > 0)
                stats["pairs_with_affix_like_endpoint"] += int(affix > 0)\n                stats["pairs_with_any_directed_morphynet_match"] += int(morph_both + morph_forward + morph_reverse > 0)
                writer.writerow({
                    "endpoint_a_casefold": a, "endpoint_b_casefold": b,
                    "membership_rows": count, "source_row_ids": ids,
                    "core_membership_rows": core, "full_membership_rows": full,
                    "active_morphynet_rows": active, "quarantined_morphynet_rows": quarantined,
                    "morphynet_evidence_status": evidence,
                    "boku_both_endpoint_rows": both, "boku_one_endpoint_rows": one,
                    "boku_no_endpoint_rows": none, "multiword_endpoint_rows": multiword,
                    "affix_like_endpoint_rows": affix,
                    "relation_semantics": "morphological_or_etymological_kin_unspecified",
                    "directionality": "undirected", "human_decision": "pending", "approved": "false",
                })
        db.close()
    stats["human_approvals"] = 0
    stats["production_approvals"] = 0
    summary = {
        "schema_version": 1,
        "generated_by": "scripts/audit_linguabase_family_pairs.py",
        "source": "build/linguabase-family-membership-priority-queue.tsv.gz",
        "policy": {
            "grouping_only": True,
            "pair_key": "sorted casefolded endpoints",
            "source_row_ids_preserved": True,
            "linguabase_relations_remain_undirected": True,
            "morphynet_match_is_corroboration_not_approval": True,\n            "directed_morphynet_counts_are_source_row_oriented_diagnostics_only": True,
            "no_derivational_direction_inferred": True,
            "no_membership_approved": True,
        },
        "stats": dict(stats),
    }
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = [
        "# Linguabase pair-level family evidence audit", "",
        "Pairs are grouped by sorted, casefolded endpoints. All source row IDs and membership counts are retained. MorphyNet matches are corroborating evidence only; Linguabase relations remain undirected and may represent derivation, inflection, or etymological kinship. No pair is approved.", "",
        "## Evidence states", "",
        "- Active MorphyNet pair corroboration",
        "- Quarantined MorphyNet match only",
        "- Mixed active and quarantined MorphyNet evidence",
        "- No MorphyNet pair match", "",
        "## Counts", "",
    ]
    lines.extend(f"- **{k.replace('_', ' ')}:** {v:,}" for k, v in sorted(stats.items()))
    lines.extend(["", "Human approvals: **0**", "Production approvals: **0**", ""])
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("build/linguabase-family-pair-evidence.tsv.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/linguabase-family-pair-evidence.json"))
    parser.add_argument("--report", type=Path, default=Path("build/linguabase-family-pair-evidence.md"))
    audit(parser.parse_args())


if __name__ == "__main__":
    main()
