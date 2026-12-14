#!/usr/bin/env python3
"""Audit private Boku dataset schemas and counts without retaining source payloads."""
from __future__ import annotations
import csv, gzip, json, os, re, hashlib
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download
from dataset_audit_summary import count_delimited_rows, has_record_count, summarize_categorical_values
try:
    from research.datasets.upstream_file_integrity import compare_upstream_digest
except ModuleNotFoundError:
    from upstream_file_integrity import compare_upstream_digest

REPO = "Gwizdo/Boku-Datasets"
OUT = Path("dataset-audit")
OUT.mkdir(exist_ok=True)
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
LICENSE_REGISTER_PATH = Path("research/datasets/source_license_register.json")
if not LICENSE_REGISTER_PATH.is_file():
    raise SystemExit("The upstream source/license register is missing.")
with LICENSE_REGISTER_PATH.open(encoding="utf-8") as register_handle:
    license_register = json.load(register_handle)
if license_register.get("schema_version") != 1 or not isinstance(license_register.get("datasets"), dict):
    raise SystemExit("The upstream source/license register has an unsupported schema.")
SOURCE_MANIFEST_PATH = Path("data/research/dataset_source_manifest_2026-12-12.json")
if not SOURCE_MANIFEST_PATH.is_file():
    raise SystemExit("The pinned dataset source manifest is missing.")
with SOURCE_MANIFEST_PATH.open(encoding="utf-8") as manifest_handle:
    source_manifest = json.load(manifest_handle)
morphoseg_source = next((x for x in source_manifest.get("sources", []) if x.get("id") == "morphoseg"), {})
morphoseg_upstream_hashes = morphoseg_source.get("upstream_file_sha256", {})
if not morphoseg_upstream_hashes:
    raise SystemExit("MorphoSeg upstream file SHA-256 pins are missing from the source manifest.")
linguabase_source = next((x for x in source_manifest.get("sources", []) if x.get("id") == "linguabase"), {})
linguabase_upstream_commit = linguabase_source.get("upstream_commit")
if not isinstance(linguabase_upstream_commit, str) or not re.fullmatch(r"[0-9a-f]{40}", linguabase_upstream_commit):
    raise SystemExit("Linguabase exact upstream commit pin is missing from the source manifest.")
api = HfApi(token=TOKEN)
snapshot = source_manifest.get("snapshot", {})
if snapshot.get("private_huggingface_repository") != REPO:
    raise SystemExit("The source manifest pins a different private Hugging Face repository.")
revision = snapshot.get("revision")
if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
    raise SystemExit("The source manifest does not contain a full immutable private snapshot revision.")
info = api.dataset_info(REPO, revision=revision, files_metadata=True)
if info.sha != revision:
    raise SystemExit("Hugging Face resolved a different revision than the pinned private snapshot.")
tree = list(api.list_repo_tree(repo_id=REPO, repo_type="dataset", revision=revision,
                               recursive=True, expand=True))
files = []
for item in tree:
    path = getattr(item, "path", "")
    if not path or path.endswith("/") or getattr(item, "type", "file") == "directory":
        continue
    files.append({"path": path, "size": getattr(item, "size", None),
                  "folder": path.split("/", 1)[0] if "/" in path else "[root]"})
files.sort(key=lambda x: x["path"].lower())
folders = sorted({f["folder"] for f in files if f["folder"] != "[root]"})
if set(folders) != set(license_register["datasets"]):
    missing = sorted(set(folders) - set(license_register["datasets"]))
    extra = sorted(set(license_register["datasets"]) - set(folders))
    raise SystemExit(f"Source/license register does not match mirrored collections; missing={missing}, extra={extra}.")

def getfile(path):
    return hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                           revision=revision, token=TOKEN)

def linguabase_upstream_audit():
    upstream_repo = "linguabase/linguabase"
    upstream_info = HfApi().dataset_info(
        repo_id=upstream_repo, revision=linguabase_upstream_commit, files_metadata=True
    )
    if upstream_info.sha != linguabase_upstream_commit:
        raise SystemExit("Linguabase upstream commit did not resolve to the pinned immutable revision.")
    upstream_files = {item.rfilename: item for item in (upstream_info.siblings or [])}
    results = []
    private_files = [item for item in files if item["folder"] == "Linguabase"]
    for item in private_files:
        relative_path = item["path"].split("/", 1)[1]
        upstream_item = upstream_files.get(relative_path)
        if upstream_item is None:
            results.append({"path": relative_path, "status": "missing_upstream_file",
                            "matches": False})
            continue
        lfs = getattr(upstream_item, "lfs", None)
        if isinstance(lfs, dict):
            lfs_sha256 = lfs.get("sha256") or lfs.get("oid")
        else:
            lfs_sha256 = getattr(lfs, "sha256", None) or getattr(lfs, "oid", None)
        blob_id = getattr(upstream_item, "blob_id", None)
        local_path = getfile(item["path"])
        payload = Path(local_path).read_bytes()
        comparison = compare_upstream_digest(
            payload, lfs_sha256=lfs_sha256, blob_id=blob_id
        )
        results.append({
            "path": relative_path,
            "size_bytes": len(payload),
            "upstream_lfs_sha256": comparison["expected"] if comparison["method"] == "git-lfs-sha256" else None,
            "upstream_git_blob_id": comparison["expected"] if comparison["method"] == "git-blob-sha1" else None,
            "private_mirror_digest": comparison["actual"],
            "digest_method": comparison["method"],
            "status": comparison["status"],
            "matches": comparison["matches"],
        })
    comparable = [x for x in results if x.get("matches") is not None]
    return {
        "upstream_repository": upstream_repo,
        "upstream_commit": linguabase_upstream_commit,
        "private_repository": REPO,
        "private_revision": revision,
        "private_files_found": len(private_files),
        "upstream_files_at_revision": len(upstream_files),
        "files_compared": len(comparable),
        "files_matched": sum(x["matches"] is True for x in comparable),
        "files_mismatched": sum(x["matches"] is False for x in comparable),
        "files_without_upstream_digest": sum(x.get("status") == "missing_upstream_digest" for x in results),
        "missing_upstream_files": sum(x.get("status") == "missing_upstream_file" for x in results),
        "file_results": results,
        "raw_lexical_data_included": False,
    }

def doc_audit(path):
    local = getfile(path)
    text = Path(local).read_text(encoding="utf-8", errors="replace")
    return {
        "path": path,
        "headings": [x.strip("# ").strip() for x in text.splitlines()
                     if x.lstrip().startswith("#")][:25],
        "licence_indicators": sorted(set(re.findall(
            r"CC[- ]BY[- ]SA(?:[- ]\d(?:\.\d)?)?|CC0|\bMIT\b|Apache[- ]2\.0|GPL|ODbL|Public Domain|Creative Commons|Wikimedia|Open Software License(?: version)? 1\.1|OSL[- ]1\.1",
            text, re.I))),
        "attribution_mentioned": bool(re.search(r"attribution|citation|cite", text, re.I)),
        "share_alike_mentioned": bool(re.search(r"share.?alike", text, re.I)),
        "commercial_use_mentioned": bool(re.search(r"commercial", text, re.I)),
        "relevant_documentation_lines": [line.strip()[:300] for line in text.splitlines()
            if re.search(r"licen[cs]e|copyright|attribution|citation|provenance|source|share.?alike|CC0|MIT|Apache", line, re.I)][:40],
    }

def parquet_audit(path):
    local = getfile(path)
    pf = pq.ParquetFile(local)
    result = {"path": path, "format": "parquet", "rows": pf.metadata.num_rows,
              "row_groups": pf.metadata.num_row_groups,
              "schema": [{"name": f.name, "type": str(f.type), "nullable": f.nullable}
                         for f in pf.schema_arrow]}
    # Only inspect bounded categorical metadata for MorphoSeg. Never read or
    # publish word, segment, or original-segmentation payload columns.
    if path.startswith("MorphoSeg-English/"):
        relative_upstream_path = "data/" + Path(path).name
        historical_identity = ((morphoseg_source.get("normalization_coverage") or {})
                               .get("extra_val") or {}).get("upstream_identity") or {}
        is_historical_val = Path(path).name == "val-00000-of-00001.parquet"
        if is_historical_val:
            expected_sha256 = historical_identity.get("sha256")
            expected_commit = historical_identity.get("revision")
            identity_kind = "separately_pinned_historical_val"
        else:
            expected_sha256 = morphoseg_upstream_hashes.get(relative_upstream_path)
            expected_commit = morphoseg_source.get("upstream_commit")
            identity_kind = "canonical_current_split"
        actual_sha256 = hashlib.sha256(Path(local).read_bytes()).hexdigest()
        result["upstream_source_identity"] = {
            "identity_kind": identity_kind,
            "upstream_repository": morphoseg_source.get("upstream_repository"),
            "upstream_commit": expected_commit,
            "upstream_path": relative_upstream_path,
            "expected_sha256": expected_sha256,
            "private_mirror_sha256": actual_sha256,
            "byte_identical_to_pinned_upstream": expected_sha256 == actual_sha256 if expected_sha256 else None,
        }
        columns = [name for name in ("source", "subcategory") if name in pf.schema_arrow.names]
        if columns:
            category_table = pq.read_table(local, columns=columns)
            summaries = {}
            for name in columns:
                summary = summarize_categorical_values(category_table[name].to_pylist())
                summaries[name] = summary if summary is not None else {
                    "status": "suppressed_non_categorical_or_high_cardinality"
                }
            result["categorical_value_counts"] = summaries
    return result

def json_audit(path):
    with open(getfile(path), encoding="utf-8") as h:
        obj = json.load(h)
    r = {"path": path, "format": "json", "top_level_type": type(obj).__name__}
    if isinstance(obj, dict):
        r["top_level_keys"] = len(obj)
        r["top_level_value_type_counts"] = dict(Counter(type(v).__name__ for v in obj.values()))
        # For compact morphology lexicons, report only fixed schema collection sizes.
        if set(obj).issuperset({"m", "w", "k", "x"}):
            r["collection_lengths"] = {k: len(obj[k]) for k in ("m", "w", "k", "x")}
        sample_value = next(iter(obj.values()), None)
        if isinstance(sample_value, dict):
            r["record_schema_keys"] = list(sample_value)[:40]
            r["record_schema_types"] = {str(k): type(v).__name__ for k, v in list(sample_value.items())[:40]}
        elif isinstance(sample_value, list) and sample_value and isinstance(sample_value[0], dict):
            r["record_schema_keys"] = list(sample_value[0])[:40]
    elif isinstance(obj, list):
        r["records"] = len(obj)
        r["first_record_keys"] = list(obj[0]) if obj and isinstance(obj[0], dict) else []
    return r

def delimited_audit(path):
    local = getfile(path)
    opener = gzip.open if path.lower().endswith(".gz") else open
    with opener(local, "rt", encoding="utf-8", errors="replace", newline="") as h:
        sample = h.read(65536)
        h.seek(0)
        try:
            delim = csv.Sniffer().sniff(sample, delimiters="\t,;|").delimiter
        except csv.Error:
            delim = "\t" if "\t" in sample else ","
        reader = csv.reader(h, delimiter=delim)
        first = next(reader, [])
        header = Path(path).suffix.lower() == ".csv"
        if "/MorphyNet/" in path:
            header = False
        if path.startswith("UniMorph/") or "/UniMorph/" in path:
            header = path.endswith("/eng.derivations.tsv")
        count = count_delimited_rows(first, reader, header)
    return {"path": path, "format": "delimited-text", "delimiter": "TAB" if delim == "\t" else delim,
            "header_assumed": header, "field_count": len(first),
            "columns": first[:80] if header else None, "data_rows": count}

doc_names = {"readme", "readme.md", "license", "license.txt", "copying",
             "citation.cff", "dataset_card.md", "notice", "notice.txt"}
docs = []
for f in files:
    if Path(f["path"]).name.lower() in doc_names:
        try:
            docs.append(doc_audit(f["path"]))
        except Exception as e:
            docs.append({"path": f["path"], "error": f"{type(e).__name__}: {e}"})

parquet_stems = {p[:-8] for p in (f["path"] for f in files) if p.lower().endswith(".parquet")}
inspections = []
for f in files:
    p, low, name = f["path"], f["path"].lower(), Path(f["path"]).name.lower()
    if name in {".gitattributes", ".gitignore"} or low.endswith((".py", ".md", ".license")):
        continue
    if low.endswith((".tsv.gz", ".csv.gz")):
        stem = p.rsplit(".", 2)[0]
        if stem in parquet_stems:
            inspections.append({"path": p, "format": "compressed text",
                                "note": "paired Parquet file supplies row count and schema"})
            continue
    try:
        if low.endswith(".parquet"):
            r = parquet_audit(p)
        elif low.endswith(".json"):
            r = json_audit(p)
        elif low.endswith((".csv", ".tsv", ".args", ".segmentations", ".signed", ".gz")) or name in {"eng", "english-morph.txt"}:
            r = delimited_audit(p)
        else:
            continue
        inspections.append(r)
    except Exception as e:
        inspections.append({"path": p, "error": f"{type(e).__name__}: {e}"})

linguabase_verification = linguabase_upstream_audit()

summary = []
for folder in folders:
    ds = [f for f in files if f["folder"] == folder]
    rs = [r for r in inspections if r["path"].startswith(folder + "/")]
    summary.append({"dataset": folder, "files": len(ds),
                    "known_size_bytes": sum(f["size"] or 0 for f in ds),
                    "data_files_inspected": len(rs),
                    "record_counts_available": sum(has_record_count(r) for r in rs),
                    "errors": [r for r in rs if "error" in r],
                    "documentation": [d["path"] for d in docs if d["path"].startswith(folder + "/")]})

report = {"repository": REPO, "revision": revision,
          "generated_at_utc": datetime.now(timezone.utc).isoformat(),
          "collections_found": folders, "file_count": len(files),
          "known_total_size_bytes": sum(f["size"] or 0 for f in files),
          "collection_summary": summary, "documentation_licence_audit": docs,
          "upstream_source_license_register": license_register,
          "data_file_inspections": inspections,
          "linguabase_upstream_file_verification": linguabase_verification,
          "raw_payloads_committed": False, "raw_payloads_artifacted": False}
(OUT / "audit.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
lines = ["# Boku private dataset structural audit", "",
         f"- Repository: {REPO}", f"- Revision: {revision}",
         f"- Collections: {len(folders)}", f"- Files: {len(files)}",
         f"- Known size: {report['known_total_size_bytes'] / 1024**3:.3f} GiB",
         "- Raw source payloads are not committed or uploaded as artifacts.", "",
         "## Collection summary", "",
         "| Dataset | Files | Inspected | Counts available | Errors |",
         "|---|---:|---:|---:|---:|"]
for s in summary:
    lines.append(f"| {s['dataset']} | {s['files']} | {s['data_files_inspected']} | {s['record_counts_available']} | {len(s['errors'])} |")
lines += ["", "## Data file schemas and counts", ""]
for r in inspections:
    lines.append(f"### {r['path']}")
    for k in ("format", "rows", "records", "data_rows", "row_groups", "schema",
              "first_row_or_columns", "categorical_value_counts", "note", "error"):
        if k in r:
            lines.append(f"- {k}: {json.dumps(r[k], ensure_ascii=False)}")
    lines.append("")
lines += ["## Linguabase upstream byte-identity audit", "",
          f"- Upstream commit: {linguabase_verification['upstream_commit']}",
          f"- Private files: {linguabase_verification['private_files_found']}",
          f"- Files compared: {linguabase_verification['files_compared']}",
          f"- Exact matches: {linguabase_verification['files_matched']}",
          f"- Mismatches: {linguabase_verification['files_mismatched']}",
          f"- Missing upstream files: {linguabase_verification['missing_upstream_files']}",
          f"- Files without upstream digest: {linguabase_verification['files_without_upstream_digest']}",
          "- Raw lexical payloads are not included.", "",
          "## Upstream source and licence register", "",
          json.dumps(license_register, indent=2, ensure_ascii=False), "",
          "## Documentation and licence indicators", ""]
for d in docs:
    lines.append(f"### {d['path']}")
    lines.append(json.dumps({k:v for k,v in d.items() if k != "path"}, ensure_ascii=False))
    lines.append("")
(OUT / "audit.md").write_text("\n".join(lines), encoding="utf-8")
print(f"Audited {len(files)} files across {len(folders)} collections at {revision}.")
print(f"Inspected {len(inspections)} data files and {len(docs)} documentation/licence files.")
