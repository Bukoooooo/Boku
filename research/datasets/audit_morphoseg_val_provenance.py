#!/usr/bin/env python3
"""Resolve provenance of extra MorphoSeg val file without exporting lexical rows."""
from __future__ import annotations
import hashlib, json, os, re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download
from morphoseg_split_policy import CURRENT_SPLITS, HISTORICAL_SPLITS, split_partition

REPO = "Gwizdo/Boku-Datasets"
REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
api = HfApi(token=TOKEN)

def file_sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def parquet_metadata(path):
    pf = pq.ParquetFile(path)
    fields = {field.name: str(field.type) for field in pf.schema_arrow}
    return {
        "rows": pf.metadata.num_rows,
        "columns": pf.schema_arrow.names,
        "field_types": fields,
        "schema_hash": hashlib.sha256(json.dumps(fields, sort_keys=True).encode()).hexdigest()
    }

def row_hashes(path, columns):
    pf = pq.ParquetFile(path)
    types = {field.name: str(field.type) for field in pf.schema_arrow}
    schema = [(column, types[column]) for column in columns]
    schema_hash = hashlib.sha256(json.dumps(schema, separators=(",", ":")).encode()).hexdigest()
    counts = Counter()
    for batch in pf.iter_batches(batch_size=5000, columns=columns):
        data = batch.to_pydict()
        for i in range(batch.num_rows):
            row = {column: data[column][i] for column in columns}
            raw = json.dumps(row, ensure_ascii=False, sort_keys=True,
                             default=str, separators=(",", ":"))
            counts[hashlib.sha256(raw.encode("utf-8")).hexdigest()] += 1
    return {"rows": pf.metadata.num_rows, "unique_row_hashes": len(counts),
            "hash_counts": counts, "columns": columns, "schema_hash": schema_hash}

def word_segment_fingerprints(path):
    pf = pq.ParquetFile(path)
    word_counts = Counter()
    pair_counts = Counter()
    word_segments = defaultdict(Counter)
    for batch in pf.iter_batches(batch_size=5000, columns=["word", "segments"]):
        data = batch.to_pydict()
        for i in range(batch.num_rows):
            word = " ".join(str(data["word"][i] or "").strip().casefold().split())
            word_hash = hashlib.sha256(word.encode("utf-8")).hexdigest()
            segment_value = json.dumps(data["segments"][i], ensure_ascii=False,
                                       sort_keys=True, default=str, separators=(",", ":"))
            segment_hash = hashlib.sha256(segment_value.encode("utf-8")).hexdigest()
            word_counts[word_hash] += 1
            pair_counts[(word_hash, segment_hash)] += 1
            word_segments[word_hash][segment_hash] += 1
    return {"word_counts": word_counts, "pair_counts": pair_counts,
            "word_segments": word_segments}

files = api.list_repo_files(repo_id=REPO, repo_type="dataset",
                            revision=REVISION, token=TOKEN)
morpho = [path for path in files if "morphoseg" in path.casefold()]
val_paths = [path for path in morpho
             if Path(path).name in HISTORICAL_SPLITS]
split_names = ("train", "validation", "test")
split_paths = {
    name: next((path for path in morpho
                if Path(path).name == filename), None)
    for name, filename in zip(split_names, CURRENT_SPLITS)
}
readme_path = next((path for path in morpho if Path(path).name.casefold()=="readme.md"),None)
tracked_paths = [p for p in [*split_paths.values(),*val_paths,readme_path] if p]
file_history = {}
for info in api.get_paths_info(repo_id=REPO,paths=tracked_paths,expand=True,repo_type="dataset",
                               revision=REVISION,token=TOKEN):
    commit=getattr(info,"last_commit",None)
    file_history[info.path]={
      "last_commit_id":getattr(commit,"commit_id",None) or getattr(commit,"oid",None),
      "last_commit_date":str(getattr(commit,"created_at",None) or getattr(commit,"date",None))
        if commit else None
    }
readme_mentions = {"readme_path":readme_path,"mentions_extra_val_filename":False,
                   "mentions_val_split_word":False}
if readme_path:
    readme_local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=readme_path,
      revision=REVISION,token=TOKEN)
    readme_text=Path(readme_local).read_text(encoding="utf-8",errors="replace")
    readme_mentions["mentions_extra_val_filename"]=bool(re.search(
      r"val-00000-of-00001\.parquet|(?:^|[/\s])val\.parquet(?:$|[/\s])",readme_text,re.I))
    readme_mentions["mentions_val_split_word"]=bool(re.search(r"\bval\b",readme_text,re.I))

results = []
split_cache = {}
split_fingerprints = {}
for name, path in split_paths.items():
    if not path:
        continue
    local = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                            revision=REVISION, token=TOKEN)
    meta = parquet_metadata(local)
    split_cache[name] = {"path": path, "local": local, "meta": meta}
    split_fingerprints[name] = word_segment_fingerprints(local)
    results.append({
        "role": "official_split", "name": name, "path": path,
        "size_bytes": os.path.getsize(local), "sha256": file_sha(local),
        "parquet_rows": meta["rows"], "columns": meta["columns"],
        "schema_hash": meta["schema_hash"]
    })

for path in val_paths:
    local = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                            revision=REVISION, token=TOKEN)
    meta = parquet_metadata(local)
    item = {
        "role": "extra_val_candidate", "path": path,
        "size_bytes": os.path.getsize(local), "sha256": file_sha(local),
        "parquet_rows": meta["rows"], "columns": meta["columns"],
        "schema_hash": meta["schema_hash"]
    }
    comparisons = {}
    candidate_hash_cache = {}
    official_union_counts = Counter()
    union_columns = None
    candidate_word_fingerprints = word_segment_fingerprints(local)
    official_word_counts = Counter()
    official_pair_counts = Counter()
    official_word_segments = defaultdict(Counter)
    for name, split in split_cache.items():
        split_meta = split["meta"]
        common = [column for column in meta["columns"] if column in split_meta["columns"]]
        type_match = all(meta["field_types"][column] == split_meta["field_types"][column]
                         for column in common)
        if not common or not type_match:
            comparisons[name] = {
                "comparison_columns": common, "schema_match": False,
                "reason": "No common columns or differing column types."
            }
            continue
        key = tuple(common)
        if key not in candidate_hash_cache:
            candidate_hash_cache[key] = row_hashes(local, common)
        candidate_hashes = candidate_hash_cache[key]
        split_hashes = row_hashes(split["local"], common)
        overlap = sum((candidate_hashes["hash_counts"] & split_hashes["hash_counts"]).values())
        fingerprints = split_fingerprints[name]
        official_word_counts.update(fingerprints["word_counts"])
        official_pair_counts.update(fingerprints["pair_counts"])
        for word_hash, segment_counts in fingerprints["word_segments"].items():
            official_word_segments[word_hash].update(segment_counts)
        comparisons[name] = {
            "comparison_columns": common, "schema_match": True,
            "exact_row_hash_overlap": overlap,
            "candidate_rows_not_in_split": meta["rows"] - overlap,
            "all_candidate_rows_in_split": overlap == meta["rows"]
        }
        if union_columns is None:
            union_columns = common
        if common == union_columns:
            official_union_counts.update(split_hashes["hash_counts"])
    item["split_comparisons"] = comparisons
    if union_columns is not None:
        union_candidate_hashes = candidate_hash_cache[tuple(union_columns)]
        union_overlap = sum((union_candidate_hashes["hash_counts"] & official_union_counts).values())
        item["official_split_union_comparison"] = {
            "comparison_columns": union_columns,
            "unique_official_row_hashes": len(official_union_counts),
            "exact_row_hash_overlap": union_overlap,
            "candidate_rows_not_in_any_official_split": meta["rows"] - union_overlap,
            "all_candidate_rows_in_any_official_split": union_overlap == meta["rows"]
        }
    candidate_words = candidate_word_fingerprints["word_counts"]
    candidate_pairs = candidate_word_fingerprints["pair_counts"]
    word_row_overlap = sum((candidate_words & official_word_counts).values())
    pair_row_overlap = sum((candidate_pairs & official_pair_counts).values())
    shared_word_hashes = set(candidate_words) & set(official_word_counts)
    new_word_hashes = set(candidate_words) - set(official_word_counts)
    exact_word_hashes = {
        word_hash for word_hash in shared_word_hashes
        if set(candidate_word_fingerprints["word_segments"][word_hash])
        & set(official_word_segments[word_hash])
    }
    conflicting_word_hashes = shared_word_hashes - exact_word_hashes
    mixed_word_hashes = {
        word_hash for word_hash in exact_word_hashes
        if set(candidate_word_fingerprints["word_segments"][word_hash])
        - set(official_word_segments[word_hash])
    }
    item["word_level_union_comparison"] = {
        "candidate_unique_words": len(candidate_words),
        "official_unique_words": len(official_word_counts),
        "candidate_unique_words_seen_in_official_splits": len(shared_word_hashes),
        "candidate_unique_words_absent_from_official_splits": len(new_word_hashes),
        "candidate_unique_words_with_no_exact_segmentation_match": len(conflicting_word_hashes),
        "candidate_unique_words_with_any_exact_segmentation_match": len(exact_word_hashes),
        "candidate_unique_words_with_both_matching_and_alternate_segmentations": len(mixed_word_hashes),
        "candidate_rows_with_word_seen_in_official_splits": word_row_overlap,
        "candidate_rows_with_exact_word_and_segmentation_match": pair_row_overlap,
        "candidate_rows_with_word_seen_but_no_exact_pair_match": word_row_overlap - pair_row_overlap,
        "candidate_rows_with_word_absent_from_official_splits": meta["rows"] - word_row_overlap
    }
    results.append(item)

report = {
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "source_revision": REVISION, "morphoseg_files": sorted(morpho),
    "official_splits": split_paths, "extra_val_candidates": len(val_paths),
    "split_policy": {"current_splits": list(CURRENT_SPLITS), "historical_splits": list(HISTORICAL_SPLITS),
                     "historical_val_in_current_union": False},
    "file_history": file_history, "readme_mentions": readme_mentions,
    "file_results": results, "raw_lexical_rows_exported": False,
    "interpretation": "File metadata, hashes, schemas and exact row-hash overlap counts only. "
                      "Where schemas differ, comparisons use only common columns with matching types. "
                      "No word forms or segmentation payloads are emitted."
}
out = Path("morphoseg-val-provenance-audit")
out.mkdir(exist_ok=True)
(out / "morphoseg-val-provenance.json").write_text(
    json.dumps(report, indent=2) + "\n", encoding="utf-8")
lines = ["# MorphoSeg extra val-file provenance audit", "",
         f"- Source revision: {REVISION}",
         f"- Extra val candidates: {len(val_paths)}", "", "## File results", ""]
for result in results:
    lines.append(
        f"- {result['role']} {result.get('name', result['path'])}: "
        f"{result.get('size_bytes', 0):,} bytes, SHA-256 {result['sha256']}; "
        f"rows={result.get('parquet_rows', 'not Parquet')}."
    )
    for split, comparison in result.get("split_comparisons", {}).items():
        lines.append(f"  - vs {split}: {comparison}")
lines += ["", "No lexical rows or segmentation strings are included."]
(out / "morphoseg-val-provenance.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(json.dumps(report, indent=2, default=lambda value: "<set>"))
