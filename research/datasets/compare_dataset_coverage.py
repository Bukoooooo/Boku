#!/usr/bin/env python3
"""Measure cross-dataset and Boku vocabulary/family coverage; emit counts only."""
from __future__ import annotations
import csv, json, os, re
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from morphoseg_split_policy import CURRENT_SPLITS, HISTORICAL_SPLITS
from dataset_comparison import compare_annotated_splits, compare_relation_sets, pairwise_set_overlaps, wordnet_entry_paths
import pyarrow.parquet as pq
from huggingface_hub import hf_hub_download

REPO = "Gwizdo/Boku-Datasets"
# Use the exact immutable snapshot inspected by audit_private_datasets.py.
AUDIT_PATH = Path("dataset-audit/audit.json")
LICENSE_REGISTER_PATH = Path("research/datasets/source_license_register.json")
if not AUDIT_PATH.is_file():
    raise SystemExit("dataset-audit/audit.json is missing; run audit_private_datasets.py first.")
if not LICENSE_REGISTER_PATH.is_file():
    raise SystemExit("The upstream source/license register is missing.")
with AUDIT_PATH.open(encoding="utf-8") as audit_handle:
    audit_metadata = json.load(audit_handle)
with LICENSE_REGISTER_PATH.open(encoding="utf-8") as license_handle:
    license_metadata = json.load(license_handle)
if license_metadata.get("schema_version") != 1:
    raise SystemExit("The upstream source/license register has an unsupported schema.")
license_summary = {
    name: {
        "license": item.get("license", item.get("data_license")),
        "integration_status": item.get("integration_status"),
        "redundancy_warning": item.get("redundancy_warning"),
        "mirror_limitation": item.get("mirror_limitation"),
    }
    for name, item in sorted(license_metadata.get("datasets", {}).items())
}
if audit_metadata.get("repository") != REPO:
    raise SystemExit("The structural audit belongs to a different Hugging Face repository.")
REVISION = audit_metadata.get("revision")
if not REVISION:
    raise SystemExit("The structural audit does not record a source revision.")
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
OUT = Path("dataset-audit")
OUT.mkdir(exist_ok=True)

def getfile(path):
    return hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path, revision=REVISION, token=TOKEN)

def norm(value):
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value).strip().lower())

def read_parquet(path, columns):
    return pq.read_table(getfile(path), columns=columns)

def read_json(path):
    with open(getfile(path), encoding="utf-8") as h:
        return json.load(h)

sets = defaultdict(set)
relations = defaultdict(set)
cluster_counts = {}

# Boku baseline is read from the checked-out research branch, never modified.
with open("vocabulary.json", encoding="utf-8") as h:
    vocabulary = json.load(h)
boku_words = {norm(row[0]) for row in vocabulary if isinstance(row, list) and row}
with open("word-families.json", encoding="utf-8") as h:
    family_data = json.load(h)
family_groups = family_data.get("groups", [])
family_words = {norm(w) for g in family_groups for w in g.get("words", []) if norm(w)}

# CatVar: clusters are explicit word+POS variants; retain cluster membership separately.
for path, label in [
    ("CatVar/catvar-master/catvar21.signed", "catvar"),
    ("CatVar/catvar-master/catvar2.prep.signed", "catvar_prep_verb"),
]:
    clusters = []
    with open(getfile(path), encoding="utf-8", errors="replace") as h:
        for line in h:
            tokens = [t.strip() for t in line.strip().split("#") if t.strip()]
            members = []
            for token in tokens:
                if "_" in token and "%" in token:
                    word, tail = token.rsplit("_", 1)
                    if "%" in tail:
                        word = norm(word)
                        if word:
                            members.append(word)
                            sets[label].add(word)
            if members:
                clusters.append(sorted(set(members)))
                if len(members) > 1:
                    for a, b in combinations(sorted(set(members)), 2):
                        relations[label].add((a, b))
    cluster_counts[label] = {"clusters": len(clusters), "multi_member_clusters": sum(len(x)>1 for x in clusters)}

# Fixie: word-level pedagogical segmentation; its derivational lineage overlaps MorphyNet.
fixie_path = "English-Morpheme-Segmentation/English Morpheme Segmentation Dataset/fixie-morpheme-segmentations.csv"
with open(getfile(fixie_path), encoding="utf-8", newline="") as h:
    for row in csv.DictReader(h):
        w = norm(row.get("word"))
        if w:
            sets["fixie"].add(w)

# Linguabase: vocabulary and broad word-family relatives are distinct concepts.
for tier in ("core", "full"):
    path = f"Linguabase/vocabulary/vocabulary.{tier}.parquet"
    table = read_parquet(path, ["word"])
    sets[f"linguabase_vocabulary_{tier}"].update(norm(x) for x in table.column("word").to_pylist() if norm(x))
path = "Linguabase/word_families/word_families.full.parquet"
table = read_parquet(path, ["word", "relatives"])
for word, relatives in zip(table.column("word").to_pylist(), table.column("relatives").to_pylist()):
    w = norm(word)
    if w:
        sets["linguabase_family"].add(w)
    for rel in relatives or []:
        v = norm(rel)
        if w and v:
            sets["linguabase_family"].add(v)

# MorphoSeg: use the tested policy to keep current splits and historical val separate.
morphoseg_root = "MorphoSeg-English/MorphoSeg English/"
morphoseg_split_sets = {}
morphoseg_split_annotations = {}
for split in (*CURRENT_SPLITS, *HISTORICAL_SPLITS):
    path = morphoseg_root + split
    table = read_parquet(path, ["word", "segments"])
    annotations = defaultdict(set)
    for word, segments in zip(table.column("word").to_pylist(), table.column("segments").to_pylist()):
        w = norm(word)
        if w:
            normalized_segments = tuple(norm(x) for x in (segments or []) if norm(x))
            annotations[w].add(normalized_segments)
    morphoseg_split_annotations[split] = dict(annotations)
    split_words = set(annotations)
    morphoseg_split_sets[split] = split_words
    if split in CURRENT_SPLITS:
        sets["morphoseg_current"].update(split_words)
    else:
        sets["morphoseg_historical_val"].update(split_words)

morphoseg_split_overlaps = pairwise_set_overlaps(morphoseg_split_sets)
morphoseg_split_annotation_overlaps = [
    compare_annotated_splits(left_name, morphoseg_split_annotations[left_name],
                             right_name, morphoseg_split_annotations[right_name])
    for left_name, right_name in combinations(sorted(morphoseg_split_annotations), 2)
]
historical_val_name = HISTORICAL_SPLITS[0]
current_train_name = CURRENT_SPLITS[0]
historical_train_overlap = len(
    morphoseg_split_sets.get(historical_val_name, set())
    & morphoseg_split_sets.get(current_train_name, set())
)
historical_train_annotation = compare_annotated_splits(
    historical_val_name, morphoseg_split_annotations[historical_val_name],
    current_train_name, morphoseg_split_annotations[current_train_name],
)
morphoseg_split_integrity = {
    "canonical_splits": list(CURRENT_SPLITS),
    "historical_split": historical_val_name,
    "historical_val_train_shared_unique_words": historical_train_overlap,
    "historical_val_train_annotation_comparison": historical_train_annotation,
    "warning": (
        "Historical val is not interchangeable with the current validation split. "
        "Keep it in its own bucket; its word overlap with current train is measured "
        "separately and must not be used as a clean holdout."
    ),
}

# MorphyNet: headerless base/derived/POS/affix/type rows.
path = "MorphyNet/MorphyNet/eng.derivational.v1.tsv"
with open(getfile(path), encoding="utf-8", errors="replace", newline="") as h:
    for row in csv.reader(h, delimiter="\t"):
        if len(row) >= 2:
            a, b = norm(row[0]), norm(row[1])
            if a and b:
                sets["morphynet"].update((a, b))
                relations["morphynet"].add((a, b))

# Open English WordNet: use the exact entries-* files recorded by the
# immutable structural audit. Do not guess shard names or silently suppress
# missing/corrupt files, which would make coverage look smaller than it is.
audited_wordnet_entry_paths = wordnet_entry_paths(audit_metadata)
if not audited_wordnet_entry_paths:
    raise SystemExit(
        "The structural audit lists no Open English WordNet entries-* JSON files; "
        "refusing to report a misleading zero-coverage result."
    )
for path in audited_wordnet_entry_paths:
    obj = read_json(path)
    if not isinstance(obj, dict):
        raise SystemExit(f"Expected an entries-* JSON object in {path}.")
    sets["open_english_wordnet"].update(norm(x) for x in obj if norm(x))

# UniMorph: eng (lemma, form, feature bundle), derivations and segmentation exports.
path = "UniMorph/eng-master/eng"
with open(getfile(path), encoding="utf-8", errors="replace", newline="") as h:
    for row in csv.reader(h, delimiter="\t"):
        if len(row) >= 2:
            a, b = norm(row[0]), norm(row[1])
            if a and b:
                sets["unimorph_inflection"].update((a, b))
                relations["unimorph_inflection"].add((a, b))
path = "UniMorph/eng-master/eng.derivations.tsv"
with open(getfile(path), encoding="utf-8", errors="replace", newline="") as h:
    reader = csv.reader(h, delimiter="\t")
    first = next(reader, None)
    if first != ["sense", "nonsense", "N:N", "non-"]:
        import itertools
        reader = itertools.chain([first], reader) if first else reader
    for row in reader:
        if len(row) >= 2:
            a, b = norm(row[0]), norm(row[1])
            if a and b:
                sets["unimorph_derivation"].update((a, b))
                relations["unimorph_derivation"].add((a, b))
path = "UniMorph/eng-master/eng.segmentations"
with open(getfile(path), encoding="utf-8", errors="replace", newline="") as h:
    for row in csv.reader(h, delimiter="\t"):
        if len(row) >= 2:
            sets["unimorph_segmentation"].update(norm(x) for x in row[:2] if norm(x))

# Etymology-DB in the private repo currently has only a language-code lookup table,
# not the actual etymology.csv.gz / etymology.parquet relation dataset.
source_sets = {k: v for k, v in sets.items()}
coverage = {}
for name, words in sorted(source_sets.items()):
    overlap = words & boku_words
    family_overlap = words & family_words
    coverage[name] = {
        "unique_words": len(words),
        "boku_vocabulary_overlap": len(overlap),
        "boku_vocabulary_coverage_pct": round(100 * len(overlap) / len(boku_words), 2) if boku_words else 0,
        "curated_family_word_overlap": len(family_overlap),
        "curated_family_coverage_pct": round(100 * len(family_overlap) / len(family_words), 2) if family_words else 0,
    }

pairwise = []
for a, b in combinations(sorted(source_sets), 2):
    left, right = source_sets[a], source_sets[b]
    inter = len(left & right)
    union = len(left | right)
    pairwise.append({"dataset_a": a, "dataset_b": b, "intersection": inter,
                     "jaccard_pct": round(100 * inter / union, 2) if union else 0})
pairwise.sort(key=lambda x: (-x["intersection"], x["dataset_a"], x["dataset_b"]))

relation_pairs = {}
for name, pairs in relations.items():
    relation_pairs[name] = len(pairs)
relation_comparison = compare_relation_sets(
    relations.get("morphynet", set()),
    relations.get("unimorph_derivation", set()),
)
relation_comparison["dataset_pair"] = "MorphyNet vs UniMorph English derivations"
if (relation_comparison["right_only_directed_pairs"] == 0
        and relation_comparison["shared_directed_pairs"] == relation_comparison["right_unique_directed_pairs"]):
    relation_comparison["lineage_warning"] = (
        f"Every UniMorph directed pair is present in MorphyNet; MorphyNet has "
        f"{relation_comparison['left_only_directed_pairs']:,} additional unique directed "
        "pair(s). Treat these exports as non-independent evidence and never add their "
        "counts together."
    )
else:
    relation_comparison["lineage_warning"] = (
        "The derivation exports overlap strongly but are not identical. Keep them "
        "non-independent until upstream provenance and the differing pairs are reviewed."
    )
relation_comparison["linguabase_note"] = (
    "Linguabase relatives include broad etymological kin; lexical coverage is measured "
    "separately and relation-pair matching remains deferred to a streaming validator."
)
report = {
    "generated_at_utc": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(),
    "source_revision": REVISION,
    "boku_vocabulary_words": len(boku_words),
    "boku_curated_family_groups": len(family_groups),
    "boku_curated_family_unique_words": len(family_words),
    "dataset_coverage": coverage,
    "top_pairwise_word_overlaps": pairwise[:30],
    "relation_comparison": relation_comparison,
    "morphoseg_split_pairwise_overlaps": morphoseg_split_overlaps,
    "morphoseg_split_annotation_overlaps": morphoseg_split_annotation_overlaps,
    "morphoseg_split_integrity": morphoseg_split_integrity,
    "source_license_and_lineage_controls": license_summary,
    "catvar_cluster_counts": cluster_counts,
    "coverage_scope_note": {
        "etymology_db": "The pinned private mirror contains only wiktionary_codes.csv, so Etymology-DB is intentionally absent from this mirror-coverage comparison. Its official 2023-12 relation export was separately acquired, checksummed, normalized, and audited in the Etymology-DB release workflow; see research/datasets/ETYMOLOGY_DB_INTEGRATION_PLAN_2026-12-14.md. Do not interpret omission from this coverage table as a missing or unacquired source."
    },
    "safety": "Only aggregate counts are written. No source records, word lists, or raw data are emitted."
}
(OUT / "coverage.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
lines = ["# Dataset coverage and overlap audit", "",
         f"- Boku vocabulary words: {len(boku_words):,}",
         f"- Curated family groups: {len(family_groups):,}",
         f"- Unique curated family words: {len(family_words):,}", "",
         "## Coverage by dataset", "",
         "| Dataset | Unique words | Boku overlap | Boku coverage | Curated family overlap | Family coverage |",
         "|---|---:|---:|---:|---:|---:|"]
for name, x in sorted(coverage.items()):
    lines.append(f"| {name} | {x['unique_words']:,} | {x['boku_vocabulary_overlap']:,} | {x['boku_vocabulary_coverage_pct']}% | {x['curated_family_word_overlap']:,} | {x['curated_family_coverage_pct']}% |")
lines += ["", "## Largest pairwise word-set overlaps", "",
          "| Dataset A | Dataset B | Shared words | Jaccard |", "|---|---|---:|---:|"]
for x in pairwise[:30]:
    lines.append(f"| {x['dataset_a']} | {x['dataset_b']} | {x['intersection']:,} | {x['jaccard_pct']}% |")
lines += ["", "## Relation-pair comparison", "", json.dumps(relation_comparison, indent=2),
          "", "## MorphoSeg split overlap audit", "",
          "| Split A | Split B | Shared unique words | Jaccard |",
          "|---|---|---:|---:|"]
for x in morphoseg_split_overlaps:
    lines.append(f"| {x['set_a']} | {x['set_b']} | {x['intersection']:,} | {x['jaccard_pct']}% |")
lines += ["", "## MorphoSeg annotation-level overlap", "",
          "| Split A | Split B | Shared words | Same annotation sets | Different annotation sets | Identical word-segmentation pairs |",
          "|---|---:|---:|---:|---:|---:|"]
for x in morphoseg_split_annotation_overlaps:
    lines.append(f"| {x['split_a']} | {x['split_b']} | {x['shared_words']:,} | {x['words_with_identical_annotation_sets']:,} | {x['words_with_different_annotation_sets']:,} | {x['identical_word_segmentation_pairs']:,} |")
lines += ["", json.dumps(morphoseg_split_integrity, indent=2), "",
          "## Source licensing and lineage controls", "",
          json.dumps(license_summary, indent=2, ensure_ascii=False),
          "", "## Coverage scope note", "", report["coverage_scope_note"]["etymology_db"], "",
          "This report measures lexical overlap, not semantic equivalence or relation correctness. Dataset lineage and relation types must be reviewed before merging."]
(OUT / "coverage.md").write_text("\n".join(lines), encoding="utf-8")
print(f"Compared {len(source_sets)} dataset word sets against {len(boku_words)} Boku vocabulary words.")
print("Aggregate coverage and relation-overlap reports written to dataset-audit/.")
