#!/usr/bin/env python3
"""Create a sense-evidence review queue for clean reviewed-combining-form edges.

This is a prioritization report only. It never approves or removes an edge.
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path


def lexical_snapshot(node):
    evidence = node.get("lexical_evidence") or {}
    return {
        "boku_status": evidence.get("boku_status", node.get("boku_status")),
        "scowl_attested": evidence.get("scowl_attested"),
        "wordnet_pos": evidence.get("wordnet_pos", []),
        "wordnet_senses": evidence.get("wordnet_senses", [])[:8],
        "validation_status": evidence.get("validation_status"),
        "review_reasons": evidence.get("review_reasons", []),
    }


def collect_records(graph):
    nodes = {node["node_id"]: node for node in graph.get("nodes", [])}
    records = []
    for edge in graph.get("edges", []):
        classification = edge.get("reviewed_morpheme_classification")
        validation = edge.get("validation") or {}
        if not classification:
            continue
        if validation.get("review_reasons"):
            continue
        if validation.get("review_required", False):
            continue
        if edge.get("approved") or classification.get("edge_approved"):
            continue

        source = nodes.get(edge.get("source_node_id"))
        target = nodes.get(edge.get("target_node_id"))
        if source is None or target is None:
            raise ValueError("Eligible edge has a missing endpoint: %s" % edge.get("edge_id"))

        records.append({
            "edge_id": edge["edge_id"],
            "form": classification.get("form"),
            "reviewed_morpheme_class": classification.get("reviewed_class"),
            "morpheme_senses": classification.get("senses", []),
            "source": {
                "lemma": edge.get("source_lemma"),
                "pos": edge.get("source_pos"),
                "node_id": edge.get("source_node_id"),
                "lexical_evidence": lexical_snapshot(source),
            },
            "target": {
                "lemma": edge.get("target_lemma"),
                "pos": edge.get("target_pos"),
                "node_id": edge.get("target_node_id"),
                "lexical_evidence": lexical_snapshot(target),
            },
            "relation_kind": edge.get("relation_kind"),
            "morpheme_type": edge.get("morpheme_type"),
            "morpheme": edge.get("morpheme"),
            "source_rows": (edge.get("source_evidence") or {}).get("source_rows", []),
            "source_evidence": edge.get("source_evidence", {}),
            "edge_validation": validation,
            "partition_status": edge.get("partition_status"),
            "human_review_status": "pending",
            "edge_approved": False,
            "review_priority_reason": "no edge-level validation warnings; this is not proof of lexical validity or direct derivation",
        })

    records.sort(key=lambda item: (
        item.get("form") or "",
        item["source"].get("lemma") or "",
        item["target"].get("lemma") or "",
        item["edge_id"],
    ))
    return records


def render_senses(senses):
    if not senses:
        return "No WordNet sense record available."
    parts = []
    for sense in senses:
        gloss = sense.get("gloss") or "No gloss"
        lemmas = ", ".join(sense.get("lemmas", []))
        parts.append("%s (%s; %s): %s" % (
            sense.get("pos", "?"),
            sense.get("synset_offset", "no offset"),
            lemmas or "no lemma list",
            gloss,
        ))
    return " | ".join(parts)


def render_report(records, graph_stats=None):
    graph_stats = graph_stats or {}
    by_form = defaultdict(list)
    for record in records:
        by_form[record.get("form") or "unknown"].append(record)

    lines = [
        "# Clean combining-form edge sense-review queue",
        "",
        "Review-priority queue only. Every edge remains unapproved and pending human review.",
        "A missing WordNet gloss or SCOWL match is missing evidence, not proof that a word is invalid.",
        "A clean edge-level validation result does not prove that the source is the immediate morphological base.",
        "",
        "## Selection rule",
        "",
        "Included edges have a reviewed morpheme-sense overlay, no edge-level validation reasons,",
        "and no approval flag. The endpoint lexical evidence is shown separately for each side.",
        "The underlying source relationship and row provenance are preserved.",
        "",
        "## Counts",
        "",
        "- Total selected edge records: %d" % len(records),
    ]
    for form in sorted(by_form):
        lines.append("- %s: %d" % (form, len(by_form[form])))
    lines.extend([
        "",
        "## Interpretation cautions",
        "",
        "- MorphyNet supplies the directed relationship and source row; this report does not independently verify it.",
        "- WordNet glosses support sense comparison but are not a derivational dictionary.",
        "- SCOWL and WordNet have partially overlapping provenance; two positive matches are not fully independent corroboration.",
        "- Combining-form compounds must not be merged into one family merely because they share a combining form.",
        "- Preserve alternate analyses, spelling variants, and uncertain links for explicit review.",
        "",
    ])

    tick = chr(96)
    for form in sorted(by_form):
        lines.extend(["## %s%s%s" % (tick, form, tick), ""])
        for record in by_form[form]:
            src = record["source"]
            tgt = record["target"]
            lines.append("### %s %s %s %s" % (
                src["lemma"], src["pos"], "->", tgt["lemma"] + " (" + tgt["pos"] + ")"
            ))
            lines.append("")
            lines.append("- Edge ID: %s" % record["edge_id"])
            lines.append("- MorphyNet source row(s): %s" % (
                ", ".join(str(x) for x in record["source_rows"]) or "not supplied"
            ))
            lines.append("- Morpheme: %s (%s); relation: %s" % (
                record.get("morpheme", ""),
                record.get("morpheme_type", ""),
                record.get("relation_kind", ""),
            ))
            lines.append("- Source lexical evidence: Boku=%s; SCOWL=%s; WordNet POS=%s; status=%s" % (
                src["lexical_evidence"].get("boku_status"),
                src["lexical_evidence"].get("scowl_attested"),
                src["lexical_evidence"].get("wordnet_pos"),
                src["lexical_evidence"].get("validation_status"),
            ))
            lines.append("- Source WordNet senses: %s" % render_senses(
                src["lexical_evidence"].get("wordnet_senses", [])
            ))
            lines.append("- Target lexical evidence: Boku=%s; SCOWL=%s; WordNet POS=%s; status=%s" % (
                tgt["lexical_evidence"].get("boku_status"),
                tgt["lexical_evidence"].get("scowl_attested"),
                tgt["lexical_evidence"].get("wordnet_pos"),
                tgt["lexical_evidence"].get("validation_status"),
            ))
            lines.append("- Target WordNet senses: %s" % render_senses(
                tgt["lexical_evidence"].get("wordnet_senses", [])
            ))
            lines.append("- Human review: pending; edge approved: false")
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", required=True, help="Directed graph JSON")
    parser.add_argument("--out-json", required=True, help="Review queue JSON output")
    parser.add_argument("--report", required=True, help="Markdown review report output")
    args = parser.parse_args()

    graph = json.loads(Path(args.graph).read_text(encoding="utf-8"))
    records = collect_records(graph)
    payload = {
        "schema_version": 1,
        "generated_by": "scripts/review_combining_form_edges.py",
        "policy": {
            "review_only": True,
            "automatic_edge_approval": False,
            "automatic_edge_rejection": False,
            "selection_means_no_edge_level_warnings_only": True,
            "all_source_rows_preserved": True,
        },
        "source_graph_stats": graph.get("stats", {}),
        "stats": {
            "selected_edge_records": len(records),
            "by_form": dict(sorted(Counter(r.get("form") for r in records).items())),
        },
        "edges": records,
    }
    Path(args.out_json).parent.mkdir(parents=True, exist_ok=True)
    Path(args.report).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out_json).write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    Path(args.report).write_text(render_report(records, graph.get("stats")), encoding="utf-8")
    print(json.dumps(payload["stats"], sort_keys=True))


if __name__ == "__main__":
    main()
