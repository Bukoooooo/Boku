#!/usr/bin/env python3
"""Rank unanchored MorphyNet components by Linguabase familiarity for review only.

Familiarity is a vocabulary-prioritization signal, not a derivational-validity
score, CEFR level, human decision, or production approval.
"""
import argparse
import csv
import gzip
import json
import sqlite3
import statistics
import tempfile
from collections import Counter
from pathlib import Path


def number(value):
    try:
        if value is None or str(value).strip() == "":
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


def truth(value):
    return str(value or "").strip().lower() == "true"


def load_vocabulary(db, path, stats):
    db.execute("""
        CREATE TABLE vocabulary (
            word TEXT PRIMARY KEY,
            familiarity_rank REAL,
            familiarity_score REAL,
            in_core INTEGER NOT NULL,
            core_rank REAL,
            in_boku_vocabulary INTEGER NOT NULL
        )
    """)
    required = {
        "word", "familiarity_rank", "familiarity_score", "in_core",
        "core_rank", "in_boku_vocabulary",
    }
    with gzip.open(path, "rt", encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source, delimiter="\t")
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"Vocabulary input is missing columns: {sorted(missing)}")
        for row in reader:
            word = row["word"].strip().casefold()
            if not word:
                continue
            rank = number(row.get("familiarity_rank"))
            score = number(row.get("familiarity_score"))
            core_rank = number(row.get("core_rank"))
            in_core = int(truth(row.get("in_core")))
            in_boku = int(truth(row.get("in_boku_vocabulary")))
            db.execute(
                """
                INSERT INTO vocabulary VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(word) DO UPDATE SET
                    familiarity_rank = CASE
                        WHEN vocabulary.familiarity_rank IS NULL THEN excluded.familiarity_rank
                        WHEN excluded.familiarity_rank IS NULL THEN vocabulary.familiarity_rank
                        ELSE MIN(vocabulary.familiarity_rank, excluded.familiarity_rank)
                    END,
                    familiarity_score = CASE
                        WHEN vocabulary.familiarity_score IS NULL THEN excluded.familiarity_score
                        WHEN excluded.familiarity_score IS NULL THEN vocabulary.familiarity_score
                        ELSE MAX(vocabulary.familiarity_score, excluded.familiarity_score)
                    END,
                    in_core = MAX(vocabulary.in_core, excluded.in_core),
                    core_rank = CASE
                        WHEN vocabulary.core_rank IS NULL THEN excluded.core_rank
                        WHEN excluded.core_rank IS NULL THEN vocabulary.core_rank
                        ELSE MIN(vocabulary.core_rank, excluded.core_rank)
                    END,
                    in_boku_vocabulary = MAX(vocabulary.in_boku_vocabulary, excluded.in_boku_vocabulary)
                """,
                (word, rank, score, in_core, core_rank, in_boku),
            )
            stats["vocabulary_rows_read"] += 1
    db.commit()
    stats["unique_linguabase_vocabulary_words"] = db.execute(
        "SELECT COUNT(*) FROM vocabulary"
    ).fetchone()[0]


def familiarity_priority(core_count, top_10k, top_50k, top_100k, matched_count):
    if core_count > 0 or top_10k > 0:
        return "F1_core_or_top10k"
    if top_50k > 0:
        return "F2_top50k"
    if top_100k > 0 or matched_count >= 2:
        return "F3_top100k_or_multiple_ranked_members"
    return "F4_low_or_unmatched"


def rank_components(args):
    args.out_gzip.parent.mkdir(parents=True, exist_ok=True)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    stats = Counter()

    with tempfile.TemporaryDirectory(prefix="boku-unanchored-familiarity-") as tmp:
        db = sqlite3.connect(str(Path(tmp) / "linguabase.sqlite"))
        db.execute("PRAGMA journal_mode=OFF")
        db.execute("PRAGMA synchronous=OFF")
        db.execute("PRAGMA temp_store=MEMORY")
        load_vocabulary(db, args.vocabulary, stats)

        with gzip.open(args.components, "rt", encoding="utf-8") as source, \
             gzip.open(args.out_gzip, "wt", encoding="utf-8", newline="") as target:
            for line in source:
                if not line.strip():
                    continue
                component = json.loads(line)
                words = component.get("words", [])
                ranks = []
                scores = []
                matched = core_count = top_10k = top_50k = top_100k = boku_count = 0

                for word in words:
                    lemma = str(word.get("lemma", "")).strip()
                    if not lemma:
                        continue
                    row = db.execute(
                        """
                        SELECT familiarity_rank, familiarity_score, in_core, core_rank,
                               in_boku_vocabulary
                        FROM vocabulary WHERE word=?
                        """,
                        (lemma.casefold(),),
                    ).fetchone()
                    if row is None:
                        word.update({
                            "linguabase_familiarity_rank": None,
                            "linguabase_familiarity_score": None,
                            "linguabase_in_core": False,
                            "linguabase_core_rank": None,
                            "linguabase_in_boku_vocabulary": False,
                        })
                        continue

                    rank, score, in_core, core_rank, in_boku = row
                    matched += 1
                    core_count += int(bool(in_core))
                    boku_count += int(bool(in_boku))
                    if rank is not None:
                        ranks.append(rank)
                        top_10k += int(rank <= 10000)
                        top_50k += int(rank <= 50000)
                        top_100k += int(rank <= 100000)
                    if score is not None:
                        scores.append(score)
                    word.update({
                        "linguabase_familiarity_rank": rank,
                        "linguabase_familiarity_score": score,
                        "linguabase_in_core": bool(in_core),
                        "linguabase_core_rank": core_rank,
                        "linguabase_in_boku_vocabulary": bool(in_boku),
                    })

                priority = familiarity_priority(core_count, top_10k, top_50k, top_100k, matched)
                word_count = len(words)
                best_rank = min(ranks) if ranks else None
                median_rank = statistics.median(ranks) if ranks else None
                component["linguabase_familiarity"] = {
                    "matched_word_count": matched,
                    "familiarity_rank_coverage": round(matched / word_count, 6) if word_count else 0,
                    "core_word_count": core_count,
                    "top_10k_word_count": top_10k,
                    "top_50k_word_count": top_50k,
                    "top_100k_word_count": top_100k,
                    "boku_vocabulary_word_count": boku_count,
                    "best_familiarity_rank": best_rank,
                    "median_familiarity_rank": median_rank,
                    "mean_familiarity_score": round(statistics.mean(scores), 6) if scores else None,
                    "priority": priority,
                }
                component["familiarity_review_status"] = "pending"
                component["human_decision"] = "pending"
                component["production_approved"] = False

                stats["components"] += 1
                stats["component_words"] += word_count
                stats["linguabase_matched_component_words"] += matched
                stats["core_component_words"] += core_count
                stats["top_10k_component_words"] += top_10k
                stats["top_50k_component_words"] += top_50k
                stats["top_100k_component_words"] += top_100k
                stats["components_with_core_word"] += int(core_count > 0)
                stats["components_with_top_10k_word"] += int(top_10k > 0)
                stats["components_with_top_50k_word"] += int(top_50k > 0)
                stats["components_with_top_100k_word"] += int(top_100k > 0)
                stats[f"familiarity_priority:{priority}"] += 1
                target.write(json.dumps(component, ensure_ascii=False, separators=(",", ":")) + "\n")

        db.close()

    stats["human_decisions"] = 0
    stats["production_approvals"] = 0
    summary = {
        "schema_version": 1,
        "generated_by": "scripts/rank_unanchored_components_by_linguabase_familiarity.py",
        "sources": {
            "components": "build/word-family-unanchored-components.jsonl.gz",
            "vocabulary": "build/linguabase-vocabulary-candidates.tsv.gz",
        },
        "policy": {
            "familiarity_priority_is_triage_only": True,
            "familiarity_rank_is_not_cefr": True,
            "does_not_validate_derivational_edges": True,
            "does_not_approve_words_or_components": True,
            "source_component_edges_and_evidence_preserved": True,
        },
        "priority_definitions": {
            "F1_core_or_top10k": "At least one component member is in Linguabase core or has familiarity rank <= 10,000.",
            "F2_top50k": "No F1 member, but at least one member has familiarity rank <= 50,000.",
            "F3_top100k_or_multiple_ranked_members": "No F1/F2 member, but at least one member has rank <= 100,000 or at least two members have a Linguabase rank.",
            "F4_low_or_unmatched": "No core member and no member in the top 100,000 familiarity ranks.",
        },
        "stats": dict(stats),
    }
    args.summary.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Unanchored MorphyNet components ranked by Linguabase familiarity", "",
        "This is a vocabulary-prioritization aid only. Linguabase familiarity is not a CEFR level, a measure of derivational validity, or approval to add a word to Boku. Every component and edge remains pending review.", "",
        "## Familiarity priority bands", "",
        "- **F1**: at least one member is in Linguabase core or the top 10,000 familiarity ranks.",
        "- **F2**: no F1 member, but at least one member is in the top 50,000.",
        "- **F3**: no F1/F2 member, but at least one member is in the top 100,000 or at least two members have a familiarity rank.",
        "- **F4**: no core member, no member in the top 100,000, and fewer than two members with any familiarity rank.", "",
        "These bands are separate from the unanchored component evidence tiers P1-P4. Evidence coverage and learner familiarity answer different questions.", "",
        "## Counts", "",
    ]
    lines.extend(f"- **{key.replace('_', ' ')}:** {value:,}" for key, value in sorted(stats.items()))
    lines.extend(["", "Human decisions: **0**", "Production approvals: **0**", ""])
    args.report.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--components", type=Path, required=True)
    parser.add_argument("--vocabulary", type=Path, required=True)
    parser.add_argument("--out-gzip", type=Path, default=Path("build/word-family-unanchored-linguabase-familiarity.jsonl.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/word-family-unanchored-linguabase-familiarity.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-unanchored-linguabase-familiarity.md"))
    rank_components(parser.parse_args())


if __name__ == "__main__":
    main()
