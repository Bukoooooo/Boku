#!/usr/bin/env python3
"""Inspect front/back matter of the uploaded image-only Large Dictionary PDF."""
from __future__ import annotations
import hashlib,json,os,re
from pathlib import Path
import fitz,pytesseract
from PIL import Image
from huggingface_hub import HfApi,hf_hub_download

REPO="Gwizdo/Boku-Datasets"
REVISION="c45d802690ddd62a83dcc2abe3a25fe7432d18cd"
PATH="Dictionary-PDFs/largedictionary/largedictionary.pdf"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is required")

def ocr_page(page):
 pix=page.get_pixmap(matrix=fitz.Matrix(2,2),alpha=False)
 image=Image.frombytes("RGB",[pix.width,pix.height],pix.samples)
 text=pytesseract.image_to_string(image,config="--psm 6")
 data=pytesseract.image_to_data(image,config="--psm 6",output_type=pytesseract.Output.DICT)
 conf=[]
 for raw,word in zip(data.get("conf",[]),data.get("text",[])):
  try:
   value=float(raw)
   if word.strip() and value>=0:conf.append(value)
  except (TypeError,ValueError):pass
 return text,(sum(conf)/len(conf) if conf else None)

api=HfApi(token=TOKEN)
available=set(api.list_repo_files(repo_id=REPO,repo_type="dataset",revision=REVISION))
if PATH not in available:raise RuntimeError(f"Missing PDF {PATH}")
local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=PATH,revision=REVISION,token=TOKEN)
raw=Path(local).read_bytes()
doc=fitz.open(local)
page_count=len(doc)
metadata=doc.metadata
page_numbers=sorted(set(list(range(1,min(13,page_count+1)))+list(range(max(1,page_count-2),page_count+1))))
pages=[]
for number in page_numbers:
 page=doc.load_page(number-1)
 text_layer=page.get_text("text")
 ocr_text,confidence=ocr_page(page)
 pages.append({
  "pdf_page":number,
  "text_layer_characters":len(text_layer.strip()),
  "embedded_image_count":len(page.get_images(full=True)),
  "ocr_mean_confidence":confidence,
  "ocr_text":ocr_text,
  "rights_metadata_hits":sorted(set(re.findall(r"(?i)copyright|©|publisher|published|edition|isbn|author|printed|public domain|all rights|permission|license|licence",ocr_text))),
 })
doc.close()
report={
 "schema":"boku_large_dictionary_front_matter_audit_v1",
 "repository":REPO,"revision":REVISION,"source_path":PATH,
 "sha256":hashlib.sha256(raw).hexdigest(),"size_bytes":len(raw),
 "page_count":page_count,"pdf_metadata":metadata,
 "inspected_pdf_pages":page_numbers,"pages":pages,
 "limitations":["OCR was applied to selected front-matter and final pages only.","OCR text is a locator and may contain recognition errors; verify against page images before deciding title, edition, or rights.","No dictionary definitions or vocabulary entries were extracted."],
 "production_import":False,
}
out=Path("large-dictionary-front-matter");out.mkdir(exist_ok=True)
(out/"large-dictionary-front-matter.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps({
 "page_count":page_count,"size_bytes":len(raw),"sha256":report["sha256"],
 "pdf_metadata":metadata,
 "pages":[{"page":p["pdf_page"],"ocr_mean_confidence":p["ocr_mean_confidence"],
           "rights_metadata_hits":p["rights_metadata_hits"],
           "text_preview":p["ocr_text"][:500]} for p in pages]
},indent=2,ensure_ascii=False))

# Trigger the front-matter audit workflow.
