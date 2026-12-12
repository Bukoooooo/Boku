#!/usr/bin/env python3
"""Compare Linguabase core/full definition coverage for Boku targets without exporting text."""
from __future__ import annotations
import hashlib,json,os,statistics
from collections import Counter,defaultdict
from datetime import datetime,timezone
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import HfApi,hf_hub_download
REPO="Gwizdo/Boku-Datasets"; TOKEN=os.environ.get("HF_TOKEN")
REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
if not TOKEN: raise SystemExit("HF_TOKEN is not configured.")
def norm(x): return " ".join(str(x or "").strip().casefold().split())
def sha(x): return hashlib.sha256(x.encode("utf-8")).hexdigest()
with open("vocabulary.json",encoding="utf-8") as h: vocab=json.load(h)
with open("word-families.json",encoding="utf-8") as h: families=json.load(h)
targets={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
targets|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}
api=HfApi(token=TOKEN)
def audit(tier):
 path=f"Linguabase/definitions/definitions.{tier}.parquet"
 local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=REVISION,token=TOKEN)
 pf=pq.ParquetFile(local); values=defaultdict(list); row=0; lengths=[]; counts=Counter()
 for batch in pf.iter_batches(batch_size=10000,columns=["word","definition"]):
  d=batch.to_pydict()
  for word,definition in zip(d["word"],d["definition"]):
   row+=1; w=norm(word)
   if w not in targets: continue
   text=str(definition or "")
   values[w].append({"hash":sha(text),"length":len(text),"nonempty":bool(text.strip()),
     "brace_pairs":text.count("{"),"angle_tokens":text.count("<")})
   lengths.append(len(text)); counts["target_rows"]+=1
   if not text.strip(): counts["empty_definitions"]+=1
   if "{" in text: counts["definitions_with_braces"]+=1
   if "<" in text: counts["definitions_with_angle_brackets"]+=1
 duplicates={w:v for w,v in values.items() if len(v)>1}
 duplicate_identical=sum(len({x["hash"] for x in rows})==1 for rows in duplicates.values())
 duplicate_conflicting=len(duplicates)-duplicate_identical
 return {"file":path,"rows_in_file":pf.metadata.num_rows,"target_rows":counts["target_rows"],
   "unique_target_words":len(values),"duplicate_word_keys":len(duplicates),
   "duplicate_rows":sum(len(v) for v in duplicates.values()),
   "duplicate_rows_beyond_first":sum(len(v)-1 for v in duplicates.values()),
   "duplicate_groups_identical_payload":duplicate_identical,
   "duplicate_groups_conflicting_payload":duplicate_conflicting,
   "empty_definitions":counts["empty_definitions"],
   "definitions_with_braces":counts["definitions_with_braces"],
   "definitions_with_angle_brackets":counts["definitions_with_angle_brackets"],
   "definition_length_chars":{"median":statistics.median(lengths) if lengths else 0,
      "p90":sorted(lengths)[int(.9*(len(lengths)-1))] if lengths else 0,
      "max":max(lengths,default=0)},
   "values":values}
core=audit("core"); full=audit("full")
core_values=core.pop("values"); full_values=full.pop("values")
ck=set(core_values); fk=set(full_values); shared=ck&fk
exact=0; changed=0
for w in shared:
 ch={x["hash"] for x in core_values[w]}; fh={x["hash"] for x in full_values[w]}
 if ch==fh: exact+=1
 else: changed+=1
full_only=fk-ck
report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),"source_revision":REVISION,
 "target_word_count":len(targets),"core":core,"full":full,
 "coverage_comparison":{"core_only_target_words":len(ck-fk),"full_only_target_words":len(full_only),
   "full_only_unique_words":sum(len(full_values[w])==1 for w in full_only),
   "full_only_duplicate_words":sum(len(full_values[w])>1 for w in full_only),
   "full_only_duplicate_rows":sum(max(0,len(full_values[w])-1) for w in full_only),
   "shared_target_words":len(shared),"shared_words_with_identical_definition_hash_sets":exact,
   "shared_words_with_different_definition_hash_sets":changed},
 "raw_lexical_forms_or_definition_text_exported":False,
 "interpretation":"Only aggregate coverage, duplicate, length and hash-equality metrics are exported. Definition text and word forms are never emitted."}
out=Path("linguabase-definition-tier-audit");out.mkdir(exist_ok=True)
(out/"definition-tier-audit.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
lines=["# Linguabase definition tier audit","",f"- Source revision: {REVISION}",f"- Boku target words: {len(targets):,}","","| Metric | Core | Full |","|---|---:|---:|"]
for k in ["rows_in_file","target_rows","unique_target_words","duplicate_word_keys","duplicate_rows_beyond_first","empty_definitions"]:
 lines.append(f"| {k} | {core[k]:,} | {full[k]:,} |")
lines += ["","## Cross-tier comparison","",
 f"- Shared target words: {len(shared):,}",
 f"- Core-only target words: {len(ck-fk):,}",
 f"- Full-only target words: {len(fk-ck):,}",
 f"- Shared words with identical definition hash sets: {exact:,}",
 f"- Shared words with differing definition hash sets: {changed:,}",
 "","No word forms or definition text are included."]
(out/"definition-tier-audit.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2))
