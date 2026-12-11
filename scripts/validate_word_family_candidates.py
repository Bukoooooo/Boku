#!/usr/bin/env python3
"""Cross-check MorphyNet word-family candidates against ESDB/SCOWL and WordNet.

This produces review-only evidence. It never edits Boku production data.
"""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

POS_FILES = {"noun": "index.noun", "verb": "index.verb",
             "adjective": "index.adj", "adverb": "index.adv"}
DATA_FILES = {"noun": "data.noun", "verb": "data.verb",
              "adjective": "data.adj", "adverb": "data.adv"}
WORDNET_SENSE_LIMIT = 8
WORD_RE = re.compile(r"^[a-z]+(?:[-'][a-z]+)*$")
POSSIBLE_INFLECTIONAL_SUFFIXES = {"s", "es", "ed", "ing", "est"}


def norm(value):
    return str(value).strip().lower().replace("_", " ")


def read_scowl(path):
    """Read lowercase headwords from a plain ESDB/SCOWL word-list export."""
    words = set()
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        raw = line.strip().split("\t", 1)[0].strip()
        # The export includes proper names and acronyms; do not let capitalized
        # entries attest ordinary lowercase headwords.
        if not raw or raw.startswith("#") or raw != raw.lower():
            continue
        word = norm(raw)
        if WORD_RE.fullmatch(word):
            words.add(word)
    return words


def read_wordnet(directory):
    """Read Princeton WordNet index.* files and retain lemma-to-POS evidence."""
    entries = {}
    for pos, filename in POS_FILES.items():
        path = directory / filename
        if not path.exists():
            raise FileNotFoundError("Missing WordNet index file: %s" % path)
        with path.open(encoding="utf-8", errors="replace") as stream:
            for line in stream:
                if not line.strip() or line[0].isspace():
                    continue
                lemma = norm(line.split()[0])
                if WORD_RE.fullmatch(lemma):
                    entries.setdefault(lemma, set()).add(pos)
    return entries


def read_wordnet_senses(directory, limit=WORDNET_SENSE_LIMIT):
    """Read WordNet synset glosses as sense evidence, not family proof."""
    entries = {}
    for pos, filename in DATA_FILES.items():
        path = directory / filename
        if not path.exists():
            raise FileNotFoundError("Missing WordNet data file: %s" % path)
        with path.open(encoding="utf-8", errors="replace") as stream:
            for line in stream:
                if not line or not line[0].isdigit() or "|" not in line:
                    continue
                record, gloss = line.split("|", 1)
                fields = record.split()
                if len(fields) < 4:
                    continue
                try:
                    word_count = int(fields[3], 16)
                except ValueError:
                    continue
                word_start = 4
                word_end = word_start + (word_count * 2)
                if len(fields) < word_end:
                    continue
                lemmas = sorted({
                    norm(fields[word_start + (index * 2)])
                    for index in range(word_count)
                    if WORD_RE.fullmatch(norm(fields[word_start + (index * 2)]))
                })
                if not lemmas:
                    continue
                sense = {
                    "synset_offset": fields[0],
                    "pos": pos,
                    "lemmas": lemmas,
                    "gloss": gloss.strip(),
                }
                for lemma in lemmas:
                    senses = entries.setdefault(lemma, [])
                    if len(senses) < limit and not any(
                        item["synset_offset"] == sense["synset_offset"] and item["pos"] == pos
                        for item in senses
                    ):
                        senses.append(sense)
    return entries


def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidates", required=True, type=Path)
    parser.add_argument("--scowl", required=True, type=Path,
                        help="Plain lowercase headword list, one word per line")
    parser.add_argument("--wordnet-dir", required=True, type=Path,
                        help="Directory containing WordNet index.* and data.* files for all four POS categories")
    parser.add_argument("--out", type=Path, default=Path("build/word-family-validation.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-validation.md"))
    args = parser.parse_args()

    candidates = json.loads(args.candidates.read_text(encoding="utf-8"))
    scowl = read_scowl(args.scowl)
    wordnet = read_wordnet(args.wordnet_dir)
    wordnet_senses = read_wordnet_senses(args.wordnet_dir)
    groups, word_counts, edge_counts, reason_counts = [], Counter(), Counter(), Counter()
    seen_words, edge_total = set(), 0

    for group_index, group in enumerate(candidates.get("groups", [])):
        members, member_by_word = [], {}
        for member in group.get("members", []):
            word = norm(member.get("word", ""))
            if not word:
                continue
            scowl_hit = word in scowl
            wn_pos = sorted(wordnet.get(word, set()))
            morphynet_pos = sorted(set(member.get("pos", [])))
            if member.get("status") == "in_boku_vocabulary":
                status = "existing_boku_entry"
            elif scowl_hit and wn_pos:
                status = "supported_by_both_sources"
            elif scowl_hit or wn_pos:
                status = "supported_by_one_source"
            else:
                status = "no_external_source_match"
            reasons = []
            if not scowl_hit and not wn_pos:
                reasons.append("not_found_in_scowl_or_wordnet")
            if len(morphynet_pos) > 1:
                reasons.append("morphynet_multiple_pos_assignments")
            if wn_pos and morphynet_pos and not set(morphynet_pos).intersection(wn_pos):
                reasons.append("morphynet_wordnet_pos_disagreement")
            record = {
                "word": word, "boku_status": member.get("status"),
                "scowl_attested": scowl_hit, "wordnet_pos": wn_pos,
                "wordnet_senses": wordnet_senses.get(word, []),
                "morphynet_pos": morphynet_pos, "validation_status": status,
                "review_required": bool(reasons) or status != "existing_boku_entry",
                "review_reasons": reasons,
            }
            members.append(record)
            member_by_word[word] = record
            seen_words.add(word)
            word_counts[status] += 1
            reason_counts.update(reasons)

        edges = []
        for edge in group.get("relationships", []):
            source, target = norm(edge.get("source", "")), norm(edge.get("target", ""))
            source_member, target_member = member_by_word.get(source, {}), member_by_word.get(target, {})
            reasons = []
            if edge.get("type") != "curated_seed" and (
                source_member.get("validation_status") == "no_external_source_match" or
                target_member.get("validation_status") == "no_external_source_match"
            ):
                reasons.append("endpoint_lacks_external_lexical_support")
            morpheme = norm(edge.get("morpheme", ""))
            possible_comparative_er = (
                edge.get("type") == "suffix" and morpheme == "er"
                and norm(edge.get("source_pos", "")) == "adjective"
                and norm(edge.get("target_pos", "")) == "adjective"
            )
            if edge.get("type") == "suffix" and (
                morpheme in POSSIBLE_INFLECTIONAL_SUFFIXES or possible_comparative_er
            ):
                reasons.append("possible_inflectional_or_comparative_suffix_needs_review")
            if edge.get("type") == "prefix":
                base_form = source.replace("-", "")
                derived_form = target.replace("-", "")
                # Prefix-derived forms place the base after the prefix, but may
                # also add a suffix (e.g. account -> unaccountable). Do not
                # incorrectly require the base to be the final characters.
                # This is only a surface-form screen; all edges remain review-only.
                if base_form and base_form not in derived_form:
                    reasons.append("prefix_relation_base_not_found_in_target")
            if edge.get("type") == "curated_seed":
                reasons.append("curated_seed_requires_manual_review")
            for endpoint in (source_member, target_member):
                endpoint_reasons = set(endpoint.get("review_reasons", []))
                if endpoint_reasons.intersection({
                    "morphynet_multiple_pos_assignments",
                    "morphynet_wordnet_pos_disagreement",
                }):
                    reasons.append("endpoint_pos_evidence_needs_review")
                    break
            for endpoint, expected in ((source_member, edge.get("source_pos", "unknown")),
                                       (target_member, edge.get("target_pos", "unknown"))):
                if expected != "unknown" and endpoint.get("wordnet_pos") and expected not in endpoint["wordnet_pos"]:
                    reasons.append("edge_pos_not_supported_by_wordnet")
                    break
            record = dict(edge)
            record["validation_status"] = "review_required" if reasons else "lexically_supported_candidate"
            record["review_required"] = bool(reasons) or edge.get("type") == "curated_seed"
            record["review_reasons"] = sorted(set(reasons))
            edges.append(record)
            edge_counts[record["validation_status"]] += 1
            reason_counts.update(record["review_reasons"])
            edge_total += 1

        # A connected component is only an exploratory source grouping.
        groups.append({
            "candidate_component_index": group_index,
            "base_candidates": group.get("base_candidates", []),
            "component_size": len(members),
            "component_is_importable_family": False,
            "warning": "Connected component is exploratory, not an approved word family.",
            "members": members, "relationships": edges,
        })

    stats = {
        "input_candidate_groups": len(candidates.get("groups", [])),
        "unique_candidate_words": len(seen_words),
        "relationship_records": edge_total,
        "scowl_word_count": len(scowl), "wordnet_lemma_count": len(wordnet),
        "word_status_counts": dict(word_counts), "edge_status_counts": dict(edge_counts),
        "review_reason_counts": dict(reason_counts),
    }
    output = {
        "schema_version": 1,
        "generated_by": "scripts/validate_word_family_candidates.py",
        "policy": {
            "automatic_import_approved": False,
            "connected_components_are_final_families": False,
            "lexical_attestation_is_not_a_definition_or_sense_check": True,
            "scowl_and_wordnet_are_not_fully_independent": True,
            "esdb_has_partially_overlapping_provenance_with_wordnet": True,
            "wordnet_glosses_are_sense_evidence_not_family_proof": True,
        },
        "sources": {
            "morphynet_candidate_sha256": sha256(args.candidates),
            "scowl_wordlist_sha256": sha256(args.scowl),
            "wordnet_index_sha256": {pos: sha256(args.wordnet_dir / filename)
                                     for pos, filename in POS_FILES.items()},
            "wordnet_data_sha256": {pos: sha256(args.wordnet_dir / filename)
                                    for pos, filename in DATA_FILES.items()},
        },
        "stats": stats, "groups": groups,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Boku cross-source lexical validation audit", "",
        "Review artifact only. No Boku production files or candidate source files are modified.", "",
        "## Validation policy", "",
        "- ESDB/SCOWL and Princeton WordNet are cross-reference resources with partially overlapping provenance.",
        "- ESDB has used WordNet in parts of its data lineage; matches in both are not fully independent corroboration.",
        "- A match shows that a form is listed, not proof of its sense, learner value, or family relationship.",
        "- Connected components are exploratory groupings, never import-ready families.",
        "- No candidate is automatically approved for Boku.", "", "## Counts", "",
    ]
    for key, value in stats.items():
        if isinstance(value, int):
            lines.append("- **%s:** %s" % (key.replace("_", " "), format(value, ",")))
    for heading, counts in (("Word validation status", word_counts),
                            ("Relationship validation status", edge_counts),
                            ("Review reasons", reason_counts)):
        lines.extend(["", "## " + heading, ""])
        lines.extend("- **%s:** %s" % (key.replace("_", " "), format(value, ","))
                     for key, value in sorted(counts.items()))
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
