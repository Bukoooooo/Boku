#!/usr/bin/env python3
"""Audit missing Boku syllable metadata against pinned pysyllables and CMUdict sources."""
import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path


def load_vocabulary(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("vocabulary must be a JSON list")
    words, seen = [], set()
    for index, row in enumerate(data):
        if not isinstance(row, list) or not row or not isinstance(row[0], str):
            raise ValueError(f"Invalid vocabulary row at index {index}")
        word = row[0]
        key = word.casefold()
        if key in seen:
            raise ValueError(f"Duplicate vocabulary word: {word!r}")
        seen.add(key)
        words.append(word)
    return words


def load_metadata(path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("word metadata must be a JSON object")
    return data


def load_pysyllables(path):
    counts = {}
    for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        match = re.fullmatch(r"(\S+)\s+(\d+)", stripped)
        if not match:
            raise ValueError(f"Invalid pysyllables row at line {line_number}: {stripped!r}")
        word, count_text = match.groups()
        key = word.casefold()
        if key in counts:
            raise ValueError(f"Duplicate pysyllables word at line {line_number}: {word!r}")
        count = int(count_text)
        if count < 1:
            raise ValueError(f"Invalid syllable count at line {line_number}: {count}")
        counts[key] = count
    return counts


def load_cmudict_variants(path):
    variants = defaultdict(list)
    with path.open("r", encoding="latin-1") as source:
        for line in source:
            stripped = line.strip()
            if not stripped or stripped.startswith(";;;"):
                continue
            parts = stripped.split()
            if len(parts) < 2:
                continue
            token = parts[0]
            base = re.sub(r"\(\d+\)$", "", token).casefold()
            count = sum(1 for phoneme in parts[1:] if phoneme[-1:] in {"0", "1", "2"})
            if count:
                variants[base].append(count)
    return variants


def classify_word(word, metadata, pysyllables, cmudict_variants):
    key = word.casefold()
    record = metadata.get(key)
    if not isinstance(record, dict):
        record = {}
    current = record.get("syllables")
    has_current = isinstance(current, int) and not isinstance(current, bool) and current > 0
    estimated = record.get("syllablesEstimated") is True
    source_count = pysyllables.get(key)
    raw_variants = cmudict_variants.get(key, [])
    distinct_variants = sorted(set(raw_variants))

    if has_current:
        if source_count is not None:
            if current == source_count:
                status = "existing_exact_source_match"
            elif current in distinct_variants:
                status = "existing_alternative_pronunciation"
            elif estimated:
                status = "existing_estimated_override"
            else:
                status = "existing_unresolved_mismatch"
        elif estimated:
            status = "existing_estimated_no_source"
        else:
            status = "existing_no_source_unverified"
    elif source_count is not None:
        if not distinct_variants:
            status = "source_candidate_without_cmudict_variants"
        elif source_count not in distinct_variants:
            status = "source_candidate_mismatch"
        elif len(distinct_variants) > 1:
            status = "pronunciation_variant_review"
        else:
            status = "unambiguous_source_candidate"
    else:
        status = "manual_pronunciation_review"

    return {
        "word": word,
        "status": status,
        "current_syllables": current if has_current else None,
        "current_syllables_estimated": estimated if has_current else None,
        "pysyllables_syllables": source_count,
        "cmudict_pronunciation_count": len(raw_variants),
        "cmudict_syllable_counts": distinct_variants,
        "proposed_syllables": source_count if status == "unambiguous_source_candidate" else None,
        "human_decision": "pending" if status in {
            "unambiguous_source_candidate", "pronunciation_variant_review",
            "manual_pronunciation_review", "source_candidate_without_cmudict_variants",
            "source_candidate_mismatch", "existing_unresolved_mismatch",
            "existing_no_source_unverified",
        } else "existing_value_retained",
        "approved": False,
        "production_change": False,
    }


def build_audit(args):
    words = load_vocabulary(args.vocabulary)
    metadata = load_metadata(args.metadata)
    pysyllables = load_pysyllables(args.pysyllables)
    cmudict_variants = load_cmudict_variants(args.cmudict)
    records = [classify_word(word, metadata, pysyllables, cmudict_variants) for word in words]
    status_counts = Counter(record["status"] for record in records)
    missing_count = sum(status_counts[key] for key in (
        "unambiguous_source_candidate", "pronunciation_variant_review",
        "manual_pronunciation_review", "source_candidate_without_cmudict_variants",
        "source_candidate_mismatch",
    ))
    review_records = [record for record in records if record["status"] != "existing_exact_source_match"]
    stats = {
        "vocabulary_words": len(words),
        "words_with_syllable_metadata": len(words) - missing_count,
        "words_missing_syllable_metadata": missing_count,
        "existing_exact_source_matches": status_counts["existing_exact_source_match"],
        "existing_alternative_pronunciation_values": status_counts["existing_alternative_pronunciation"],
        "existing_estimated_overrides": status_counts["existing_estimated_override"],
        "existing_estimated_values_without_source": status_counts["existing_estimated_no_source"],
        "existing_unresolved_mismatches": status_counts["existing_unresolved_mismatch"],
        "existing_unverified_values_without_source": status_counts["existing_no_source_unverified"],
        "missing_words_with_source_count": sum(status_counts[key] for key in (
            "unambiguous_source_candidate", "pronunciation_variant_review",
            "source_candidate_without_cmudict_variants", "source_candidate_mismatch",
        )),
        "unambiguous_source_candidates": status_counts["unambiguous_source_candidate"],
        "pronunciation_variant_reviews": status_counts["pronunciation_variant_review"],
        "manual_pronunciation_reviews": status_counts["manual_pronunciation_review"],
        "source_candidates_without_cmudict_variants": status_counts["source_candidate_without_cmudict_variants"],
        "source_candidates_with_variant_count_mismatch": status_counts["source_candidate_mismatch"],
        "review_records_exported": len(review_records),
    }
    summary = {
        "schema_version": 1,
        "generated_by": "scripts/audit_boku_syllable_coverage.py",
        "source": {
            "pysyllables_repository": "voberoi/pysyllables",
            "pysyllables_revision": args.pysyllables_revision,
            "pysyllables_file_blob_sha": args.pysyllables_blob_sha,
            "cmudict_repository": "Alexir/CMUdict",
            "cmudict_revision": args.cmudict_revision,
            "cmudict_file_blob_sha": args.cmudict_blob_sha,
            "cmudict_file": "cmudict-0.7b",
            "count_method": "number of lexical stress markers in each CMUdict pronunciation",
            "pysyllables_uses_first_pronunciation": True,
        },
        "policy": {
            "research_only": True,
            "production_metadata_modified": False,
            "human_approvals_created": 0,
            "production_approvals_created": 0,
            "production_changes_created": 0,
            "unambiguous_source_candidates_are_not_auto_approved": True,
            "pronunciation_variant_conflicts_require_human_review": True,
            "words_absent_from_source_require_manual_pronunciation_research": True,
        },
        "stats": stats,
        "records": sorted(review_records, key=lambda item: item["word"].casefold()),
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Boku syllable coverage audit", "",
        "Research-only audit. No production syllable values are changed or approved.", "",
        "## Pinned sources", "",
        f"- pysyllables revision: {args.pysyllables_revision}",
        f"- pysyllables file blob SHA: {args.pysyllables_blob_sha}",
        f"- CMUdict revision: {args.cmudict_revision}",
        f"- CMUdict file blob SHA: {args.cmudict_blob_sha}", "",
        "## Counts", "", "| Measure | Words |", "|---|---:|",
    ]
    lines.extend(f"| {key.replace('_', ' ')} | {value:,} |" for key, value in stats.items())
    lines += ["", "## Pronunciation-variant review words", ""]
    for record in summary["records"]:
        if record["status"] == "pronunciation_variant_review":
            lines.append(f"- **{record['word']}**: pysyllables={record['pysyllables_syllables']}; CMUdict variants={record['cmudict_syllable_counts']}.")
    lines += ["", "## Manual pronunciation review words", ""]
    lines.extend(f"- {record['word']}" for record in summary["records"] if record["status"] == "manual_pronunciation_review")
    lines += ["", "## Existing exceptions", ""]
    for record in summary["records"]:
        if record["status"] in {
            "existing_alternative_pronunciation", "existing_estimated_override",
            "existing_estimated_no_source", "existing_unresolved_mismatch",
            "existing_no_source_unverified",
        }:
            lines.append(f"- **{record['word']}**: {record['status']}; current={record['current_syllables']}; pysyllables={record['pysyllables_syllables']}; CMUdict variants={record['cmudict_syllable_counts']}.")
    lines += ["", "All candidate records remain approved=false and production_change=false.", ""]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines), encoding="utf-8")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vocabulary", type=Path, required=True)
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--pysyllables", type=Path, required=True)
    parser.add_argument("--cmudict", type=Path, required=True)
    parser.add_argument("--pysyllables-revision", required=True)
    parser.add_argument("--pysyllables-blob-sha", required=True)
    parser.add_argument("--cmudict-revision", required=True)
    parser.add_argument("--cmudict-blob-sha", required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/boku-syllable-coverage-audit.json"))
    parser.add_argument("--report", type=Path, default=Path("build/boku-syllable-coverage-audit.md"))
    build_audit(parser.parse_args())


if __name__ == "__main__":
    main()
