#!/usr/bin/env python3
"""Join Linguabase scores and labels to vocabulary candidates for safety review.

This adds source-provided ratings and sensitivity signals. It does not decide
that a word is safe, unsafe, or suitable for a learner audience.
"""
import argparse
import csv
import gzip
import json
import sqlite3
import tempfile
from collections import Counter
from pathlib import Path


def build(args):
    stats = Counter()
    score_fields = None
    args.output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="boku-scores-labels-") as tmp:
        db = sqlite3.connect(str(Path(tmp) / "scores.sqlite"))
        db.execute(
            "CREATE TABLE labels (word TEXT PRIMARY KEY, records TEXT NOT NULL, occurrences INTEGER NOT NULL)"
        )
        with gzip.open(args.scores, "rt", encoding="utf-8", newline="") as source:
            reader = csv.DictReader(source, delimiter="\t")
            required = {"word", "content_rating", "sensitivity"}
            missing = required - set(reader.fieldnames or [])
            if missing:
                raise ValueError(f"scores_labels input is missing columns: {sorted(missing)}")
            score_fields = [field for field in reader.fieldnames if field != "word"]
            for row in reader:
                word = row.get("word", "")
                if not word:
                    stats["scores_labels_rows_missing_word"] += 1
                    continue
                payload = {field: row.get(field, "") for field in score_fields}
                existing = db.execute(
                    "SELECT records, occurrences FROM labels WHERE word=?", (word,)
                ).fetchone()
                if existing is None:
                    db.execute(
                        "INSERT INTO labels(word, records, occurrences) VALUES (?, ?, 1)",
                        (word, json.dumps([payload], ensure_ascii=False, separators=(",", ":"))),
                    )
                else:
                    records = json.loads(existing[0])
                    records.append(payload)
                    db.execute(
                        "UPDATE labels SET records=?, occurrences=? WHERE word=?",
                        (json.dumps(records, ensure_ascii=False, separators=(",", ":")),
                         existing[1] + 1, word),
                    )
                    stats["duplicate_exact_word_rows"] += 1
                stats["scores_labels_source_rows"] += 1
        db.commit()
        stats["unique_exact_word_keys"] = db.execute(
            "SELECT COUNT(*) FROM labels"
        ).fetchone()[0]

        with gzip.open(args.input, "rt", encoding="utf-8", newline="") as source, \
             gzip.open(args.output, "wt", encoding="utf-8", newline="") as target:
            reader = csv.DictReader(source, delimiter="\t")
            if "word" not in (reader.fieldnames or []):
                raise ValueError("Vocabulary candidate input is missing the word column")
            fields = list(reader.fieldnames) + [
                "scores_labels_match_status",
                "scores_labels_source_row_count",
                "content_rating_values",
                "sensitivity_values",
                "content_rating_review_bucket",
                "content_safety_review_status",
            ] + [f"scores_label_{field}" for field in score_fields] + [
                "scores_labels_records_json"
            ]
            writer = csv.DictWriter(
                target, fieldnames=fields, delimiter="\t", lineterminator="\n"
            )
            writer.writeheader()
            for row in reader:
                stats["vocabulary_candidates"] += 1
                word = row.get("word", "")
                found = db.execute(
                    "SELECT records, occurrences FROM labels WHERE word=?", (word,)
                ).fetchone() if word else None
                out = dict(row)
                if found is None:
                    records = []
                    match_status = "no_exact_word_match"
                    rating_values = []
                    sensitivity_values = []
                    bucket = "missing_scores_labels"
                    stats["missing_exact_matches"] += 1
                else:
                    records = json.loads(found[0])
                    occurrences = found[1]
                    match_status = (
                        "duplicate_source_rows_needs_review" if occurrences > 1
                        else "exact_word_match"
                    )
                    rating_values = sorted({
                        item.get("content_rating", "").strip()
                        for item in records if item.get("content_rating", "").strip()
                    })
                    sensitivity_values = sorted({
                        item.get("sensitivity", "").strip()
                        for item in records if item.get("sensitivity", "").strip()
                    })
                    if len(rating_values) > 1:
                        bucket = "conflicting_duplicate_ratings"
                    elif rating_values:
                        bucket = rating_values[0]
                    else:
                        bucket = "rating_missing"
                    stats["exact_matches"] += 1
                    stats["candidates_with_duplicate_label_rows"] += int(occurrences > 1)
                    stats[f"content_rating_{bucket}"] += 1
                    out.update({
                        f"scores_label_{field}": records[0].get(field, "")
                        for field in score_fields
                    })
                if found is None:
                    out.update({f"scores_label_{field}": "" for field in score_fields})
                out.update({
                    "scores_labels_match_status": match_status,
                    "scores_labels_source_row_count": found[1] if found else 0,
                    "content_rating_values": "|".join(rating_values),
                    "sensitivity_values": "|".join(sensitivity_values),
                    "content_rating_review_bucket": bucket,
                    "content_safety_review_status": "pending_human_review",
                    "scores_labels_records_json": json.dumps(
                        records, ensure_ascii=False, separators=(",", ":")
                    ),
                })
                writer.writerow(out)

        db.close()

    stats["human_safety_approvals"] = 0
    stats["learner_facing_approvals"] = 0
    summary = {
        "schema_version": 1,
        "generated_by": "scripts/audit_linguabase_content_safety.py",
        "source": {
            "dataset": "Linguabase",
            "version": "1.1",
            "revision": args.source_revision,
            "scores_labels_file": "scores_labels/scores_labels.full.tsv.gz",
            "join_key": "exact case-sensitive word string",
        },
        "policy": {
            "source_signals_only": True,
            "no_casefold_or_fuzzy_join": True,
            "missing_labels_remain_pending": True,
            "duplicate_label_rows_flagged": True,
            "all_candidates_require_human_safety_review": True,
            "no_safety_or_learner_facing_approval": True,
        },
        "stats": dict(stats),
    }
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    lines = [
        "# Linguabase vocabulary content-safety evidence audit", "",
        "This report joins source-provided scores and labels to the prioritized single-word vocabulary queue. It does not classify any word as safe or unsafe and does not approve entries for learners.", "",
        "The join uses exact, case-sensitive word strings only. Missing labels stay pending. Duplicate source rows are preserved in the per-word JSON field and flagged for review.", "",
        "## Source fields", "",
        "All columns from the Linguabase scores_labels table are retained. In particular, content_rating and sensitivity are screening signals, not a substitute for human review.", "",
        "## Counts", "",
    ]
    lines.extend(
        f"- **{key.replace('_', ' ')}:** {value:,}"
        for key, value in sorted(stats.items())
    )
    lines += ["", "Human safety approvals: **0**", "Learner-facing approvals: **0**", ""]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--scores", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("build/linguabase-vocabulary-safety-review.tsv.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/linguabase-vocabulary-safety-review.json"))
    parser.add_argument("--report", type=Path, default=Path("build/linguabase-vocabulary-safety-review.md"))
    parser.add_argument("--source-revision", default="5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e")
    build(parser.parse_args())


if __name__ == "__main__":
    main()
