#!/usr/bin/env python3
"""Build reviewable Boku word-family candidates from MorphyNet derivational TSV.

Never edits live vocabulary, metadata, or curated families. Python 3.9+, stdlib only.
"""
import argparse
import csv
import json
import re
import hashlib
from collections import Counter, defaultdict
from pathlib import Path

SOURCE_NAME = "MorphyNet English derivational morphology v1"
SOURCE_URL = "https://github.com/kbatsuren/MorphyNet/blob/main/eng/eng.derivational.v1.tsv"
LICENSE = "CC BY-SA 3.0"
POS_MAP = {"N": "noun", "V": "verb", "J": "adjective", "R": "adverb"}
WORD_RE = re.compile(r"^[a-z]+(?:[-'][a-z]+)*$")


def norm(value):
    return value.strip().lower()


class UnionFind:
    def __init__(self):
        self.parent = {}

    def find(self, x):
        self.parent.setdefault(x, x)
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra != rb:
            self.parent[rb] = ra


def read_json(path, default):
    if path is None:
        return default
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def vocabulary_words(data):
    if isinstance(data, list):
        return {norm(str(row[0])) for row in data if isinstance(row, list) and row and norm(str(row[0]))}
    if isinstance(data, dict):
        return {norm(str(k)) for k in data if not str(k).startswith("_")}
    raise ValueError("Unsupported vocabulary structure")


def parse_source(path):
    edges, rejected = [], Counter()
    with path.open(encoding="utf-8-sig", newline="") as f:
        for line_no, row in enumerate(csv.reader(f, delimiter="\t"), 1):
            if not row or all(not c.strip() for c in row):
                continue
            if len(row) < 6:
                rejected["too_few_columns"] += 1
                continue
            # The English-specific file has six columns; language is encoded by its directory.
            source, target, src_pos, tgt_pos, morpheme, rel_type = [c.strip() for c in row[:6]]
            if source.lower() in {"source word", "source"}:
                continue
            source, target = norm(source), norm(target)
            if not WORD_RE.fullmatch(source) or not WORD_RE.fullmatch(target):
                rejected["invalid_word_form"] += 1
                continue
            if source == target:
                rejected["self_link"] += 1
                continue
            if rel_type.lower() not in {"prefix", "suffix", "infix", "conversion", "other"}:
                rejected["unknown_relation_type"] += 1
                continue
            edges.append({
                "source": source, "target": target,
                "source_pos": POS_MAP.get(src_pos.upper(), "unknown"),
                "target_pos": POS_MAP.get(tgt_pos.upper(), "unknown"),
                "morpheme": morpheme, "type": rel_type.lower(),
                "source_row": line_no,
            })
    return edges, rejected


def curated_edges(families):
    edges = []
    for group in families.get("groups", []):
        words = sorted({norm(str(w)) for w in group.get("words", []) if norm(str(w))})
        if len(words) < 2:
            continue
        base = norm(str(group.get("base", words[0])))
        if base not in words:
            words.insert(0, base)
        for word in words:
            if word != base:
                edges.append({
                    "source": base, "target": word,
                    "source_pos": "unknown", "target_pos": "unknown",
                    "morpheme": "", "type": "curated_seed", "source_row": None,
                })
    return edges


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--source", required=True, type=Path)
    ap.add_argument("--vocabulary", required=True, type=Path)
    ap.add_argument("--families", required=True, type=Path)
    ap.add_argument("--metadata", type=Path)
    ap.add_argument("--verify-wordlist", type=Path, help="Optional one-headword-per-line lexical cross-check")
    ap.add_argument("--out", type=Path, default=Path("build/word-family-candidates.json"))
    ap.add_argument("--report", type=Path, default=Path("build/word-family-audit.md"))
    args = ap.parse_args()

    vocab = vocabulary_words(read_json(args.vocabulary, []))
    families = read_json(args.families, {"groups": []})
    metadata = read_json(args.metadata, {}) if args.metadata else {}
    verify = None
    if args.verify_wordlist:
        verify = {norm(x) for x in args.verify_wordlist.read_text(encoding="utf-8").splitlines() if norm(x)}

    morph_edges, rejected = parse_source(args.source)
    seed_edges = curated_edges(families)
    all_edges = morph_edges + seed_edges
    uf = UnionFind()
    for e in all_edges:
        uf.union(e["source"], e["target"])

    components = defaultdict(set)
    for word in list(uf.parent):
        components[uf.find(word)].add(word)
    curated_words = {w for e in seed_edges for w in (e["source"], e["target"])}
    anchors = vocab | curated_words
    selected = [words for words in components.values() if words & anchors]
    edge_by_root = defaultdict(list)
    for e in all_edges:
        edge_by_root[uf.find(e["source"])].append(e)

    output_groups = []
    for words in selected:
        root = uf.find(next(iter(words)))
        members = []
        pos_by_word = defaultdict(set)
        for e in edge_by_root[root]:
            if e["source_pos"] != "unknown":
                pos_by_word[e["source"]].add(e["source_pos"])
            if e["target_pos"] != "unknown":
                pos_by_word[e["target"]].add(e["target_pos"])
        for word in sorted(words):
            pos = set(pos_by_word[word])
            if isinstance(metadata, dict):
                pos.update(p for p in metadata.get(word, {}).get("pos", [])
                           if p in {"noun", "verb", "adjective", "adverb"})
            if word in vocab:
                status = "in_boku_vocabulary"
            elif verify is not None and word in verify:
                status = "verified_by_external_wordlist"
            elif verify is not None:
                status = "not_found_in_external_wordlist"
            else:
                status = "source_attested_not_in_boku"
            members.append({
                "word": word, "pos": sorted(pos), "status": status,
                "boku_metadata_present": word in metadata,
            })
        group_edges = sorted(edge_by_root[root],
                             key=lambda e: (e["source"], e["target"], e["type"], e["morpheme"]))
        base_candidates = sorted((words & vocab) | (words & curated_words))
        output_groups.append({
            "base_candidates": base_candidates,
            "component_size": len(words),
            "large_component": len(words) > 100,
            "multiple_boku_bases": len(words & vocab) > 1,
            "members": members,
            "relationships": group_edges,
            "review_required": len(words) > 100 or len(words & vocab) > 1
                or any(m["status"] != "in_boku_vocabulary" for m in members),
        })

    output_groups.sort(key=lambda g: (g["base_candidates"][0] if g["base_candidates"] else "", len(g["members"])))
    status_counts = Counter(m["status"] for g in output_groups for m in g["members"])
    pos_counts = Counter(p for g in output_groups for m in g["members"] for p in m["pos"])
    total_members = sum(len(g["members"]) for g in output_groups)
    large_groups = sum(1 for g in output_groups if g["large_component"])
    multi_base_groups = sum(1 for g in output_groups if g["multiple_boku_bases"])
    data = {
        "schema_version": 1,
        "generated_by": "scripts/generate_word_families.py",
        "source": {
            "name": SOURCE_NAME, "url": SOURCE_URL, "license": LICENSE,
            "attribution": "Batsuren, Bella & Giunchiglia (2021), MorphyNet, SIGMORPHON 2021.",
            "scope": "English derivational relationships only; inflectional tables excluded.",
            "sha256": hashlib.sha256(args.source.read_bytes()).hexdigest(),
        },
        "policy": {
            "existing_boku_data_modified": False,
            "groups_are_candidates_not_auto_approved": True,
            "connected_components_can_join_multiple_roots": "Review base_candidates before import.",
            "missing_vocabulary_words_are_not_assumed_valid": True,
        },
        "stats": {
            "input_derivational_edges": len(morph_edges),
            "curated_seed_edges": len(seed_edges),
            "rejected_rows": dict(rejected),
            "selected_groups": len(output_groups),
            "unique_words_in_selected_groups": total_members,
            "large_components_over_100_words": large_groups,
            "components_with_multiple_boku_bases": multi_base_groups,
            "member_status_counts": dict(status_counts),
            "pos_assignments": dict(pos_counts),
        },
        "groups": output_groups,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    report = [
        "# Boku word-family generation audit", "",
        "Review artifact only. No live vocabulary, metadata, family file, or app code is modified.", "",
        f"- Source: {SOURCE_NAME} ({SOURCE_URL})",
        f"- License: {LICENSE}",
        "- Scope: English derivational relationships only; inflectional data excluded.",
        f"- Accepted derivational edges: **{len(morph_edges):,}**",
        f"- Curated seed links: **{len(seed_edges):,}**",
        f"- Candidate groups connected to Boku: **{len(output_groups):,}**",
        f"- Candidate member records: **{total_members:,}**",
        f"- Components over 100 words: **{large_groups:,}**",
        f"- Components with multiple Boku base candidates: **{multi_base_groups:,}**", "",
        "## Candidate status", "",
    ]
    report.extend([f"- {k}: {v:,}" for k, v in sorted(status_counts.items())] or ["- None"])
    report.extend(["", "## POS evidence", ""])
    report.extend([f"- {k}: {v:,}" for k, v in sorted(pos_counts.items())] or ["- None"])
    report.extend(["", "## Rejected source rows", ""])
    report.extend([f"- {k}: {v:,}" for k, v in sorted(rejected.items())] or ["- None"])
    report.extend([
        "", "## Review rules", "",
        "1. Do not import every source-attested form automatically.",
        "2. Review large components and multiple base candidates for accidental over-merging.",
        "3. Manually check forms absent from the optional external wordlist, including rare and technical terms.",
        "4. POS comes from MorphyNet source/target annotations and existing Boku metadata; empty POS means evidence is unavailable.",
        "5. Preserve MorphyNet CC BY-SA 3.0 attribution and share-alike terms for adapted data.", "",
    ])
    args.report.write_text("\n".join(report), encoding="utf-8")
    print(json.dumps(data["stats"], indent=2))
    print(f"Wrote {args.out} and {args.report}")


if __name__ == "__main__":
    main()
