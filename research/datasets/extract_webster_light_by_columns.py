#!/usr/bin/env python3
"""Extract Light entries from Webster pages using fixed column bins and OCR fallback."""
from __future__ import annotations
import hashlib,json,os,re,statistics
from pathlib import Path
import fitz,pytesseract
from PIL import Image
from huggingface_hub import HfApi,hf_hub_download
from detect_dictionary_columns import detect_column_bands

REPO="Gwizdo/Boku-Datasets"
REVISION="c45d802690ddd62a83dcc2abe3a25fe7432d18cd"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN:raise SystemExit("HF_TOKEN is required")
SOURCES={
 "websters_complete_1886":{"path":"Dictionary-PDFs/websterscomplete00webs/websterscomplete00webs.pdf","pages":[850,851,852,958],"columns":3},
 "websters_international_1907":{"path":"Dictionary-PDFs/webstersinternat01webs/webstersinternat01webs.pdf","pages":[957,958],"columns":3},
 "websters_reliable_1911":{"path":"Dictionary-PDFs/webstersreliable00webs/webstersreliable00webs.pdf","pages":[286],"columns":2},
}

# Accept explicit dictionary POS labels, or a clean standalone heading.
# Deliberately reject lowercase prose such as "light, and anchored..." and
# fragments such as "light." which were false positives in earlier runs.
EXPLICIT_ENTRY = re.compile(
    r"^Light(?:\\s*\\(lit\\))?\\s*,\\s*"
    r"(?:n\\.?|a\\.?|adj\\.?|adv\\.?|"
    r"v\\.?\\s*(?:t\\.?|i\\.?|t\\.?\\s*i\\.?|i\\.?\\s*t\\.?)?)"
    r"(?:\\s|$)",
    re.IGNORECASE,
)
ISOLATED_TITLE = re.compile(r"^Light(?:\\s*\\(lit\\))?$")
ISOLATED_SMALLCAPS = re.compile(r"^LIGHT$")

def classify_headword_line(line):
    """Return a reviewable candidate class, never an approval decision."""
    value=" ".join(line.strip().split())
    if EXPLICIT_ENTRY.match(value):
        return "explicit_pos_entry"
    if ISOLATED_SMALLCAPS.match(value):
        return "standalone_small_caps_heading"
    if ISOLATED_TITLE.match(value):
        return "standalone_title_case_heading"
    return None

def _test_headword_classifier():
    positives={
        "LIGHT":"standalone_small_caps_heading",
        "Light":"standalone_title_case_heading",
        "Light (lit)":"standalone_title_case_heading",
        "Light (lit), n. [A S. leoht":"explicit_pos_entry",
        "Light, a. not heavy":"explicit_pos_entry",
        "Light, adv. lightly":"explicit_pos_entry",
        "Light, v. t. to set fire":"explicit_pos_entry",
        "Light, v. i. to descend":"explicit_pos_entry",
    }
    negatives=[
        "light, and anchored off shore, to guide seamen; —",
        "light.",
        "light a fire, to kindle the material of a fire.",
        "Light-hearted",
        "Light-handed",
        "Light, and the surrounding text",
    ]
    for line,expected in positives.items():
        assert classify_headword_line(line)==expected,(line,classify_headword_line(line))
    for line in negatives:
        assert classify_headword_line(line) is None,(line,classify_headword_line(line))

_test_headword_classifier()

def extract_columns_by_bands(page,bands):
 # Detector bands describe dense text regions, but the gaps between them can
 # contain the first/last glyphs of a headword. Split each gap at its midpoint
 # so every word centre is assigned to its nearest detected column instead of
 # silently dropping words in the gutter.
 assignment_bands=[]
 for idx,(left,right) in enumerate(bands):
  assign_left=left if idx==0 else (bands[idx-1][1]+left)/2
  assign_right=right if idx==len(bands)-1 else (right+bands[idx+1][0])/2
  assignment_bands.append((assign_left,assign_right))
 bins=[[] for _ in bands]
 for w in page.get_text("words",sort=False):
  x0,y0,x1,y1,word,block_no,line_no,word_no=w
  center=(x0+x1)/2
  for idx,(left,right) in enumerate(assignment_bands):
   if left <= center <= right:
    bins[idx].append({"x0":x0,"y0":y0,"x1":x1,"text":word,"block":block_no,"line":line_no,"word":word_no})
    break
 result=[]
 for idx,words in enumerate(bins,1):
  grouped={}
  for w in words:
   key=(w["block"],w["line"])
   grouped.setdefault(key,[]).append(w)
  lines=[]
  for key,group in grouped.items():
   group.sort(key=lambda x:x["x0"])
   lines.append({"y0":min(x["y0"] for x in group),"text":" ".join(x["text"] for x in group)})
  lines.sort(key=lambda x:x["y0"])
  text_lines=[x["text"] for x in lines]
  contexts=[]
  for i,line in enumerate(text_lines):
   candidate_type=classify_headword_line(line)
   if candidate_type:
    contexts.append({"line_index":i,"headword_line":line,"candidate_type":candidate_type,
                     "context_lines":text_lines[max(0,i-2):min(len(text_lines),i+100)]})
  result.append({"column":idx,"bounds":[round(bands[idx-1][0],2),round(bands[idx-1][1],2)],
                 "assignment_bounds":[round(assignment_bands[idx-1][0],2),round(assignment_bands[idx-1][1],2)],
                 "word_count":len(words),"line_count":len(lines),
                 "headword_candidate_count":len(contexts),"headword_contexts":contexts,
                 "column_text":"\\n".join(text_lines)})
 return result


def extract_fixed_columns(page,column_count):
 width=page.rect.width
 step=width/column_count
 bands=[(idx*step,(idx+1)*step) for idx in range(column_count)]
 return extract_columns_by_bands(page,bands)

def ocr_page(page,psm):
 pix=page.get_pixmap(matrix=fitz.Matrix(3,3),alpha=False)
 image=Image.frombytes("RGB",[pix.width,pix.height],pix.samples)
 config=f"--psm {psm}"
 text=pytesseract.image_to_string(image,config=config,timeout=180)
 data=pytesseract.image_to_data(image,config=config,output_type=pytesseract.Output.DICT,timeout=180)
 conf=[]
 for raw,word in zip(data.get("conf",[]),data.get("text",[])):
  try:
   value=float(raw)
   if word.strip() and value>=0:conf.append(value)
  except (TypeError,ValueError):pass
 return text,(sum(conf)/len(conf) if conf else None)

api=HfApi(token=TOKEN)
available=set(api.list_repo_files(repo_id=REPO,repo_type="dataset",revision=REVISION))
results={}
for name,meta in SOURCES.items():
 path=meta["path"]
 if path not in available:raise RuntimeError(f"Missing {path}")
 local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=REVISION,token=TOKEN)
 doc=fitz.open(local);pages=[]
 for number in meta["pages"]:
  page=doc.load_page(number-1)
  pdf_words=page.get_text("words",sort=False)
  proposed_bands=detect_column_bands(pdf_words,page.rect.width)
  item={"pdf_page":number,"page_size":[round(page.rect.width,1),round(page.rect.height,1)],
        "fixed_columns":extract_fixed_columns(page,meta["columns"]),
        "experimental_geometry_bands":[[round(a,2),round(b,2)] for a,b in proposed_bands],
        "experimental_geometry_word_counts":[sum(1 for w in pdf_words if a <= (w[0]+w[2])/2 <= b)
                                             for a,b in proposed_bands],
        "experimental_geometry_columns":extract_columns_by_bands(page,proposed_bands),
        "experimental_geometry_only":True}
  item["text_layer_text"]=page.get_text("text")
  item["ocr_versions"]={}
  psm_list=[4,6] if name=="websters_reliable_1911" else [3]
  for psm in psm_list:
   text,conf=ocr_page(page,psm)
   lines=text.splitlines()
   matches=[]
   for i,line in enumerate(lines):
    if re.search(r"(?i)\\blight\\b",line):
     matches.append({"line_index":i,"context_lines":lines[max(0,i-4):min(len(lines),i+20)]})
   item["ocr_versions"][str(psm)]={"mean_confidence":conf,"light_match_count":len(matches),
                                    "light_contexts":matches[:20],"text":text}
  pages.append(item)
 doc.close()
 results[name]={"source_path":path,"sha256":hashlib.sha256(Path(local).read_bytes()).hexdigest(),"pages":pages}
report={
 "schema":"boku_webster_light_column_extraction_v1",
 "repository":REPO,"revision":REVISION,"dictionaries":results,
 "limitations":["Fixed-width column bins are a first-pass heuristic and must be visually checked.",
                "Experimental geometry columns are diagnostic only; compare their extracted text and boundaries with page images before treating any candidate as verified.",
                "Some PDF text layers may merge columns or provide unreliable word coordinates.",
                "OCR variants are alternatives, not validated transcription; compare them with the page images and text layer.",
                "Candidate classes identify likely headword lines only; they do not validate entry boundaries, senses, or transcription."],
 "production_import":False,
}
out=Path("webster-light-column-extraction");out.mkdir(exist_ok=True)
image_dir=out/"page-images";image_dir.mkdir(exist_ok=True)
for source_name,source_data in results.items():
 pdf_local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=source_data["source_path"],revision=REVISION,token=TOKEN)
 with fitz.open(pdf_local) as image_doc:
  for page_data in source_data["pages"]:
   image_page=image_doc.load_page(page_data["pdf_page"]-1)
   image_page.get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).save(str(image_dir/f"{source_name}_p{page_data['pdf_page']}.png"))
(out/"webster-light-column-extraction.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\\n",encoding="utf-8")
print(json.dumps({name:[{"page":p["pdf_page"],"columns":[{"column":c["column"],"words":c["word_count"],"headword_hits":c["headword_candidate_count"]} for c in p["fixed_columns"]],
                         "ocr_matches":{psm:{"confidence":x["mean_confidence"],"matches":x["light_match_count"]} for psm,x in p.get("ocr_versions",{}).items()}}
                        for p in value["pages"]] for name,value in results.items()},indent=2))
