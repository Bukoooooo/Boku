#!/usr/bin/env python3
"""Attach diagnostic Open English WordNet 2025 evidence to boundary proposals."""
import argparse, csv, gzip, json
from collections import Counter, defaultdict
from pathlib import Path

SOURCE = {
    "name": "Open English WordNet", "release": "2025",
    "commit": "dc343f2683279ecbb13fab4e2fd778d7b162d287",
    "asset_sha256": "9ca6d1dcb75f822fdd66617f7d9da48142ace38dd544d6ad5e2feca1674ad3fe",
    "url": "https://github.com/globalwordnet/english-wordnet/releases/tag/2025-edition",
    "license": "CC BY 4.0 plus the underlying Princeton WordNet 3.1 license notice",
    "attribution": "Open English WordNet Team and Princeton University",
}
POS = {"n": "noun", "v": "verb", "a": "adjective", "s": "adjective", "r": "adverb"}


def open_tsv(path):
    path = Path(path)
    return gzip.open(path, "rt", encoding="utf-8", newline="") if path.suffix == ".gz" else path.open("r", encoding="utf-8", newline="")


def load_synsets(path):
    result = {}
    with open_tsv(path) as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            try:
                definitions = json.loads(row.get("definitions_json") or "[]")
            except json.JSONDecodeError:
                definitions = []
            result[row["synset_id"]] = [x.get("text", "") for x in definitions if x.get("text")]
    return result


def load_entries(path, synsets):
    by_pair, by_lemma = defaultdict(list), defaultdict(set)
    with open_tsv(path) as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            lemma = row.get("lemma", "")
            pos = POS.get(row.get("pos_code"), row.get("pos_label", "unknown").casefold())
            try:
                senses = json.loads(row.get("senses_json") or "[]")
            except json.JSONDecodeError:
                senses = []
            profiles = []
            for sense in senses[:8]:
                attrs = sense.get("attributes", {})
                synset_id = attrs.get("synset")
                profiles.append({"sense_id": attrs.get("id"), "synset_id": synset_id,
                                 "definitions": synsets.get(synset_id, []), "tags": sense.get("tags", [])})
            by_pair[(lemma.casefold(), pos)].append({
                "entry_id": row.get("entry_id"), "lemma": lemma, "pos_code": row.get("pos_code"),
                "pos_label": row.get("pos_label"), "sense_count": int(row.get("sense_count") or len(senses)),
                "form_count": int(row.get("form_count") or 0), "senses": profiles,
            })
            by_lemma[lemma.casefold()].add(pos)
    return by_pair, by_lemma


def load_derivations(path):
    index = defaultdict(list)
    with open_tsv(path) as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            if row.get("relation_type") != "derivation" or row.get("family_review_scope") != "candidate_family_evidence":
                continue
            key = (row.get("source_lemma", "").casefold(), POS.get(row.get("source_pos"), row.get("source_pos")),
                   row.get("target_lemma", "").casefold(), POS.get(row.get("target_pos"), row.get("target_pos")))
            index[key].append({k: row.get(k) for k in (
                "source_dataset", "source_revision", "source_entry_id", "source_sense_id", "source_lemma",
                "source_pos", "target_entry_id", "target_sense_id", "target_lemma", "target_pos",
                "relation_type", "relation_direction", "family_review_scope", "target_resolved")})
    return index


def endpoint_evidence(endpoint, by_pair, by_lemma):
    lemma = endpoint.get("lemma")
    if endpoint.get("placeholder") or not lemma:
        return {"status": "unresolved_placeholder", "attested": False, "entries": [], "other_pos": []}
    pos = endpoint.get("pos")
    if not pos:
        return {"status": "unresolved_pos", "attested": False, "entries": [],
                "other_pos": sorted(by_lemma.get(lemma.casefold(), set()))}
    matches = by_pair.get((lemma.casefold(), pos), [])
    other = sorted(by_lemma.get(lemma.casefold(), set()) - {pos})
    if matches:
        return {"status": "attested_exact_pos", "attested": True, "entries": matches, "other_pos": other}
    if other:
        return {"status": "lemma_attested_other_pos", "attested": False, "entries": [], "other_pos": other}
    return {"status": "not_attested", "attested": False, "entries": [], "other_pos": []}


def build(proposals, entries_path, synsets_path, relations_path):
    synsets = load_synsets(synsets_path)
    by_pair, by_lemma = load_entries(entries_path, synsets)
    derivations = load_derivations(relations_path)
    output, endpoint_counts = [], Counter()
    both = one = neither = direct = 0
    for original in proposals.get("proposals", []):
        item = json.loads(json.dumps(original))
        source, target = item.get("source", {}), item.get("target", {})
        se, te = endpoint_evidence(source, by_pair, by_lemma), endpoint_evidence(target, by_pair, by_lemma)
        endpoint_counts[se["status"]] += 1
        endpoint_counts[te["status"]] += 1
        hits = []
        if all(x.get("lemma") and x.get("pos") for x in (source, target)):
            forward = (source["lemma"].casefold(), source["pos"], target["lemma"].casefold(), target["pos"])
            reverse = (target["lemma"].casefold(), target["pos"], source["lemma"].casefold(), source["pos"])
            hits += [{"pair_orientation": "same_lemma_pos_order_as_proposal", **r} for r in derivations.get(forward, [])]
            hits += [{"pair_orientation": "reverse_lemma_pos_order_to_proposal", **r} for r in derivations.get(reverse, [])]
        direct += bool(hits)
        both += se["attested"] and te["attested"]
        one += se["attested"] != te["attested"]
        neither += not se["attested"] and not te["attested"]
        item["oewn_2025_evidence"] = {
            "source_endpoint": se, "target_endpoint": te, "direct_derivation_relation_matches": hits,
            "direct_derivation_relation_status": (
                "matching_relation_records_found" if hits else
                "no_exact_lemma_pos_pair_match" if all(x.get("lemma") and x.get("pos") for x in (source, target))
                else "not_evaluable_unresolved_endpoint"),
            "interpretation_warning": (
                "Endpoint attestation is not proof of the proposed relationship. OEWN relation direction is "
                "preserved, not converted into a parent-child decision. No match is not evidence of invalidity."),
        }
        output.append(item)
    stats = {
        "proposals": len(output), "endpoint_slots": 2 * len(output),
        "endpoint_status_counts": dict(sorted(endpoint_counts.items())),
        "proposals_both_endpoints_attested_exact_pos": both,
        "proposals_one_endpoint_attested_exact_pos": one,
        "proposals_neither_endpoint_attested_exact_pos": neither,
        "proposals_with_direct_oewn_derivation_pair_match": direct,
        "proposals_without_direct_oewn_derivation_pair_match": len(output) - direct,
        "human_decisions_pending": sum(x.get("human_decision") == "pending" for x in output),
        "approved_proposals": sum(x.get("approved") is True for x in output),
    }
    return {
        "schema_version": 1, "generated_by": "scripts/enrich_family_boundary_proposals_oewn.py",
        "source": SOURCE,
        "policy": {"diagnostic_only": True, "lexical_attestation_is_not_relationship_proof": True,
                   "oewn_derivation_relations_are_not_automatic_parent_child_edges": True,
                   "no_match_is_not_rejection_evidence": True, "no_human_decisions_changed": True,
                   "no_proposals_approved_or_rejected": True, "source_relation_direction_preserved": True},
        "stats": stats, "proposals": output,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--proposals", type=Path, required=True)
    parser.add_argument("--entries", type=Path, required=True)
    parser.add_argument("--synsets", type=Path, required=True)
    parser.add_argument("--sense-relations", type=Path, required=True)
    parser.add_argument("--out-json", type=Path, default=Path("build/word-family-boundary-proposals-oewn.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-boundary-proposals-oewn.md"))
    args = parser.parse_args()
    result = build(json.loads(args.proposals.read_text(encoding="utf-8")), args.entries, args.synsets, args.sense_relations)
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    s = result["stats"]
    lines = [
        "# Open English WordNet 2025 evidence overlay for family boundaries", "",
        "Diagnostic only. Lexical attestation does not prove a MorphyNet relationship. OEWN relation direction is preserved; no edge is auto-approved.", "",
        "## Source", "", f"- Release: {SOURCE['name']} {SOURCE['release']} ({SOURCE['url']})",
        f"- Pinned commit: {SOURCE['commit']}", f"- Asset SHA-256: {SOURCE['asset_sha256']}",
        f"- License: {SOURCE['license']}", "", "## Summary", "",
        f"- Boundary proposals: **{s['proposals']:,}**", f"- Endpoint records: **{s['endpoint_slots']:,}**",
        f"- Both endpoints attested at exact POS: **{s['proposals_both_endpoints_attested_exact_pos']:,}**",
        f"- One endpoint attested at exact POS: **{s['proposals_one_endpoint_attested_exact_pos']:,}**",
        f"- Neither endpoint attested at exact POS: **{s['proposals_neither_endpoint_attested_exact_pos']:,}**",
        f"- Exact OEWN derivation-pair matches: **{s['proposals_with_direct_oewn_derivation_pair_match']:,}**",
        f"- Pending human decisions: **{s['human_decisions_pending']:,}**",
        f"- Approved proposals: **{s['approved_proposals']:,}**", "",
        "## Endpoint status counts", "", "| Status | Count |", "|---|---:|",
    ]
    lines += [f"| {k} | {v:,} |" for k, v in s["endpoint_status_counts"].items()]
    lines += ["", "## Proposals", "", "| Edge | Source → target | Endpoint evidence | Direct derivation match | Decision |", "|---|---|---|---|---|"]
    for p in result["proposals"]:
        ev = p["oewn_2025_evidence"]
        lines.append("| {} | {} → {} | {} / {} | {} | {} |".format(
            p.get("edge_id"), p.get("source", {}).get("lemma") or "[unresolved]",
            p.get("target", {}).get("lemma") or "[unresolved]", ev["source_endpoint"]["status"],
            ev["target_endpoint"]["status"], ev["direct_derivation_relation_status"],
            p.get("human_decision", "pending")))
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
