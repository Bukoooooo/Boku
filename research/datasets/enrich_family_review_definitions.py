#!/usr/bin/env python3
"""Attach OEWN sense gloss context to the strict human-review shortlist."""
from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

from morphynet_family_queue import norm

OEWN_SOURCE = "Open English WordNet mirrored synset files"
OEWN_LICENSE = "CC BY 4.0 plus underlying Princeton WordNet terms"
OEWN_URL = "https://github.com/globalwordnet/english-wordnet"


def _member_details(member) -> tuple[str, str]:
    if isinstance(member, str):
        parts = member.split("%", 1)
        return norm(parts[0].replace("_", " ")), member if len(parts) > 1 else ""
    if isinstance(member, dict):
        value = member.get("lemma") or member.get("word") or member.get("member") or ""
        sense_key = member.get("sense_key") or member.get("senseKey") or member.get("id") or ""
        return norm(str(value).replace("_", " ")), str(sense_key)
    return "", ""


def _member_lemma(member) -> str:
    return _member_details(member)[0]


def _oewn_preferred_pos(candidate_pos_values: set[str]) -> set[str]:
    mapping = {
        "N": {"n"},
        "V": {"v"},
        "J": {"a", "s"},
        "R": {"r"},
    }
    return {
        pos
        for value in candidate_pos_values
        for pos in mapping.get(str(value).strip().upper(), set())
    }


def load_oewn_definitions(directory: Path) -> dict[str, list[dict[str, str]]]:
    definitions = defaultdict(list)
    files = []
    for pattern in ("noun.*.json", "verb.*.json", "adj.*.json", "adv.*.json"):
        files.extend(directory.glob(pattern))
    for path in sorted(set(files)):
        with path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        if not isinstance(data, dict):
            continue
        for synset_id, synset in data.items():
            if not isinstance(synset, dict):
                continue
            pos = str(synset.get("partOfSpeech", "")).casefold()
            raw_definitions = synset.get("definition", []) or []
            glosses = []
            for item in raw_definitions:
                if isinstance(item, str):
                    gloss = item.strip()
                elif isinstance(item, dict):
                    gloss = str(item.get("text") or item.get("definition") or "").strip()
                else:
                    gloss = ""
                if gloss and gloss not in glosses:
                    glosses.append(gloss)
            for member in synset.get("members", []) or []:
                lemma, sense_key = _member_details(member)
                if not lemma:
                    continue
                for gloss in glosses:
                    item = {
                        "synset_id": str(synset_id),
                        "sense_key": sense_key,
                        "lemma": lemma,
                        "pos": pos,
                        "definition": gloss,
                    }
                    if item not in definitions[lemma]:
                        definitions[lemma].append(item)
    return dict(definitions)


def _definition_selection_counts(definitions, word: str, preferred_pos: set[str], limit: int) -> dict[str, int | bool]:
    found = definitions.get(norm(word), [])
    matching = [item for item in found if not preferred_pos or item["pos"] in preferred_pos]
    selected = matching if matching else found
    return {
        "available": len(selected),
        "selected": min(len(selected), limit),
        "truncated": len(selected) > limit,
    }


def _select_definitions(definitions, word: str, preferred_pos: set[str], limit: int = 3) -> list[dict[str, str]]:
    found = definitions.get(norm(word), [])
    available_pos = sorted({item["pos"] for item in found if item.get("pos")})
    matching = [item for item in found if not preferred_pos or item["pos"] in preferred_pos]
    exact_match = bool(matching) if preferred_pos else False
    selected = matching if matching else found
    status = (
        "exact_preferred_pos_match" if exact_match
        else "pos_fallback_no_exact_match" if preferred_pos and found
        else "no_preferred_pos_filter"
    )
    return [
        {
            **item,
            "selection_status": status,
            "preferred_pos_values": sorted(preferred_pos),
            "available_lemma_pos_values": available_pos,
        }
        for item in selected[:limit]
    ]


def enrich_shortlist(
    shortlist_path: Path, crosscheck_path: Path, oewn_dir: Path,
    output_path: Path, summary_path: Path
) -> dict:
    definitions = load_oewn_definitions(oewn_dir)
    matched_anchors = defaultdict(set)
    with crosscheck_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("oewn_derivation_pair_match") == "no_oewn_derivation_match":
                continue
            if row.get("anchor_status") != "curated_family_anchor":
                continue
            candidate = norm(row.get("candidate_word", ""))
            for base in (x for x in row.get("anchor_family_bases", "").split(";") if x):
                matched_anchors[(candidate, base.casefold())].add(row.get("known_anchor", ""))

    rows = []
    with shortlist_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            candidate = row["candidate_word"]
            base = row["family_base"]
            candidate_pos = {x for x in row.get("candidate_pos_values", "").split(";") if x}
            preferred_oewn_pos = _oewn_preferred_pos(candidate_pos)
            anchors = sorted(x for x in matched_anchors.get((norm(candidate), base.casefold()), set()) if x)
            anchor_context = []
            anchor_context_counts = {
                "available": len(anchors),
                "selected": min(len(anchors), 3),
                "truncated": len(anchors) > 3,
            }
            for anchor in anchors[:3]:
                anchor_counts = _definition_selection_counts(definitions, anchor, set(), limit=2)
                anchor_context.append({
                    "word": anchor,
                    "definition_counts": anchor_counts,
                    "definitions": _select_definitions(definitions, anchor, set(), limit=2),
                })
            candidate_definition_counts = _definition_selection_counts(
                definitions, candidate, preferred_oewn_pos, limit=3
            )
            candidate_definitions = _select_definitions(definitions, candidate, preferred_oewn_pos, limit=3)
            candidate_available_pos = sorted({
                item["pos"] for item in definitions.get(norm(candidate), []) if item.get("pos")
            })
            candidate_has_exact_pos = any(pos in preferred_oewn_pos for pos in candidate_available_pos)
            row["oewn_candidate_definition_selection_status"] = (
                "exact_preferred_pos_match" if candidate_has_exact_pos
                else "pos_fallback_no_exact_match" if candidate_available_pos
                else "no_definition_found"
            )
            row["oewn_candidate_available_pos_values"] = ";".join(candidate_available_pos)
            row["oewn_candidate_expected_pos_values"] = ";".join(sorted(preferred_oewn_pos))
            row["oewn_candidate_definition_counts"] = json.dumps(candidate_definition_counts)
            row["oewn_candidate_definitions"] = json.dumps(
                candidate_definitions, ensure_ascii=False,
            )
            row["oewn_matched_anchor_words"] = ";".join(anchors)
            row["oewn_matched_anchor_context_counts"] = json.dumps(anchor_context_counts)
            row["oewn_matched_anchor_definitions"] = json.dumps(anchor_context, ensure_ascii=False)
            base_definition_counts = _definition_selection_counts(definitions, base, set(), limit=2)
            row["oewn_family_base_definition_counts"] = json.dumps(base_definition_counts)
            row["oewn_family_base_definitions"] = json.dumps(
                _select_definitions(definitions, base, set(), limit=2),
                ensure_ascii=False,
            )
            row["oewn_definition_source"] = OEWN_SOURCE
            row["oewn_definition_license"] = OEWN_LICENSE
            row["oewn_definition_url"] = OEWN_URL
            rows.append(row)

    def familiarity_order(row):
        try:
            return float(row.get("linguabase_familiarity_rank") or float("inf"))
        except (TypeError, ValueError):
            return float("inf")

    rows.sort(key=lambda row: (
        familiarity_order(row),
        row.get("family_base", "").casefold(),
        row.get("candidate_word", "").casefold(),
    ))
    for index, row in enumerate(rows, 1):
        row["review_priority_order"] = str(index)

    fields = list(rows[0].keys()) if rows else [
        "family_base", "candidate_word", "oewn_candidate_definitions",
        "oewn_matched_anchor_words", "oewn_matched_anchor_definitions",
        "oewn_family_base_definitions", "oewn_definition_source",
        "oewn_definition_license", "oewn_definition_url",
    ]
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        "shortlist_rows_enriched": len(rows),
        "rows_with_candidate_definitions": sum(bool(json.loads(row["oewn_candidate_definitions"])) for row in rows),
        "rows_with_matched_anchor_definitions": sum(
            any(item.get("definitions") for item in json.loads(row["oewn_matched_anchor_definitions"]))
            for row in rows
        ),
        "unique_oewn_headwords_with_definitions": len(definitions),
        "definition_limit_per_candidate": 3,
        "candidate_rows_with_truncated_definition_context": sum(
            json.loads(row["oewn_candidate_definition_counts"])["truncated"] for row in rows
        ),
        "candidate_total_available_definitions": sum(
            json.loads(row["oewn_candidate_definition_counts"])["available"] for row in rows
        ),
        "candidate_total_selected_definitions": sum(
            json.loads(row["oewn_candidate_definition_counts"])["selected"] for row in rows
        ),
        "rows_with_truncated_matched_anchor_list": sum(
            json.loads(row["oewn_matched_anchor_context_counts"])["truncated"] for row in rows
        ),
        "matched_anchor_words_available_total": sum(
            json.loads(row["oewn_matched_anchor_context_counts"])["available"] for row in rows
        ),
        "matched_anchor_words_with_definition_context_total": sum(
            json.loads(row["oewn_matched_anchor_context_counts"])["selected"] for row in rows
        ),
        "anchor_rows_with_any_truncated_definition_context": sum(
            any(item.get("definition_counts", {}).get("truncated") for item in json.loads(row["oewn_matched_anchor_definitions"]))
            for row in rows
        ),
        "family_base_rows_with_truncated_definition_context": sum(
            json.loads(row["oewn_family_base_definition_counts"])["truncated"] for row in rows
        ),
        "candidate_pos_fallback_rows": sum(
            row.get("oewn_candidate_definition_selection_status") == "pos_fallback_no_exact_match"
            for row in rows
        ),
        "candidate_no_definition_rows": sum(
            row.get("oewn_candidate_definition_selection_status") == "no_definition_found"
            for row in rows
        ),
        "candidate_pos_selection_policy": "MorphyNet candidate POS codes are mapped to OEWN POS (N→n, V→v, J→a/s, R→r). Candidate glosses are filtered to those expected OEWN POS values when available. If no exact POS gloss exists, all available POS glosses may be shown as an explicitly labelled fallback; this is context for human review, not a match or approval.",
        "definition_limit_per_anchor": 2,
        "definition_truncation_policy": "The private reviewer packet keeps configured small gloss limits and records available, selected, and truncated counts for candidate, matched-anchor, and family-base glosses. It also records whether the matched-anchor list itself exceeds the three-anchor context limit. The aggregate summary reports truncation totals; it does not expose lexical forms or glosses.",
        "automatic_import": False,
        "production_files_modified": False,
        "ordering": "Linguabase publisher familiarity rank ascending, then family base and candidate word; this is a weak prioritization signal, not a frequency or CEFR label.",
        "warning": "OEWN definitions provide synset-linked sense context only; the selected glosses are not proof of semantic equivalence or a derivational relation and do not replace human review.",
        "sense_locator_policy": "Each exported gloss retains its OEWN synset ID and member sense key when supplied by the source, so reviewers can trace the exact synset. Lemma-level lookup still returns multiple senses and does not select the semantically correct sense automatically.",
        "source_name": OEWN_SOURCE,
        "source_license": OEWN_LICENSE,
        "source_url": OEWN_URL,
    }
    summary_path.parent.mkdir(parents=True, exist_ok=True)
    summary_path.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--shortlist", type=Path, default=Path("dataset-audit/family-review-priority-shortlist.csv"))
    parser.add_argument("--crosscheck", type=Path, default=Path("dataset-audit/morphynet-oewn-derivation-crosscheck.csv"))
    parser.add_argument("--oewn-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("dataset-audit/family-review-priority-shortlist-with-definitions.csv"))
    parser.add_argument("--summary", type=Path, default=Path("dataset-audit/family-review-priority-shortlist-definitions-summary.json"))
    args = parser.parse_args()
    print(json.dumps(enrich_shortlist(
        args.shortlist, args.crosscheck, args.oewn_dir, args.output, args.summary
    ), indent=2))


if __name__ == "__main__":
    main()
