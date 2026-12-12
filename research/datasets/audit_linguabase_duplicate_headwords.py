#!/usr/bin/env python3
"""Aggregate-only check of duplicate Linguabase headwords across core tables."""
from __future__ import annotations
import json, os
from datetime import datetime, timezone
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download

REPO="Gwizdo/Boku-Datasets"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is not configured.")
api=HfApi(token=TOKEN)
revision=api.dataset_info(REPO).sha
def norm(x): return " ".join(str(x or "").strip().casefold().split())
with open("vocabulary.json",encoding="utf-8") as h: vocab=json.load(h)
with open("word-families.json",encoding="utf-8") as h: families=json.load(h)
target={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
target|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}
def duplicates(path):
    local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=revision,token=TOKEN)
    pf=pq.ParquetFile(local)
    seen=set(); dup=set(); rows=0
    for batch in pf.iter_batches(batch_size=10000,columns=["word"]):
        for raw in batch.column(0).to_pylist():
            key=norm(raw)
            if key not in target: continue
            rows+=1
            if key in seen: dup.add(key)
            else: seen.add(key)
    return {"rows_for_target_words":rows,"unique_target_words":len(seen),
            "duplicate_target_words":len(dup)},dup
paths={
 "associations":"Linguabase/associations/associations.core.parquet",
 "senses":"Linguabase/senses/senses.core.parquet",
 "scores_labels":"Linguabase/scores_labels/scores_labels.core.parquet"
}
sets={}; metrics={}
for name,path in paths.items():
    metrics[name],sets[name]=duplicates(path)
overlap={}
names=list(paths)
for i,left in enumerate(names):
    for right in names[i+1:]:
        overlap[left+"__"+right]=len(sets[left]&sets[right])
overlap["all_three"]=len(set.intersection(*(sets[n] for n in names)))
report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),
        "source_revision":revision,"target_word_count":len(target),
        "tables":metrics,"duplicate_headword_overlap_counts":overlap,
        "raw_lexical_forms_exported":False}
out=Path("linguabase-duplicate-audit");out.mkdir(exist_ok=True)
(out/"duplicate-audit.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
(out/"duplicate-audit.md").write_text("# Linguabase duplicate-headword audit\n\n"+json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2))
