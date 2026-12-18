#!/usr/bin/env python3
"""Probe PDF block geometry and column order on known Webster Light entry pages."""
from __future__ import annotations
import hashlib,json,os,re,statistics
from pathlib import Path
import fitz
from huggingface_hub import HfApi,hf_hub_download

REPO="Gwizdo/Boku-Datasets"
REVISION="c45d802690ddd62a83dcc2abe3a25fe7432d18cd"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN:raise SystemExit("HF_TOKEN is required")
SOURCES={
 "websters_complete_1886":{"path":"Dictionary-PDFs/websterscomplete00webs/websterscomplete00webs.pdf","pages":[850,851,852]},
 "websters_international_1907":{"path":"Dictionary-PDFs/webstersinternat01webs/webstersinternat01webs.pdf","pages":[957,958]},
 "websters_reliable_1911":{"path":"Dictionary-PDFs/webstersreliable00webs/webstersreliable00webs.pdf","pages":[286]},
}
def clean(s):return re.sub(r"\s+"," ",s or "").strip()

def extract_blocks(page):
 data=page.get_text("dict",sort=False)
 blocks=[]
 for block in data.get("blocks",[]):
  if block.get("type")!=0:continue
  lines=[]
  sizes=[];fonts=[];flags=[]
  for line in block.get("lines",[]):
   spans=line.get("spans",[])
   txt="".join(s.get("text","") for s in spans).strip()
   if txt:lines.append(txt)
   for s in spans:
    if s.get("text","").strip():
     sizes.append(round(float(s.get("size",0)),2))
     fonts.append(str(s.get("font","")))
     flags.append(int(s.get("flags",0)))
  text="\n".join(lines).strip()
  if not text:continue
  x0,y0,x1,y1=block.get("bbox",[0,0,0,0])
  blocks.append({"bbox":[round(x0,1),round(y0,1),round(x1,1),round(y1,1)],
                 "x_center":round((x0+x1)/2,1),"x0":round(x0,1),
                 "y0":round(y0,1),"y1":round(y1,1),
                 "line_count":len(lines),"char_count":len(text),
                 "font_sizes":sorted(set(sizes)),
                 "font_names":sorted(set(fonts)),
                 "font_flags":sorted(set(flags)),
                 "text":text})
 return blocks

def cluster_columns(blocks,page_width):
 ordered=sorted(blocks,key=lambda b:b["x0"])
 clusters=[]
 threshold=max(28,page_width*0.045)
 for block in ordered:
  if not clusters:
   clusters.append([block]);continue
  centers=[x["x0"] for x in clusters[-1]]
  center=statistics.median(centers)
  if abs(block["x0"]-center)<=threshold:
   clusters[-1].append(block)
  else:
   clusters.append([block])
 # Merge clusters that are clearly adjacent fragments of the same column.
 merged=[]
 for cluster in clusters:
  if merged and abs(statistics.median([x["x0"] for x in cluster])-statistics.median([x["x0"] for x in merged[-1]]))<threshold*1.5:
   merged[-1].extend(cluster)
  else:merged.append(cluster)
 result=[]
 for i,cluster in enumerate(merged,1):
  cluster=sorted(cluster,key=lambda b:(b["y0"],b["x0"]))
  text="\n".join(b["text"] for b in cluster)
  lines=text.splitlines()
  head_hits=[]
  for j,line in enumerate(lines):
   if re.match(r"(?i)^\s*light(?:\s*\(lit\))?(?:\s*[,.;:]|\s+(?:n|a|v|adv)\b|$)",line.strip()):
    head_hits.append({"line_index":j,"line":line,"context_lines":lines[max(0,j-2):min(len(lines),j+45)]})
  result.append({"column":i,"block_count":len(cluster),
                 "x0_range":[min(b["x0"] for b in cluster),max(b["x0"] for b in cluster)],
                 "y0_range":[min(b["y0"] for b in cluster),max(b["y1"] for b in cluster)],
                 "headword_like_line_count":len(head_hits),
                 "headword_contexts":head_hits,
                 "column_text":text})
 return result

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
  blocks=extract_blocks(page)
  columns=cluster_columns(blocks,page.rect.width)
  pages.append({"pdf_page":number,"page_size":[round(page.rect.width,1),round(page.rect.height,1)],
                "block_count":len(blocks),"columns":columns,
                "block_preview":[{k:b[k] for k in ["bbox","line_count","font_sizes","font_names","font_flags","text"]} for b in blocks[:60]]})
 doc.close()
 results[name]={"source_path":path,"sha256":hashlib.sha256(Path(local).read_bytes()).hexdigest(),"pages":pages}
report={
 "schema":"boku_webster_light_column_layout_probe_v1",
 "revision":REVISION,"repository":REPO,"dictionaries":results,
 "limitations":["Column clustering is heuristic and needs review against the scanned page image.","Font flags and font names are diagnostic; do not assume bold metadata is reliable.","This probe covers only known Light entry pages and is not a general parser."],
 "production_import":False,
}
out=Path("webster-light-column-layout");out.mkdir(exist_ok=True)
(out/"webster-light-column-layout.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps({name:[{"page":p["pdf_page"],"blocks":p["block_count"],"columns":len(p["columns"]),
                         "headword_hits":[{"column":c["column"],"hits":c["headword_like_line_count"]} for c in p["columns"] if c["headword_like_line_count"]]}
                        for p in value["pages"]] for name,value in results.items()},indent=2))

# Trigger the column-aware Light layout probe.
