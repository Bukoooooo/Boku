#!/usr/bin/env python3
"""Build reviewable Boku word-family candidates from MorphyNet derivational TSV.

Never edits live vocabulary, metadata, curated families, or app code.
Python 3.9+, standard library only.
"""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

SOURCE_NAME = "MorphyNet English derivational morphology v1"
SOURCE_URL = "https://github.com/kbatsuren/MorphyNet/blob/main/eng/eng.derivational.v1.tsv"
LICENSE = "CC BY-SA 3.0"
ATTRIBUTION = "Batsuren, Bella & Giunchiglia (2021), MorphyNet, SIGMORPHON 2021."
POS_MAP = {"N": "noun", "V": "verb", "J": "adjective", "R": "adverb"}
VALID_RELATIONS = {"prefix", "suffix", "infix", "conversion", "other"}
WORD_RE = re.compile(r"^[a-z]+(?:[-'][a-z]+)*$")


def norm(value):
    return str(value).strip().lower()


class UnionFind:
    def __init__(self):
        self.parent = {}

    def find(self, item):
        self.parent.setdefault(item, item)
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, left, right):
        a, b = self.find(left), self.find(right)
        if a != b:
            self.parent[max(a, b)] = min(a, b)


def read_json(path, default):
    if path is None:
        return default
    with path.open(encoding="utf-8") as stream:
        return json.load(stream)


def vocabulary_words(data):
    if isinstance(data, list):
        return {norm(row[0]) for row in data
                if isinstance(row, list) and row and norm(row[0])}
    if isinstance(data, dict):
        return {norm(key) for key in data if not str(key).startswith("_")}
    raise ValueError("Unsupported vocabulary structure")


def parse_source(path):
    """Parse only the explicitly supplied derivational TSV; never infer derivation from spelling."""
    edges, rejected = [], Counter()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for line_no, row in enumerate(csv.reader(stream, delimiter="\t"), 1):
            if not row or all(not cell.strip() for cell in row):
                continue
            if len(row) < 6:
                rejected["too_few_columns"] += 1
                continue
            source, target, src_pos, tgt_pos, morpheme, rel_type = [
                cell.strip() for cell in row[:6]
            ]
            if source.lower() in {"source word", "source"}:
                continue
            source, target = norm(source), norm(target)
            if not WORD_RE.fullmatch(source) or not WORD_RE.fullmatch(target):
                rejected["invalid_word_form"] += 1
                continue
            if source == target:
                rejected["self_link"] += 1
                continue
            rel_type = rel_type.lower()
            if rel_type not in VALID_RELATIONS:
                rejected["unknown_relation_type"] += 1
                continue
            edges.append({
                "source": source,
                "target": target,
                "source_pos": POS_MAP.get(src_pos.upper(), "unknown"),
                "target_pos": POS_MAP.get(tgt_pos.upper(), "unknown"),
                "morpheme": morpheme,
                "type": rel_type,
                "source_rows": [line_no],
                "evidence": SOURCE_NAME,
            })
    return edges, rejected


def deduplicate_edges(edges):
    """Collapse identical edges while retaining every source row as provenance."""
    merged = {}
    for edge in edges:
        key = (edge["source"], edge["target"], edge["source_pos"],
               edge["target_pos"], edge["morpheme"], edge["type"],
               edge.get("evidence", SOURCE_NAME))
        if key not in merged:
            merged[key] = dict(edge)
            merged[key]["source_rows"] = list(edge.get("source_rows", []))
        else:
            merged[key]["source_rows"].extend(edge.get("source_rows", []))
    result = list(merged.values())
    for edge in result:
        edge["source_rows"] = sorted(set(edge["source_rows"]))
    return sorted(result, key=lambda e: (
        e["source"], e["target"], e["type"], e["morpheme"],
        e["source_pos"], e["target_pos"]
    ))


def curated_edges(families):
    edges = []
    for group in families.get("groups", []):
        words = sorted({norm(word) for word in group.get("words", []) if norm(word)})
        if len(words) < 2:
            continue
        base = norm(group.get("base", words[0]))
        if base not in words:
            words.insert(0, base)
        for word in words:
            if word != base:
                edges.append({
                    "source": base, "target": word,
                    "source_pos": "unknown", "target_pos": "unknown",
                    "morpheme": "", "type": "curated_seed",
                    "source_rows": [], "evidence": "Boku existing curated family data"
                })
    return edges


def metadata_pos(metadata, word):
    record = metadata.get(word, {}) if isinstance(metadata, dict) else {}
    if not isinstance(record, dict):
        return set()
    values = record.get("pos", [])
    if isinstance(values, str):
        values = [values]
    return {p for p in values if p in {"noun", "verb", "adjective", "adverb"}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path,
                        help="MorphyNet English derivational TSV only")
    parser.add_argument("--vocabulary", required=True, type=Path)
    parser.add_argument("--families", required=True, type=Path)
    parser.add_argument("--metadata", type=Path)
    parser.add_argument("--verify-wordlist", type=Path,
                        help="Optional one-headword-per-line lexical cross-check")
    parser.add_argument("--out", type=Path, default=Path("build/word-family-candidates.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-audit.md"))
    args = parser.parse_args()

    vocabulary = vocabulary_words(read_json(args.vocabulary, []))
    families = read_json(args.families, {"groups": []})
    metadata = read_json(args.metadata, {})
    verify = None
    if args.verify_wordlist:
        verify = {norm(line) for line in
                  args.verify_wordlist.read_text(encoding="utf-8").splitlines()
                  if norm(line)}

    morph_edges, rejected = parse_source(args.source)
    morph_edges = deduplicate_edges(morph_edges)
    seed_edges = deduplicate_edges(curated_edges(families))
    all_edges = morph_edges + seed_edges

    union = UnionFind()
    for edge in all_edges:
        union.union(edge["source"], edge["target"])

    components = defaultdict(set)
    for word in union.parent:
        components[union.find(word)].add(word)
    curated_words = {word for edge in seed_edges
                     for word in (edge["source"], edge["target"])}
    anchors = vocabulary | curated_words
    selected_roots = {
        root for root, words in components.items() if words & anchors
    }
    edges_by_root = defaultdict(list)
    for edge in all_edges:
        edges_by_root[union.find(edge["source"])].append(edge)

    output_groups = []
    review_items = []
    for root in selected_roots:
        words = components[root]
        group_edges = sorted(edges_by_root[root], key=lambda edge: (
            edge["source"], edge["target"], edge["type"], edge["morpheme"]
        ))
        pos_by_word = defaultdict(set)
        for edge in group_edges:
            if edge["source_pos"] != "unknown":
                pos_by_word[edge["source"]].add(edge["source_pos"])
            if edge["target_pos"] != "unknown":
                pos_by_word[edge["target"]].add(edge["target_pos"])

        members = []
        for word in sorted(words):
            pos = pos_by_word[word] | metadata_pos(metadata, word)
            if word in vocabulary:
                status = "in_boku_vocabulary"
            elif verify is not None and word in verify:
                status = "verified_by_external_wordlist"
            elif verify is not None:
                status = "not_found_in_external_wordlist"
            else:
                status = "source_attested_not_in_boku"

            reasons = []
            if word not in vocabulary:
                reasons.append("not_in_boku_vocabulary")
            if verify is None and word not in vocabulary:
                reasons.append("external_lexical_check_not_run")
            elif verify is not None and word not in verify:
                reasons.append("not_found_in_external_wordlist")
            if len(pos) > 1:
                reasons.append("multiple_pos_assignments_check_context")
            member = {
                "word": word,
                "pos": sorted(pos),
                "status": status,
                "boku_metadata_present": word in metadata,
                "review_required": bool(reasons),
                "review_reasons": reasons,
            }
            members.append(member)
            if reasons:
                review_items.append({
                    "word": word, "group_root": root,
                    "status": status, "reasons": reasons
                })

        boku_bases = sorted(words & vocabulary)
        base_candidates = sorted((words & vocabulary) | (words & curated_words))
        group_reasons = []
        if len(words) > 100:
            group_reasons.append("large_connected_component_check_for_overmerging")
        if len(boku_bases) > 1:
            group_reasons.append("multiple_boku_bases_review_family_boundaries")
        if any(len(m["pos"]) > 1 for m in members):
            group_reasons.append("conflicting_or_multiple_pos_evidence")
        output_groups.append({
            "base_candidates": base_candidates,
            "component_size": len(words),
            "large_component": len(words) > 100,
            "multiple_boku_bases": len(boku_bases) > 1,
            "review_required": bool(group_reasons or any(m["review_required"] for m in members)),
            "review_reasons": group_reasons,
            "members": members,
            "relationships": group_edges,
        })

    output_groups.sort(key=lambda group: (
        group["base_candidates"][0] if group["base_candidates"] else "",
        len(group["members"])
    ))
    status_counts = Counter(m["status"] for g in output_groups for m in g["members"])
    pos_counts = Counter(pos for g in output_groups for m in g["members"] for pos in m["pos"])
    reason_counts = Counter(reason for item in review_items for reason in item["reasons"])
    total_members = sum(len(group["members"]) for group in output_groups)
    large_groups = sum(group["large_component"] for group in output_groups)
    multi_base_groups = sum(group["multiple_boku_bases"] for group in output_groups)

    data = {
        "schema_version": 1,
        "generated_by": "scripts/generate_word_families.py",
        "source": {
            "name": SOURCE_NAME, "url": SOURCE_URL,
            "license": LICENSE, "attribution": ATTRIBUTION,
            "scope": "English derivational relationships only; inflectional tables excluded.",
            "sha256": hashlib.sha256(args.source.read_bytes()).hexdigest(),
        },
        "policy": {
            "existing_boku_data_modified": False,
            "groups_are_candidates_not_auto_approved": True,
            "inflectional_data_imported": False,
            "spelling_similarity_used_as_relationship_evidence": False,
            "connected_components_can_join_multiple_roots":
                "Review base_candidates and group review_reasons before import.",
            "missing_vocabulary_words_are_not_assumed_valid": True,
            "deduplication_preserves_source_rows": True,
        },
        "stats": {
            "input_unique_derivational_edges": len(morph_edges),
            "curated_seed_edges": len(seed_edges),
            "rejected_rows": dict(rejected),
            "selected_groups": len(output_groups),
            "unique_words_in_selected_groups": total_members,
            "large_components_over_100_words": large_groups,
            "components_with_multiple_boku_bases": multi_base_groups,
            "member_status_counts": dict(status_counts),
            "pos_assignments": dict(pos_counts),
            "review_items": len(review_items),
            "review_reason_counts": dict(reason_counts),
        },
        "groups": output_groups,
        "review_items": sorted(review_items, key=lambda item: (item["word"], item["group_root"])),
    }

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                        encoding="utf-8")

    report = [
        "# Boku word-family generation audit", "",
        "Review artifact only. No live vocabulary, metadata, family file, or app code is modified.", "",
        f"- Source: {SOURCE_NAME} ({SOURCE_URL})",
        f"- License: {LICENSE}",
        f"- Attribution: {ATTRIBUTION}",
        "- Scope: English derivational relationships only; inflectional data excluded.",
        f"- Unique accepted derivational edges: **{len(morph_edges):,}**",
        f"- Curated seed edges: **{len(seed_edges):,}**",
        f"- Candidate groups connected to Boku: **{len(output_groups):,}**",
        f"- Candidate member records: **{total_members:,}**",
        f"- Components over 100 words: **{large_groups:,}**",
        f"- Components with multiple Boku base candidates: **{multi_base_groups:,}**",
        f"- Individual member review items: **{len(review_items):,}**", "",
        "## Candidate status", "",
    ]
    report.extend([f"- {key}: {value:,}" for key, value in sorted(status_counts.items())] or ["- None"])
    report.extend(["", "## POS evidence", ""])
    report.extend([f"- {key}: {value:,}" for key, value in sorted(pos_counts.items())] or ["- None"])
    report.extend(["", "## Review reasons", ""])
    report.extend([f"- {key}: {value:,}" for key, value in sorted(reason_counts.items())] or ["- None"])
    report.extend(["", "## Rejected source rows", ""])
    report.extend([f"- {key}: {value:,}" for key, value in sorted(rejected.items())] or ["- None"])
    report.extend([
        "", "## Review rules", "",
        "1. Do not import every source-attested form automatically.",
        "2. Review large components and multiple Boku base candidates for accidental over-merging.",
        "3. Check every form absent from Boku against independent lexical evidence and editorial priorities.",
        "4. POS comes from MorphyNet source/target annotations and existing Boku metadata; empty POS means evidence is unavailable.",
        "5. Identical relationships are deduplicated, with all source row numbers retained.",
        "6. Only the supplied derivational TSV is parsed. Inflectional paradigms must remain in a separate dataset and are not added to these families.",
        "7. Preserve MorphyNet CC BY-SA 3.0 attribution and share-alike terms for adapted data.", "",
    ])
    args.report.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(json.dumps(data["stats"], indent=2))
    print(f"Wrote {args.out} and {args.report}")


if __name__ == "__main__":
    main()
