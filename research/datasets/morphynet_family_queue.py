#!/usr/bin/env python3
"""Build a review-only candidate queue from MorphyNet English derivations.

The source file is headerless TSV with six columns:
source, target, source POS, target POS, morpheme, affix type.
This tool never edits Boku vocabulary or family data.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from pathlib import Path

SOURCE_NAME = "MorphyNet English derivational v1"
SOURCE_LICENSE = "CC BY-SA 3.0"
SOURCE_CITATION = (
    "Batsuren, K., Bella, G., & Giunchiglia, F. (2021). MorphyNet: "
    "A Large Multilingual Database of Derivational and Inflectional Morphology. "
    "SIGMORPHON 2021. https://aclanthology.org/2021.sigmorphon-1.5/"
)
SOURCE_URL = "https://github.com/kbatsuren/MorphyNet"
UNIMORPH_WARNING = (
    "UniMorph English derivations are a near-identical export in the audited snapshot; "
    "do not count as independent corroboration."
)
FIXIE_WARNING = "Fixie segmentation is derived from MorphyNet; not independent corroboration."


def norm(value: str | None) -> str:
    return re.sub(r"\s+", " ", (value or "").strip().casefold())


def classify_morphology(source_pos: str, target_pos: str, morpheme: str, affix_type: str) -> tuple[str, str]:
    """Flag common inflectional-looking patterns without deleting or relabeling them."""
    morph = norm(morpheme).strip("-")
    same_pos = bool(source_pos and target_pos and source_pos == target_pos)
    if affix_type == "suffix" and morph in {"s", "es"} and same_pos and source_pos in {"N", "V"}:
        return "possible_inflection", "s/es with unchanged noun or verb POS may be plural or third-person singular inflection"
    if affix_type == "suffix" and morph == "ed" and source_pos == "V" and target_pos == "V":
        return "possible_inflection", "verb-to-verb -ed may be past-tense or participial inflection"
    if affix_type == "suffix" and morph == "ing" and source_pos == "V":
        return "possible_inflection_or_gerund", "verb -ing may be participial, gerundive, or lexicalized derivation"
    if affix_type == "suffix" and morph == "est" and source_pos == "J" and target_pos == "J":
        return "possible_inflection", "adjective-to-adjective -est may be superlative inflection"
    if affix_type == "suffix" and morph == "er" and source_pos == "J" and target_pos == "J":
        return "possible_inflection_or_derivation", "adjective-to-adjective -er may be comparative inflection or a lexicalized derivative"
    if not source_pos or not target_pos:
        return "missing_pos_review", "source or target POS is missing"
    return "no_common_inflection_pattern_flag", "no common inflectional suffix pattern detected; derivational validity still requires review"



def load_words(path: Path) -> set[str]:
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    words = set()
    for row in data:
        if isinstance(row, list) and row and norm(str(row[0])):
            words.add(norm(str(row[0])))
    return words


def load_families(path: Path) -> set[str]:
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    return {
        norm(word)
        for group in data.get("groups", [])
        for word in group.get("words", [])
        if norm(word)
    }


def load_family_map(path: Path) -> dict[str, list[str]]:
    with path.open(encoding="utf-8") as handle:
        data = json.load(handle)
    mapping = {}
    for group in data.get("groups", []):
        base = norm(group.get("base"))
        if not base:
            continue
        for word in group.get("words", []):
            key = norm(word)
            if key:
                mapping.setdefault(key, set()).add(base)
    return {word: sorted(bases) for word, bases in mapping.items()}


def build_queue(source: Path, known_words: set[str], family_words: set[str], family_map: dict[str, list[str]], output: Path) -> dict:
    counts: Counter[str] = Counter()
    seen = set()
    output.parent.mkdir(parents=True, exist_ok=True)
    with source.open(encoding="utf-8-sig", newline="") as src, output.open(
        "w", encoding="utf-8", newline=""
    ) as dst:
        reader = csv.reader(src, delimiter="\t")
        fields = [
            "source_word", "target_word", "source_pos", "target_pos",
            "morpheme", "affix_type", "candidate_word", "candidate_pos", "known_anchor",
            "relation_direction", "review_status", "source_name",
            "source_license", "source_url", "source_citation",
            "anchor_status", "anchor_family_bases", "morphology_review_flag",
            "morphology_review_note", "lineage_warning",
        ]
        writer = csv.DictWriter(dst, fieldnames=fields)
        writer.writeheader()
        for line_number, row in enumerate(reader, 1):
            counts["source_rows"] += 1
            if len(row) != 6:
                counts["malformed_rows"] += 1
                continue
            source_word, target_word, source_pos, target_pos, morpheme, affix_type = (
                value.strip() for value in row
            )
            a, b = norm(source_word), norm(target_word)
            if not a or not b or a == b:
                counts["invalid_or_self_relations"] += 1
                continue
            if norm(affix_type) not in {"prefix", "suffix"}:
                counts["unknown_affix_type"] += 1
                continue
            anchors = []
            if a in known_words and b not in family_words:
                anchors.append((target_word, source_word, "source_to_target"))
            if b in known_words and a not in family_words:
                anchors.append((source_word, target_word, "target_to_source"))
            if not anchors:
                counts["no_known_anchor_or_already_covered"] += 1
                continue
            morphology_flag, morphology_note = classify_morphology(
                source_pos, target_pos, morpheme, norm(affix_type)
            )
            for candidate, anchor, direction in anchors:
                candidate_norm = norm(candidate)
                key = (a, b, source_pos, target_pos, morpheme, affix_type, candidate_norm)
                if key in seen:
                    counts["duplicate_candidate_rows"] += 1
                    continue
                seen.add(key)
                multiword = bool(re.search(r"\s", candidate_norm))
                hyphenated = any(character in candidate_norm for character in "-‐‑‒–—")
                if multiword:
                    status = "manual_review_multiword"
                elif hyphenated:
                    status = "manual_review_hyphenated_compound"
                elif candidate_norm in known_words:
                    status = "already_in_vocabulary_family_review"
                else:
                    status = "new_vocabulary_candidate_review"
                writer.writerow({
                    "source_word": source_word,
                    "target_word": target_word,
                    "source_pos": source_pos,
                    "target_pos": target_pos,
                    "morpheme": morpheme,
                    "affix_type": affix_type,
                    "candidate_word": candidate,
                    "candidate_pos": target_pos if direction == "source_to_target" else source_pos,
                    "known_anchor": anchor,
                    "anchor_status": "curated_family_anchor" if norm(anchor) in family_words else "vocabulary_only_anchor",
                    "anchor_family_bases": ";".join(family_map.get(norm(anchor), [])),
                    "morphology_review_flag": morphology_flag,
                    "morphology_review_note": morphology_note,
                    "relation_direction": direction,
                    "review_status": status,
                    "source_name": SOURCE_NAME,
                    "source_license": SOURCE_LICENSE,
                    "source_url": SOURCE_URL,
                    "source_citation": SOURCE_CITATION,
                    "lineage_warning": UNIMORPH_WARNING + " " + FIXIE_WARNING,
                })
                counts["candidate_rows"] += 1
                counts[status] += 1
                counts["morphology_flag:" + morphology_flag] += 1
                if multiword:
                    counts["multiword_candidates"] += 1
                if hyphenated:
                    counts["hyphenated_compound_candidates"] += 1
                if not source_pos or not target_pos:
                    counts["missing_pos_candidates"] += 1
    return dict(sorted(counts.items()))


def build_candidate_index(queue_path: Path, index_path: Path) -> dict:
    """Collapse relation rows to unique candidate words while retaining evidence counts."""
    grouped = {}
    with queue_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            word = norm(row.get("candidate_word"))
            if not word:
                continue
            item = grouped.setdefault(word, {
                "candidate_word": row["candidate_word"],
                "statuses": set(),
                "source_pos": set(),
                "target_pos": set(),
                "affix_types": set(),
                "directions": set(),
                "anchors": set(),
                "anchor_statuses": set(),
                "family_bases": set(),
                "morphology_flags": set(),
                "morphology_notes": set(),
                "candidate_pos": set(),
                "relation_count": 0,
            })
            item["statuses"].add(row["review_status"])
            item["source_pos"].add(row["source_pos"])
            item["target_pos"].add(row["target_pos"])
            item["affix_types"].add(row["affix_type"])
            item["directions"].add(row["relation_direction"])
            item["anchors"].add(row["known_anchor"])
            item["anchor_statuses"].add(row.get("anchor_status", "unknown_anchor_status"))
            item["family_bases"].update(x for x in row.get("anchor_family_bases", "").split(";") if x)
            item["morphology_flags"].add(row.get("morphology_review_flag", "unknown"))
            item["morphology_notes"].add(row.get("morphology_review_note", ""))
            if row.get("candidate_pos"):
                item["candidate_pos"].add(row["candidate_pos"])
            item["relation_count"] += 1
    fields = [
        "candidate_word", "review_status", "relation_count", "known_anchor_count",
        "source_pos_values", "target_pos_values", "candidate_pos_values", "affix_types", "relation_directions",
        "anchor_statuses", "curated_family_bases", "morphology_review_flags",
        "morphology_review_notes", "source_name", "source_license", "source_url", "source_citation",
    ]
    index_path.parent.mkdir(parents=True, exist_ok=True)
    with index_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for word in sorted(grouped):
            item = grouped[word]
            if "manual_review_multiword" in item["statuses"]:
                status = "manual_review_multiword"
            elif "already_in_vocabulary_family_review" in item["statuses"]:
                status = "already_in_vocabulary_family_review"
            else:
                status = "new_vocabulary_candidate_review"
            writer.writerow({
                "candidate_word": item["candidate_word"],
                "review_status": status,
                "relation_count": item["relation_count"],
                "known_anchor_count": len(item["anchors"]),
                "source_pos_values": ";".join(sorted(item["source_pos"])),
                "target_pos_values": ";".join(sorted(item["target_pos"])),
                "candidate_pos_values": ";".join(sorted(item["candidate_pos"])),
                "affix_types": ";".join(sorted(item["affix_types"])),
                "relation_directions": ";".join(sorted(item["directions"])),
                "anchor_statuses": ";".join(sorted(item["anchor_statuses"])),
                "curated_family_bases": ";".join(sorted(item["family_bases"])),
                "morphology_review_flags": ";".join(sorted(item["morphology_flags"])),
                "morphology_review_notes": " | ".join(sorted(x for x in item["morphology_notes"] if x)),
                "source_name": SOURCE_NAME,
                "source_license": SOURCE_LICENSE,
                "source_url": SOURCE_URL,
                "source_citation": SOURCE_CITATION,
            })
    unique_counts = Counter()
    for item in grouped.values():
        if "manual_review_multiword" in item["statuses"]:
            status = "manual_review_multiword"
        elif "already_in_vocabulary_family_review" in item["statuses"]:
            status = "already_in_vocabulary_family_review"
        else:
            status = "new_vocabulary_candidate_review"
        unique_counts[status] += 1
    anchor_type_counts = Counter()
    family_group_counts = Counter()
    for item in grouped.values():
        for anchor_status in item["anchor_statuses"]:
            anchor_type_counts[anchor_status] += 1
        for base in item["family_bases"]:
            family_group_counts[base] += 1
    return {
        "unique_candidate_words": len(grouped),
        "unique_candidates_by_status": dict(sorted(unique_counts.items())),
        "unique_candidates_by_anchor_type": dict(sorted(anchor_type_counts.items())),
        "curated_family_group_candidate_counts": dict(sorted(family_group_counts.items())),
    }



def build_family_group_index(index_path: Path, output_path: Path) -> dict:
    """Create one review row per candidate-to-curated-family membership."""
    rows = []
    group_counts = {}
    with index_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            for base in (x for x in row.get("curated_family_bases", "").split(";") if x):
                item = {
                    "family_base": base,
                    "candidate_word": row["candidate_word"],
                    "review_status": row["review_status"],
                    "relation_count": row["relation_count"],
                    "known_anchor_count": row["known_anchor_count"],
                    "anchor_statuses": row.get("anchor_statuses", ""),
                    "source_pos_values": row["source_pos_values"],
                    "target_pos_values": row["target_pos_values"],
                    "candidate_pos_values": row.get("candidate_pos_values", ""),
                    "affix_types": row["affix_types"],
                    "relation_directions": row["relation_directions"],
                    "source_name": row["source_name"],
                    "source_license": row["source_license"],
                    "source_url": row["source_url"],
                    "source_citation": row["source_citation"],
                }
                rows.append(item)
                counts = group_counts.setdefault(base, Counter())
                counts[row["review_status"]] += 1
    rows.sort(key=lambda row: (
        row["family_base"],
        0 if row["review_status"] == "already_in_vocabulary_family_review" else 1,
        -int(row["relation_count"]),
        norm(row["candidate_word"]),
    ))
    fields = list(rows[0].keys()) if rows else [
        "family_base", "candidate_word", "review_status", "relation_count",
        "known_anchor_count", "anchor_statuses", "source_pos_values",
        "target_pos_values", "affix_types", "relation_directions",
        "source_name", "source_license", "source_url", "source_citation",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return {
        "family_group_count": len(group_counts),
        "candidate_family_memberships": len(rows),
        "candidate_memberships_by_family": {
            base: dict(sorted(counts.items()))
            for base, counts in sorted(group_counts.items())
        },
    }



def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True, help="MorphyNet six-column TSV")
    parser.add_argument("--vocabulary", type=Path, default=Path("vocabulary.json"))
    parser.add_argument("--families", type=Path, default=Path("word-families.json"))
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/morphynet-family-review-queue.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/morphynet-family-review-summary.json"))
    parser.add_argument("--index", type=Path, default=Path("dataset-audit/morphynet-unique-candidate-index.csv"))
    parser.add_argument("--group-index", type=Path, default=Path("dataset-audit/morphynet-curated-family-review-index.csv"))
    args = parser.parse_args()
    vocabulary_words = load_words(args.vocabulary)
    family_map = load_family_map(args.families)
    family_words = set(family_map)
    known = vocabulary_words | family_words
    counts = build_queue(args.source, known, family_words, family_map, args.output)
    index_summary = build_candidate_index(args.output, args.index)
    group_index_summary = build_family_group_index(args.index, args.group_index)
    summary = {
        "source": SOURCE_NAME,
        "source_license": SOURCE_LICENSE,
        "source_url": SOURCE_URL,
        "source_citation": SOURCE_CITATION,
        "known_anchor_words": len(known),
        "existing_vocabulary_words": len(vocabulary_words),
        "curated_family_words": len(family_words),
        "candidate_selection": "An endpoint is already in Boku vocabulary or curated families; the other endpoint is not yet in any curated family. Existing vocabulary entries are retained as family-link candidates, not mislabeled as new words.",
        "automatic_import": False,
        "production_files_modified": False,
        "counts": counts,
        "candidate_index": index_summary,
        "curated_family_group_index": group_index_summary,
        "limitations": [
            "Candidate rows are not verified family membership or spelling recommendations.",
            "Original POS labels and relation direction are retained; POS is not normalized.",
            "Inflectional forms are not imported from the inflection file.",
            "UniMorph derivations and Fixie are related provenance, not independent votes.",
            "CC BY-SA 3.0 attribution and share-alike obligations apply to adapted source data.",
            "Sense, register, frequency, and audience suitability require further review.",
        ],
    }
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({"summary": str(args.summary), "queue": str(args.output), "index": str(args.index), "group_index": str(args.group_index), "counts": counts, "candidate_index": index_summary, "curated_family_group_index": group_index_summary}, indent=2))


if __name__ == "__main__":
    main()
