#!/usr/bin/env python3
"""Download and inspect the published Etymology-DB Parquet release, aggregate-only."""
from __future__ import annotations
import base64, hashlib, html, json, os, re, tempfile
from urllib.parse import urlparse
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
(out/"etymology-db-release-audit.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\\n",encoding="utf-8")
public_report={k:v for k,v in report.items() if k!="graph_integrity_review_queue"}
(out/"etymology-db-release-audit.md").write_text("# Etymology-DB upstream release audit\\n\\n"+json.dumps(public_report,indent=2,ensure_ascii=False)+"\\n",encoding="utf-8")
(out/"etymology-db-graph-review-queue.json").write_text(json.dumps({
    "source_sha256":report.get("download",{}).get("sha256"),
    "items":report.get("graph_integrity_review_queue",{}).get("items",[])
},indent=2)+"\\n",encoding="utf-8")
print(json.dumps(report,indent=2,ensure_ascii=False))
