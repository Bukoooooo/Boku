#!/usr/bin/env python3
"""Locate the Light headword in three Webster PDFs using flexible text-layer matching."""
from __future__ import annotations
import hashlib, json, os, re, unicodedata
from pathlib import Path
import fitz
from huggingface_hub import HfApi, hf_hub_download

REPO="Gwizdo/Boku-Datasets"
REVISION="c45d802690ddd62a83dcc2abe3a25fe7432d18cd"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is required")
PDFS={
 "websters_complete_1886":{"path":"Dictionary-PDFs/websterscomplete00webs/websterscomplete00webs.pdf","title":"Webster's Complete Dictionary of the English Language","edition":"1886","publisher":"George Bell & Sons, London"},
 "websters_international_1907":{"path":"Dictionary-PDFs/webstersinternat01webs/webstersinternat01webs.pdf","title":"Webster's International Dictionary of the English Language, Volume I","edition":"1907","publisher":"George Bell & Sons, London"},
 "websters_reliable_1911":{"path":"Dictionary-PDFs/webstersreliable00webs/webstersreliable00webs.pdf","title":"Webster's Reliable Dictionary for Home, School and Office","edition":"1911","publisher":"Saalfield Publishing Company, Akron, Ohio"},
}
FLEX_LIGHT=re.compile(r"(?<![A-Za-z])l[\W_]*i[\W_]*g[\W_]*h[\W_]*t(?![A-Za-z])",re.I)

def inspect_pdf(path):
    doc=fitz.open(path)
    page_count=len(doc)
    pages_with_text=0
    headword_pages=[]
    contexts=[]
    top_pages=[]
    for index in range(page_count):
        page=doc.load_page(index)
        text=unicodedata.normalize("NFKC",page.get_text("text") or "")
        if not text.strip(): continue
        pages_with_text+=1
        matches=list(FLEX_LIGHT.finditer(text))
        if not matches: continue
        lines=text.splitlines()
        page_snippets=[]
        for match in matches:
            line_index=text[:match.start()].count("\n")
            context=lines[max(0,line_index-3):min(len(lines),line_index+8)]
            snippet="\n".join(context).strip()
            if snippet and snippet not in page_snippets:
                page_snippets.append(snippet)
        top_pages.append({"page":index+1,"occurrence_count":len(matches),"snippets":page_snippets[:20]})
        # A candidate headword line must begin with Light, allowing spaces/punctuation between letters.
        line_hits=[]
        for line_index,line in enumerate(lines):
            if FLEX_LIGHT.match(line.strip()):
                line_hits.append({"line_index":line_index,"line":line.strip(),
                                  "context_lines":lines[max(0,line_index-2):min(len(lines),line_index+100)]})
        if line_hits:
            headword_pages.append(index+1)
            for hit in line_hits:
                contexts.append({"page":index+1,**hit})
    doc.close()
    top_pages.sort(key=lambda x:(-x["occurrence_count"],x["page"]))
    return {
      "page_count":page_count,
      "pages_with_extractable_text":pages_with_text,
      "pages_containing_light_token":len(top_pages),
      "headword_line_match_count":len(contexts),
      "headword_pages":sorted(set(headword_pages)),
      "headword_contexts":contexts,
      "top_occurrence_pages":top_pages[:12],
    }

api=HfApi(token=TOKEN)
repo_files=set(api.list_repo_files(repo_id=REPO,repo_type="dataset",revision=REVISION))
results={}
for key,meta in PDFS.items():
    if meta["path"] not in repo_files: raise RuntimeError(f"Missing PDF: {meta['path']}")
    local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=meta["path"],revision=REVISION,token=TOKEN)
    raw=Path(local).read_bytes()
    results[key]={**meta,"source_path":meta["path"],"sha256":hashlib.sha256(raw).hexdigest(),**inspect_pdf(local)}
report={
 "schema":"boku_webster_light_entry_context_v3",
 "repository":REPO,"private_mirror_revision":REVISION,"dictionaries":results,
 "rights_note":"Historical Webster editions; see docs/DICTIONARY_PDF_SOURCE_REVIEW_2026-12-18.md for public-domain evidence and source citations.",
 "limitations":["Flexible character matching is a locator, not a validated headword parser.","Top occurrence pages may include ordinary body-text mentions; inspect contexts before treating them as entries.","Only pages with Light-token matches are retained; whole-book text is not exported."],
 "production_import":False,
}
out=Path("light-webster-entries");out.mkdir(exist_ok=True)
(out/"light-webster-entries.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps({"revision":REVISION,"dictionaries":{
 k:{"pages":v["page_count"],"pages_with_text":v["pages_with_extractable_text"],
    "pages_containing_light_token":v["pages_containing_light_token"],
    "headword_line_match_count":v["headword_line_match_count"],
    "headword_pages":v["headword_pages"],
    "top_occurrence_pages":[x["page"] for x in v["top_occurrence_pages"][:5]]}
 for k,v in results.items()}},indent=2))
