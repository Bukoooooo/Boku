#!/usr/bin/env python3
"""Audit MorphyNet components not anchored to existing Boku vocabulary/seeds."""
import argparse
import csv
import gzip
import hashlib
import io
import json
from collections import Counter, defaultdict
from pathlib import Path

from generate_word_families import (
    UnionFind, curated_edges, deduplicate_edges, metadata_pos, parse_source,
    read_json, vocabulary_words,
)
from validate_word_family_candidates import read_scowl

PILOT_AFFIXES = {
    "prefix:un", "prefix:re", "prefix:pre", "prefix:dis",
    "suffix:ness", "suffix:ment", "suffix:able", "suffix:less",
    "suffix:ful", "suffix:tion",
}


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def component_id(words):
    return "unanchored:" + hashlib.sha256("\n".join(sorted(words)).encode("utf-8")).hexdigest()[:20]


def stable_id(prefix, payload):
    encoded = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return "%s:%s" % (prefix, hashlib.sha256(encoded.encode("utf-8")).hexdigest()[:20])


def resolve_pos(value, word, pos_by_word):
    original = (value or "unknown").strip().lower()
    positions = sorted(pos_by_word[word])
    if original != "unknown":
        return original, "source_annotation"
    if len(positions) == 1:
        return positions[0], "single_member_pos_fallback"
    if len(positions) > 1:
        return "unknown", "ambiguous_member_pos"
    return "unknown", "no_pos_evidence"


def size_band(size):
    if size == 1: return "1"
    if size <= 5: return "2-5"
    if size <= 10: return "6-10"
    if size <= 25: return "11-25"
    if size <= 100: return "26-100"
    return ">100"


def read_oewn_lexical_entries(path):
    entries = defaultdict(set)
    with gzip.open(path, "rt", encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            lemma = (row.get("lemma") or "").strip().lower()
            pos = (row.get("pos_label") or "").strip().lower()
            if pos == "adjective_satellite": pos = "adjective"
            if lemma and pos in {"noun", "verb", "adjective", "adverb"}:
                entries[lemma].add(pos)
    return entries


def build_audit(morph_edges, seed_edges, vocabulary, scowl_words, oewn_entries=None,
                metadata=None, source_sha256=None):
    oewn_entries, metadata = oewn_entries or {}, metadata or {}
    all_edges = list(morph_edges) + list(seed_edges)
    union, edges_by_root = UnionFind(), defaultdict(list)
    for edge in all_edges:
        union.union(edge["source"], edge["target"])
    components = defaultdict(set)
    for word in union.parent:
        components[union.find(word)].add(word)
    for edge in all_edges:
        edges_by_root[union.find(edge["source"])].append(edge)

    curated_words = {word for edge in seed_edges for word in (edge["source"], edge["target"])}
    anchors = set(vocabulary) | curated_words
    sizes, records, anchored = Counter(), [], Counter()
    scowl_hits_all, oewn_hits_all, oewn_pos_all, oewn_conflicts_all, lexical_all = set(), set(), set(), set(), set()
    pilot_targets, pilot_counts = set(), Counter()
    edges_both_scowl = edges_both_oewn = edges_both_lexical = 0
    coverage_50 = coverage_80 = 0

    for root, word_set in components.items():
        words = sorted(word_set)
        group_edges = sorted(
            edges_by_root[root],
            key=lambda e: (e["source"], e["target"], e["type"], e["morpheme"],
                          e["source_pos"], e["target_pos"], tuple(e.get("source_rows", []))),
        )
        if word_set & anchors:
            anchored["components"] += 1
            anchored["words"] += len(words)
            anchored["morphynet_edges"] += sum(e["evidence"] != "Boku existing curated family data" for e in group_edges)
            continue

        sizes[size_band(len(words))] += 1
        scowl_hits = sorted(w for w in words if w in scowl_words)
        scowl_hits_all.update(scowl_hits)
        pos_by_word = defaultdict(set)
        for edge in group_edges:
            if edge["source_pos"] != "unknown": pos_by_word[edge["source"]].add(edge["source_pos"])
            if edge["target_pos"] != "unknown": pos_by_word[edge["target"]].add(edge["target_pos"])
        for word in words: pos_by_word[word].update(metadata_pos(metadata, word))

        oewn_hits = sorted(w for w in words if oewn_entries.get(w))
        exact_pos = sorted(w for w in words if pos_by_word[w] & set(oewn_entries.get(w, set())))
        conflicts = sorted(w for w in words if pos_by_word[w] and oewn_entries.get(w)
                           and not (pos_by_word[w] & set(oewn_entries.get(w, set()))))
        lexical_hits = sorted(set(scowl_hits) | set(exact_pos))
        oewn_hits_all.update(oewn_hits)
        oewn_pos_all.update(exact_pos)
        oewn_conflicts_all.update(conflicts)
        lexical_all.update(lexical_hits)
        coverage = len(lexical_hits) / len(words) if words else 0.0
        coverage_50 += coverage >= 0.5
        coverage_80 += coverage >= 0.8

        comp_id, edge_records = component_id(words), []
        for edge in group_edges:
            if edge["evidence"] == "Boku existing curated family data": continue
            affix = "%s:%s" % (edge["type"], edge["morpheme"])
            if affix in PILOT_AFFIXES:
                pilot_counts[affix] += 1
                pilot_targets.add(edge["target"])
            sp, sr = resolve_pos(edge.get("source_pos"), edge["source"], pos_by_word)
            tp, tr = resolve_pos(edge.get("target_pos"), edge["target"], pos_by_word)
            source_scowl, target_scowl = edge["source"] in scowl_words, edge["target"] in scowl_words
            if source_scowl and target_scowl: edges_both_scowl += 1
            source_oewn = sp in oewn_entries.get(edge["source"], set())
            target_oewn = tp in oewn_entries.get(edge["target"], set())
            if source_oewn and target_oewn: edges_both_oewn += 1
            if (source_scowl or source_oewn) and (target_scowl or target_oewn): edges_both_lexical += 1

            rows = sorted(set(edge.get("source_rows", [])))
            identity = {"source": edge["source"], "target": edge["target"],
                        "source_pos": sp, "target_pos": tp, "type": edge["type"],
                        "morpheme": edge.get("morpheme", ""), "source_rows": rows,
                        "evidence": edge.get("evidence", "")}
            edge_records.append({
                "edge_id": stable_id("edge", identity),
                "component_id": comp_id,
                "source_node_id": "%s#%s" % (edge["source"], sp),
                "target_node_id": "%s#%s" % (edge["target"], tp),
                "source_lemma": edge["source"], "target_lemma": edge["target"],
                "source_pos": sp, "target_pos": tp,
                "source_pos_original": edge.get("source_pos", "unknown"),
                "target_pos_original": edge.get("target_pos", "unknown"),
                "source_pos_resolution": sr, "target_pos_resolution": tr,
                "relation_kind": "derivation" if edge["type"] in {"prefix", "suffix"} else edge["type"],
                "morpheme_type": edge["type"], "morpheme": edge.get("morpheme", ""),
                "source_evidence": {
                    "dataset": edge.get("evidence"),
                    "source_name": "MorphyNet English derivational morphology v1",
                    "source_url": "https://github.com/kbatsuren/MorphyNet/blob/378144f64df58c78db5245af19d16a511ccecf3a/eng/eng.derivational.v1.tsv",
                    "license": "CC BY-SA 3.0", "source_sha256": source_sha256,
                    "source_rows": rows,
                },
                "research_status": "unanchored_discovery_pending",
                "production_approved": False,
            })

        records.append({
            "component_id": comp_id, "anchor_status": "unanchored",
            "word_count": len(words), "edge_count": len(edge_records),
            "scowl_attested_word_count": len(scowl_hits),
            "scowl_coverage": round(len(scowl_hits) / len(words), 6),
            "oewn_attested_word_count": len(oewn_hits),
            "oewn_exact_pos_word_count": len(exact_pos),
            "oewn_pos_conflict_word_count": len(conflicts),
            "lexically_supported_word_count": len(lexical_hits),
            "lexical_coverage": round(coverage, 6),
            "pilot_affix_edge_count": sum(1 for e in edge_records
                if "%s:%s" % (e["morpheme_type"], e["morpheme"]) in PILOT_AFFIXES),
            "words": [{
                "lemma": w, "pos": sorted(pos_by_word[w]),
                "scowl_attested": w in scowl_words,
                "oewn_pos": sorted(oewn_entries.get(w, set())),
                "oewn_attested": bool(oewn_entries.get(w)),
                "oewn_exact_pos_match": bool(pos_by_word[w] & set(oewn_entries.get(w, set()))),
            } for w in words],
            "edges": edge_records,
        })

    records.sort(key=lambda x: x["component_id"])
    top = sorted(records, key=lambda x: (-x["lexically_supported_word_count"],
                -x["lexical_coverage"], -x["word_count"], x["component_id"]))[:25]
    largest = sorted(records, key=lambda x: (-x["edge_count"], -x["word_count"], x["component_id"]))[:10]
    stats = {
        "source_unique_derivational_edges": len(morph_edges),
        "curated_seed_edges": len(seed_edges),
        "source_component_count": len(components),
        "source_unique_word_count": len(union.parent),
        "anchored_component_count": anchored["components"],
        "anchored_word_count": anchored["words"],
        "anchored_morphynet_edge_count": anchored["morphynet_edges"],
        "unanchored_component_count": len(records),
        "unanchored_word_count": sum(x["word_count"] for x in records),
        "unanchored_morphynet_edge_count": sum(x["edge_count"] for x in records),
        "scowl_wordlist_count": len(scowl_words),
        "unanchored_scowl_attested_word_count": len(scowl_hits_all),
        "unanchored_oewn_attested_word_count": len(oewn_hits_all),
        "unanchored_oewn_exact_pos_word_count": len(oewn_pos_all),
        "unanchored_oewn_pos_conflict_word_count": len(oewn_conflicts_all),
        "unanchored_lexically_supported_word_count": len(lexical_all),
        "unanchored_edges_both_endpoints_scowl": edges_both_scowl,
        "unanchored_edges_both_endpoints_oewn_exact_pos": edges_both_oewn,
        "unanchored_edges_both_endpoints_lexically_supported": edges_both_lexical,
        "unanchored_components_lexical_coverage_at_least_50_pct": coverage_50,
        "unanchored_components_lexical_coverage_at_least_80_pct": coverage_80,
        "unanchored_pilot_affix_edge_count": sum(pilot_counts.values()),
        "unanchored_pilot_affix_target_count": len(pilot_targets),
        "unanchored_pilot_affix_counts": dict(sorted(pilot_counts.items())),
        "unanchored_component_size_distribution": dict(sorted(sizes.items())),
        "human_decisions_added": 0, "production_approvals_added": 0,
    }
    summary = {
        "schema_version": 1,
        "generated_by": "scripts/audit_unanchored_morphynet_components.py",
        "policy": {
            "full_morphynet_source_component_coverage": True,
            "components_are_discovery_neighborhoods_not_word_families": True,
            "scowl_match_is_lexical_evidence_not_relationship_approval": True,
            "oewn_exact_pos_match_is_lexical_evidence_not_relationship_approval": True,
            "human_decisions_added": 0, "learner_facing_approvals_added": 0,
            "production_approved": False,
        },
        "stats": stats,
        "top_lexically_supported_components": [{
            "component_id": x["component_id"], "word_count": x["word_count"],
            "edge_count": x["edge_count"],
            "lexically_supported_word_count": x["lexically_supported_word_count"],
            "lexical_coverage": x["lexical_coverage"],
            "sample_words": [w["lemma"] for w in x["words"] if w["scowl_attested"] or w["oewn_exact_pos_match"]][:12],
        } for x in top],
        "largest_unanchored_components": [{
            "component_id": x["component_id"], "word_count": x["word_count"],
            "edge_count": x["edge_count"], "sample_words": [w["lemma"] for w in x["words"][:12]],
        } for x in largest],
    }
    return summary, records


def render_report(summary):
    s = summary["stats"]
    lines = [
        "# Unanchored MorphyNet component discovery audit", "",
        "Full-source discovery inventory only. Connected components are not learner-facing word families.", "",
        f"- Unique MorphyNet derivation edges: **{s['source_unique_derivational_edges']:,}**",
        f"- Source connected components: **{s['source_component_count']:,}**",
        f"- Boku-anchored components: **{s['anchored_component_count']:,}**",
        f"- Unanchored components: **{s['unanchored_component_count']:,}**",
        f"- Unanchored words: **{s['unanchored_word_count']:,}**",
        f"- Unanchored MorphyNet edges: **{s['unanchored_morphynet_edge_count']:,}**",
        f"- Unanchored words with exact SCOWL match: **{s['unanchored_scowl_attested_word_count']:,}**",
        f"- Unanchored words with an OEWN lexical entry: **{s['unanchored_oewn_attested_word_count']:,}**",
        f"- Unanchored words with exact OEWN POS match: **{s['unanchored_oewn_exact_pos_word_count']:,}**",
        f"- Unanchored words with an OEWN POS conflict: **{s['unanchored_oewn_pos_conflict_word_count']:,}**",
        f"- Components with at least 50% combined lexical coverage: **{s['unanchored_components_lexical_coverage_at_least_50_pct']:,}**",
        f"- Components with at least 80% combined lexical coverage: **{s['unanchored_components_lexical_coverage_at_least_80_pct']:,}**",
        f"- Unanchored edges with both endpoints SCOWL-attested: **{s['unanchored_edges_both_endpoints_scowl']:,}**",
        f"- Unanchored edges with both endpoints lexically supported: **{s['unanchored_edges_both_endpoints_lexically_supported']:,}**",
        f"- Unanchored pilot-affix edges: **{s['unanchored_pilot_affix_edge_count']:,}**", "",
        "## Component size distribution", "", "| Size | Components |", "|---|---:|",
    ]
    for band, count in s["unanchored_component_size_distribution"].items():
        lines.append(f"| {band} | {count:,} |")
    lines.extend(["", "## Top lexically supported components", "",
                  "| Sample anchor | Words | Edges | Supported words | Coverage |",
                  "|---|---:|---:|---:|---:|"])
    for item in summary["top_lexically_supported_components"]:
        anchor = item["sample_words"][0] if item["sample_words"] else item["component_id"]
        lines.append(f"| {anchor} | {item['word_count']:,} | {item['edge_count']:,} | "
                     f"{item['lexically_supported_word_count']:,} | {item['lexical_coverage']:.1%} |")
    lines.extend(["", "## Interpretation limits", "",
        "- SCOWL attestation supports lexical existence only, not a proposed derivation or family boundary.",
        "- OEWN exact-POS matches support lexical status/POS only, not the proposed relationship or sense equivalence.",
        "- SCOWL does not comprehensively cover specialist vocabulary; absence is not rejection.",
        "- Every directed edge and family membership still requires independent review.",
        "- No human, learner-facing, or production approvals are created.", ""])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--vocabulary", type=Path, required=True)
    parser.add_argument("--families", type=Path, required=True)
    parser.add_argument("--metadata", type=Path, required=True)
    parser.add_argument("--scowl", type=Path, required=True)
    parser.add_argument("--oewn-entries", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, required=True)
    parser.add_argument("--out-gzip", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()

    parsed, rejected = parse_source(args.source)
    morph_edges = deduplicate_edges(parsed)
    families = read_json(args.families, {"groups": []})
    seed_edges = deduplicate_edges(curated_edges(families))
    vocabulary = vocabulary_words(read_json(args.vocabulary, []))
    metadata = read_json(args.metadata, {})
    scowl_words = read_scowl(args.scowl)
    oewn_entries = read_oewn_lexical_entries(args.oewn_entries)
    source_sha = sha256_file(args.source)
    summary, records = build_audit(morph_edges, seed_edges, vocabulary, scowl_words,
                                   oewn_entries, metadata, source_sha)
    summary["source"] = {
        "dataset": "MorphyNet English derivational morphology v1",
        "revision": "378144f64df58c78db5245af19d16a511ccecf3a",
        "license": "CC BY-SA 3.0",
        "attribution": "Batsuren, Bella & Giunchiglia (2021), MorphyNet, SIGMORPHON 2021.",
        "sha256": source_sha, "rejected_rows": dict(rejected),
    }
    summary["anchor_sources"] = {
        "vocabulary_sha256": sha256_file(args.vocabulary),
        "curated_families_sha256": sha256_file(args.families),
        "word_metadata_sha256": sha256_file(args.metadata),
    }
    summary["oewn_source"] = {
        "edition": "Open English WordNet 2025",
        "sha256": sha256_file(args.oewn_entries),
        "matching_policy": "exact lemma and POS; adjective satellite normalized to adjective",
    }
    summary["scowl_source"] = {
        "revision": "fb126c0b3666c73ee6e2e76a0302c3725cca0ac7",
        "sha256": sha256_file(args.scowl),
        "matching_policy": "exact lowercase headword only",
    }

    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_gzip.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with args.out_gzip.open("wb") as raw_output:
        with gzip.GzipFile(fileobj=raw_output, mode="wb", mtime=0) as compressed:
            with io.TextIOWrapper(compressed, encoding="utf-8", newline="\n") as stream:
                for record in records:
                    stream.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    args.report.write_text(render_report(summary), encoding="utf-8")


if __name__ == "__main__":
    main()
