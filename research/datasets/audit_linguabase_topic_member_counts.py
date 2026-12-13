#!/usr/bin/env python3
"""Aggregate-only topic member-count audit; exports no topic text or member forms."""
from __future__ import annotations
import hashlib,json,os
from collections import Counter
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import HfApi,hf_hub_download
try:
    from research.datasets.linguabase_topic_member_logic import classify_topic_members
except ModuleNotFoundError:
    from linguabase_topic_member_logic import classify_topic_members

REPO="Gwizdo/Boku-Datasets"
REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
PATH="Linguabase/topics/topics.full.parquet"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is not configured.")

def norm(value): return " ".join(str(value or "").strip().casefold().split())
def canonical(value): return json.dumps(value,ensure_ascii=False,sort_keys=True,default=str,separators=(",",":"))
def digest(value): return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()

with open("vocabulary.json",encoding="utf-8") as f: vocab=json.load(f)
with open("word-families.json",encoding="utf-8") as f: families=json.load(f)
targets={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
targets|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}
api=HfApi(token=TOKEN)
if api.dataset_info(REPO,revision=REVISION).sha!=REVISION:
    raise SystemExit("Pinned Linguabase revision mismatch.")
local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=PATH,revision=REVISION,token=TOKEN)
pf=pq.ParquetFile(local)
required={"headword","sense","members","member_count"}
missing=sorted(required-set(pf.schema_arrow.names))
if missing: raise SystemExit(f"Topic schema missing required fields: {missing}")
counts=Counter(); review=[]; row_no=0; duplicate_keys=Counter()
columns=pf.schema_arrow.names
for batch in pf.iter_batches(batch_size=2000,columns=columns):
    d=batch.to_pydict()
    for i in range(batch.num_rows):
        row_no+=1
        headword=d["headword"][i]
        if norm(headword) not in targets: continue
        members=d["members"][i]; member_count=d["member_count"][i]; sense=d["sense"][i]
        raw={name:d[name][i] for name in columns}
        rh=digest(raw)
        duplicate_keys[(norm(headword),norm(sense))]+=1
        result=classify_topic_members(member_count,members)
        counts[result["classification"]]+=1
        counts["target_rows"]+=1
        if result["review_required"]:
            review.append({"source_file":PATH,"source_record_locator":f"row:{row_no}",
              "source_record_hash":rh,"reason":result["classification"],
              "expected_member_count":member_count,"parsed_member_count":result["parsed_member_count"],
              "status":"needs_review"})
duplicate_groups=sum(n>1 for n in duplicate_keys.values())
report={"schema_version":"1.0.0","source_revision":REVISION,"target_headword_count":len(targets),
 "target_rows":counts["target_rows"],"classification_counts":dict(sorted((k,v) for k,v in counts.items() if k!="target_rows")),
 "duplicate_headword_sense_groups":duplicate_groups,"review_queue_items":len(review),
 "raw_topic_text_or_member_forms_exported":False,"hashes_are_anonymization":False,
 "interpretation":"Duplicate (headword,sense) rows remain separate resources. Member-count checks do not approve audience suitability or source content."}
out=Path("linguabase-topic-member-audit");out.mkdir(exist_ok=True)
(out/"topic-member-audit.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
(out/"topic-member-review-queue.json").write_text(json.dumps({"source_revision":REVISION,"items":review},indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2))
