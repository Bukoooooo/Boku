#!/usr/bin/env python3
"""Resolve provenance of extra MorphoSeg val file without exporting lexical rows."""
from __future__ import annotations
import hashlib,json,os,re
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import HfApi,hf_hub_download
REPO="Gwizdo/Boku-Datasets"; REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is not configured.")
api=HfApi(token=TOKEN)
def file_sha(path):
 h=hashlib.sha256()
 with open(path,"rb") as f:
  for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
 return h.hexdigest()
def row_hashes(path):
 pf=pq.ParquetFile(path); out=Counter()
 for batch in pf.iter_batches(batch_size=5000):
  data=batch.to_pydict(); cols=list(data)
  for i in range(batch.num_rows):
   row={c:data[c][i] for c in cols}
   raw=json.dumps(row,ensure_ascii=False,sort_keys=True,default=str,separators=(",",":"))
   out[hashlib.sha256(raw.encode()).hexdigest()]+=1
 schema=str(pf.schema_arrow.remove_metadata())
 return {"rows":pf.metadata.num_rows,"unique_row_hashes":len(out),"hash_counts":out,
   "columns":pf.schema_arrow.names,"schema_hash":hashlib.sha256(schema.encode()).hexdigest()}
files=api.list_repo_files(repo_id=REPO,repo_type="dataset",revision=REVISION,token=TOKEN)
morpho=[p for p in files if "morphoseg" in p.casefold()]
val_paths=[p for p in morpho if Path(p).stem.casefold()=="val" or re.search(r"(^|[/_-])val([._-]|$)",p.casefold())]
split_paths={name:next((p for p in morpho if Path(p).stem.casefold()==name),None)
 for name in ["train","validation","test"]}
results=[]; split_cache={}
for name,path in split_paths.items():
 if not path: continue
 local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=REVISION,token=TOKEN)
 try:
  meta=row_hashes(local); split_cache[name]=meta
  results.append({"role":"official_split","name":name,"path":path,"size_bytes":os.path.getsize(local),
    "sha256":file_sha(local),"parquet_rows":meta["rows"],"unique_row_hashes":meta["unique_row_hashes"],
    "columns":meta["columns"],"schema_hash":meta["schema_hash"]})
 except Exception as e:
  results.append({"role":"official_split","name":name,"path":path,"size_bytes":os.path.getsize(local),
    "sha256":file_sha(local),"parquet_read_error":type(e).__name__})
for path in val_paths:
 local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=REVISION,token=TOKEN)
 item={"role":"extra_val_candidate","path":path,"size_bytes":os.path.getsize(local),"sha256":file_sha(local)}
 try:
  meta=row_hashes(local)
  item.update({"parquet_rows":meta["rows"],"unique_row_hashes":meta["unique_row_hashes"],
    "columns":meta["columns"],"schema_hash":meta["schema_hash"]})
  comparisons={}
  for name,split in split_cache.items():
   if meta["schema_hash"]!=split["schema_hash"]:
    comparisons[name]={"schema_match":False}
   else:
    overlap=sum((meta["hash_counts"]&split["hash_counts"]).values())
    comparisons[name]={"schema_match":True,"exact_row_hash_overlap":overlap,
      "candidate_rows_not_in_split":meta["rows"]-overlap,
      "all_candidate_rows_in_split":overlap==meta["rows"]}
  item["split_comparisons"]=comparisons
 except Exception as e:
  item["parquet_read_error"]=type(e).__name__
 results.append(item)
report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),"source_revision":REVISION,
 "morphoseg_files":sorted(morpho),"official_splits":{k:v for k,v in split_paths.items()},
 "extra_val_candidates":len(val_paths),"file_results":results,
 "raw_lexical_rows_exported":False,
 "interpretation":"File metadata, hashes, schemas and exact row-hash overlap counts only. No word forms or segmentation payloads are emitted."}
out=Path("morphoseg-val-provenance-audit");out.mkdir(exist_ok=True)
(out/"morphoseg-val-provenance.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
lines=["# MorphoSeg extra val-file provenance audit","",f"- Source revision: {REVISION}",
 f"- Extra val candidates: {len(val_paths)}","","## File results",""]
for r in results:
 lines.append(f"- {r['role']} {r.get('name',r['path'])}: {r.get('size_bytes',0):,} bytes, SHA-256 {r['sha256']}; rows={r.get('parquet_rows','not Parquet')}.")
 for split,cmp in r.get("split_comparisons",{}).items():
  lines.append(f"  - vs {split}: {cmp}")
lines += ["","No lexical rows or segmentation strings are included."]
(out/"morphoseg-val-provenance.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2,default=lambda x:"<set>"))
