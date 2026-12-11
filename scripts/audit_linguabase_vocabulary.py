#!/usr/bin/env python3
"""Audit Linguabase vocabulary as a review-only Boku lexical expansion source."""
import argparse
import csv
import gzip
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_graph_pos(path):
    """Load MorphyNet POS evidence only; graph membership is not Boku vocabulary membership."""
    graph = json.loads(path.read_text(encoding="utf-8"))
    morphynet_pos = defaultdict(set)
    for node in graph.get("nodes", []):
        if node.get("placeholder"):
            continue
        lemma = (node.get("lemma") or "").casefold()
        if not lemma:
            continue
        pos = node.get("pos")
        if pos and node.get("boku_status") != "not_a_lexical_item":
            morphynet_pos[lemma].add(pos)
    return morphynet_pos


def load_boku_vocabulary(path):
    """Read canonical Boku entries, including words with no family-graph node."""
    data = json.loads(path.read_text(encoding="utf-8"))
    words = set()
    entries = data if isinstance(data, list) else data.get("words", [])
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


def load_wordnet_pos(wordnet_dir):
    """Read direct lemma/POS evidence from the four WordNet 3.0 index files."""
    result = defaultdict(set)
    files = {
        "index.noun": "noun",
        "index.verb": "verb",
        "index.adj": "adj",
        "index.adv": "adv",
    }
    for filename, pos in files.items():
        path = wordnet_dir / filename
        if not path.is_file():
            raise FileNotFoundError(f"WordNet index file not found: {path}")
        with path.open("r", encoding="latin-1") as stream:
            for line in stream:
                if not line or line[0].isspace():
                    continue
                fields = line.split()
                if not fields:
                    continue
                lemma = fields[0]
                # Multiword WordNet lemmas use underscores and are not joined
                # to single-word vocabulary candidates in this audit.
                if "_" in lemma:
                    continue
                result[lemma.casefold()].add(pos)
    return result


def load_scowl_words(path):
    """Read lowercase ESDB/SCOWL headwords as lexical attestation only."""
    words = set()
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        raw = line.strip().split("\t", 1)[0].strip()
        if not raw or raw.startswith("#") or raw != raw.lower():
            continue
        if raw and all(char.isalpha() or char in "-'" for char in raw):
            words.add(raw.casefold())
    return words


def audit(args):
    boku_words = load_boku_vocabulary(args.boku_vocabulary)
    morphynet_pos = load_graph_pos(args.graph)
    wordnet_pos = load_wordnet_pos(args.wordnet_dir)
    scowl_words = load_scowl_words(args.scowl)
    stats = Counter()
    seen = set()
    fields = [
        "source_dataset", "source_revision", "source_tier", "source_row_number", "source_row_id",
        "word", "familiarity_score", "familiarity_rank", "in_core", "core_rank", "is_mwe",
        "n_chars", "n_words", "in_boku_vocabulary", "in_morphynet_graph", "morphynet_pos",
        "in_wordnet_lexicon", "wordnet_pos", "scowl_attested", "has_any_pos_evidence", "pos_evidence_sources",
        "candidate_type", "content_safety_status", "review_status", "human_decision", "approved"
    ]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(args.vocabulary, "rt", encoding="utf-8", newline="") as source, \
         gzip.open(args.output, "wt", encoding="utf-8", newline="") as target:
        reader = csv.DictReader(source, delimiter="\t")
        required = {"word", "familiarity_score", "familiarity_rank", "in_core", "core_rank", "is_mwe", "n_chars", "n_words"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"Vocabulary file is missing columns: {sorted(required - set(reader.fieldnames or []))}")
        writer = csv.DictWriter(target, fieldnames=fields, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for row_number, row in enumerate(reader, start=2):
            word = row.get("word", "")
            if not word:
                stats["rows_missing_word"] += 1
                continue
            key = word.casefold()
            stats["rows"] += 1
            if key in seen:
                stats["duplicate_casefolded_word_rows"] += 1
            seen.add(key)
            in_core = row.get("in_core", "").lower() == "true"
            is_mwe = row.get("is_mwe", "").lower() == "true" or " " in word
            in_boku = key in boku_words
            pos = sorted(morphynet_pos.get(key, set()))
            in_morphynet = bool(pos)
            wn_pos = sorted(wordnet_pos.get(key, set()))
            in_wordnet = bool(wn_pos)
            scowl_hit = key in scowl_words
            has_any_pos = bool(pos or wn_pos)
            pos_sources = []
            if in_morphynet:
                pos_sources.append("MorphyNet")
            if in_wordnet:
                pos_sources.append("WordNet")
            stats["core_rows"] += int(in_core)
            stats["multiword_rows"] += int(is_mwe)
            stats["single_word_rows"] += int(not is_mwe)
            stats["in_boku_rows"] += int(in_boku)
            stats["not_in_boku_rows"] += int(not in_boku)
            stats["with_morphynet_pos_rows"] += int(in_morphynet)
            stats["without_morphynet_pos_rows"] += int(not in_morphynet)
            stats["with_wordnet_pos_rows"] += int(in_wordnet)
            stats["without_wordnet_pos_rows"] += int(not in_wordnet)
            stats["with_any_lexical_pos_evidence_rows"] += int(has_any_pos)
            stats["without_any_lexical_pos_evidence_rows"] += int(not has_any_pos)
            stats["morphynet_only_pos_rows"] += int(in_morphynet and not in_wordnet)
            stats["wordnet_only_pos_rows"] += int(in_wordnet and not in_morphynet)
            stats["both_morphynet_and_wordnet_pos_rows"] += int(in_morphynet and in_wordnet)
            stats["scowl_attested_rows"] += int(scowl_hit)
            stats["not_scowl_attested_rows"] += int(not scowl_hit)
            stats["single_word_not_in_boku_rows"] += int(not is_mwe and not in_boku)
            stats["single_word_core_not_in_boku_rows"] += int(not is_mwe and in_core and not in_boku)
            stats["single_word_not_in_boku_with_morphynet_pos_rows"] += int(not is_mwe and not in_boku and in_morphynet)
            stats["single_word_not_in_boku_without_morphynet_pos_rows"] += int(not is_mwe and not in_boku and not in_morphynet)
            stats["single_word_not_in_boku_with_wordnet_pos_rows"] += int(not is_mwe and not in_boku and in_wordnet)
            stats["single_word_not_in_boku_without_wordnet_pos_rows"] += int(not is_mwe and not in_boku and not in_wordnet)
            stats["single_word_not_in_boku_with_any_lexical_pos_evidence_rows"] += int(not is_mwe and not in_boku and has_any_pos)
            stats["single_word_not_in_boku_without_any_lexical_pos_evidence_rows"] += int(not is_mwe and not in_boku and not has_any_pos)
            writer.writerow({
                "source_dataset": "Linguabase",
                "source_revision": args.source_revision,
                "source_tier": "full",
                "source_row_number": row_number,
                "source_row_id": f"Linguabase:v1.1:full-vocabulary:{row_number}",
                "word": word,
                "familiarity_score": row.get("familiarity_score", ""),
                "familiarity_rank": row.get("familiarity_rank", ""),
                "in_core": str(in_core).lower(),
                "core_rank": row.get("core_rank", ""),
                "is_mwe": str(is_mwe).lower(),
                "n_chars": row.get("n_chars", ""),
                "n_words": row.get("n_words", ""),
                "in_boku_vocabulary": str(in_boku).lower(),
                "in_morphynet_graph": str(in_morphynet).lower(),
                "morphynet_pos": "|".join(pos),
                "in_wordnet_lexicon": str(in_wordnet).lower(),
                "wordnet_pos": "|".join(wn_pos),
                "scowl_attested": str(scowl_hit).lower(),
                "has_any_pos_evidence": str(has_any_pos).lower(),
                "pos_evidence_sources": "|".join(pos_sources),
                "candidate_type": "existing_boku_entry" if in_boku else ("multiword_expression" if is_mwe else "single_word_candidate"),
                "content_safety_status": "not_assessed_scores_labels_not_imported",
                "review_status": "existing_entry" if in_boku else "pending_lexical_review",
                "human_decision": "not_applicable_existing_entry" if in_boku else "pending",
                "approved": "false",
            })

    stats["unique_casefolded_words"] = len(seen)
    stats["boku_vocabulary_unique_word_count"] = len(boku_words)
    stats["morphynet_lemma_count"] = len(morphynet_pos)
    stats["wordnet_lemma_count"] = len(wordnet_pos)
    stats["human_approvals"] = 0
    stats["production_approvals"] = 0
    summary = {
        "schema_version": 1,
        "generated_by": "scripts/audit_linguabase_vocabulary.py",
        "source": {
            "dataset": "Linguabase", "version": "1.1", "revision": args.source_revision,
            "tier": "full", "license": "CC0-1.0",
        },
        "policy": {
            "review_only": True,
            "no_pos_inferred": True,
            "no_vocabulary_entry_approved": True,
            "boku_membership_uses_canonical_vocabulary_not_candidate_graph": True,
            "content_safety_not_assessed": True,
            "scowl_attestation_is_not_pos_or_lexical_approval": True,
        },
        "input_sha256": {
            "vocabulary_sha256": sha256_file(args.vocabulary),
            "scowl_sha256": sha256_file(args.scowl),
            "graph_sha256": sha256_file(args.graph),
            "boku_vocabulary_sha256": sha256_file(args.boku_vocabulary),
            "wordnet_index_sha256": {
                filename: sha256_file(args.wordnet_dir / filename)
                for filename in ("index.noun", "index.verb", "index.adj", "index.adv")
            },
        },
        "stats": dict(stats),
    }
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# Linguabase vocabulary coverage audit", "",
             "This is a review-only lexical coverage inventory. Existing Boku membership is checked against canonical vocabulary.json, not the smaller derivational candidate graph. It does not add words to Boku or infer POS.",
             "Content safety is not assessed in this pass; the source's scores_labels table must be joined before any learner-facing use.", "",
             f"- Dataset revision: `{args.source_revision}`", "- Tier: full vocabulary", "- License: CC0 1.0", "- Human approvals: 0", "- Production approvals: 0", "",
             "## Summary", ""]
    lines.extend(f"- **{key.replace('_', ' ')}:** {value:,}" for key, value in sorted(stats.items()))
    lines += ["", "## Interpretation", "",
              "- Keep multi-word expressions separate from single-word vocabulary candidates.",
              "- Familiarity rank is a prioritization signal, not a correctness or frequency guarantee.",
              "- MorphyNet and WordNet POS overlap are direct source evidence for review, not a complete POS assignment.",
              "- SCOWL attestation is a separate spelling-list signal; it does not assign POS or prove sense validity.",
              "- No new word is approved or added to the production vocabulary by this audit."]
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vocabulary", type=Path, required=True,
                        help="Linguabase full vocabulary TSV")
    parser.add_argument("--boku-vocabulary", type=Path, required=True,
                        help="Canonical Boku vocabulary.json used for existing-entry checks")
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--wordnet-dir", type=Path, required=True)
    parser.add_argument("--scowl", type=Path, required=True,
                        help="Plain ESDB/SCOWL word list; used only for spelling attestation")
    parser.add_argument("--source-revision", required=True)
    parser.add_argument("--output", type=Path, default=Path("build/linguabase-vocabulary-candidates.tsv.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/linguabase-vocabulary-audit.json"))
    parser.add_argument("--report", type=Path, default=Path("build/linguabase-vocabulary-audit.md"))
    args = parser.parse_args()
    audit(args)


if __name__ == "__main__":
    main()
