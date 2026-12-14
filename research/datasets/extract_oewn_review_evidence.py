#!/usr/bin/env python3
"""Extract compact OEWN sense evidence for the source-only curated-family shortlist."""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from morphynet_family_queue import norm

OEWN_SOURCE = "Open English WordNet"
OEWN_LICENSE = "CC BY 4.0 plus underlying Princeton WordNet terms"
OEWN_URL = "https://github.com/globalwordnet/english-wordnet"


def split_words(value: str) -> list[str]:
    return sorted({norm(x) for x in (value or "").split(";") if norm(x)})


def load_synset_glosses(oewn_dir: Path) -> tuple[dict[str, dict], int]:
    glosses: dict[str, dict] = {}
    files = []
    for pattern in ("noun.*.json", "verb.*.json", "adj.*.json", "adv.*.json"):
        files.extend(oewn_dir.glob(pattern))
    for path in sorted(set(files)):
        with path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            continue
        for synset_id, synset in data.items():
            if not isinstance(synset, dict):
                continue
            raw_definitions = synset.get("definition", []) or []
            if isinstance(raw_definitions, (str, dict)):
                raw_definitions = [raw_definitions]
            definitions = []
            for item in raw_definitions:
                if isinstance(item, str):
                    value = item.strip()
                elif isinstance(item, dict):
                    value = str(item.get("text") or item.get("definition") or "").strip()
                else:
                    value = ""
                if value and value not in definitions:
                    definitions.append(value)
            raw_examples = synset.get("examples", []) or []
            if isinstance(raw_examples, (str, dict)):
                raw_examples = [raw_examples]
            examples = []
            for item in raw_examples:
                if isinstance(item, str):
                    value = item.strip()
                elif isinstance(item, dict):
                    value = str(item.get("text") or item.get("example") or "").strip()
                else:
                    value = ""
                if value and value not in examples:
                    examples.append(value)
            if definitions or examples:
                glosses[str(synset_id)] = {
                    "pos": str(synset.get("partOfSpeech", "")).casefold(),
                    "definitions": definitions,
                    "examples": examples,
                }
    return glosses, len(set(files))


def sense_record(pos: str, sense: dict, synset_glosses: dict[str, dict]) -> dict:
    derivations = []
    for target in sense.get("derivation", []) or []:
        if isinstance(target, str):
            derivations.append(target.split("%", 1)[0].replace("_", " "))
        elif isinstance(target, dict):
            value = target.get("lemma") or target.get("target_lemma") or target.get("target")
            if value:
                derivations.append(str(value).replace("_", " "))
    synset_id = str(sense.get("synset", ""))
    synset = synset_glosses.get(synset_id, {})
    definitions = synset.get("definitions", [])
    definition = (
        sense.get("definition") or sense.get("gloss") or sense.get("description")
        or (definitions[0] if definitions else "")
    )
    examples = sense.get("examples", []) or synset.get("examples", [])
    if isinstance(examples, str):
        examples = [examples]
    return {
        "pos": pos,
        "sense_id": sense.get("id", ""),
        "synset": synset_id,
        "definition": definition,
        "definitions": definitions[:3],
        "examples": [str(x) for x in examples[:3]],
        "derivation_targets": sorted(set(derivations)),
    }


def load_requested_entries(
    oewn_dir: Path, requested: set[str], synset_glosses: dict[str, dict]
) -> dict[str, list[dict]]:
    found: dict[str, list[dict]] = {}
    files = sorted(oewn_dir.glob("entries-*.json"))
    if not files:
        raise SystemExit(f"No Open English WordNet entries-*.json files found in {oewn_dir}")
    for path in files:
        with path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            continue
        for lemma, buckets in data.items():
            word = norm(str(lemma).replace("_", " "))
            if word not in requested or not isinstance(buckets, dict):
                continue
            senses = found.setdefault(word, [])
            for pos, entry in buckets.items():
                if not isinstance(entry, dict):
                    continue
                for sense in entry.get("sense", []) or []:
                    if isinstance(sense, dict):
                        senses.append(sense_record(str(pos), sense, synset_glosses))
    return found


def load_requested_synsets(oewn_dir: Path, requested: set[str]) -> dict[str, dict]:
    found = {}
    patterns = ("noun.*.json", "verb.*.json", "adj.*.json", "adv.*.json")
    files = [path for pattern in patterns for path in sorted(oewn_dir.glob(pattern))]
    if not files:
        raise SystemExit(f"No OEWN noun/verb/adj/adv synset shards found in {oewn_dir}")
    for path in files:
        with path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            continue
        for synset_id in requested.intersection(data):
            value = data[synset_id]
            if isinstance(value, dict):
                found[synset_id] = value
    return found


def attach_synset_definitions(records: list[dict], synsets: dict[str, dict]) -> None:
    for record in records:
        synset = synsets.get(record.get("synset", ""), {})
        definition = synset.get("definition", synset.get("gloss", [])) or []
        if isinstance(definition, str):
            definition = [definition]
        examples = synset.get("examples", synset.get("example", [])) or []
        if isinstance(examples, str):
            examples = [examples]
        members = synset.get("members", []) or []
        if isinstance(members, str):
            members = [members]
        record["definition"] = " | ".join(str(x) for x in definition)
        record["examples"] = [str(x) for x in examples[:3]]
        record["synset_members"] = [str(x) for x in members[:12]]
        record["synset_part_of_speech"] = synset.get("partOfSpeech", "")
        record["ili"] = synset.get("ili", "")


def extract_evidence(template_path: Path, oewn_dir: Path, output_path: Path, summary_path: Path) -> dict:
    with template_path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    requested = set()
    for row in rows:
        requested.update(split_words(row.get("candidate_words", "")))
        requested.update(split_words(row.get("known_anchors", "")))
        requested.update(split_words(row.get("curated_family_bases", "")))
    synset_glosses, synset_files_inspected = load_synset_glosses(oewn_dir)
    entries = load_requested_entries(oewn_dir, requested, synset_glosses)

    fields = list(rows[0].keys()) if rows else []
    extra = [
        "oewn_candidate_senses_json", "oewn_anchor_senses_json",
        "oewn_family_base_senses_json", "oewn_candidate_sense_count",
        "oewn_anchor_sense_count", "oewn_family_base_sense_count",
        "oewn_source", "oewn_license", "oewn_url",
    ]
    output_rows = []
    found_candidates = set()
    found_anchors = set()
    found_bases = set()
    candidate_senses = 0
    definition_count = 0
    example_count = 0
    for row in rows:
        candidates = split_words(row.get("candidate_words", ""))
        anchors = split_words(row.get("known_anchors", ""))
        bases = split_words(row.get("curated_family_bases", ""))
        candidate_records = [record for word in candidates for record in entries.get(word, [])]
        anchor_records = [record for word in anchors for record in entries.get(word, [])]
        base_records = [record for word in bases for record in entries.get(word, [])]
        found_candidates.update(word for word in candidates if word in entries)
        found_anchors.update(word for word in anchors if word in entries)
        found_bases.update(word for word in bases if word in entries)
        candidate_senses += len(candidate_records)
        all_records = candidate_records + anchor_records + base_records
        definition_count += sum(bool(record["definition"]) for record in all_records)
        example_count += sum(bool(record["examples"]) for record in all_records)
        row.update({
            "oewn_candidate_senses_json": json.dumps(candidate_records, ensure_ascii=False, separators=(",", ":")),
            "oewn_anchor_senses_json": json.dumps(anchor_records, ensure_ascii=False, separators=(",", ":")),
            "oewn_family_base_senses_json": json.dumps(base_records, ensure_ascii=False, separators=(",", ":")),
            "oewn_candidate_sense_count": str(len(candidate_records)),
            "oewn_anchor_sense_count": str(len(anchor_records)),
            "oewn_family_base_sense_count": str(len(base_records)),
            "oewn_source": OEWN_SOURCE,
            "oewn_license": OEWN_LICENSE,
            "oewn_url": OEWN_URL,
        })
        output_rows.append(row)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields + extra)
        writer.writeheader()
        writer.writerows(output_rows)
    summary = {
        "review_rows_enriched": len(rows),
        "unique_requested_terms": len(requested),
        "unique_candidate_terms_with_oewn_entries": len(found_candidates),
        "unique_anchor_terms_with_oewn_entries": len(found_anchors),
        "unique_family_base_terms_with_oewn_entries": len(found_bases),
        "candidate_sense_records": candidate_senses,
        "synset_files_inspected": synset_files_inspected,
        "synsets_with_gloss_or_examples": len(synset_glosses),
        "sense_records_with_definitions": definition_count,
        "sense_records_with_examples": example_count,
        "oewn_source": OEWN_SOURCE,
        "oewn_license": OEWN_LICENSE,
        "oewn_url": OEWN_URL,
        "warning": "Sense glosses and examples help reviewers inspect meaning but do not establish sense identity or derivational correctness. Retain OEWN and Princeton WordNet attribution.",
        "automatic_import": False,
        "production_files_modified": False,
        "output_file": output_path.name,
    }
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--oewn-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/etymology-db/source-only-family-review-evidence-packet.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/etymology-db/source-only-family-review-evidence-summary.json"))
    args = parser.parse_args()
    print(json.dumps(extract_evidence(args.template, args.oewn_dir, args.output, args.summary), indent=2))


if __name__ == "__main__":
    main()
