#!/usr/bin/env python3
"""Aggregate-only comparison of Fixie and official MorphoSeg surface/role analyses."""
from __future__ import annotations
import csv, hashlib, json, os
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download
from morphoseg_audit_utils import source_row_number, review_pair_id

REPO = "Gwizdo/Boku-Datasets"
REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
api = HfApi(token=TOKEN)

def norm(value):
    return " ".join(str(value or "").strip().casefold().split())

def digest(value):
    if not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=False, sort_keys=True, default=str, separators=(",", ":"))
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def split_plus(value):
    return tuple(norm(x) for x in str(value or "").split("+") if norm(x))

def role_fixie(value):
    value = norm(value)
    return {"root": "root", "base": "root", "prefix": "prefix",
            "suffix": "suffix", "interfix": "interfix"}.get(value, "other")

def role_morphoseg(value):
    value = norm(value)
    if not value:
        return "missing"
    return {"base": "root", "root": "root", "prefix": "prefix",
            "suffix": "suffix", "interfix": "interfix"}.get(value, "other")

def add_source(target, source, row_no, row_hash):
    target[source]["row_locators"].append(f"row:{row_no}")
    target[source]["source_record_hashes"].append(row_hash)

with open("vocabulary.json", encoding="utf-8") as h:
    vocabulary = json.load(h)
with open("word-families.json", encoding="utf-8") as h:
    family_data = json.load(h)
TARGETS = {norm(x[0]) for x in vocabulary if isinstance(x, list) and x and norm(x[0])}
TARGETS |= {norm(word) for group in family_data.get("groups", [])
            for word in group.get("words", []) if norm(word)}

fixie_path = "English-Morpheme-Segmentation/English Morpheme Segmentation Dataset/fixie-morpheme-segmentations.csv"
fixie_local = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=fixie_path,
                              revision=REVISION, token=TOKEN)
fixie_by_word = defaultdict(list)
fixie_role_patterns = Counter()
fixie_structure_counts = Counter()
fixie_target_rows = 0
fixie_malformed = 0
fixie_surface_underlying_length_mismatch = 0
with open(fixie_local, encoding="utf-8", errors="replace", newline="") as handle:
    reader = csv.DictReader(handle)
    for row_no, row in enumerate(reader, 2):
        word = norm(row.get("word"))
        if word not in TARGETS:
            continue
        fixie_target_rows += 1
        surface = split_plus(row.get("segmentation"))
        underlying = split_plus(row.get("morphemes"))
        raw_roles = tuple(norm(x) for x in str(row.get("structure") or "").split("+") if norm(x))
        roles = tuple(role_fixie(x) for x in raw_roles)
        row_hash = digest(row)
        if not surface or len(surface) != len(roles):
            fixie_malformed += 1
        if underlying and len(underlying) != len(surface):
            fixie_surface_underlying_length_mismatch += 1
        fixie_role_patterns["+".join(roles)] += 1
        fixie_structure_counts["+".join(roles)] += 1
        fixie_by_word[word].append({
            "row": row_no, "hash": row_hash, "surface": surface,
            "underlying": underlying, "roles": roles, "raw_roles": raw_roles
        })

morpho_paths = {
    "train": "MorphoSeg-English/MorphoSeg English/train-00000-of-00001.parquet",
    "validation": "MorphoSeg-English/MorphoSeg English/validation-00000-of-00001.parquet",
    "test": "MorphoSeg-English/MorphoSeg English/test-00000-of-00001.parquet"
}
morpho_by_word = defaultdict(list)
morpho_role_patterns = Counter()
morpho_role_counts = Counter()
morpho_raw_role_counts = Counter()
morpho_target_rows = 0
morpho_rows_without_role_array = 0
morpho_rows_with_missing_role_labels = 0
morpho_missing_role_cells = 0
morpho_role_length_mismatch = 0
morpho_segment_length_distribution = Counter()
morpho_files = {}
for split, path in morpho_paths.items():
    local = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                            revision=REVISION, token=TOKEN)
    pf = pq.ParquetFile(local)
    morpho_files[split] = {"path": path, "rows": pf.metadata.num_rows}
    row_offset = 0
    for batch in pf.iter_batches(batch_size=5000, columns=[
        "word", "segments", "segment_pos", "original_segments", "source", "subcategory"
    ]):
        data = batch.to_pydict()
        for i in range(batch.num_rows):
            word = norm(data["word"][i])
            if word not in TARGETS:
                continue
            morpho_target_rows += 1
            segments = tuple(norm(x) for x in (data["segments"][i] or []) if norm(x))
            raw_roles = data["segment_pos"][i] or []
            roles = tuple(role_morphoseg(x) for x in raw_roles)
            for raw_role in raw_roles:
                morpho_raw_role_counts[norm(raw_role) or "[blank]"] += 1
            if not raw_roles:
                morpho_rows_without_role_array += 1
            missing_cells = sum(role == "missing" for role in roles)
            if missing_cells:
                morpho_rows_with_missing_role_labels += 1
                morpho_missing_role_cells += missing_cells
            if len(roles) != len(segments):
                morpho_role_length_mismatch += 1
            morpho_role_patterns["+".join(roles) if roles else "[missing]"] += 1
            morpho_segment_length_distribution[str(len(segments))] += 1
            for role in roles:
                morpho_role_counts[role] += 1
            raw_record = {
                "word": data["word"][i], "segments": data["segments"][i],
                "segment_pos": data["segment_pos"][i],
                "original_segments": data["original_segments"][i],
                "source": data["source"][i], "subcategory": data["subcategory"][i]
            }
            morpho_by_word[word].append({
                "split": split, "row": source_row_number(row_offset, i), "hash": digest(raw_record),
                "segments": segments, "roles": roles, "raw_roles": list(raw_roles)
            })
        row_offset += batch.num_rows

fixie_words = set(fixie_by_word)
morpho_words = set(morpho_by_word)
shared_words = fixie_words & morpho_words
fixie_only_words = fixie_words - morpho_words
morpho_only_words = morpho_words - fixie_words
exact_words = set()
different_words = set()
exact_surface_pairs = 0
role_agreement_pairs = 0
role_conflict_pairs = 0
role_unresolved_pairs = 0
role_conflict_counts = Counter()
role_review_pairs = []
queue_by_word = {}

def queue_word(word, reason):
    item = queue_by_word.setdefault(word, {
        "pair_hash": digest(word), "reason_codes": set(),
        "sources": {
            "fixie": {"row_locators": [], "source_record_hashes": []},
            "morphoseg": {"row_locators": [], "source_record_hashes": []}
        }, "status": "needs_review"
    })
    item["reason_codes"].add(reason)
    for row in fixie_by_word.get(word, []):
        add_source(item["sources"], "fixie", row["row"], row["hash"])
    for row in morpho_by_word.get(word, []):
        add_source(item["sources"], "morphoseg", f"{row['split']}:row:{row['row']}", row["hash"])

morpho_multiplicity = Counter(len(rows) for rows in morpho_by_word.values())
fixie_multiplicity = Counter(len(rows) for rows in fixie_by_word.values())
for word, rows in fixie_by_word.items():
    if len(rows) > 1:
        queue_word(word, "multiple_fixie_analyses_for_target_word")
for word, rows in morpho_by_word.items():
    if len(rows) > 1:
        queue_word(word, "multiple_morphoseg_analyses_for_target_word")
    if any(len(row["roles"]) != len(row["segments"]) for row in rows):
        queue_word(word, "morphoseg_segment_pos_length_mismatch")
    if any("missing" in row["roles"] for row in rows):
        queue_word(word, "morphoseg_missing_segment_pos_label")

for word in shared_words:
    fixie_rows = fixie_by_word[word]
    morpho_rows = morpho_by_word[word]
    if len(fixie_rows) > 1:
        queue_word(word, "multiple_fixie_analyses_for_target_word")
    if len(morpho_rows) > 1:
        queue_word(word, "multiple_morphoseg_analyses_for_target_word")
    matched_pairs = 0
    for frow in fixie_rows:
        for mrow in morpho_rows:
            if frow["surface"] != mrow["segments"]:
                continue
            matched_pairs += 1
            exact_surface_pairs += 1
            exact_words.add(word)
            if (not frow["roles"] or len(frow["roles"]) != len(frow["surface"])
                    or len(mrow["roles"]) != len(mrow["segments"])
                    or "missing" in mrow["roles"]):
                role_unresolved_pairs += 1
                queue_word(word, "role_alignment_unresolved_on_exact_surface_match")
                role_review_pairs.append({
                    "pair_id": review_pair_id(REVISION, word, frow["row"], frow["hash"], mrow["split"], mrow["row"], mrow["hash"]),
                    "word": word,
                    "reason_code": "role_alignment_unresolved_on_exact_surface_match",
                    "fixie": {"row": frow["row"], "surface_segments": list(frow["surface"]),
                              "underlying_morphemes": list(frow["underlying"]), "roles": list(frow["roles"]),
                              "source_record_sha256": frow["hash"]},
                    "morphoseg": {"split": mrow["split"], "row": mrow["row"],
                                  "segments": list(mrow["segments"]), "roles": list(mrow["roles"]),
                                  "source_record_sha256": mrow["hash"]}
                })
                continue
            mismatches = [(a, b) for a, b in zip(frow["roles"], mrow["roles"]) if a != b]
            if mismatches:
                role_conflict_pairs += 1
                for a, b in mismatches:
                    role_conflict_counts[f"{a}->{b}"] += 1
                queue_word(word, "role_conflict_on_exact_surface_segmentation")
                role_review_pairs.append({
                    "pair_id": review_pair_id(REVISION, word, frow["row"], frow["hash"], mrow["split"], mrow["row"], mrow["hash"]),
                    "word": word,
                    "reason_code": "role_conflict_on_exact_surface_segmentation",
                    "conflicting_positions": [
                        {"index_zero_based": index, "fixie_role": left, "morphoseg_role": right}
                        for index, (left, right) in enumerate(zip(frow["roles"], mrow["roles"]))
                        if left != right
                    ],
                    "fixie": {"row": frow["row"], "surface_segments": list(frow["surface"]),
                              "underlying_morphemes": list(frow["underlying"]), "roles": list(frow["roles"]),
                              "source_record_sha256": frow["hash"]},
                    "morphoseg": {"split": mrow["split"], "row": mrow["row"],
                                  "segments": list(mrow["segments"]), "roles": list(mrow["roles"]),
                                  "source_record_sha256": mrow["hash"]}
                })
            else:
                role_agreement_pairs += 1
    if not matched_pairs:
        different_words.add(word)
        queue_word(word, "different_surface_segmentation_for_shared_target_word")

if len({item["pair_id"] for item in role_review_pairs}) != len(role_review_pairs):
    raise SystemExit("Private role-review packet contains duplicate source-pair identifiers.")

review_items = []
review_queue_reason_counts = Counter()
review_queue_reason_count_distribution = Counter()
review_priority_counts = Counter()
review_priority_by_word = {}
review_priority_reason_counts = {
    "P1_integrity_or_role_label_problem": Counter(),
    "P2_role_conflict_or_unresolved_alignment": Counter(),
    "P3_multiple_analyses": Counter(),
    "P4_surface_segmentation_disagreement": Counter(),
}
for word, item in sorted(queue_by_word.items()):
    reasons = item["reason_codes"]
    review_queue_reason_count_distribution[str(len(reasons))] += 1
    for reason in reasons:
        review_queue_reason_counts[reason] += 1

    # Mutually exclusive triage tier per word; retain all underlying reason codes.
    if {"morphoseg_segment_pos_length_mismatch", "morphoseg_missing_segment_pos_label"} & reasons:
        priority = "P1_integrity_or_role_label_problem"
    elif {"role_conflict_on_exact_surface_segmentation",
          "role_alignment_unresolved_on_exact_surface_match"} & reasons:
        priority = "P2_role_conflict_or_unresolved_alignment"
    elif {"multiple_fixie_analyses_for_target_word",
            "multiple_morphoseg_analyses_for_target_word"} & reasons:
        priority = "P3_multiple_analyses"
    else:
        priority = "P4_surface_segmentation_disagreement"
    review_priority_counts[priority] += 1
    review_priority_by_word[word] = priority
    for reason in reasons:
        review_priority_reason_counts[priority][reason] += 1

    for source in item["sources"].values():
        source["row_locators"] = sorted(set(source["row_locators"]))
        source["source_record_hashes"] = sorted(set(source["source_record_hashes"]))
    review_items.append({
        "pair_hash": item["pair_hash"],
        "reason_codes": sorted(item["reason_codes"]),
        "sources": item["sources"], "status": item["status"]
    })

report = {
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "source_revision": REVISION, "target_word_count": len(TARGETS),
    "fixie_row_locator_scheme": "physical_csv_line_number_including_header",
    "morphoseg_row_locator_scheme": "one_based_global_parquet_row_number_per_split",
    "fixie": {
        "path": fixie_path, "target_rows": fixie_target_rows,
        "unique_target_words": len(fixie_words), "malformed_or_unaligned_rows": fixie_malformed,
        "surface_underlying_token_count_mismatch_rows": fixie_surface_underlying_length_mismatch,
        "words_with_multiple_rows": sum(count for multiplicity, count in fixie_multiplicity.items() if multiplicity > 1),
        "max_rows_per_word": max(fixie_multiplicity, default=0),
        "row_multiplicity_distribution": {str(k): v for k, v in sorted(fixie_multiplicity.items())},
        "role_pattern_counts": dict(fixie_role_patterns.most_common())
    },
    "morphoseg": {
        "official_splits": morpho_files, "target_rows": morpho_target_rows,
        "unique_target_words": len(morpho_words), "rows_without_segment_pos_array": morpho_rows_without_role_array,
        "rows_with_missing_segment_pos_labels": morpho_rows_with_missing_role_labels,
        "missing_segment_pos_label_count": morpho_missing_role_cells,
        "segment_pos_length_mismatch_rows": morpho_role_length_mismatch,
        "words_with_multiple_rows": sum(count for multiplicity, count in morpho_multiplicity.items() if multiplicity > 1),
        "max_rows_per_word": max(morpho_multiplicity, default=0),
        "row_multiplicity_distribution": {str(k): v for k, v in sorted(morpho_multiplicity.items())},
        "role_label_counts": dict(morpho_role_counts),
        "raw_segment_pos_label_counts": dict(morpho_raw_role_counts),
        "role_pattern_counts": dict(morpho_role_patterns.most_common()),
        "segment_count_distribution": dict(sorted(morpho_segment_length_distribution.items(), key=lambda x: int(x[0])))
    },
    "comparison": {
        "shared_target_words": len(shared_words),
        "fixie_only_target_words": len(fixie_only_words),
        "morphoseg_only_target_words": len(morpho_only_words),
        "shared_words_with_exact_surface_segmentation": len(exact_words),
        "shared_words_without_exact_surface_segmentation": len(different_words),
        "exact_surface_segmentation_pairs": exact_surface_pairs,
        "role_agreement_pairs": role_agreement_pairs,
        "role_conflict_pairs": role_conflict_pairs,
        "role_unresolved_pairs": role_unresolved_pairs,
        "role_conflict_position_counts": dict(role_conflict_counts),
        "lineage_note": "Fixie derives from MorphyNet; MorphyNet and MorphoSeg both have Wiktionary lineage. Agreement is useful for reconciliation but must not be counted as fully independent corroboration."
    },
    "review_queue_items": len(review_items),
    "review_queue_reason_counts": dict(sorted(review_queue_reason_counts.items())),
    "review_queue_items_by_number_of_reasons": dict(sorted(review_queue_reason_count_distribution.items(), key=lambda item: int(item[0]))),
    "review_priority_counts_exclusive": dict(sorted(review_priority_counts.items())),
    "review_priority_reason_counts": {
        priority: dict(sorted(counts.items()))
        for priority, counts in sorted(review_priority_reason_counts.items())
    },
    "review_priority_policy": {
        "P1_integrity_or_role_label_problem": "Missing role labels or segment/role length mismatch; review source integrity first.",
        "P2_role_conflict_or_unresolved_alignment": "Exact surface segmentation exists but roles conflict or cannot be aligned.",
        "P3_multiple_analyses": "More than one source analysis exists for a target word.",
        "P4_surface_segmentation_disagreement": "No exact surface segmentation match and no higher-priority issue applies.",
        "assignment": "One mutually exclusive highest-priority tier per target word; all reason codes remain recorded separately."
    },
    "raw_lexical_forms_or_segmentations_exported": False,
    "automatic_role_resolution": False
}
out = Path("morphoseg-fixie-role-audit")
out.mkdir(exist_ok=True)
(out / "role-audit.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
(out / "role-review-queue.json").write_text(json.dumps({
    "source_revision": REVISION, "items": review_items,
    "note": "Resolve source locators against the private HF files. No lexical forms or segmentation strings are included."
}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
private_out = Path("morphoseg-fixie-private-review")
private_out.mkdir(exist_ok=True)
private_packet = {
    "source_revision": REVISION,
    "attribution": [
        {"source": "Fixie English Morpheme Segmentation Lexicon", "license": "CC BY-SA 3.0",
         "doi": "10.5281/zenodo.24264741", "lineage_note": "Derived from MorphyNet."},
        {"source": "MorphoSeg English", "license": "CC BY-SA 3.0",
         "doi": "10.5281/zenodo.5172856", "lineage_note": "Wiktionary-derived; not independent of MorphyNet/Fixie lineage."}
    ],
    "decision_status": "needs_human_review",
    "automatic_role_resolution": False,
    "items": role_review_pairs
}
(private_out / "role-review.json").write_text(
    json.dumps(private_packet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# P2 contains only words whose highest-priority tier is role conflict/unresolved alignment.
p2_role_pairs = [
    pair for pair in role_review_pairs
    if review_priority_by_word.get(pair["word"]) == "P2_role_conflict_or_unresolved_alignment"
]
p2_packet = {
    "source_revision": REVISION,
    "priority": "P2_role_conflict_or_unresolved_alignment",
    "decision_status": "needs_human_review",
    "automatic_role_resolution": False,
    "items": p2_role_pairs,
    "note": "Only exact-surface pairs belonging to P2 words are included. P1 integrity cases are handled in integrity-review.json; multiple-analysis and segmentation disagreements remain separate."
}
(private_out / "priority-2-review.json").write_text(
    json.dumps(p2_packet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# P3 preserves every source analysis for words with multiple MorphoSeg/Fixie rows.
p3_multiple_analysis_items = []
for word, item in sorted(queue_by_word.items()):
    if review_priority_by_word.get(word) != "P3_multiple_analyses":
        continue
    source_rows = {
        "fixie": [
            {"row": row["row"], "surface_segments": list(row["surface"]),
             "underlying_morphemes": list(row["underlying"]),
             "raw_role_labels": list(row["raw_roles"]), "normalized_roles": list(row["roles"]),
             "source_record_sha256": row["hash"]}
            for row in fixie_by_word.get(word, [])
        ],
        "morphoseg": [
            {"split": row["split"], "row": row["row"], "segments": list(row["segments"]),
             "raw_role_labels": list(row["raw_roles"]), "normalized_roles": list(row["roles"]),
             "source_record_sha256": row["hash"]}
            for row in morpho_by_word.get(word, [])
        ]
    }
    item_id = digest({
        "source_revision": REVISION, "word": word,
        "fixie_hashes": [row["source_record_sha256"] for row in source_rows["fixie"]],
        "morphoseg_hashes": [
            {"split": row["split"], "hash": row["source_record_sha256"]}
            for row in source_rows["morphoseg"]
        ]
    })
    p3_multiple_analysis_items.append({
        "item_id": item_id, "word": word,
        "reason_codes": sorted(item["reason_codes"]),
        "review_status": "needs_human_review",
        "analysis_count": len(source_rows["morphoseg"]) + len(source_rows["fixie"]),
        "sources": source_rows
    })
p3_packet = {
    "source_revision": REVISION,
    "priority": "P3_multiple_analyses",
    "decision_status": "needs_human_review",
    "automatic_analysis_selection": False,
    "items": p3_multiple_analysis_items,
    "note": "Every source analysis is preserved with split, row locator, role labels, and record hash. No preferred analysis is selected automatically."
}
(private_out / "priority-3-review.json").write_text(
    json.dumps(p3_packet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# P4 preserves both source segmentations for shared words without an exact surface match.
p4_surface_disagreement_items = []
for word, item in sorted(queue_by_word.items()):
    if review_priority_by_word.get(word) != "P4_surface_segmentation_disagreement":
        continue
    source_rows = {
        "fixie": [
            {"row": row["row"], "surface_segments": list(row["surface"]),
             "underlying_morphemes": list(row["underlying"]),
             "raw_role_labels": list(row["raw_roles"]), "normalized_roles": list(row["roles"]),
             "source_record_sha256": row["hash"]}
            for row in fixie_by_word.get(word, [])
        ],
        "morphoseg": [
            {"split": row["split"], "row": row["row"], "segments": list(row["segments"]),
             "raw_role_labels": list(row["raw_roles"]), "normalized_roles": list(row["roles"]),
             "source_record_sha256": row["hash"]}
            for row in morpho_by_word.get(word, [])
        ]
    }
    item_id = digest({
        "source_revision": REVISION, "word": word,
        "fixie_hashes": [row["source_record_sha256"] for row in source_rows["fixie"]],
        "morphoseg_hashes": [
            {"split": row["split"], "hash": row["source_record_sha256"]}
            for row in source_rows["morphoseg"]
        ]
    })
    p4_surface_disagreement_items.append({
        "item_id": item_id, "word": word,
        "reason_codes": sorted(item["reason_codes"]),
        "review_status": "needs_human_review",
        "sources": source_rows
    })
p4_packet = {
    "source_revision": REVISION,
    "priority": "P4_surface_segmentation_disagreement",
    "decision_status": "needs_human_review",
    "automatic_segmentation_selection": False,
    "items": p4_surface_disagreement_items,
    "note": "Both source analyses are retained. Different surface segmentation is not itself proof that either source is incorrect; no segmentation is selected automatically."
}
(private_out / "priority-4-review.json").write_text(
    json.dumps(p4_packet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# P1 integrity review includes the private source-bearing records for each affected word.
# This is separate from exact-surface role-pair review and is never uploaded publicly.
p1_integrity_items = []
for word, item in sorted(queue_by_word.items()):
    reasons = item["reason_codes"]
    if not ({"morphoseg_segment_pos_length_mismatch",
             "morphoseg_missing_segment_pos_label"} & reasons):
        continue
    source_rows = {
        "fixie": [
            {"row": row["row"], "surface_segments": list(row["surface"]),
             "underlying_morphemes": list(row["underlying"]),
             "raw_role_labels": list(row["raw_roles"]), "normalized_roles": list(row["roles"]),
             "source_record_sha256": row["hash"]}
            for row in fixie_by_word.get(word, [])
        ],
        "morphoseg": [
            {"split": row["split"], "row": row["row"], "segments": list(row["segments"]),
             "raw_role_labels": list(row["raw_roles"]), "normalized_roles": list(row["roles"]),
             "segment_count": len(row["segments"]), "role_label_count": len(row["roles"]),
             "source_record_sha256": row["hash"]}
            for row in morpho_by_word.get(word, [])
        ]
    }
    item_id = digest({
        "source_revision": REVISION, "word": word,
        "fixie_hashes": [row["source_record_sha256"] for row in source_rows["fixie"]],
        "morphoseg_hashes": [
            {"split": row["split"], "hash": row["source_record_sha256"]}
            for row in source_rows["morphoseg"]
        ]
    })
    p1_integrity_items.append({
        "item_id": item_id, "word": word,
        "reason_codes": sorted(reasons),
        "review_status": "needs_human_review",
        "sources": source_rows
    })
integrity_packet = {
    "source_revision": REVISION,
    "priority": "P1_integrity_or_role_label_problem",
    "decision_status": "needs_human_review",
    "automatic_repair": False,
    "items": p1_integrity_items,
    "note": "Private source-bearing integrity packet. Raw labels and segmentation rows are included only for human inspection; no corrections are prefilled."
}
(private_out / "integrity-review.json").write_text(
    json.dumps(integrity_packet, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
# Blank decision templates are generated from stable IDs only; no lexical data or decisions are prefilled.
template_dir = private_out / "decision-templates"
template_dir.mkdir(exist_ok=True)
template_packets = [
    ("P1", p1_integrity_items, "item_id"),
    ("P2", p2_role_pairs, "pair_id"),
    ("P3", p3_multiple_analysis_items, "item_id"),
    ("P4", p4_surface_disagreement_items, "item_id"),
]
for prefix, items, id_field in template_packets:
    template_rows = []
    for item in items:
        template_rows.append({
            "review_item_id": item[id_field],
            "priority": next(key for key in review_priority_counts if key.startswith(prefix + "_")),
            "review_decision": "",
            "reviewed_by": "",
            "reviewed_at_utc": "",
            "decision_evidence": "",
            "reviewer_notes": "",
            "selected_source_record_hashes": [],
            "evidence_refs": []
        })
    (template_dir / f"{prefix}-decisions-template.jsonl").write_text(
        "".join(json.dumps(row, ensure_ascii=False) + "\\n" for row in template_rows),
        encoding="utf-8"
    )

(private_out / "README.md").write_text(
    "# Private Fixie and MorphoSeg role-review packet\n\n"
    "This packet contains source lexical forms and segmentation analyses for human review only. "
    "Keep it in the private Boku dataset repository; never publish it as a public GitHub artifact.\n\n"
    "The priority-4-review.json file preserves both sources for P4 surface-segmentation disagreements; neither source is presumed correct.\n\n"
    "The priority-3-review.json file preserves all source analyses for words assigned to P3; no analysis is selected automatically.\n\n"
    "The priority-2-review.json file contains only exact-surface role conflicts and unresolved alignments assigned to P2 words.\n\n"
    "The separate integrity-review.json file contains the P1 source-bearing queue, including raw source role labels, segment arrays, source locators, record hashes, and stable item identifiers for words with missing role labels or segment/role length mismatches. Review these rows without pre-approving or repairing them.\n\n"
    "Fixie row locators are physical CSV line numbers (header is line 1; first data row is line 2). "
    "MorphoSeg row locators are one-based Parquet data-row numbers within each split.\n\n"
    "Attribution and licence notices are included in role-review.json. Fixie derives from MorphyNet; "
    "MorphoSeg and MorphyNet have Wiktionary lineage, so agreement is not independent corroboration. "
    "No role decisions are prefilled and no automatic role resolution is authorized.\n\n"
    "Blank decision templates are in decision-templates/P1-decisions-template.jsonl through P4-decisions-template.jsonl. "
    "Copy a template to a private decisions directory and fill only decisions that have actually been reviewed. "
    "Use morphoseg_fixie_human_decision_schema.json for the four-tier record format. Each record uses review_item_id "
    "(the pair_id for P2), priority, review_decision, reviewed_by (pseudonymous), "
    "and reviewed_at_utc (UTC Z timestamp). Source selections must cite source_record_sha256 values present in the item. "
    "Accepted/rejected decisions need decision_evidence; ambiguous/deferred decisions need reviewer_notes. "
    "Validate with python research/datasets/validate_morphoseg_fixie_human_decisions.py --packet-dir PRIVATE_PACKET "
    "--decisions-dir PRIVATE_DECISIONS --summary aggregate-summary.json. The validator permits partial decisions, "
    "rejects duplicate/unknown IDs and mismatched source hashes, and emits aggregate counts only. Keep packet and "
    "decisions private; publish only the aggregate summary.\n",
    encoding="utf-8")
lines = [
    "# Fixie and MorphoSeg role reconciliation audit", "",
    f"- Source revision: {REVISION}",
    f"- Boku target words: {len(TARGETS):,}",
    f"- Fixie target words: {len(fixie_words):,}",
    f"- MorphoSeg target words: {len(morpho_words):,}",
    f"- Shared target words: {len(shared_words):,}",
    f"- Shared words with exact surface segmentation: {len(exact_words):,}",
    f"- Shared words with different surface segmentation: {len(different_words):,}",
    f"- Exact surface segmentation pairs: {exact_surface_pairs:,}",
    f"- Role agreement/conflict/unresolved pairs: {role_agreement_pairs:,}/{role_conflict_pairs:,}/{role_unresolved_pairs:,}",
    f"- Locator/hash-only review queue items: {len(review_items):,}",
    "- Raw lexical forms and segmentation strings exported: no",
    "- Automatic role resolution: no", "",
    "## Role conflict counts", ""
]
for role_pair, count in sorted(role_conflict_counts.items()):
    lines.append(f"- {role_pair}: {count:,}")
lines += ["", report["comparison"]["lineage_note"]]
(out / "role-audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(json.dumps({
    "target_words": len(TARGETS), "fixie_target_words": len(fixie_words),
    "morphoseg_target_words": len(morpho_words), "shared_target_words": len(shared_words),
    "exact_surface_words": len(exact_words), "role_conflicts": role_conflict_pairs,
    "review_queue_items": len(review_items), "p1_integrity_review_items": len(p1_integrity_items), "p2_role_review_pairs": len(p2_role_pairs), "p2_role_review_words": len({item["word"] for item in p2_role_pairs}), "p3_multiple_analysis_words": len(p3_multiple_analysis_items), "p4_surface_disagreement_words": len(p4_surface_disagreement_items), "raw_lexical_forms_or_segmentations_exported": False
}, indent=2))
