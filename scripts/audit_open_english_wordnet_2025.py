#!/usr/bin/env python3
"""Audit Open English WordNet 2025 GWN-LMF data without approving lexical relations."""
import argparse
import csv
import gzip
import json
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

SOURCE_VERSION = "2025"
SOURCE_COMMIT = "dc343f2683279ecbb13fab4e2fd778d7b162d287"
SOURCE_SHA256 = "9ca6d1dcb75f822fdd66617f7d9da48142ace38dd544d6ad5e2feca1674ad3fe"
SOURCE_URL = "https://github.com/globalwordnet/english-wordnet/releases/download/2025-edition/english-wordnet-2025.xml.gz"
POS_LABELS = {
    "n": "noun", "v": "verb", "a": "adjective", "s": "adjective_satellite",
    "r": "adverb", "c": "conjunction", "p": "adposition", "x": "other",
    "u": "unknown",
}


def local_name(tag):
    return tag.rsplit("}", 1)[-1]


def child_elements(element, name):
    return [child for child in list(element) if local_name(child.tag) == name]


def tags_for(element):
    return [
        {"category": child.attrib.get("category", ""), "text": child.text or ""}
        for child in child_elements(element, "Tag")
    ]


def json_text(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def open_tsv(path, fields):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    stream = gzip.open(path, "wt", encoding="utf-8", newline="")
    writer = csv.DictWriter(stream, fieldnames=fields, delimiter="\t", lineterminator="\n")
    writer.writeheader()
    return stream, writer


def build(args):
    entries_fields = [
        "source_dataset", "source_revision", "entry_id", "lemma", "pos_code",
        "pos_label", "lemma_attributes_json", "lemma_tags_json", "forms_json",
        "senses_json", "sense_count", "form_count",
    ]
    synsets_fields = [
        "source_dataset", "source_revision", "synset_id", "pos_code", "pos_label",
        "ili", "attributes_json", "definitions_json", "examples_json",
    ]
    sense_rel_fields = [
        "source_dataset", "source_revision", "source_entry_id", "source_sense_id",
        "source_lemma", "source_pos", "source_synset_id", "target_entry_id",
        "target_sense_id", "target_lemma", "target_pos", "target_synset_id",
        "relation_type", "relation_direction", "family_review_scope",
        "target_resolved", "human_decision", "approved",
    ]
    synset_rel_fields = [
        "source_dataset", "source_revision", "source_synset_id", "source_pos",
        "target_synset_id", "target_pos", "relation_type", "relation_direction",
        "semantic_relation_only", "human_decision", "approved",
    ]

    source_dataset = "Open English WordNet"
    source_revision = f"2025:{args.source_commit}"
    sense_index = {}
    sense_relations = []
    synset_index = {}
    synset_relations = []
    pos_counts = Counter()
    relation_types = Counter()
    synset_relation_types = Counter()
    lemma_keys = set()
    stats = Counter()

    entries_stream, entries_writer = open_tsv(args.entries_output, entries_fields)
    synsets_stream, synsets_writer = open_tsv(args.synsets_output, synsets_fields)
    try:
        with gzip.open(args.input, "rb") as source:
            stack = []
            for event, element in ET.iterparse(source, events=("start", "end")):
                name = local_name(element.tag)
                if event == "start":
                    stack.append(element)
                    continue

                if name == "LexicalEntry":
                    entry_id = element.attrib.get("id", "")
                    lemma_element = next(iter(child_elements(element, "Lemma")), None)
                    lemma = lemma_element.attrib.get("writtenForm", "") if lemma_element is not None else ""
                    pos = lemma_element.attrib.get("partOfSpeech", "") if lemma_element is not None else ""
                    forms = []
                    senses = []

                    for child in list(element):
                        child_name = local_name(child.tag)
                        if child_name == "Form":
                            forms.append({
                                "written_form": child.attrib.get("writtenForm", ""),
                                "attributes": dict(child.attrib),
                                "tags": tags_for(child),
                            })
                        elif child_name == "Sense":
                            sense_id = child.attrib.get("id", "")
                            synset_id = child.attrib.get("synset", "")
                            sense_record = {
                                "attributes": dict(child.attrib),
                                "tags": tags_for(child),
                                "examples": [
                                    {"text": x.text or "", "attributes": dict(x.attrib)}
                                    for x in child_elements(child, "Example")
                                ],
                            }
                            senses.append(sense_record)
                            if sense_id:
                                sense_index[sense_id] = {
                                    "entry_id": entry_id, "lemma": lemma, "pos": pos,
                                    "synset_id": synset_id,
                                }
                            for relation in child_elements(child, "SenseRelation"):
                                relation_record = dict(relation.attrib)
                                relation_record["source_entry_id"] = entry_id
                                relation_record["source_sense_id"] = sense_id
                                relation_record["source_lemma"] = lemma
                                relation_record["source_pos"] = pos
                                relation_record["source_synset_id"] = synset_id
                                sense_relations.append(relation_record)
                                relation_types[relation_record.get("relType", "unknown")] += 1

                    entries_writer.writerow({
                        "source_dataset": source_dataset,
                        "source_revision": source_revision,
                        "entry_id": entry_id,
                        "lemma": lemma,
                        "pos_code": pos,
                        "pos_label": POS_LABELS.get(pos, "unmapped"),
                        "lemma_attributes_json": json_text(dict(lemma_element.attrib) if lemma_element is not None else {}),
                        "lemma_tags_json": json_text(tags_for(lemma_element) if lemma_element is not None else []),
                        "forms_json": json_text(forms),
                        "senses_json": json_text(senses),
                        "sense_count": len(senses),
                        "form_count": len(forms),
                    })
                    stats["lexical_entries"] += 1
                    stats["senses"] += len(senses)
                    stats["inflected_or_variant_forms"] += len(forms)
                    pos_counts[pos or "missing"] += 1
                    if lemma:
                        lemma_keys.add(lemma.casefold())

                elif name == "Synset":
                    synset_id = element.attrib.get("id", "")
                    pos = element.attrib.get("partOfSpeech", "")
                    definitions = [
                        {"text": x.text or "", "attributes": dict(x.attrib)}
                        for x in child_elements(element, "Definition")
                    ]
                    examples = [
                        {"text": x.text or "", "attributes": dict(x.attrib)}
                        for x in child_elements(element, "Example")
                    ]
                    synset_index[synset_id] = {"pos": pos}
                    synsets_writer.writerow({
                        "source_dataset": source_dataset,
                        "source_revision": source_revision,
                        "synset_id": synset_id,
                        "pos_code": pos,
                        "pos_label": POS_LABELS.get(pos, "unmapped"),
                        "ili": element.attrib.get("ili", ""),
                        "attributes_json": json_text(dict(element.attrib)),
                        "definitions_json": json_text(definitions),
                        "examples_json": json_text(examples),
                    })
                    stats["synsets"] += 1
                    for relation in child_elements(element, "SynsetRelation"):
                        relation_record = dict(relation.attrib)
                        relation_record["source_synset_id"] = synset_id
                        relation_record["source_pos"] = pos
                        synset_relations.append(relation_record)
                        synset_relation_types[relation_record.get("relType", "unknown")] += 1

                if name in ("LexicalEntry", "Synset") and len(stack) > 1:
                    try:
                        stack[-2].remove(element)
                    except ValueError:
                        pass
                stack.pop()
    finally:
        entries_stream.close()
        synsets_stream.close()

    sense_stream, sense_writer = open_tsv(args.sense_relations_output, sense_rel_fields)
    unresolved_sense_targets = 0
    family_scope_counts = Counter()
    try:
        for relation in sense_relations:
            target_id = relation.get("target", "")
            target = sense_index.get(target_id)
            relation_type = relation.get("relType", "unknown")
            if relation_type == "derivation":
                scope = "candidate_family_evidence"
            elif relation_type == "pertainym":
                scope = "related_lexeme_evidence"
            elif relation_type == "participle":
                scope = "possible_participial_or_inflectional_relation"
            else:
                scope = "other_sense_relation"
            resolved = target is not None
            unresolved_sense_targets += not resolved
            family_scope_counts[scope] += 1
            sense_writer.writerow({
                "source_dataset": source_dataset,
                "source_revision": source_revision,
                "source_entry_id": relation.get("source_entry_id", ""),
                "source_sense_id": relation.get("source_sense_id", ""),
                "source_lemma": relation.get("source_lemma", ""),
                "source_pos": relation.get("source_pos", ""),
                "source_synset_id": relation.get("source_synset_id", ""),
                "target_entry_id": target.get("entry_id", "") if target else "",
                "target_sense_id": target_id,
                "target_lemma": target.get("lemma", "") if target else "",
                "target_pos": target.get("pos", "") if target else "",
                "target_synset_id": target.get("synset_id", "") if target else "",
                "relation_type": relation_type,
                "relation_direction": "source_to_target_as_encoded",
                "family_review_scope": scope,
                "target_resolved": str(resolved).lower(),
                "human_decision": "pending",
                "approved": "false",
            })
    finally:
        sense_stream.close()

    synset_stream, synset_writer = open_tsv(args.synset_relations_output, synset_rel_fields)
    unresolved_synset_targets = 0
    try:
        for relation in synset_relations:
            target_id = relation.get("target", "")
            target = synset_index.get(target_id)
            resolved = target is not None
            unresolved_synset_targets += not resolved
            synset_writer.writerow({
                "source_dataset": source_dataset,
                "source_revision": source_revision,
                "source_synset_id": relation.get("source_synset_id", ""),
                "source_pos": relation.get("source_pos", ""),
                "target_synset_id": target_id,
                "target_pos": target.get("pos", "") if target else "",
                "relation_type": relation.get("relType", "unknown"),
                "relation_direction": "source_to_target_as_encoded",
                "semantic_relation_only": "true",
                "human_decision": "pending",
                "approved": "false",
            })
    finally:
        synset_stream.close()

    stats["unique_casefolded_lemmas"] = len(lemma_keys)
    stats["sense_relations"] = len(sense_relations)
    stats["synset_relations"] = len(synset_relations)
    stats["total_relations"] = len(sense_relations) + len(synset_relations)
    stats["sense_relation_targets_unresolved"] = unresolved_sense_targets
    stats["synset_relation_targets_unresolved"] = unresolved_synset_targets

    summary = {
        "schema_version": 1,
        "generated_by": "scripts/audit_open_english_wordnet_2025.py",
        "source": {
            "dataset": source_dataset,
            "edition": "2025 core edition",
            "release_tag": "2025-edition",
            "release_commit": args.source_commit,
            "source_url": SOURCE_URL,
            "asset_sha256": args.source_sha256,
            "license": "CC BY 4.0 with the underlying Princeton WordNet 3.1 license notice",
            "attribution": "Open English WordNet Team and Princeton University",
        },
        "stats": {
            **dict(stats),
            "lexical_entry_pos_counts": dict(sorted(pos_counts.items())),
            "sense_relation_type_counts": dict(sorted(relation_types.items())),
            "sense_relation_review_scope_counts": dict(sorted(family_scope_counts.items())),
            "synset_relation_type_counts": dict(sorted(synset_relation_types.items())),
        },
        "release_reference_counts": {
            "lexical_entries_or_words": 135969,
            "synsets": 107519,
            "relations": 355064,
            "note": "Published release reference counts; compare with parsed counts, do not treat mismatches as silent data corruption without checking the release format.",
        },
        "policy": {
            "audit_only": True,
            "sense_relation_direction_is_preserved_as_encoded_not_interpreted_as_parent_child": True,
            "only_derivation_relations_are_flagged_as_candidate_family_evidence": True,
            "pertainym_and_participle_relations_remain_separately_classified": True,
            "synset_relations_are_semantic_not_family_edges": True,
            "inflected_or_variant_forms_are_kept_separate_from_lexical_relations": True,
            "no_relations_are_approved_or_rejected": True,
        },
    }
    Path(args.summary).parent.mkdir(parents=True, exist_ok=True)
    Path(args.summary).write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    s = summary["stats"]
    lines = [
        "# Open English WordNet 2025 audit", "",
        "Audit-only extraction. Sense relations preserve the direction encoded by the source, but are not interpreted as base-to-derivative parent-child edges. Synset relations are semantic links, not word-family edges. Forms remain separate from lexical relations.", "",
        "## Source", "",
        f"- Release: [Open English WordNet 2025](https://github.com/globalwordnet/english-wordnet/releases/tag/2025-edition)",
        f"- Pinned commit: `{args.source_commit}`",
        f"- Asset SHA-256: `{args.source_sha256}`",
        "- License: CC BY 4.0 plus the underlying Princeton WordNet 3.1 license notice.",
        "- Attribution: Open English WordNet Team and Princeton University.", "",
        "## Parsed coverage", "",
        f"- Lexical entries: **{s.get('lexical_entries', 0):,}**",
        f"- Unique casefolded lemmas: **{s.get('unique_casefolded_lemmas', 0):,}**",
        f"- Synsets: **{s.get('synsets', 0):,}**",
        f"- Senses: **{s.get('senses', 0):,}**",
        f"- Inflected or variant forms: **{s.get('inflected_or_variant_forms', 0):,}**",
        f"- Sense relations: **{s.get('sense_relations', 0):,}**",
        f"- Synset relations: **{s.get('synset_relations', 0):,}**",
        f"- Total parsed relations: **{s.get('total_relations', 0):,}**",
        f"- Unresolved sense relation targets: **{s.get('sense_relation_targets_unresolved', 0):,}**",
        f"- Unresolved synset relation targets: **{s.get('synset_relation_targets_unresolved', 0):,}**", "",
        "## Part-of-speech coverage", "",
        "| POS code | Label | Entries |", "|---|---|---:|",
    ]
    for pos, count in sorted(pos_counts.items()):
        lines.append(f"| {pos} | {POS_LABELS.get(pos, 'unmapped')} | {count:,} |")
    lines += ["", "## Sense relation types", "", "| Relation type | Count |", "|---|---:|"]
    for relation_type, count in sorted(relation_types.items()):
        lines.append(f"| {relation_type} | {count:,} |")
    lines += ["", "## Family-review scopes", "", "| Scope | Count |", "|---|---:|"]
    for scope, count in sorted(family_scope_counts.items()):
        lines.append(f"| {scope} | {count:,} |")
    lines += ["", "## Synset relation types", "", "| Relation type | Count |", "|---|---:|"]
    for relation_type, count in sorted(synset_relation_types.items()):
        lines.append(f"| {relation_type} | {count:,} |")
    lines += ["", "## Approval status", "", "- Human approvals: **0**",
              "- Approved lexical relations: **0**",
              "- This source audit does not alter Boku's family graph or production vocabulary.", ""]
    Path(args.report).parent.mkdir(parents=True, exist_ok=True)
    Path(args.report).write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--entries-output", type=Path, default=Path("build/oewn-2025-lexical-entries.tsv.gz"))
    parser.add_argument("--synsets-output", type=Path, default=Path("build/oewn-2025-synsets.tsv.gz"))
    parser.add_argument("--sense-relations-output", type=Path, default=Path("build/oewn-2025-sense-relations.tsv.gz"))
    parser.add_argument("--synset-relations-output", type=Path, default=Path("build/oewn-2025-synset-relations.tsv.gz"))
    parser.add_argument("--summary", type=Path, default=Path("build/oewn-2025-audit.json"))
    parser.add_argument("--report", type=Path, default=Path("build/oewn-2025-audit.md"))
    parser.add_argument("--source-commit", default=SOURCE_COMMIT)
    parser.add_argument("--source-sha256", default=SOURCE_SHA256)
    args = parser.parse_args()
    build(args)


if __name__ == "__main__":
    main()
