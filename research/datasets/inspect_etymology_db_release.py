#!/usr/bin/env python3
"""Download and inspect the published Etymology-DB Parquet release, aggregate-only."""
from __future__ import annotations
import hashlib, json, os, tempfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import requests
import pyarrow.parquet as pq

UPSTREAM_REPO = "https://github.com/droher/etymology-db"
UPSTREAM_COMMIT = "35bf42b83b5911e7778e3ed0d0837dc9d12537f9"
README_URL = "https://github.com/droher/etymology-db/blob/master/README.md"
PARQUET_URL = "https://1drv.ms/u/s!AtpEocFNRNBWhhP6w5D9XfdtPH9I?e=jWRwnI"
with open("vocabulary.json",encoding="utf-8") as h: vocab=json.load(h)
with open("word-families.json",encoding="utf-8") as h: families=json.load(h)
def norm(x): return " ".join(str(x or "").strip().casefold().split())
target={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
target|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}
report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),
        "upstream_repository":UPSTREAM_REPO,"upstream_commit":UPSTREAM_COMMIT,
        "readme_url":README_URL,"dataset_generated_date":"2023-12-05",
        "data_license":"CC BY-SA 3.0","code_license":"Apache-2.0",
        "target_word_count":len(target),"raw_lexical_records_exported":False}
out=Path("etymology-db-release-audit");out.mkdir(exist_ok=True)
try:
    with tempfile.NamedTemporaryFile(prefix="etymology-db-",suffix=".parquet") as tmp:
        response=requests.get(PARQUET_URL,stream=True,allow_redirects=True,timeout=(30,180))
        response.raise_for_status()
        digest=hashlib.sha256(); size=0
        for chunk in response.iter_content(chunk_size=1024*1024):
            if chunk:
                tmp.write(chunk); digest.update(chunk); size+=len(chunk)
        tmp.flush()
        report["download"]={"status":"downloaded","bytes":size,
                            "sha256":digest.hexdigest(),
                            "content_type":response.headers.get("content-type","")}
        tmp.seek(0)
        if size<8 or tmp.read(4)!=b"PAR1":
            report["download"]["status"]="not_parquet_or_unavailable"
            report["download"]["note"]="The published share link did not return a Parquet file."
        else:
            tmp.seek(0)
            pf=pq.ParquetFile(tmp.name)
            report["parquet"]={"rows":pf.metadata.num_rows,
                               "row_groups":pf.metadata.num_row_groups,
                               "columns":pf.schema_arrow.names}
            required={"lang","term","reltype","related_lang","related_term"}
            missing=required-set(pf.schema_arrow.names)
            if missing:
                report["inspection"]={"status":"schema_mismatch","missing_columns":sorted(missing)}
            else:
                reltypes=Counter(); languages=Counter(); related_languages=Counter()
                target_rows=0; target_terms=set(); target_relation_types=Counter()
                target_related_english=0; target_related_boku=0
                null_related=0; group_rows=0; parent_rows=0
                cols=["lang","term","reltype","related_lang","related_term"]
                for batch in pf.iter_batches(batch_size=50000,columns=cols+
                    [c for c in ["group_tag","parent_tag"] if c in pf.schema_arrow.names]):
                    d=batch.to_pydict()
                    for i,(lang,term,reltype,related_lang,related_term) in enumerate(zip(
                        d["lang"],d["term"],d["reltype"],d["related_lang"],d["related_term"])):
                        if lang is not None: languages[str(lang)] += 1
                        if related_lang is not None: related_languages[str(related_lang)] += 1
                        if reltype is not None: reltypes[str(reltype)] += 1
                        if norm(lang)=="english" and norm(term) in target:
                            target_rows+=1; target_terms.add(norm(term))
                            target_relation_types[str(reltype or "null")] += 1
                            if related_term is None: null_related+=1
                            if norm(related_lang)=="english":
                                target_related_english+=1
                                if norm(related_term) in target: target_related_boku+=1
                            if "group_tag" in d and d["group_tag"][i] is not None: group_rows+=1
                            if "parent_tag" in d and d["parent_tag"][i] is not None: parent_rows+=1
                report["inspection"]={
                    "status":"success","distinct_languages_in_subject_column":len(languages),
                    "distinct_related_language_labels":len(related_languages),
                    "distinct_relation_types":len(reltypes),
                    "relation_type_counts":dict(sorted(reltypes.items())),
                    "boku_target_english_rows":target_rows,
                    "unique_boku_target_terms_with_etymology":len(target_terms),
                    "target_relation_type_counts":dict(sorted(target_relation_types.items())),
                    "target_rows_with_null_related_term":null_related,
                    "target_rows_with_english_related_term":target_related_english,
                    "target_rows_linking_to_another_boku_word":target_related_boku,
                    "target_rows_with_group_tag":group_rows,
                    "target_rows_with_parent_tag":parent_rows
                }
except Exception as exc:
    report["download"]={"status":"unavailable_or_failed",
                        "error_type":type(exc).__name__,
                        "error":str(exc)[:500]}
(out/"etymology-db-release-audit.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
(out/"etymology-db-release-audit.md").write_text("# Etymology-DB upstream release audit\n\n"+json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2,ensure_ascii=False))
