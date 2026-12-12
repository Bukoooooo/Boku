#!/usr/bin/env python3
"""Aggregate-only audit of Linguabase clue coverage and data quality."""
from __future__ import annotations
import hashlib, json, os, re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from statistics import median
import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download

HF_REPO = "Gwizdo/Boku-Datasets"
HF_REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
api = HfApi(token=TOKEN)

def norm(value):
    return " ".join(str(value or "").strip().casefold().split())

def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, default=str, separators=(",", ":"))

def digest(value):
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()

with open("vocabulary.json", encoding="utf-8") as h:
    vocab = json.load(h)
with open("word-families.json", encoding="utf-8") as h:
    families = json.load(h)
TARGETS = {norm(x[0]) for x in vocab if isinstance(x, list) and x and norm(x[0])}
TARGETS |= {norm(w) for g in families.get("groups", []) for w in g.get("words", []) if norm(w)}

def percentile(values, q):
    if not values:
        return None
    ordered = sorted(values)
    index = round((len(ordered) - 1) * q)
    return ordered[index]

def audit_tier(tier):
    path = f"Linguabase/clues/clues.{tier}.parquet"
    local = hf_hub_download(repo_id=HF_REPO, repo_type="dataset", filename=path,
                            revision=HF_REVISION, token=TOKEN)
    pf = pq.ParquetFile(local)
    names = pf.schema_arrow.names
    clue_columns = [c for c in names if c.startswith("clue_")]
    required = {"word", "meaning", "senses", "sense_words"}
    missing = sorted(required - set(names))
    if missing:
        raise SystemExit(f"{tier}: expected v1.1 clue fields are missing: {missing}")
    if len(clue_columns) != 26:
        raise SystemExit(f"{tier}: expected 26 clue columns, found {len(clue_columns)}")

    columns = ["word", "meaning", "senses", "sense_words"] + clue_columns
    target_rows = 0
    words = set()
    main_words = set()
    other_words = set()
    meanings_per_word = Counter()
    main_rows = 0
    other_meaning_rows = 0
    missing_meaning_rows = 0
    missing_meaning_words = set()
    key_counts = Counter()
    first_signatures = {}
    first_queue_item = {}
    duplicate_queue = defaultdict(list)
    duplicate_conflicting_keys = set()
    duplicate_identical_keys = set()
    clue_stats = {c: {"usable": 0, "n_a": 0, "empty": 0, "stars": Counter(),
                      "lengths": [], "word_counts": [], "over_8_words": 0,
                      "over_200_chars": 0, "over_500_chars": 0, "over_1000_chars": 0}
                  for c in clue_columns}
    rows_with_any_clue = 0
    rows_without_usable_clues = 0
    words_with_usable_clue = set()
    outlier_review_items = []
    outlier_rows = set()
    outlier_clue_cells = 0
    duplicate_clue_cells_within_row = 0
    sense_list_lengths = []
    sense_word_list_lengths = []
    review_items = []
    row_no = 0

    for batch in pf.iter_batches(batch_size=2000, columns=columns):
        data = batch.to_pydict()
        for i in range(batch.num_rows):
            row_no += 1
            word = data["word"][i]
            key_word = norm(word)
            if key_word not in TARGETS:
                continue
            target_rows += 1
            words.add(key_word)
            meaning = norm(data["meaning"][i])
            if meaning == "main":
                main_words.add(key_word)
                main_rows += 1
            elif meaning:
                other_words.add(key_word)
                other_meaning_rows += 1
            else:
                missing_meaning_words.add(key_word)
                missing_meaning_rows += 1
            meanings_per_word[key_word] += 1

            senses = data["senses"][i] or []
            sense_words = data["sense_words"][i] or []
            sense_list_lengths.append(len(senses))
            sense_word_list_lengths.append(len(sense_words))

            raw_record = {c: data[c][i] for c in columns}
            row_hash = digest(raw_record)
            key = (key_word, meaning)
            key_counts[key] += 1
            if key not in first_signatures:
                first_signatures[key] = row_hash
                first_queue_item[key] = {
                    "source_file": path, "source_record_locator": f"row:{row_no}",
                    "source_record_hash": row_hash
                }
            else:
                if row_hash == first_signatures[key]:
                    duplicate_identical_keys.add(key)
                else:
                    duplicate_conflicting_keys.add(key)
                duplicate_queue[key].append({
                    "source_file": path, "source_record_locator": f"row:{row_no}",
                    "source_record_hash": row_hash
                })

            row_has_clue = False
            outlier_columns = []
            seen_in_row = set()
            for column in clue_columns:
                value = data[column][i]
                stats = clue_stats[column]
                if value is None or not str(value).strip():
                    stats["empty"] += 1
                    continue
                text = str(value).strip()
                if norm(text) == "n/a":
                    stats["n_a"] += 1
                    continue
                match = re.search(r"(\*+)$", text)
                stars = len(match.group(1)) if match else 0
                clean = text[:match.start()].rstrip() if match else text
                if stars > 3:
                    stats["stars"]["unexpected_gt_3"] += 1
                else:
                    stats["stars"][str(stars)] += 1
                if not clean:
                    stats["empty"] += 1
                    continue
                stats["usable"] += 1
                stats["lengths"].append(len(clean))
                clue_word_count = len(clean.split())
                stats["word_counts"].append(clue_word_count)
                stats["over_8_words"] += clue_word_count > 8
                stats["over_200_chars"] += len(clean) > 200
                stats["over_500_chars"] += len(clean) > 500
                stats["over_1000_chars"] += len(clean) > 1000
                if len(clean) > 200 or clue_word_count > 8:
                    outlier_columns.append(column)
                row_has_clue = True
                clue_key = norm(clean)
                if clue_key in seen_in_row:
                    duplicate_clue_cells_within_row += 1
                seen_in_row.add(clue_key)
            if row_has_clue:
                rows_with_any_clue += 1
                words_with_usable_clue.add(key_word)
            else:
                rows_without_usable_clues += 1
            if outlier_columns:
                outlier_clue_cells += len(outlier_columns)
                outlier_rows.add(row_no)
                outlier_review_items.append({
                    "source_file": path,
                    "source_record_locator": f"row:{row_no}",
                    "source_record_hash": row_hash,
                    "reason": "Clue length or word-count outlier in field(s): " + ", ".join(outlier_columns),
                    "status": "needs_review"
                })

    for key, extra_rows in duplicate_queue.items():
        all_rows = [first_queue_item[key]] + extra_rows
        reason = ("Duplicate (word, meaning) key with identical payload rows."
                  if key in duplicate_identical_keys and key not in duplicate_conflicting_keys
                  else "Duplicate (word, meaning) key with differing clue payloads.")
        for item in all_rows:
            review_items.append({**item, "reason": reason, "status": "needs_review"})

    review_items.extend(outlier_review_items)
    clue_report = {}
    for column, stats in clue_stats.items():
        lengths = stats.pop("lengths")
        word_counts = stats.pop("word_counts")
        clue_report[column] = {
            **stats,
            "stars": dict(sorted(stats["stars"].items())),
            "length_chars": {"median": median(lengths) if lengths else None,
                             "p90": percentile(lengths, 0.90),
                             "max": max(lengths) if lengths else None},
            "word_count": {"median": median(word_counts) if word_counts else None,
                           "p90": percentile(word_counts, 0.90),
                           "max": max(word_counts) if word_counts else None}
        }

    return {
        "file": path, "rows_in_file": pf.metadata.num_rows,
        "row_groups": pf.metadata.num_row_groups, "clue_column_count": len(clue_columns),
        "target_rows": target_rows, "unique_target_words": len(words),
        "target_words_with_main_row": len(main_words),
        "target_words_with_non_main_rows": len(other_words),
        "target_words_with_only_non_main_rows": len(other_words - main_words),
        "target_words_with_missing_meaning_rows": len(missing_meaning_words),
        "main_rows": main_rows,
        "other_meaning_rows": other_meaning_rows,
        "missing_meaning_rows": missing_meaning_rows,
        "unique_word_meaning_keys": len(key_counts),
        "duplicate_word_meaning_keys": sum(v > 1 for v in key_counts.values()),
        "duplicate_rows": sum(v for v in key_counts.values() if v > 1),
        "duplicate_rows_beyond_first": sum(v - 1 for v in key_counts.values() if v > 1),
        "duplicate_identical_keys": len(duplicate_identical_keys),
        "duplicate_conflicting_keys": len(duplicate_conflicting_keys),
        "max_meaning_rows_per_word": max(meanings_per_word.values(), default=0),
        "rows_with_any_usable_clue": rows_with_any_clue,
        "rows_without_usable_clues": rows_without_usable_clues,
        "target_words_without_any_usable_clue": len(words - words_with_usable_clue),
        "rows_with_outlier_clues": len(outlier_rows),
        "outlier_clue_cells": outlier_clue_cells,
        "outlier_review_queue_items": len(outlier_review_items),
        "duplicate_clue_cells_within_row": duplicate_clue_cells_within_row,
        "sense_list_length": {"median": median(sense_list_lengths) if sense_list_lengths else None,
                              "max": max(sense_list_lengths) if sense_list_lengths else None},
        "sense_words_list_length": {"median": median(sense_word_list_lengths) if sense_word_list_lengths else None,
                                    "max": max(sense_word_list_lengths) if sense_word_list_lengths else None},
        "clue_columns": clue_report,
        "review_queue_items": len(review_items)
    }, review_items, words, main_words

def main():
    reports = {}
    queues = []
    tier_words = {}
    tier_main_words = {}
    for tier in ("core", "full"):
        reports[tier], items, tier_words[tier], tier_main_words[tier] = audit_tier(tier)
        queues.extend([{**x, "tier": tier} for x in items])
    core = reports["core"]
    full = reports["full"]
    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "source_revision": HF_REVISION, "target_word_count": len(TARGETS),
        "tiers": reports,
        "coverage_comparison": {
            "core_only_target_words": len(tier_words["core"] - tier_words["full"]),
            "full_only_target_words": len(tier_words["full"] - tier_words["core"]),
            "neither_tier_target_words": len(TARGETS - (tier_words["core"] | tier_words["full"])),
            "shared_target_words": len(tier_words["core"] & tier_words["full"]),
            "core_main_target_words": len(tier_main_words["core"]),
            "full_main_target_words": len(tier_main_words["full"])
        },
        "raw_lexical_forms_or_clue_text_exported": False,
        "interpretation": "All clue text remains source material for review. Duplicate (word, meaning) keys are not collapsed; n/a is treated as not applicable; trailing stars are parsed only as source recommendation markers. No clue content is exported."
    }
    out = Path("linguabase-clue-audit")
    out.mkdir(exist_ok=True)
    (out / "clue-audit.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (out / "clue-review-queue.json").write_text(json.dumps(
        {"source_revision": HF_REVISION, "items": queues}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = ["# Linguabase clue audit", "", f"- Source revision: {HF_REVISION}",
             f"- Boku target words: {len(TARGETS):,}",
             "- Raw clue text and lexical forms exported: no", "", "| Tier | Rows | Target rows | Target words | Main words | Duplicate keys | Rows without usable clues |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for tier in ("core", "full"):
        r = reports[tier]
        lines.append(f"| {tier} | {r['rows_in_file']:,} | {r['target_rows']:,} | {r['unique_target_words']:,} | {r['target_words_with_main_row']:,} | {r['duplicate_word_meaning_keys']:,} | {r['rows_without_usable_clues']:,} |")
    lines += ["", "## Clue field quality", ""]
    for tier in ("core", "full"):
        lines += [f"### {tier}", ""]
        for col, data in reports[tier]["clue_columns"].items():
            lines.append(f"- {col}: {data['usable']:,} usable; {data['n_a']:,} n/a; {data['empty']:,} empty; max {data['length_chars']['max']} characters; >8 words: {data['over_8_words']:,}; >200 chars: {data['over_200_chars']:,}.")
        lines.append("")
    lines += [f"- Locator/hash-only review rows (duplicate keys plus clue outliers): {len(queues):,}",
              "", "No word forms, sense labels or clue text are included in these reports."]
    (out / "clue-audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({"source_revision": HF_REVISION, "target_word_count": len(TARGETS),
                      "core_target_words": core["unique_target_words"],
                      "full_target_words": full["unique_target_words"],
                      "review_queue_items": len(queues),
                      "raw_lexical_forms_or_clue_text_exported": False}, indent=2))

if __name__ == "__main__":
    main()
