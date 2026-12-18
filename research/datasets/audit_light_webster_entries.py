#!/usr/bin/env python3
"""Locate and capture the Light entry context from three historical Webster PDFs.

The probe uses text-layer line search rather than relying on bold-font metadata,
which proved too brittle across scanned/encoded editions. Only pages containing
a likely Light headword start or the strongest fallback matches are retained.
"""
from __future__ import annotations
import hashlib, json, os, re
from pathlib import Path
import fitz
from huggingface_hub import HfApi, hf_hub_download

REPO="Gwizdo/Boku-Datasets"
REVISION="c45d802690ddd62a83dcc2abe3a25fe7432d18cd"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is required")
PDFS={
 "websters_complete_1886":{
  "path":"Dictionary-PDFs/websterscomplete00webs/websterscomplete00webs.pdf",
  "title":"Webster's Complete Dictionary of the English Language","edition":"1886",
  "publisher":"George Bell & Sons, London"},
 "websters_international_1907":{
  "path":"Dictionary-PDFs/webstersinternat01webs/webstersinternat01webs.pdf",
  "title":"Webster's International Dictionary of the English Language, Volume I","edition":"1907",
  "publisher":"George Bell & Sons, London"},
 "websters_reliable_1911":{
  "path":"Dictionary-PDFs/webstersreliable00webs/webstersreliable00webs.pdf",
  "title":"Webster's Reliable Dictionary for Home, School and Office","edition":"1911",
  "publisher":"Saalfield Publishing Company, Akron, Ohio"},
}

def headword_line(line):
    return bool(re.match(r"^\\s*(?:[0-9]+\\s+)?light(?:\\b|[,.;:])", line or "", re.I))

def inspect_pdf(path):
    doc=fitz.open(path)
    page_count=len(doc)
    pages_with_text=0
    matches=[]
    fallback=[]
    for index in range(page_count):
        page=doc.load_page(index)
        text=page.get_text("text")
        if not text.strip(): continue
        pages_with_text+=1
        lines=[x.rstrip() for x in text.splitlines()]
        starts=[i for i,line in enumerate(lines) if headword_line(line)]
        if starts:
            for i in starts:
                context=lines[max(0,i-2):min(len(lines),i+100)]
                matches.append({
                    "page":index+1,
                    "line_index":i,
                    "headword_line":lines[i].strip(),
                    "context_lines":context,
                    "context_line_count":len(context),
                })
        count=len(re.findall(r"\\blight\\b",text,re.I))
        if count:
            snippets=[]
            for i,line in enumerate(lines):
                if re.search(r"\\blight\\b",line,re.I):
                    snippets.extend(lines[max(0,i-2):min(len(lines),i+3)])
            fallback.append({"page":index+1,"light_occurrences":count,
                             "snippets":list(dict.fromkeys(snippets))[:40]})
    doc.close()
    fallback.sort(key=lambda x:(-x["light_occurrences"],x["page"]))
    return {
      "page_count":page_count,
      "pages_with_extractable_text":pages_with_text,
      "headword_line_match_count":len(matches),
      "headword_pages":sorted({x["page"] for x in matches}),
      "headword_contexts":matches,
      "fallback_top_pages":fallback[:8] if not matches else [],
    }

api=HfApi(token=TOKEN)
repo_files=set(api.list_repo_files(repo_id=REPO,repo_type="dataset",revision=REVISION))
results={}
for key,meta in PDFS.items():
    if meta["path"] not in repo_files: raise RuntimeError(f"Missing PDF: {meta['path']}")
    local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=meta["path"],revision=REVISION,token=TOKEN)
    raw=Path(local).read_bytes()
    results[key]={**meta,"source_path":meta["path"],
                  "sha256":hashlib.sha256(raw).hexdigest(),**inspect_pdf(local)}
report={
 "schema":"boku_webster_light_entry_context_v2",
 "repository":REPO,"private_mirror_revision":REVISION,
 "dictionaries":results,
 "rights_note":"Historical Webster editions; see docs/DICTIONARY_PDF_SOURCE_REVIEW_2026-12-18.md for public-domain evidence and source citations.",
 "limitations":[
  "A line-start match is a candidate headword boundary, not a validated sense parser.",
  "If no line-start match is found, the report provides only the pages with the most Light occurrences for manual inspection.",
  "Only candidate Light contexts are retained; whole-book text is not exported.",
 ],
 "production_import":False,
}
out=Path("light-webster-entries");out.mkdir(exist_ok=True)
(out/"light-webster-entries.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\\n",encoding="utf-8")
print(json.dumps({
 "revision":REVISION,
 "dictionaries":{
  k:{"page_count":v["page_count"],"pages_with_text":v["pages_with_extractable_text"],
     "headword_line_match_count":v["headword_line_match_count"],
     "headword_pages":v["headword_pages"],
     "fallback_pages":[x["page"] for x in v["fallback_top_pages"]]}
  for k,v in results.items()
 }
},indent=2))
