#!/usr/bin/env python3
"""Locate Light in Webster PDFs; OCR image-only pages when text extraction is absent."""
from __future__ import annotations
import hashlib, json, os, re, unicodedata
from pathlib import Path
import fitz
import pytesseract
from PIL import Image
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

def context_snippets(text):
    lines=unicodedata.normalize("NFKC",text or "").splitlines()
    out=[]
    for i,line in enumerate(lines):
        if FLEX_LIGHT.search(line):
            snippet="\n".join(lines[max(0,i-3):min(len(lines),i+8)]).strip()
            if snippet and snippet not in out: out.append(snippet)
    return out

def ocr_page(page):
    pix=page.get_pixmap(matrix=fitz.Matrix(2.0,2.0),alpha=False)
    image=Image.frombytes("RGB",[pix.width,pix.height],pix.samples)
    text=pytesseract.image_to_string(image,config="--psm 6")
    data=pytesseract.image_to_data(image,config="--psm 6",output_type=pytesseract.Output.DICT)
    conf=[]
    for raw,word in zip(data.get("conf",[]),data.get("text",[])):
        try:
            value=float(raw)
            if word.strip() and value>=0: conf.append(value)
        except (TypeError,ValueError):
            pass
    return text,(sum(conf)/len(conf) if conf else None)

def inspect_pdf(path):
    doc=fitz.open(path)
    page_count=len(doc)
    pages_with_text=0
    no_text_pages=[]
    text_matches=[]
    ocr_matches=[]
    top_pages=[]
    for index in range(page_count):
        page=doc.load_page(index)
        text=unicodedata.normalize("NFKC",page.get_text("text") or "")
        if text.strip():
            pages_with_text+=1
            matches=list(FLEX_LIGHT.finditer(text))
            if matches:
                snippets=context_snippets(text)
                text_matches.append({"page":index+1,"occurrence_count":len(matches),"snippets":snippets[:20]})
                top_pages.append({"page":index+1,"occurrence_count":len(matches)})
        else:
            no_text_pages.append(index+1)
            ocr_text,mean_conf=ocr_page(page)
            matches=list(FLEX_LIGHT.finditer(ocr_text))
            if matches:
                ocr_matches.append({"page":index+1,"occurrence_count":len(matches),
                                    "mean_ocr_confidence":mean_conf,
                                    "snippets":context_snippets(ocr_text)[:20]})
    doc.close()
    top_pages.sort(key=lambda x:(-x["occurrence_count"],x["page"]))
    return {
      "page_count":page_count,
      "pages_with_extractable_text":pages_with_text,
      "no_text_page_count":len(no_text_pages),
      "no_text_pages":no_text_pages,
      "text_layer_light_matches":text_matches,
      "ocr_light_matches":ocr_matches,
      "top_text_occurrence_pages":top_pages[:12],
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
 "schema":"boku_webster_light_entry_context_v4",
 "repository":REPO,"private_mirror_revision":REVISION,"dictionaries":results,
 "rights_note":"Historical Webster editions; see docs/DICTIONARY_PDF_SOURCE_REVIEW_2026-12-18.md for public-domain evidence and source citations.",
 "limitations":["OCR was run only on pages with no extractable text layer.","OCR matches are candidate locators and require human verification against the page layout.","Only Light-matching contexts and the page numbers of image-only pages are retained; whole-book text is not exported."],
 "production_import":False,
}
out=Path("light-webster-entries");out.mkdir(exist_ok=True)
(out/"light-webster-entries.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps({"revision":REVISION,"dictionaries":{
 k:{"pages":v["page_count"],"pages_with_text":v["pages_with_extractable_text"],
    "no_text_page_count":v["no_text_page_count"],
    "text_layer_light_match_pages":[x["page"] for x in v["text_layer_light_matches"]],
    "ocr_light_match_pages":[x["page"] for x in v["ocr_light_matches"]]}
 for k,v in results.items()}},indent=2))

# Re-run with OCR enabled for image-only pages.
