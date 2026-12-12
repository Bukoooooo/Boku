#!/usr/bin/env python3
"""Resolve provenance of extra MorphoSeg val file without exporting lexical rows."""
from __future__ import annotations
import hashlib, json, os, re
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download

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

files = api.list_repo_files(repo_id=REPO, repo_type="dataset",
                            revision=REVISION, token=TOKEN)
morpho = [path for path in files if "morphoseg" in path.casefold()]
val_paths = [path for path in morpho
             if re.search(r"(^|[/_-])val([._-]|$)", path.casefold())
             and path.casefold().endswith(".parquet")]
split_paths = {
    name: next((path for path in morpho
                if re.search(rf"/{name}-[^/]+\.parquet$", path.casefold())), None)
    for name in ("train", "validation", "test")
}

results = []
split_cache = {}
for name, path in split_paths.items():
    if not path:
        continue
    local = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                            revision=REVISION, token=TOKEN)
    meta = parquet_metadata(local)
    split_cache[name] = {"path": path, "local": local, "meta": meta}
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
    results.append(item)

report = {
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "source_revision": REVISION, "morphoseg_files": sorted(morpho),
    "official_splits": split_paths, "extra_val_candidates": len(val_paths),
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
