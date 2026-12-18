#!/usr/bin/env python3
"""Extract only the pages containing the Light headword from three Webster PDFs."""
from __future__ import annotations
import hashlib,json,os,re
from pathlib import Path
import fitz
from huggingface_hub import HfApi,hf_hub_download

REPO="Gwizdo/Boku-Datasets"
REVISION="c45d802690ddd62a83dcc2abe3a25fe7432d18cd"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is required")
SOURCES={
 "websters_complete_1886":{
  "path":"Dictionary-PDFs/websterscomplete00webs/websterscomplete00webs.pdf",
  "title":"Webster's Complete Dictionary of the English Language","edition":"1886",
  "pages":[850,851,852]},
 "websters_international_1907":{
  "path":"Dictionary-PDFs/webstersinternat01webs/webstersinternat01webs.pdf",
  "title":"Webster's International Dictionary of the English Language, Volume I","edition":"1907",
  "pages":[957,958,959]},
 "websters_reliable_1911":{
  "path":"Dictionary-PDFs/webstersreliable00webs/webstersreliable00webs.pdf",
  "title":"Webster's Reliable Dictionary for Home, School and Office","edition":"1911",
  "pages":[286,287]},
}
api=HfApi(token=TOKEN)
available=set(api.list_repo_files(repo_id=REPO,repo_type="dataset",revision=REVISION))
results={}
for key,meta in SOURCES.items():
 path=meta["path"]
 if path not in available: raise RuntimeError(f"Missing PDF: {path}")
 local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=REVISION,token=TOKEN)
 raw=Path(local).read_bytes()
 doc=fitz.open(local)
 pages=[]
 for number in meta["pages"]:
  if number<1 or number>len(doc): continue
  page=doc.load_page(number-1)
  text=page.get_text("text",sort=True)
  pages.append({
   "pdf_page":number,
   "printed_page_number_candidates":re.findall(r"(?m)^\s*(\d{1,4})\s*$",text)[:5],
   "light_occurrences":len(re.findall(r"\blight\b",text,re.I)),
   "word_count":len(re.findall(r"\b\w+\b",text)),
   "text":text,
  })
 doc.close()
 results[key]={
  "title":meta["title"],"edition":meta["edition"],"source_path":path,
  "sha256":hashlib.sha256(raw).hexdigest(),"pages":pages,
 }
report={
 "schema":"boku_webster_light_page_extract_v1",
 "source_repository":REPO,"private_mirror_revision":REVISION,
 "dictionaries":results,
 "rights_note":"Historical editions; public-domain evidence is documented in docs/DICTIONARY_PDF_SOURCE_REVIEW_2026-12-18.md.",
 "limitations":["These are page-level extracts, not validated entry segmentation.","The page ranges were selected from the targeted Light locator audit; verify exact entry boundaries manually."],
 "production_import":False,
}
out=Path("light-webster-pages");out.mkdir(exist_ok=True)
(out/"light-webster-pages.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps({k:{"pages":[{"pdf_page":p["pdf_page"],"light_occurrences":p["light_occurrences"],"word_count":p["word_count"]} for p in v["pages"]]} for k,v in results.items()},indent=2))

# Trigger the targeted page-extraction workflow.
