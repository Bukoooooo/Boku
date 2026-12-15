#!/usr/bin/env python3
"""Compare MorphyNet and UniMorph derivations; emit aggregate metrics and locator-only review queue."""
from __future__ import annotations
import csv, hashlib, json, os, itertools, io
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from huggingface_hub import HfApi, hf_hub_download
from relation_lineage_review_packet import build_difference_packet

REPO = "Gwizdo/Boku-Datasets"
REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
OUT = Path("dataset-audit")
OUT.mkdir(exist_ok=True)
revision = REVISION

def local(path):
    return hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                           revision=revision, token=TOKEN)

def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()

def read_morphynet():
    path = "MorphyNet/MorphyNet/eng.derivational.v1.tsv"
    pairs, triples, pair_analyses, pair_rows, pair_hashes = set(), set(), defaultdict(set), defaultdict(list), defaultdict(list)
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
            triples.add((base.casefold(),derived.casefold(),canonical_affix(affix),typ.casefold()))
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
        "_pairs":pairs,"_triples":triples,"_analyses":pair_analyses,"_rows":pair_rows,"_hashes":pair_hashes,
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


def read_fixie_derivations(morphynet_triples):
    root="English-Morpheme-Segmentation/English Morpheme Segmentation Dataset/"
    path=root+"fixie-morpheme-segmentations.csv"
    affix_path=root+"fixie-morpheme-affixes.csv"
    affix_classes=defaultdict(set)
    with open(local(affix_path),encoding="utf-8",newline="") as h:
        for row in csv.DictReader(h):
            affix_classes[row.get("morpheme","").strip().casefold()].add(
                row.get("class","").strip().casefold())
    counts=Counter()
    queue_items=[]
    eligible=0
    with open(local(path),encoding="utf-8",newline="") as h:
        for row_no,row in enumerate(csv.DictReader(h),2):
            roles=[x.strip().casefold() for x in row.get("structure","").split("+") if x.strip()]
            parts=[x.strip() for x in row.get("morphemes","").split("+") if x.strip()]
            if len(roles)!=2 or len(parts)!=2:
                continue
            if roles==["prefix","root"]:
                base,affix,typ=parts[1],parts[0],"prefix"
            elif roles==["root","suffix"]:
                base,affix,typ=parts[0],parts[1],"suffix"
            else:
                continue
            word=row.get("word","").strip()
            if not base or not word:
                counts["malformed_rows"]+=1
                continue
            eligible+=1
            classes=affix_classes.get(affix.casefold(),set())
            pair=(base.casefold(),word.casefold())
            triple=(base.casefold(),word.casefold(),affix.strip("-").casefold(),typ)
            matched=triple in morphynet_triples
            if classes=={"derivational"}:
                category="derivational_only"
            elif classes=={"inflectional"}:
                category="inflectional_only"
            elif classes=={"derivational","inflectional"}:
                category="ambiguous_class"
            else:
                category="unclassified"
            counts[f"{category}_rows"]+=1
            if matched:
                counts[f"{category}_exact_morphynet_matches"]+=1
            else:
                counts[f"{category}_no_exact_morphynet_match"]+=1
            reason=None
            if category=="derivational_only" and not matched:
                reason="fixie_derivational_analysis_not_found_in_morphynet"
            elif category=="inflectional_only" and matched:
                reason="fixie_inflectional_class_matches_morphynet_derivation"
            elif category=="ambiguous_class":
                reason=("fixie_ambiguous_affix_class_matches_morphynet"
                        if matched else "fixie_ambiguous_affix_class_unmatched")
            elif category=="unclassified":
                reason="fixie_affix_class_unresolved"
            if reason:
                queue_items.append({
                    "pair_hash":digest("|".join(pair)),
                    "reason_codes":[reason],
                    "sources":{"fixie":{"row_locators":[f"row:{row_no}"],
                                        "source_record_hashes":[digest(json.dumps(row,ensure_ascii=False))]}},
                    "status":"needs_review"
                })
    return {
        "path":path,"affix_class_source_file":affix_path,
        "eligible_two_part_single_affix_rows":eligible,
        "class_counts":dict(counts),
        "review_items":len(queue_items),
        "automatic_classification":"Only affix-class-exclusive derivational rows are treated as derivational candidates; ambiguous class rows remain in review even when a MorphyNet match exists.",
        "_queue":queue_items
    }

def canonical_pos(tag):
    return {"J":"ADJ","R":"ADV"}.get(tag,tag)

def canonical_affix(affix):
    return affix.strip().strip("-").casefold()

m, u = read_morphynet(), read_unimorph()
morphynet_triples=m.pop("_triples")
fixie = read_fixie_derivations(morphynet_triples)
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
        "fixie_review_items":fixie["review_items"],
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
       f"- Fixie eligible two-part single-affix rows: {fixie['eligible_two_part_single_affix_rows']:,}",
       f"- Fixie affix-class counts: {json.dumps(fixie['class_counts'],sort_keys=True)}",
       f"- Fixie rows queued for review: {fixie['review_items']:,}",
       f"- Review queue items: {len(queue):,}","",
       "## Interpretation","",
       comparison["interpretation"],
       "Retain separate source citations and original POS/affix fields. Deduplicate only at the canonical relation layer; do not count the two files as independent votes.","",
       "## Review queue","",
       "The companion JSON contains pair hashes, source row locators, and row hashes. It deliberately omits source forms; resolve entries against the private Hugging Face files. No candidate is automatically approved."]
(OUT/"relation-lineage.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
# Raw lexical forms and source locators are published only to the private HF review branch.
PRIVATE_BRANCH = "research-relation-lineage-review-2026-12-14"
PRIVATE_PATH = "review-queues/morphynet-unimorph-difference-review-2026-12-14-v2.json"
PRIVATE_QUEUE_PATH = "review-queues/morphynet-unimorph-row-locator-queue-2026-12-14.json"
private_packet = build_difference_packet(
    m_only, u_only, ma, ua, mr, mh, ur, uh, revision
)
private_payload = (json.dumps(private_packet, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
private_digest = hashlib.sha256(private_payload).hexdigest()
api = HfApi(token=TOKEN)
api.create_branch(repo_id=REPO, repo_type="dataset", branch=PRIVATE_BRANCH,
                  revision="main", exist_ok=True)
if api.file_exists(repo_id=REPO, repo_type="dataset", filename=PRIVATE_PATH, revision=PRIVATE_BRANCH):
    existing = hf_hub_download(repo_id=REPO, repo_type="dataset", filename=PRIVATE_PATH,
                               revision=PRIVATE_BRANCH, token=TOKEN, force_download=True)
    if Path(existing).read_bytes() != private_payload:
        raise RuntimeError("A different private lineage review packet already exists; refusing to overwrite.")
    private_status = "already_published_identical"
    private_commit_url = None
else:
    uploaded = api.upload_file(
        path_or_fileobj=io.BytesIO(private_payload),
        path_in_repo=PRIVATE_PATH,
        repo_id=REPO,
        repo_type="dataset",
        revision=PRIVATE_BRANCH,
        commit_message="Add private MorphyNet-UniMorph difference review packet",
        token=TOKEN,
    )
    private_status = "published"
    private_commit_url = getattr(uploaded, "commit_url", None)
published_path = hf_hub_download(
    repo_id=REPO, repo_type="dataset", filename=PRIVATE_PATH,
    revision=PRIVATE_BRANCH, token=TOKEN, force_download=True,
)
published_packet = json.loads(Path(published_path).read_text(encoding="utf-8"))
if published_packet.get("summary", {}).get("total_items") != private_packet["summary"]["total_items"]:
    raise RuntimeError("Published private lineage packet failed count verification.")
if published_packet.get("summary", {}).get("all_pending") is not True or any(x.get("review_decision") is not None for x in published_packet.get("review_items", [])):
    raise RuntimeError("Published private lineage packet contains a non-pending review decision.")

# Keep the locator/hash queue private as well. Hashes are linkage identifiers, not anonymization.
private_queue_payload = (json.dumps({
    "source_revision": revision,
    "items": queue,
    "note": "Private locator/hash queue. Resolve row locators only against the pinned private Hugging Face source files. Hashes are linkage identifiers, not anonymization.",
}, ensure_ascii=False, indent=2) + "\\n").encode("utf-8")
private_queue_digest = hashlib.sha256(private_queue_payload).hexdigest()
if api.file_exists(repo_id=REPO, repo_type="dataset", filename=PRIVATE_QUEUE_PATH, revision=PRIVATE_BRANCH):
    existing_queue = hf_hub_download(
        repo_id=REPO, repo_type="dataset", filename=PRIVATE_QUEUE_PATH,
        revision=PRIVATE_BRANCH, token=TOKEN, force_download=True,
    )
    if Path(existing_queue).read_bytes() != private_queue_payload:
        raise RuntimeError("A different private locator/hash queue already exists; refusing to overwrite.")
    private_queue_status = "already_published_identical"
else:
    api.upload_file(
        path_or_fileobj=io.BytesIO(private_queue_payload),
        path_in_repo=PRIVATE_QUEUE_PATH,
        repo_id=REPO,
        repo_type="dataset",
        revision=PRIVATE_BRANCH,
        commit_message="Keep MorphyNet-UniMorph locator queue in private review branch",
        token=TOKEN,
    )
    private_queue_status = "published"
published_queue_path = hf_hub_download(
    repo_id=REPO, repo_type="dataset", filename=PRIVATE_QUEUE_PATH,
    revision=PRIVATE_BRANCH, token=TOKEN, force_download=True,
)
published_queue = json.loads(Path(published_queue_path).read_text(encoding="utf-8"))
if len(published_queue.get("items", [])) != len(queue):
    raise RuntimeError("Published private locator/hash queue failed count verification.")

print(json.dumps({
    "status": "relation_lineage_audit_complete",
    "shared_directed_pairs": len(shared),
    "morphynet_only_directed_pairs": len(m_only),
    "unimorph_only_directed_pairs": len(u_only),
    "private_review_items": private_packet["summary"]["total_items"],
    "private_packet_status": private_status,
    "private_packet_json_valid": True,
    "private_packet_all_pending": published_packet["summary"]["all_pending"],
    "private_packet_sha256": private_digest,
    "private_packet_commit_url": private_commit_url,
    "private_locator_queue_path": PRIVATE_QUEUE_PATH,
    "private_locator_queue_status": private_queue_status,
    "private_locator_queue_items": len(published_queue.get("items", [])),
    "private_locator_queue_sha256": private_queue_digest,
    "raw_forms_printed": False,
    "public_queue_contains_raw_forms": False,
}, indent=2))
