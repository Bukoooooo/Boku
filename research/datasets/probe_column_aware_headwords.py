#!/usr/bin/env python3
"""Validate headword candidates after fixed-width column separation."""
from __future__ import annotations
import hashlib,json,os,re
from pathlib import Path
import fitz
from huggingface_hub import HfApi,hf_hub_download

REPO="Gwizdo/Boku-Datasets"
REVISION="c45d802690ddd62a83dcc2abe3a25fe7432d18cd"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN:raise SystemExit("HF_TOKEN is required")
SAMPLE=["aaron","aba","abandoned","able","abortion","delhi","engineering","experiment","facing","fuck","lining","pervert","pleasant","power","proper","yell","yours","zombie","zone","zoom","light"]
PDFS={
 "websters_complete_1886":"Dictionary-PDFs/websterscomplete00webs/websterscomplete00webs.pdf",
 "websters_international_1907":"Dictionary-PDFs/webstersinternat01webs/webstersinternat01webs.pdf",
}
POS_RE=re.compile(r"\b(?:n|v|a|adv|adj|vt|vi|prep|pron|conj|interj)\.",re.I)
NUMBER_RE=re.compile(r"(?:^|\s)(?:\(?\d{1,2}[.)]|[ivx]{1,5}[.)])\s",re.I)
ETY_RE=re.compile(r"\b(?:from|derived from|etymology|origin|A\.S\.|L\.|Gr\.|OF\.)\b",re.I)

def extract_lines(page):
 width=page.rect.width;columns=[{} for _ in range(3)]
 for w in page.get_text("words",sort=False):
  x0,y0,x1,y1,word,block_no,line_no,word_no=w
  col=min(2,max(0,int(((x0+x1)/2)/(width/3))))
  key=(block_no,line_no)
  columns[col].setdefault(key,[]).append((x0,y0,word))
 result=[]
 for ci,groups in enumerate(columns):
  lines=[]
  for key,words in groups.items():
   words.sort(key=lambda x:x[0])
   lines.append({"y0":min(x[1] for x in words),"text":" ".join(x[2] for x in words)})
  lines.sort(key=lambda x:x["y0"])
  result.append(lines)
 return result

def inspect_pdf(path):
 doc=fitz.open(path)
 per_word={w:[] for w in SAMPLE}
 for page_index in range(len(doc)):
  page=doc.load_page(page_index)
  columns=extract_lines(page)
  for col_index,lines in enumerate(columns,1):
   for i,item in enumerate(lines):
    line=item["text"].strip()
    m=re.match(r"^([A-Za-z][A-Za-z'’-]*)",line)
    if not m:continue
    word=m.group(1).lower()
    if word not in per_word:continue
    context=[x["text"] for x in lines[i:min(len(lines),i+12)]]
    joined=" ".join(context)
    pos_hits=len(POS_RE.findall(joined))
    num_hits=len(NUMBER_RE.findall(joined))
    ety_hits=len(ETY_RE.findall(joined))
    same_line_pos=bool(POS_RE.search(line))
    score=5+(4 if same_line_pos else 0)+min(pos_hits,3)*2+min(num_hits,4)+min(ety_hits,2)
    per_word[word].append({"page":page_index+1,"column":col_index,"score":score,
                           "same_line_pos":same_line_pos,"pos_hits":pos_hits,
                           "numbered_sense_hits":num_hits,"etymology_hits":ety_hits,
                           "headword_line":line,"context_lines":context})
 doc.close()
 results={}
 for word,candidates in per_word.items():
  candidates.sort(key=lambda x:(-x["score"],-int(x["same_line_pos"]),-x["numbered_sense_hits"],x["page"],x["column"]))
  results[word]={"candidate_count":len(candidates),"top_candidates":candidates[:3]}
 return results

api=HfApi(token=TOKEN)
available=set(api.list_repo_files(repo_id=REPO,repo_type="dataset",revision=REVISION))
results={}
for name,path in PDFS.items():
 if path not in available:raise RuntimeError(f"Missing {path}")
 local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=REVISION,token=TOKEN)
 results[name]={"source_path":path,"sha256":hashlib.sha256(Path(local).read_bytes()).hexdigest(),
                "sample":inspect_pdf(local)}
report={
 "schema":"boku_column_aware_headword_validation_v1",
 "repository":REPO,"revision":REVISION,"sample_words":SAMPLE,
 "dictionaries":results,
 "limitations":["Three equal-width columns are a first-pass layout assumption; some pages have nonstandard layout or blocks crossing column boundaries.",
                "A word at the beginning of a line can still be part of a definition; human review is required.",
                "The sample is a diagnostic, not a coverage estimate."],
 "production_import":False,
}
out=Path("column-aware-headword-validation");out.mkdir(exist_ok=True)
(out/"column-aware-headword-validation.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps({name:{w:{"candidate_count":v["candidate_count"],"top":v["top_candidates"][0] if v["top_candidates"] else None} for w,v in result["sample"].items()} for name,result in results.items()},indent=2))

# Trigger the column-aware headword validation workflow.
