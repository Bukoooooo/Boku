#!/usr/bin/env python3
"""Stream relation-level comparison of MorphyNet and UniMorph derivations.

Only aggregate metrics are written. No source words or raw relation rows are emitted.
"""
from __future__ import annotations
import csv, hashlib, json, os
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

def read_morphynet():
    path = "MorphyNet/MorphyNet/eng.derivational.v1.tsv"
    pairs = set()
    rows = malformed = empty = self_edges = 0
    pair_analyses = defaultdict(set)
    pos_paths = Counter()
    affixes = Counter()
    types = Counter()
    row_hashes = set()
    with open(local(path), encoding="utf-8", errors="replace", newline="") as h:
        for row in csv.reader(h, delimiter="\t"):
            if not row or all(not x.strip() for x in row):
                continue
            rows += 1
            if len(row) != 6:
                malformed += 1
                continue
            base, derived, base_pos, derived_pos, affix, typ = [x.strip() for x in row]
            if not base or not derived:
                empty += 1
                continue
            if base.casefold() == derived.casefold():
                self_edges += 1
            key = (base.casefold(), derived.casefold())
            pairs.add(key)
            pair_analyses[key].add((base_pos, derived_pos, affix, typ))
            pos_paths[(base_pos, derived_pos)] += 1
            affixes[affix] += 1
            types[typ] += 1
            row_hashes.add(hashlib.sha256("\t".join(row).encode()).hexdigest())
    return {
        "path": path, "rows": rows, "unique_directed_pairs": len(pairs),
        "duplicate_pair_rows": rows - len(pairs), "malformed_rows": malformed,
        "empty_endpoint_rows": empty, "self_edges": self_edges,
        "pairs_with_multiple_analyses": sum(1 for v in pair_analyses.values() if len(v) > 1),
        "unique_row_hashes": len(row_hashes),
        "pos_path_counts": {f"{a}:{b}":n for (a,b),n in pos_paths.items()},
        "top_affix_counts": affixes.most_common(30),
        "relation_type_counts": dict(types), "_pairs": pairs, "_pair_analyses": pair_analyses
    }

def read_unimorph_derivations():
    path = "UniMorph/eng-master/eng.derivations.tsv"
    pairs = set()
    rows = malformed = 0
    pair_analyses = defaultdict(set)
    pos_paths = Counter()
    affixes = Counter()
    with open(local(path), encoding="utf-8", errors="replace", newline="") as h:
        reader = csv.reader(h, delimiter="\t")
        first = next(reader, None)
        header = first == ["sense", "nonsense", "N:N", "non-"]
        if not header and first:
            import itertools
            reader = itertools.chain([first], reader)
        for row in reader:
            if not row or all(not x.strip() for x in row):
                continue
            rows += 1
            if len(row) != 4:
                malformed += 1
                continue
            base, derived, pos_change, affix = [x.strip() for x in row]
            if not base or not derived:
                malformed += 1
                continue
            key = (base.casefold(), derived.casefold())
            pairs.add(key)
            pair_analyses[key].add((pos_change, affix))
            pos_paths[pos_change] += 1
            affixes[affix] += 1
    return {
        "path": path, "header_detected": header, "rows": rows,
        "unique_directed_pairs": len(pairs), "duplicate_pair_rows": rows-len(pairs),
        "malformed_rows": malformed,
        "pairs_with_multiple_analyses": sum(1 for v in pair_analyses.values() if len(v)>1),
        "pos_change_counts": dict(pos_paths), "top_affix_counts": affixes.most_common(30),
        "_pairs": pairs, "_pair_analyses": pair_analyses
    }

m = read_morphynet()
u = read_unimorph_derivations()
mp, up = m.pop("_pairs"), u.pop("_pairs")
ma, ua = m.pop("_pair_analyses"), u.pop("_pair_analyses")
shared_directed = mp & up
shared_undirected = {tuple(sorted(p)) for p in mp} & {tuple(sorted(p)) for p in up}
reverse_only = sum(1 for a,b in mp if (b,a) in up and (a,b) not in up)
m_only, u_only = mp-up, up-mp
def canonical_pos(tag):
    return {"J": "ADJ", "R": "ADV"}.get(tag, tag)

def canonical_affix(affix):
    return affix.strip().strip("-").casefold()

shared_analysis_different = 0
shared_analysis_match = 0
for pair in shared_directed:
    m_analyses = {
        (f"{canonical_pos(a)}:{canonical_pos(b)}", canonical_affix(affix))
        for a,b,affix,_typ in ma.get(pair, set())
    }
    u_analyses = {
        (pos_change.replace("ADJ", "ADJ").replace("ADV", "ADV"), canonical_affix(affix))
        for pos_change,affix in ua.get(pair, set())
    }
    if m_analyses and u_analyses and (m_analyses & u_analyses):
        shared_analysis_match += 1
    elif m_analyses and u_analyses:
        shared_analysis_different += 1

report = {
    "generated_at_utc": datetime.now(timezone.utc).isoformat(),
    "private_hf_repository": REPO, "source_revision": revision,
    "morphynet": m, "unimorph_derivations": u,
    "comparison": {
        "shared_exact_directed_pairs": len(shared_directed),
        "shared_undirected_pairs": len(shared_undirected),
        "morphynet_only_directed_pairs": len(m_only),
        "unimorph_only_directed_pairs": len(u_only),
        "morphynet_pairs_with_reverse_only_match": reverse_only,
        "shared_pairs_with_exact_normalized_pos_affix_match": shared_analysis_match,
        "shared_pairs_with_no_exact_pos_affix_analysis_match": shared_analysis_different,
        "interpretation": "Pair overlap measures lexical relation agreement only. It is not independent corroboration until source lineage is established; POS, affix, type and duplicate analyses remain source-specific."
    },
    "review_queue_summary": {
        "morphynet_pairs_with_multiple_analyses": m["pairs_with_multiple_analyses"],
        "unimorph_pairs_with_multiple_analyses": u["pairs_with_multiple_analyses"],
        "shared_pairs_with_pos_affix_disagreement": shared_analysis_different,
        "shared_pairs_with_normalized_analysis_match": shared_analysis_match,
        "reversed_direction_only_pairs": reverse_only,
        "malformed_rows_total": m["malformed_rows"] + u["malformed_rows"],
        "automatic_approval": False
    },
    "privacy": "Aggregate metrics only; no source forms, raw rows or derived word lists are emitted."
}
(OUT / "relation-lineage.json").write_text(json.dumps(report, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
lines = [
    "# MorphyNet and UniMorph derivation relation audit", "",
    f"- Source revision: {revision}",
    f"- MorphyNet rows / unique directed pairs: {m['rows']:,} / {m['unique_directed_pairs']:,}",
    f"- UniMorph derivation rows / unique directed pairs: {u['rows']:,} / {u['unique_directed_pairs']:,}",
    f"- Exact shared directed pairs: {len(shared_directed):,}",
    f"- Shared undirected pairs: {len(shared_undirected):,}",
    f"- MorphyNet-only directed pairs: {len(m_only):,}",
    f"- UniMorph-only directed pairs: {len(u_only):,}",
    f"- Reverse-direction-only matches: {reverse_only:,}",
    f"- Shared pairs with normalized POS/affix agreement: {shared_analysis_match:,}",
    f"- Shared pairs with POS/affix disagreement: {shared_analysis_different:,}",
    "",
    "## Interpretation", "",
    "High pair overlap is not independent corroboration until source lineage is established. Preserve the two source assertions separately, retain each dataset's original POS/affix/type fields, and deduplicate only at the canonical relation layer. Do not infer inflection from these derivation files.",
    "",
    "## Review queue", "",
    f"- MorphyNet pairs with multiple analyses: {m['pairs_with_multiple_analyses']:,}",
    f"- UniMorph pairs with multiple analyses: {u['pairs_with_multiple_analyses']:,}",
    f"- Shared pairs with POS/affix disagreement: {shared_analysis_different:,}",
    f"- Reversed-direction-only pairs: {reverse_only:,}",
    f"- Malformed rows: {m['malformed_rows'] + u['malformed_rows']:,}",
    "",
    "No candidate is automatically approved. This report contains aggregate counts only."
]
(OUT / "relation-lineage.md").write_text("\n".join(lines)+"\n", encoding="utf-8")
print("Completed relation-level comparison; aggregate reports written.")
