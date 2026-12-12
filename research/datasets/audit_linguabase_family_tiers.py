#!/usr/bin/env python3
"""Compare Linguabase core/full word-family tiers for Boku-scoped candidate volume."""
from __future__ import annotations
import hashlib, json, os, statistics
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import hf_hub_download

REPO="Gwizdo/Boku-Datasets"
REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN: raise SystemExit("HF_TOKEN is not configured.")
revision=REVISION
def norm(x): return " ".join(str(x or "").strip().casefold().split())
def hash_text(x): return hashlib.sha256(x.encode("utf-8")).hexdigest()
with open("vocabulary.json",encoding="utf-8") as h: vocab=json.load(h)
with open("word-families.json",encoding="utf-8") as h: families=json.load(h)
targets={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
targets|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}

def audit(tier):
    path=f"Linguabase/word_families/word_families.{tier}.parquet"
    local=hf_hub_download(repo_id=REPO,repo_type="dataset",filename=path,revision=revision,token=TOKEN)
    pf=pq.ParquetFile(local)
    target_anchors=set()
    pair_hashes=set()
    related_hashes=set()
    target_pair_hashes=set()
    target_related_hashes=set()
    target_anchor_new_relative_hashes=set()
    target_anchor_existing_relative_hashes=set()
    external_pair_hashes=set()
    external_related_hashes=set()
    degrees=[]
    counts=Counter()
    duplicate_pairs=0
    target_duplicate_pairs=0
    external_duplicate_pairs=0
    for batch in pf.iter_batches(batch_size=10000,columns=["word","relatives"]):
        d=batch.to_pydict()
        for word,relatives in zip(d["word"],d["relatives"]):
            anchor=norm(word)
            if not anchor or not relatives: continue
            anchor_target=anchor in targets
            if anchor_target:
                target_anchors.add(anchor)
                degrees.append(len(relatives))
                selected=enumerate(relatives)
            else:
                selected=((i,r) for i,r in enumerate(relatives) if r and norm(r) in targets)
            selected_count=0
            for _,relative in selected:
                rel=norm(relative)
                if not rel: continue
                selected_count+=1
                counts["candidate_edges"]+=1
                if anchor_target: counts["target_anchor_edges"]+=1
                else: counts["external_anchor_target_linked_edges"]+=1
                if rel==anchor:
                    counts["self_relations"]+=1
                    continue
                pair_hash=hash_text(anchor+"\0"+rel)
                if pair_hash in pair_hashes: duplicate_pairs+=1
                else: pair_hashes.add(pair_hash)
                related_hashes.add(hash_text(rel))
                if anchor_target:
                    if pair_hash in target_pair_hashes: target_duplicate_pairs+=1
                    else: target_pair_hashes.add(pair_hash)
                    target_related_hashes.add(hash_text(rel))
                    if rel in targets:
                        target_anchor_existing_relative_hashes.add(hash_text(rel))
                        counts["both_endpoints_in_boku_scope"]+=1
                    else:
                        target_anchor_new_relative_hashes.add(hash_text(rel))
                else:
                    if pair_hash in external_pair_hashes: external_duplicate_pairs+=1
                    else: external_pair_hashes.add(pair_hash)
                    external_related_hashes.add(hash_text(rel))
                    if rel in targets: counts["relative_endpoint_in_boku_scope"]+=1
            if not anchor_target and selected_count:
                counts["external_anchor_rows_linking_to_target"]+=1
    return {
      "file":path,"rows_in_file":pf.metadata.num_rows,
      "target_anchor_words_with_family_rows":len(target_anchors),
      "target_anchor_family_degree":{"median":statistics.median(degrees) if degrees else 0,
        "p90":sorted(degrees)[int(.9*(len(degrees)-1))] if degrees else 0,
        "max":max(degrees,default=0)},
      "candidate_edges_after_either_endpoint_filter":counts["candidate_edges"],
      "unique_directed_pairs":len(pair_hashes),
      "duplicate_pair_occurrences":duplicate_pairs,
      "unique_related_forms_hashed":len(related_hashes),
      "target_anchor_unique_directed_pairs":len(target_pair_hashes),
      "target_anchor_duplicate_pair_occurrences":target_duplicate_pairs,
      "target_anchor_unique_related_forms_hashed":len(target_related_hashes),
      "target_anchor_new_candidate_forms_hashed":len(target_anchor_new_relative_hashes),
      "target_anchor_existing_target_forms_hashed":len(target_anchor_existing_relative_hashes),
      "external_anchor_unique_directed_pairs":len(external_pair_hashes),
      "external_anchor_duplicate_pair_occurrences":external_duplicate_pairs,
      "external_anchor_unique_related_forms_hashed":len(external_related_hashes),
      "metrics":dict(sorted(counts.items()))
    }
report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),
 "source_revision":revision,"target_word_count":len(targets),
 "tiers":{"core":audit("core"),"full":audit("full")},
 "raw_lexical_forms_or_payloads_exported":False,
 "note":"Core and full tiers have different construction quality; this audit reports volume and duplicate structure, not linguistic correctness."}
out=Path("linguabase-family-tier-audit");out.mkdir(exist_ok=True)
(out/"family-tier-audit.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
lines=["# Linguabase family tier audit","",f"- Source revision: {revision}",f"- Boku target words: {len(targets):,}","","| Metric | Core | Full |","|---|---:|---:|"]
keys=["rows_in_file","target_anchor_words_with_family_rows","candidate_edges_after_either_endpoint_filter",
      "unique_directed_pairs","duplicate_pair_occurrences","unique_related_forms_hashed"]
for key in keys:
    lines.append(f"| {key} | {report['tiers']['core'][key]:,} | {report['tiers']['full'][key]:,} |")
lines += ["","No word forms or source payloads are included. Core is described by its README as the additionally cleaned, higher-quality tier."]
(out/"family-tier-audit.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2))
