#!/usr/bin/env python3
"""Join exact OEWN sense-relation evidence to undirected Linguabase family pairs.

This is a diagnostic evidence join only. OEWN relation direction is preserved as
encoded by OEWN; it does not assign direction to the Linguabase membership.
"""
import argparse
import csv
import gzip
import json
import sqlite3
import tempfile
from collections import Counter
from pathlib import Path

RELATION_COLUMNS = {
    "derivation": "derivation_rows",
    "pertainym": "pertainym_rows",
    "participle": "participle_rows",
}


def key(left, right):
    a, b = sorted((left.casefold(), right.casefold()))
    return a + "\x1f" + b, a, b


def run(args):
    args.output.parent.mkdir(parents=True, exist_ok=True)
    stats = Counter()
    with tempfile.TemporaryDirectory(prefix="boku-linguabase-oewn-") as tmp:
        db = sqlite3.connect(str(Path(tmp) / "oewn.sqlite"))
        db.execute("""CREATE TABLE evidence (
            pair_key TEXT PRIMARY KEY, derivation_rows INTEGER NOT NULL,
            pertainym_rows INTEGER NOT NULL, participle_rows INTEGER NOT NULL,
            other_rows INTEGER NOT NULL, a_to_b_rows INTEGER NOT NULL,
            b_to_a_rows INTEGER NOT NULL, self_pair_rows INTEGER NOT NULL,
            relation_ids TEXT NOT NULL
        )""")
        with gzip.open(args.relations, "rt", encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream, delimiter="\t")
            required = {"source_lemma", "target_lemma", "relation_type", "source_sense_id", "target_sense_id", "target_resolved"}
            missing = required - set(reader.fieldnames or [])
            if missing:
                raise ValueError(f"OEWN relation file missing columns: {sorted(missing)}")
            for row in reader:
                if row["target_resolved"].lower() != "true" or not row["source_lemma"] or not row["target_lemma"]:
                    stats["unresolved_or_blank_relation_rows_skipped"] += 1
                    continue
                pair, a, b = key(row["source_lemma"], row["target_lemma"])
                relation = row["relation_type"]
                derivation = int(relation == "derivation")
                pertainym = int(relation == "pertainym")
                participle = int(relation == "participle")
                other = int(relation not in RELATION_COLUMNS)
                is_self_pair = row["source_lemma"].casefold() == row["target_lemma"].casefold()
                forward = int(derivation and not is_self_pair and row["source_lemma"].casefold() == a and row["target_lemma"].casefold() == b)
                reverse = int(derivation and not is_self_pair and row["source_lemma"].casefold() == b and row["target_lemma"].casefold() == a)
                self_pair = int(derivation and is_self_pair)
                relation_id = row["source_sense_id"] + ">" + row["target_sense_id"]
                db.execute("""INSERT INTO evidence VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(pair_key) DO UPDATE SET
                    derivation_rows=derivation_rows+excluded.derivation_rows,
                    pertainym_rows=pertainym_rows+excluded.pertainym_rows,
                    participle_rows=participle_rows+excluded.participle_rows,
                    other_rows=other_rows+excluded.other_rows,
                    a_to_b_rows=a_to_b_rows+excluded.a_to_b_rows,
                    b_to_a_rows=b_to_a_rows+excluded.b_to_a_rows,
                    self_pair_rows=self_pair_rows+excluded.self_pair_rows,
                    relation_ids=relation_ids || '|' || excluded.relation_ids""",
                    (pair, derivation, pertainym, participle, other, forward, reverse, self_pair, relation_id))
                stats["resolved_oewn_sense_relation_rows_indexed"] += 1
        db.commit()
        fields_added = [
            "oewn_exact_derivation_rows", "oewn_exact_pertainym_rows",
            "oewn_exact_participle_rows", "oewn_exact_other_sense_relation_rows",
            "oewn_derivation_a_to_b_rows", "oewn_derivation_b_to_a_rows",
            "oewn_derivation_self_pair_rows", "oewn_exact_relation_source_sense_pairs", "oewn_exact_relation_evidence_status",
            "oewn_evidence_decision", "oewn_evidence_approved",
        ]
        with gzip.open(args.pairs, "rt", encoding="utf-8", newline="") as source, \
             gzip.open(args.output, "wt", encoding="utf-8", newline="") as target:
            reader = csv.DictReader(source, delimiter="\t")
            required = {"endpoint_a_casefold", "endpoint_b_casefold", "directionality", "human_decision", "approved"}
            missing = required - set(reader.fieldnames or [])
            if missing:
                raise ValueError(f"Pair evidence file missing columns: {sorted(missing)}")
            fields = list(reader.fieldnames) + fields_added
            writer = csv.DictWriter(target, fieldnames=fields, delimiter="\t", lineterminator="\n")
            writer.writeheader()
            for row in reader:
                pair, _, _ = key(row["endpoint_a_casefold"], row["endpoint_b_casefold"])
                found = db.execute("SELECT * FROM evidence WHERE pair_key=?", (pair,)).fetchone()
                if found:
                    (_, derivation, pertainym, participle, other, a_to_b, b_to_a, self_pair, ids) = found
                    status = "exact_oewn_sense_relation_match"
                else:
                    derivation = pertainym = participle = other = a_to_b = b_to_a = self_pair = 0
                    ids = ""
                    status = "no_exact_oewn_sense_relation_match"
                stats[status] += 1
                if found:
                    stats["matched_oewn_derivation_rows"] += derivation
                    stats["matched_oewn_pertainym_rows"] += pertainym
                    stats["matched_oewn_participle_rows"] += participle
                    stats["matched_oewn_other_sense_relation_rows"] += other
                    stats["matched_oewn_derivation_a_to_b_rows"] += a_to_b
                    stats["matched_oewn_derivation_b_to_a_rows"] += b_to_a
                    stats["matched_oewn_derivation_self_pair_rows"] += self_pair
                    stats["matched_oewn_sense_relation_rows"] += derivation + pertainym + participle + other
                    stats["pairs_with_oewn_derivation_evidence"] += int(derivation > 0)
                    stats["pairs_with_oewn_pertainym_evidence"] += int(pertainym > 0)
                    stats["pairs_with_oewn_participle_evidence"] += int(participle > 0)
                    stats["pairs_with_oewn_other_relation_evidence"] += int(other > 0)
                    stats["pairs_with_oewn_derivation_both_directions"] += int(a_to_b > 0 and b_to_a > 0)
                    stats["pairs_with_oewn_derivation_a_to_b_only"] += int(a_to_b > 0 and b_to_a == 0)
                    stats["pairs_with_oewn_derivation_b_to_a_only"] += int(b_to_a > 0 and a_to_b == 0)
                out = dict(row)
                out.update({
                    "oewn_exact_derivation_rows": derivation,
                    "oewn_exact_pertainym_rows": pertainym,
                    "oewn_exact_participle_rows": participle,
                    "oewn_exact_other_sense_relation_rows": other,
                    "oewn_derivation_a_to_b_rows": a_to_b if found and derivation else 0,
                    "oewn_derivation_b_to_a_rows": b_to_a if found and derivation else 0,
                    "oewn_derivation_self_pair_rows": self_pair if found and derivation else 0,
                    "oewn_exact_relation_source_sense_pairs": ids,
                    "oewn_exact_relation_evidence_status": status,
                    "oewn_evidence_decision": "pending",
                    "oewn_evidence_approved": "false",
                })
                if row["directionality"] != "undirected" or row["human_decision"] != "pending" or row["approved"] != "false":
                    raise ValueError("Input pair unexpectedly has non-pending or directed status")
                writer.writerow(out)
                stats["pairs_exported"] += 1
        db.close()
    stats["human_approvals"] = 0
    stats["production_approvals"] = 0
    summary = {
        "schema_version": 2,
        "generated_by": "scripts/join_linguabase_pairs_oewn_evidence.py",
        "policy": {
            "exact_casefolded_lemma_pair_match_only": True,
            "oewn_relation_direction_preserved_as_source_diagnostic": True,
            "oewn_same_lemma_derivation_rows_separated_from_directional_counts": True,
            "oewn_absence_is_not_negative_evidence": True,
            "linguabase_pairs_remain_undirected": True,
            "no_derivational_direction_inferred_for_linguabase": True,
            "all_decisions_pending": True,
            "no_approval": True,
        },
        "stats": dict(stats),
    }
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = [
        "# Linguabase pair and OEWN exact-relation evidence join", "",
        "This joins exact casefolded endpoint pairs to resolved Open English WordNet sense relations. OEWN direction is retained only as a source diagnostic. The matched relation-row totals below count OEWN source rows attached to pairs in this Linguabase export, not Linguabase relationship counts. A missing exact OEWN match is not negative evidence. Linguabase memberships remain undirected, relation subtype remains unapproved, and every decision is pending.", "",
        "## Counts", "",
    ]
    lines.extend(f"- **{name.replace('_', ' ')}:** {count:,}" for name, count in sorted(stats.items()))
    lines += ["", "Human approvals: **0**", "Production approvals: **0**", ""]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pairs", type=Path, required=True)
    parser.add_argument("--relations", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("build/linguabase-pair-oewn-evidence.tsv.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/linguabase-pair-oewn-evidence.json"))
    parser.add_argument("--report", type=Path, default=Path("build/linguabase-pair-oewn-evidence.md"))
    run(parser.parse_args())


if __name__ == "__main__":
    main()
