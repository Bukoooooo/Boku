#!/usr/bin/env python3
"""Audit Linguabase family memberships as undirected review-only candidates."""
import argparse
import csv
import gzip
import hashlib
import json
from collections import Counter
from pathlib import Path

MIXED = "present_as_active_and_quarantined_morphynet_edges"

EXCLUDED_GRAPH_STATUSES = {
    "cross_cluster_review", "intra_cluster_quarantined_review",
    "cluster_assignment_unresolved_review"
}


def digest_pair(left, right):
    a, b = sorted((left.casefold(), right.casefold()))
    return hashlib.blake2b((a + "\0" + b).encode("utf-8"), digest_size=16).digest()


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_vocabulary(path):
    words, core_words, multiword_words = set(), set(), set()
    rows = 0
    with gzip.open(path, "rt", encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream, delimiter="\t")
        required = {"word", "in_core", "is_mwe"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"Vocabulary file is missing columns: {sorted(required - set(reader.fieldnames or []))}")
        for row in reader:
            word = row["word"]
            if not word:
                continue
            rows += 1
            key = word.casefold()
            words.add(key)
            if row.get("in_core", "").lower() == "true":
                core_words.add(key)
            if row.get("is_mwe", "").lower() == "true":
                multiword_words.add(key)
    return words, core_words, multiword_words, rows


def load_graph_signals(path):
    """Load relationship corroboration only; graph nodes are not the full Boku lexicon."""
    graph = json.loads(path.read_text(encoding="utf-8"))
    active_pairs, quarantined_pairs = set(), set()
    active_directions, quarantined_directions = set(), set()
    for edge in graph.get("edges", []):
        source = edge.get("source_lemma", "").casefold()
        target = edge.get("target_lemma", "").casefold()
        if not source or not target:
            continue
        key = digest_pair(source, target)
        directed = (source, target)
        if edge.get("partition_status") in EXCLUDED_GRAPH_STATUSES:
            quarantined_pairs.add(key)
            quarantined_directions.add(directed)
        else:
            active_pairs.add(key)
            active_directions.add(directed)
    return active_pairs, quarantined_pairs, active_directions, quarantined_directions


def load_boku_vocabulary(path):
    """Read canonical Boku entries, including words absent from the family graph."""
    data = json.loads(path.read_text(encoding="utf-8"))
    entries = data if isinstance(data, list) else data.get("words", [])
    words = set()
    for entry in entries:
        if isinstance(entry, dict):
            word = entry.get("word")
        elif isinstance(entry, (list, tuple)) and entry:
            word = entry[0]
        else:
            word = None
        if isinstance(word, str) and word.strip():
            words.add(word.strip().casefold())
    return words


def flag_affix_like(value):
    return value.startswith("-") or value.endswith("-") or value in {"-", "--"}


def audit(args):
    vocab_words, vocab_core_words, vocab_mwe_words, vocab_rows = load_vocabulary(args.vocabulary)
    boku_words = load_boku_vocabulary(args.boku_vocabulary)
    morph_active, morph_quarantined, active_dirs, quarantined_dirs = load_graph_signals(args.graph)
    stats = Counter()
    unique_headwords = set()
    unique_members = set()
    unique_pairs = set()
    headword_counts = Counter()
    output_fields = [
        "source_dataset", "source_revision", "source_tier", "source_row_number", "source_row_id",
        "relative_position", "headword", "relative", "headword_in_vocabulary", "relative_in_vocabulary",
        "headword_in_core_vocabulary", "relative_in_core_vocabulary", "headword_is_multiword",
        "relative_is_multiword", "headword_affix_like", "relative_affix_like", "headword_in_boku",
        "relative_in_boku", "morphynet_pair_status", "morphynet_direction", "morphynet_quarantined_direction",
        "candidate_relation_type", "directionality", "human_decision", "approved"
    ]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(args.families, "rt", encoding="utf-8", newline="") as source, \
         gzip.open(args.output, "wt", encoding="utf-8", newline="") as target:
        reader = csv.DictReader(source, delimiter="\t")
        if not {"word", "relatives"}.issubset(reader.fieldnames or []):
            raise ValueError("Linguabase word-family file must contain word and relatives columns")
        writer = csv.DictWriter(target, fieldnames=output_fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row_number, row in enumerate(reader, start=2):
            headword = row.get("word", "")
            if not headword:
                stats["rows_missing_headword"] += 1
                continue
            stats["family_rows"] += 1
            head_key = headword.casefold()
            unique_headwords.add(head_key)
            headword_counts[head_key] += 1
            if head_key not in vocab_words:
                stats["headwords_missing_from_vocabulary"] += 1
            if head_key in vocab_mwe_words or " " in headword:
                stats["headword_multiword_rows"] += 1
            if flag_affix_like(headword):
                stats["affix_like_headword_rows"] += 1
            if headword != headword.lower():
                stats["capitalized_headword_rows"] += 1
            relatives_text = row.get("relatives", "") or ""
            relatives = relatives_text.split("|") if relatives_text else []
            row_seen = set()
            for position, relative in enumerate(relatives, start=1):
                if not relative:
                    continue
                stats["memberships"] += 1
                rel_key = relative.casefold()
                unique_members.add(rel_key)
                pair_key = digest_pair(headword, relative)
                unique_pairs.add(pair_key)
                if rel_key == head_key:
                    stats["self_memberships"] += 1
                if rel_key in row_seen:
                    stats["duplicate_relative_within_row"] += 1
                row_seen.add(rel_key)
                head_in_vocab = head_key in vocab_words
                rel_in_vocab = rel_key in vocab_words
                head_in_core = head_key in vocab_core_words
                rel_in_core = rel_key in vocab_core_words
                head_mwe = head_key in vocab_mwe_words or " " in headword
                rel_mwe = rel_key in vocab_mwe_words or " " in relative
                if not rel_in_vocab:
                    stats["relatives_missing_from_vocabulary"] += 1
                if rel_mwe:
                    stats["multiword_relative_memberships"] += 1
                if flag_affix_like(relative):
                    stats["affix_like_relative_memberships"] += 1
                if relative != relative.lower():
                    stats["capitalized_relative_memberships"] += 1
                has_active = pair_key in morph_active
                has_quarantined = pair_key in morph_quarantined
                if has_active and has_quarantined:
                    morph_status = MIXED
                elif has_active:
                    morph_status = "corroborated_by_active_morphynet_edge"
                elif has_quarantined:
                    morph_status = "present_only_as_quarantined_morphynet_edge"
                else:
                    morph_status = "no_morphynet_pair_match"
                stats["memberships_with_active_morphynet_pair"] += int(has_active)
                stats["memberships_with_quarantined_morphynet_pair"] += int(has_quarantined)
                stats["memberships_with_both_active_and_quarantined_morphynet_pairs"] += int(has_active and has_quarantined)

                active_forward = (head_key, rel_key) in active_dirs
                active_reverse = (rel_key, head_key) in active_dirs
                quarantined_forward = (head_key, rel_key) in quarantined_dirs
                quarantined_reverse = (rel_key, head_key) in quarantined_dirs
                if active_forward and active_reverse:
                    direction = "both_directions_in_morphynet"
                elif active_forward:
                    direction = "headword_to_relative"
                elif active_reverse:
                    direction = "relative_to_headword"
                else:
                    direction = "no_directed_pair_match"
                if quarantined_forward and quarantined_reverse:
                    quarantined_direction = "both_directions_in_morphynet"
                elif quarantined_forward:
                    quarantined_direction = "headword_to_relative"
                elif quarantined_reverse:
                    quarantined_direction = "relative_to_headword"
                else:
                    quarantined_direction = "no_directed_pair_match"
                stats["active_morphynet_forward_direction_rows"] += int(active_forward)
                stats["active_morphynet_reverse_direction_rows"] += int(active_reverse)
                stats["quarantined_morphynet_forward_direction_rows"] += int(quarantined_forward)
                stats["quarantined_morphynet_reverse_direction_rows"] += int(quarantined_reverse)
                if head_key in boku_words:
                    stats["memberships_with_boku_headword"] += 1
                if rel_key in boku_words:
                    stats["memberships_with_boku_relative"] += 1
                if head_key in boku_words and rel_key in boku_words:
                    stats["memberships_with_both_endpoints_in_boku"] += 1
                writer.writerow({
                    "source_dataset": "Linguabase",
                    "source_revision": args.source_revision,
                    "source_tier": "core",
                    "source_row_number": row_number,
                    "source_row_id": f"Linguabase:v1.1:core:{row_number}",
                    "relative_position": position,
                    "headword": headword,
                    "relative": relative,
                    "headword_in_vocabulary": str(head_in_vocab).lower(),
                    "relative_in_vocabulary": str(rel_in_vocab).lower(),
                    "headword_in_core_vocabulary": str(head_in_core).lower(),
                    "relative_in_core_vocabulary": str(rel_in_core).lower(),
                    "headword_is_multiword": str(head_mwe).lower(),
                    "relative_is_multiword": str(rel_mwe).lower(),
                    "headword_affix_like": str(flag_affix_like(headword)).lower(),
                    "relative_affix_like": str(flag_affix_like(relative)).lower(),
                    "headword_in_boku": str(head_key in boku_words).lower(),
                    "relative_in_boku": str(rel_key in boku_words).lower(),
                    "morphynet_pair_status": morph_status,
                    "morphynet_direction": direction,
                    "morphynet_quarantined_direction": quarantined_direction,
                    "candidate_relation_type": "morphological_or_etymological_kin_unspecified",
                    "directionality": "undirected",
                    "human_decision": "pending",
                    "approved": "false",
                })

    stats["unique_headwords"] = len(unique_headwords)
    stats["unique_relative_forms"] = len(unique_members)
    stats["unique_undirected_pairs_128bit_digest"] = len(unique_pairs)
    stats["duplicate_pair_memberships_across_rows"] = stats["memberships"] - len(unique_pairs)
    stats["duplicate_headword_rows"] = sum(count - 1 for count in headword_counts.values() if count > 1)
    stats["vocabulary_rows"] = vocab_rows
    stats["vocabulary_unique_words"] = len(vocab_words)
    stats["vocabulary_core_words"] = len(vocab_core_words)
    stats["vocabulary_multiword_entries"] = len(vocab_mwe_words)
    stats["boku_vocabulary_unique_word_count"] = len(boku_words)
    stats["morphynet_active_undirected_pairs"] = len(morph_active)
    stats["morphynet_quarantined_undirected_pairs"] = len(morph_quarantined)
    stats["human_approvals"] = 0
    stats["production_approvals"] = 0

    hashes = {
        "families_sha256": sha256_file(args.families),
        "vocabulary_sha256": sha256_file(args.vocabulary),
        "graph_sha256": sha256_file(args.graph),
        "boku_vocabulary_sha256": sha256_file(args.boku_vocabulary),
    }
    output = {
        "schema_version": 2,
        "generated_by": "scripts/audit_linguabase_word_families.py",
        "source": {
            "dataset": "Linguabase",
            "version": "1.1",
            "revision": args.source_revision,
            "license": "CC0-1.0",
            "family_semantics": "undirected morphological and etymological kin; relation subtype and POS are not supplied",
        },
        "policy": {
            "review_only": True,
            "no_directed_derivation_edges_inferred": True,
            "no_POS_inferred": True,
            "no_family_or_edge_approved": True,
            "boku_membership_uses_canonical_vocabulary_not_candidate_graph": True,
            "original_source_rows_preserved_in_membership_export": True,
            "active_and_quarantined_morphynet_matches_preserved_separately": True,
            "mixed_active_and_quarantined_pair_matches_preserved": True,
            "quarantined_directions_excluded_from_active_direction_counts": True,
        },
        "input_sha256": hashes,
        "stats": dict(stats),
    }
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# Linguabase word-family candidate audit", "",
             "This is an undirected, relation-type-unspecified candidate membership source. It is not a directed derivational graph and is not ground truth. Boku membership is checked against canonical vocabulary.json; the candidate graph is used only for relationship corroboration.", "",
             f"- Dataset revision: `{args.source_revision}`", "- License: CC0 1.0", "- Human approvals: 0", "- Production approvals: 0", "",
             "## Summary", ""]
    lines.extend(f"- **{key.replace('_', ' ')}:** {value:,}" for key, value in sorted(stats.items()))
    lines += ["", "## Interpretation", "",
              "- Keep core and full tiers separate. This audit processes core only.",
              "- The source relatives list mixes inflections, derivations, and etymological kin without POS or direction.",
              "- A MorphyNet pair match is cross-source corroboration, not automatic approval.",
              "- Active and quarantined MorphyNet pair matches and directions are recorded separately; a mixed pair remains explicitly mixed.",
              "- Direction diagnostics are partitioned by graph status; quarantined directions never contribute to active-direction counts.",
              "- Multi-word, capitalization, affix-like, missing-vocabulary, and ambiguous candidates remain reviewable records.",
              "- Every output membership retains its original source row number and remains pending."]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--families", type=Path, required=True)
    parser.add_argument("--vocabulary", type=Path, required=True)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--boku-vocabulary", type=Path, required=True,
                        help="Canonical Boku vocabulary.json used for existing-entry checks")
    parser.add_argument("--source-revision", required=True)
    parser.add_argument("--output", type=Path, default=Path("build/linguabase-family-memberships.tsv.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/linguabase-family-audit.json"))
    parser.add_argument("--report", type=Path, default=Path("build/linguabase-family-audit.md"))
    args = parser.parse_args()
    audit(args)


if __name__ == "__main__":
    main()
