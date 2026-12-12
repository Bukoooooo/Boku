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
def duplicates(path, key_columns):
    local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=revision,token=TOKEN)
    pf=pq.ParquetFile(local)
    seen=set(); dup_keys=set(); dup_words=set(); rows=0
    for batch in pf.iter_batches(batch_size=10000,columns=key_columns):
        data=batch.to_pydict()
        for i,raw_word in enumerate(data["word"]):
            word=norm(raw_word)
            if word not in target: continue
            rows+=1
            key=tuple([word]+[norm(data[c][i]) for c in key_columns if c!="word"])
            if key in seen:
                dup_keys.add(key); dup_words.add(word)
            else:
                seen.add(key)
    return {"rows_for_target_words":rows,"unique_target_keys":len(seen),
            "duplicate_keys":len(dup_keys),"unique_words_with_duplicate_keys":len(dup_words)},dup_words
paths={
 "vocabulary":("Linguabase/vocabulary/vocabulary.core.parquet",["word"]),
 "associations":("Linguabase/associations/associations.core.parquet",["word"]),
 "senses":("Linguabase/senses/senses.core.parquet",["word"]),
 "scores_labels":("Linguabase/scores_labels/scores_labels.core.parquet",["word"]),
 "antonyms":("Linguabase/antonyms/antonyms.core.parquet",["word","axis"])
}
sets={}; metrics={}
for name,(path,key_columns) in paths.items():
    metrics[name],sets[name]=duplicates(path,key_columns)
overlap={}
names=list(paths)
for i,left in enumerate(names):
    for right in names[i+1:]:
        overlap[left+"__"+right]=len(sets[left]&sets[right])
overlap["associations_senses_scores_labels"] = len(set.intersection(*(sets[n] for n in ["associations","senses","scores_labels"])))
overlap["all_five"] = len(set.intersection(*(sets[n] for n in names)))
report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),
        "source_revision":revision,"target_word_count":len(target),
        "tables":metrics,"duplicate_headword_overlap_counts":overlap,
        "raw_lexical_forms_exported":False}
out=Path("linguabase-duplicate-audit");out.mkdir(exist_ok=True)
(out/"duplicate-audit.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
(out/"duplicate-audit.md").write_text("# Linguabase duplicate-headword audit\n\n"+json.dumps(report,indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2))
