#!/usr/bin/env python3
"""Validate entry-line candidate precision on a 20-word stratified Boku sample."""
from __future__ import annotations
import hashlib,json,os,re
from collections import defaultdict
from pathlib import Path
import fitz
from huggingface_hub import HfApi,hf_hub_download

REPO="Gwizdo/Boku-Datasets"
REVISION="c45d802690ddd62a83dcc2abe3a25fe7432d18cd"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is required")
PDFS={
 "websters_complete_1886":"Dictionary-PDFs/websterscomplete00webs/websterscomplete00webs.pdf",
 "websters_international_1907":"Dictionary-PDFs/webstersinternat01webs/webstersinternat01webs.pdf",
}
STOPWORDS={"a","an","and","are","as","at","be","been","being","but","by","can","do","does","for","from","had","has","have","he","her","his","i","if","in","into","is","it","its","me","my","no","not","of","on","or","our","she","so","that","the","their","them","there","they","this","to","us","was","we","were","what","when","where","which","who","will","with","you","your"}
OUT=Path("dictionary-entry-context-validation");OUT.mkdir(exist_ok=True)

def load_sample():
 rows=json.loads(Path("vocabulary.json").read_text(encoding="utf-8"))
 buckets=defaultdict(list)
 word_bucket={}
 for row in rows:
  if not isinstance(row,list) or len(row)<2: continue
  word=str(row[0]).strip().lower()
  if re.fullmatch(r"[a-z][a-z'’-]*",word):
   rank=str(row[1]);buckets[rank].append(word);word_bucket[word]=rank
 selected=[]
 for rank in sorted(buckets,key=lambda x:int(x) if x.isdigit() else 999):
  values=sorted(set(w for w in buckets[rank] if w not in STOPWORDS))
  take=min(4,len(values))
  if not take: continue
  if take==len(values): chosen=values
  elif take==1: chosen=[values[len(values)//2]]
  else:
   indices=sorted({round(i*(len(values)-1)/(take-1)) for i in range(take)})
   chosen=[values[i] for i in indices]
  selected.extend(chosen)
 selected=sorted(set(selected))
 if "light" not in selected: selected.append("light")
 return selected,word_bucket

def clean(s): return re.sub(r"\s+"," ",s or "").strip()

def inspect_pdf(path,words,buckets):
 doc=fitz.open(path)
 stats={w:[] for w in words}
 pattern=re.compile(r"\b(?:"+"|".join(re.escape(w) for w in sorted(words,key=len,reverse=True))+r")\b",re.I)
 for page_index in range(len(doc)):
  page=doc.load_page(page_index)
  text=page.get_text("text")
  present={m.group(0).lower() for m in pattern.finditer(text)}
  if not present: continue
  data=page.get_text("dict",sort=True)
  lines=[]
  for block in data.get("blocks",[]):
   for line in block.get("lines",[]):
    spans=line.get("spans",[])
    line_text=clean("".join(s.get("text","") for s in spans))
    if not line_text: continue
    first=next((s for s in spans if s.get("text","").strip()),{})
    bold=bool(int(first.get("flags",0))&16) or "bold" in str(first.get("font","")).lower()
    lines.append((line_text,bold))
  texts=[x[0] for x in lines]
  for i,(line,bold) in enumerate(lines):
   m=re.match(r"^([A-Za-z][A-Za-z'’-]*)",line)
   if not m: continue
   word=m.group(1).lower()
   if word not in present or word not in stats: continue
   context=texts[i:min(i+10,len(texts))]
   joined=" ".join(context)
   pos=len(re.findall(r"\b(?:n|v|adj|adv|prep|pron|conj|interj|vt|vi)\.",joined,re.I))
   numbered=len(re.findall(r"(?:^|\s)(?:\(?\d{1,2}[.)]|[ivx]{1,5}[.)])\s",joined,re.I))
   etym=len(re.findall(r"\b(?:etymology|origin|from the|<latin>|<greek>)\b",joined,re.I))
   score=pos*4+numbered*2+etym+int(bold)*3
   stats[word].append({"page":page_index+1,"score":score,"pos_label_hits":pos,
                       "numbered_sense_hits":numbered,"etymology_hits":etym,
                       "bold_flag":bold,"context_lines":context})
 doc.close()
 results={}
 for word,candidates in stats.items():
  candidates.sort(key=lambda x:(-x["score"],-x["numbered_sense_hits"],-x["pos_label_hits"],x["page"]))
  results[word]={
   "bucket":buckets.get(word,"light-extra"),
   "candidate_count":len(candidates),
   "top_candidates":candidates[:2],
  }
 return results

api=HfApi(token=TOKEN)
available=set(api.list_repo_files(repo_id=REPO,repo_type="dataset",revision=REVISION))
words,buckets=load_sample()
results={}
for name,path in PDFS.items():
 if path not in available: raise RuntimeError(f"Missing {path}")
 local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=REVISION,token=TOKEN)
 results[name]={"source_path":path,"sha256":hashlib.sha256(Path(local).read_bytes()).hexdigest(),
                "sample":inspect_pdf(local,words,buckets)}
report={
 "schema":"boku_dictionary_entry_context_validation_v1",
 "repository":REPO,"revision":REVISION,
 "sample_method":"4 evenly spaced non-function words from each of five Boku second-field buckets, plus Light",
 "sample_word_count":len(words),"sample_words":words,
 "dictionaries":results,
 "limitations":["Top candidate contexts are ranked by POS, numbered-sense, etymology, and bold signals; these are not validated headword boundaries.",
                "Multi-column page reading order may interleave unrelated text; human validation is required.",
                "Only a small sample is included; results are not a corpus-wide coverage estimate."],
 "production_import":False,
}
(OUT/"entry-context-validation.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps({"sample_word_count":len(words),"sample_words":words,
 "candidate_words":{name:sum(v["candidate_count"]>0 for v in result["sample"].values()) for name,result in results.items()},
 "report":str(OUT/"entry-context-validation.json")},indent=2))

# Trigger the 20-word context validation workflow.
