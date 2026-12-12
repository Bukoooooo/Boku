#!/usr/bin/env python3
"""Compare MorphyNet and UniMorph derivations; emit aggregate metrics and locator-only review queue."""
from __future__ import annotations
import csv, hashlib, json, os, itertools
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from huggingface_hub import hf_hub_download, HfApi

REPO = "Gwizdo/Boku-Datasets"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
OUT = Path("dataset-audit")
OUT.mkdir(exist_ok=True)
api = HfApi(token=TOKEN)
revision = api.dataset_info(REPO).sha

def local(path):
    return hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                           revision=revision, token=TOKEN)

def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def read_morphynet():
    path = "MorphyNet/MorphyNet/eng.derivational.v1.tsv"
    pairs, pair_analyses, pair_rows, pair_hashes = set(), defaultdict(set), defaultdict(list), defaultdict(list)
    rows = malformed = empty = 0
    self_edges = []
    pos_paths, affixes, types = Counter(), Counter(), Counter()
    row_hashes = set()
    with open(local(path), encoding="utf-8", errors="replace", newline="") as h:
        for row_no, row in enumerate(csv.reader(h, delimiter="\t"), 1):
            if not row or all(not x.strip() for x in row):
                continue
            rows += 1
            raw = "\t".join(row)
            row_hash = digest(raw)
            row_hashes.add(row_hash)
            if len(row) != 6:
                malformed += 1
                continue
            base, derived, base_pos, derived_pos, affix, typ = [x.strip() for x in row]
            if not base or not derived:
                empty += 1
                continue
            key = (base.casefold(), derived.casefold())
            if key[0] == key[1]:
                self_edges.append({"dataset":"morphynet","row":row_no,"row_hash":row_hash,
                                   "pair_hash":digest("|".join(key)),"reason":"self_edge"})
            pairs.add(key)
            pair_analyses[key].add((base_pos, derived_pos, affix, typ))
            pair_rows[key].append(row_no)
            pair_hashes[key].append(row_hash)
            pos_paths[(base_pos, derived_pos)] += 1
            affixes[affix] += 1
            types[typ] += 1
    return {
        "path":path,"rows":rows,"unique_directed_pairs":len(pairs),
        "duplicate_pair_rows":rows-len(pairs),"malformed_rows":malformed,
        "empty_endpoint_rows":empty,"self_edges":len(self_edges),
        "pairs_with_multiple_analyses":sum(1 for v in pair_analyses.values() if len(v)>1),
        "unique_row_hashes":len(row_hashes),
        "pos_path_counts":{f"{a}:{b}":n for (a,b),n in pos_paths.items()},
        "top_affix_counts":affixes.most_common(30),"relation_type_counts":dict(types),
        "_pairs":pairs,"_analyses":pair_analyses,"_rows":pair_rows,"_hashes":pair_hashes,
        "_self_edges":self_edges
    }

def read_unimorph():
    path = "UniMorph/eng-master/eng.derivations.tsv"
    pairs, pair_analyses, pair_rows, pair_hashes = set(), defaultdict(set), defaultdict(list), defaultdict(list)
    rows = malformed = 0
    pos_paths, affixes = Counter(), Counter()
    with open(local(path), encoding="utf-8", errors="replace", newline="") as h:
        reader = csv.reader(h, delimiter="\t")
        first = next(reader, None)
        header = first == ["sense","nonsense","N:N","non-"]
        if not header and first:
            reader = itertools.chain([first],reader)
        for row_no, row in enumerate(reader, 2 if header else 1):
            if not row or all(not x.strip() for x in row):
                continue
            rows += 1
            raw = "\t".join(row)
            row_hash = digest(raw)
            if len(row) != 4:
                malformed += 1
                continue
            base, derived, pos_change, affix = [x.strip() for x in row]
            if not base or not derived:
                malformed += 1
                continue
            key = (base.casefold(),derived.casefold())
            pairs.add(key)
            pair_analyses[key].add((pos_change,affix))
            pair_rows[key].append(row_no)
            pair_hashes[key].append(row_hash)
            pos_paths[pos_change] += 1
            affixes[affix] += 1
    return {
        "path":path,"header_detected":header,"rows":rows,
        "unique_directed_pairs":len(pairs),"duplicate_pair_rows":rows-len(pairs),
        "malformed_rows":malformed,
        "pairs_with_multiple_analyses":sum(1 for v in pair_analyses.values() if len(v)>1),
        "pos_change_counts":dict(pos_paths),"top_affix_counts":affixes.most_common(30),
        "_pairs":pairs,"_analyses":pair_analyses,"_rows":pair_rows,"_hashes":pair_hashes
    }


def read_fixie_derivations(morphynet_pairs):
    root="English-Morpheme-Segmentation/English Morpheme Segmentation Dataset/"
    path=root+"fixie-morpheme-segmentations.csv"
    affix_path=root+"fixie-morpheme-affixes.csv"
    affix_classes=defaultdict(set)
    with open(local(affix_path),encoding="utf-8",newline="") as h:
        for row in csv.DictReader(h):
            affix_classes[row.get("morpheme","").strip().casefold()].add(
                row.get("class","").strip().casefold())
    eligible=[]
    excluded_inflectional=unclassified=malformed=0
    unclassified_queue=[]
    with open(local(path),encoding="utf-8",newline="") as h:
        for row_no,row in enumerate(csv.DictReader(h),2):
            roles=[x.strip().casefold() for x in row.get("structure","").split("+") if x.strip()]
            parts=[x.strip() for x in row.get("morphemes","").split("+") if x.strip()]
            if len(roles)!=2 or len(parts)!=2:
                continue
            if roles==["prefix","root"]:
                base,affix=parts[1],parts[0]
            elif roles==["root","suffix"]:
                base,affix=parts[0],parts[1]
            else:
                continue
            word=row.get("word","").strip()
            if not base or not word:
                malformed+=1
                continue
            classes=affix_classes.get(affix.casefold(),set())
            if "inflectional" in classes and "derivational" not in classes:
                excluded_inflectional+=1
                continue
            if "derivational" not in classes:
                unclassified+=1
                unclassified_queue.append({
                    "pair_hash":digest("|".join((base.casefold(),word.casefold()))),
                    "reason_codes":["fixie_affix_class_unresolved"],
                    "sources":{"fixie":{"row_locators":[f"row:{row_no}"],
                                        "source_record_hashes":[digest(json.dumps(row,ensure_ascii=False))]}},
                    "status":"needs_review"
                })
                continue
            pair=(base.casefold(),word.casefold())
            raw=json.dumps(row,ensure_ascii=False)
            eligible.append({"pair":pair,"row":row_no,"row_hash":digest(raw)})
    by_pair=defaultdict(list)
    for item in eligible:
        by_pair[item["pair"]].append(item)
    matched={pair for pair in by_pair if pair in morphynet_pairs}
    unmatched={pair for pair in by_pair if pair not in morphynet_pairs}
    queue_items=[]
    for pair in sorted(unmatched):
        rows=by_pair[pair]
        queue_items.append({
            "pair_hash":digest("|".join(pair)),
            "reason_codes":["fixie_derivational_pair_not_found_in_morphynet"],
            "sources":{"fixie":{"row_locators":[f"row:{x['row']}" for x in rows],
                                "source_record_hashes":[x["row_hash"] for x in rows]}},
            "status":"needs_review"
        })
    queue_items.extend(unclassified_queue)
    return {
        "path":path,"affix_class_source_file":affix_path,
        "eligible_single_affix_derivational_rows":len(eligible),
        "eligible_unique_directed_pairs":len(by_pair),
        "duplicate_pair_rows":len(eligible)-len(by_pair),
        "matched_unique_pairs_in_morphynet":len(matched),
        "unmatched_unique_pairs":len(unmatched),
        "excluded_inflectional_rows":excluded_inflectional,
        "unclassified_affix_class_rows":unclassified,
        "malformed_eligible_rows":malformed,
        "_queue":queue_items
    }

def canonical_pos(tag):
    return {"J":"ADJ","R":"ADV"}.get(tag,tag)

def canonical_affix(affix):
    return affix.strip().strip("-").casefold()

m, u = read_morphynet(), read_unimorph()
fixie = read_fixie_derivations(m["_pairs"])
mp, up = m.pop("_pairs"), u.pop("_pairs")
ma, ua = m.pop("_analyses"), u.pop("_analyses")
mr, ur = m.pop("_rows"), u.pop("_rows")
mh, uh = m.pop("_hashes"), u.pop("_hashes")
self_edges = m.pop("_self_edges")
fixie_queue = fixie.pop("_queue")
shared = mp & up
shared_undirected = {tuple(sorted(p)) for p in mp} & {tuple(sorted(p)) for p in up}
reverse_only = sum(1 for a,b in mp if (b,a) in up and (a,b) not in up)
m_only, u_only = mp-up, up-mp
analysis_match = analysis_conflict = 0
queue = []
for pair in sorted(mp | up):
    m_analyses = {(f"{canonical_pos(a)}:{canonical_pos(b)}",canonical_affix(affix))
                  for a,b,affix,_typ in ma.get(pair,set())}
    u_analyses = {(pos,canonical_affix(affix)) for pos,affix in ua.get(pair,set())}
    reasons = []
    if pair in shared:
        if m_analyses & u_analyses:
            analysis_match += 1
        elif m_analyses and u_analyses:
            analysis_conflict += 1
            reasons.append("normalized_pos_affix_disagreement")
    if len(ma.get(pair,set())) > 1 or len(ua.get(pair,set())) > 1:
        reasons.append("multiple_analyses_for_same_directed_pair")
    if pair in m_only:
        reasons.append("morphynet_only_pair")
    if pair in u_only:
        reasons.append("unimorph_only_pair")
    if reasons:
        queue.append({
            "pair_hash":digest("|".join(pair)),
            "reason_codes":sorted(set(reasons)),
            "sources":{
                "morphynet":{"row_locators":[f"row:{x}" for x in mr.get(pair,[])],
                             "source_record_hashes":mh.get(pair,[])},
                "unimorph":{"row_locators":[f"row:{x}" for x in ur.get(pair,[])],
                            "source_record_hashes":uh.get(pair,[])}
            },
            "status":"needs_review"
        })
queue.extend(fixie_queue)
queue.extend({"pair_hash":x["pair_hash"],"reason_codes":[x["reason"]],
              "sources":{"morphynet":{"row_locators":[f"row:{x['row']}"],
                                      "source_record_hashes":[x["row_hash"]]}},
              "status":"needs_review"} for x in self_edges)

comparison = {
    "shared_exact_directed_pairs":len(shared),
    "shared_undirected_pairs":len(shared_undirected),
    "morphynet_only_directed_pairs":len(m_only),
    "unimorph_only_directed_pairs":len(u_only),
    "morphynet_pairs_with_reverse_only_match":reverse_only,
    "shared_pairs_with_exact_normalized_pos_affix_match":analysis_match,
    "shared_pairs_with_no_exact_pos_affix_analysis_match":analysis_conflict,
    "interpretation":"UniMorph derivations are a near-copy/reformat of MorphyNet in this snapshot. Treat them as one lineage for evidence weighting, while retaining separate source assertions and provenance."
}
report = {
    "generated_at_utc":datetime.now(timezone.utc).isoformat(),
    "private_hf_repository":REPO,"source_revision":revision,
    "morphynet":m,"unimorph_derivations":u,"fixie_derivations":fixie,"comparison":comparison,
    "review_queue_summary":{
        "items":len(queue),
        "morphynet_pairs_with_multiple_analyses":m["pairs_with_multiple_analyses"],
        "unimorph_pairs_with_multiple_analyses":u["pairs_with_multiple_analyses"],
        "shared_pairs_with_pos_affix_disagreement":analysis_conflict,
        "shared_pairs_with_normalized_analysis_match":analysis_match,
        "morphynet_self_edges":len(self_edges),
        "fixie_unmatched_derivational_pairs":fixie["unmatched_unique_pairs"],
        "fixie_inflectional_rows_excluded":fixie["excluded_inflectional_rows"],
        "fixie_unclassified_rows":fixie["unclassified_affix_class_rows"],
        "automatic_approval":False
    },
    "privacy":"Review queue contains pair hashes, source row locators and source-record hashes only; no source word forms or raw rows."
}
(OUT/"relation-lineage.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
(OUT/"relation-review-queue.json").write_text(json.dumps({
    "source_revision":revision,"items":queue,
    "note":"Resolve row locators against the private HF source. No lexical forms are copied into this artifact."
},indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
lines=["# MorphyNet and UniMorph derivation relation audit","",
       f"- Source revision: {revision}",
       f"- MorphyNet rows / unique directed pairs: {m['rows']:,} / {m['unique_directed_pairs']:,}",
       f"- UniMorph derivation rows / unique directed pairs: {u['rows']:,} / {u['unique_directed_pairs']:,}",
       f"- Exact shared directed pairs: {len(shared):,}",
       f"- Shared undirected pairs: {len(shared_undirected):,}",
       f"- MorphyNet-only directed pairs: {len(m_only):,}",
       f"- UniMorph-only directed pairs: {len(u_only):,}",
       f"- Normalized POS/affix agreements: {analysis_match:,}",
       f"- Normalized POS/affix disagreements: {analysis_conflict:,}",
       f"- Fixie eligible single-affix derivations: {fixie['eligible_unique_directed_pairs']:,}",
       f"- Fixie pairs matched in MorphyNet: {fixie['matched_unique_pairs_in_morphynet']:,}",
       f"- Fixie inflectional rows excluded: {fixie['excluded_inflectional_rows']:,}",
       f"- Fixie derivational pairs queued for review: {fixie['unmatched_unique_pairs']:,}",
       f"- Fixie unclassified affix rows: {fixie['unclassified_affix_class_rows']:,}",
       f"- Review queue items: {len(queue):,}","",
       "## Interpretation","",
       comparison["interpretation"],
       "Retain separate source citations and original POS/affix fields. Deduplicate only at the canonical relation layer; do not count the two files as independent votes.","",
       "## Review queue","",
       "The companion JSON contains pair hashes, source row locators, and row hashes. It deliberately omits source forms; resolve entries against the private Hugging Face files. No candidate is automatically approved."]
(OUT/"relation-lineage.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(f"Compared {len(shared):,} shared directed pairs; emitted {len(queue):,} locator-only review items.")
