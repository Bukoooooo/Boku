#!/usr/bin/env python3
"""Compile explicitly approved word families from reviewed boundary decisions."""
import argparse
import json
from collections import defaultdict
from pathlib import Path

INFLECTION = {
    "inflection", "inflectional", "plural", "past_tense",
    "present_participle", "comparative", "superlative",
}
FAMILY_BASES = {"derivational_network", "shared_etymological_base", "mixed"}
ALLOWED_RELATION_KINDS = {"derivation", "curated_seed"}
UNKNOWN_POS = {"", "unknown", "#unknown", "none", "null"}


def cycle_path(nodes, edges):
    """Iterative DFS avoids recursion limits on unusually large reviewed families."""
    adjacency = defaultdict(list)
    for edge in edges:
        adjacency[edge["source_node_id"]].append(edge["target_node_id"])
    state = {}
    for root in nodes:
        if state.get(root, 0):
            continue
        state[root] = 1
        path = [root]
        positions = {root: 0}
        stack = [(root, iter(adjacency[root]))]
        while stack:
            node, children = stack[-1]
            try:
                nxt = next(children)
            except StopIteration:
                stack.pop()
                state[node] = 2
                positions.pop(node, None)
                path.pop()
                continue
            if state.get(nxt, 0) == 1:
                return path[positions[nxt]:] + [nxt]
            if state.get(nxt, 0) == 0:
                state[nxt] = 1
                positions[nxt] = len(path)
                path.append(nxt)
                stack.append((nxt, iter(adjacency[nxt])))
    return None


def reachable_from_anchors(anchors, edges):
    """Return nodes reachable by following accepted source-to-target edges."""
    adjacency = defaultdict(list)
    for edge in edges:
        adjacency[edge["source_node_id"]].append(edge["target_node_id"])
    reached = set(anchors)
    stack = list(anchors)
    while stack:
        node = stack.pop()
        for target in adjacency[node]:
            if target not in reached:
                reached.add(target)
                stack.append(target)
    return reached


def build(graph, ledger):
    """Build only complete, explicitly approved, directed acyclic families."""
    nodes = {node["node_id"]: node for node in graph.get("nodes", [])}
    edges = {edge["edge_id"]: edge for edge in graph.get("edges", [])}
    families = []
    blocked = []
    seen = set()

    for family in ledger.get("families", []):
        family_id = family.get("family_id", "")
        if family.get("boundary_status") != "approved" or family.get("approved") is not True:
            continue

        errors = []
        raw_members = family.get("member_node_ids", [])
        raw_anchors = family.get("anchor_node_ids", [])
        accepted_ids = family.get("accepted_edge_ids", [])
        member_ids = set(raw_members)
        anchors = list(raw_anchors)
        membership_basis = family.get("family_membership_basis", "derivational_network")
        etymological_base = family.get("etymological_base")

        if membership_basis not in FAMILY_BASES:
            errors.append("unknown_family_membership_basis")
        if membership_basis in {"shared_etymological_base", "mixed"}:
            if not isinstance(etymological_base, dict) or not etymological_base.get("form") or not etymological_base.get("language"):
                errors.append("missing_etymological_base_form_or_language")
            elif not etymological_base.get("source_evidence"):
                errors.append("missing_etymological_source_evidence")
            elif any(not item.get("url") or not item.get("claim")
                     for item in etymological_base.get("source_evidence", [])):
                errors.append("incomplete_etymological_source_evidence")

        if not family_id:
            errors.append("missing_family_id")
        if not family.get("display_name"):
            errors.append("missing_display_name")
        if not member_ids:
            errors.append("empty_member_node_ids")
        if len(raw_members) != len(member_ids):
            errors.append("duplicate_member_node_id")
        if any(node_id not in nodes for node_id in member_ids):
            errors.append("unknown_member_node_id")
        if any(nodes[node_id].get("placeholder") for node_id in member_ids if node_id in nodes):
            errors.append("placeholder_member_not_eligible")
        if not anchors or any(node_id not in member_ids or node_id not in nodes for node_id in anchors):
            errors.append("anchor_missing_or_outside_family")
        if len(anchors) != len(set(anchors)):
            errors.append("duplicate_anchor_node_id")
        if len(accepted_ids) != len(set(accepted_ids)):
            errors.append("duplicate_accepted_edge_id")

        selected = []
        for edge_id in accepted_ids:
            edge = edges.get(edge_id)
            if not edge:
                errors.append("unknown_edge_id:" + str(edge_id))
                continue
            if edge.get("relation_kind") in INFLECTION or edge.get("morpheme_type") in INFLECTION:
                errors.append("inflection_edge_excluded:" + edge_id)
                continue
            if edge.get("relation_kind") not in ALLOWED_RELATION_KINDS:
                errors.append("unsupported_relation_kind:" + edge_id)
                continue
            source_id = edge.get("source_node_id")
            target_id = edge.get("target_node_id")
            if source_id not in member_ids or target_id not in member_ids:
                errors.append("edge_endpoint_outside_family:" + edge_id)
                continue
            source_node = nodes.get(source_id, {})
            target_node = nodes.get(target_id, {})
            source_pos = str(edge.get("source_pos", "")).casefold()
            target_pos = str(edge.get("target_pos", "")).casefold()
            node_source_pos = str(source_node.get("pos", "")).casefold()
            node_target_pos = str(target_node.get("pos", "")).casefold()
            if source_pos in UNKNOWN_POS or target_pos in UNKNOWN_POS:
                errors.append("edge_pos_unresolved:" + edge_id)
                continue
            if node_source_pos in UNKNOWN_POS or node_target_pos in UNKNOWN_POS:
                errors.append("node_pos_unresolved:" + edge_id)
                continue
            if source_pos != node_source_pos or target_pos != node_target_pos:
                errors.append("edge_node_pos_mismatch:" + edge_id)
                continue
            evidence = edge.get("source_evidence")
            required_evidence = ("dataset", "source_url", "license", "source_rows")
            if not isinstance(evidence, dict) or any(
                not evidence.get(field) for field in required_evidence
            ) or not isinstance(evidence.get("source_rows"), list):
                errors.append("incomplete_edge_source_evidence:" + edge_id)
                continue
            # Presence in this human-maintained list is the individual edge approval.
            # The source graph intentionally keeps every research candidate unapproved.
            selected.append(edge)

        if len(accepted_ids) != len(selected):
            errors.append("accepted_edge_set_incomplete")
        if not selected:
            errors.append("no_accepted_edges")

        cycle = cycle_path(member_ids, selected)
        if cycle:
            errors.append("cycle_detected:" + " -> ".join(cycle))

        if anchors and all(node_id in member_ids for node_id in anchors):
            unreachable = sorted(member_ids - reachable_from_anchors(anchors, selected))
            if unreachable:
                errors.append("unreachable_family_members:" + ",".join(unreachable))

        if family_id in seen:
            errors.append("duplicate_family_id")
        seen.add(family_id)

        if errors:
            blocked.append({"family_id": family_id, "errors": errors})
            continue

        indegree = defaultdict(int)
        outgoing = defaultdict(list)
        for edge in selected:
            indegree[edge["target_node_id"]] += 1
            outgoing[edge["source_node_id"]].append(edge["edge_id"])

        families.append({
            "family_id": family_id,
            "display_name": family["display_name"],
            "family_membership_basis": membership_basis,
            "etymological_base": etymological_base,
            "anchor_node_ids": anchors,
            "member_node_ids": sorted(member_ids),
            "members": [nodes[node_id] for node_id in sorted(member_ids)],
            "accepted_edges": selected,
            "alternate_parent_node_ids": sorted(node_id for node_id, count in indegree.items() if count > 1),
            "outgoing_edge_ids_by_node": dict(outgoing),
            "source_component_ids": family.get("source_component_ids", []),
            "boundary_notes": family.get("boundary_notes", ""),
            "graph_semantics": "directed_acyclic_graph",
            "approved": True,
        })

    return {
        "schema_version": 1,
        "generated_by": "scripts/build_word_family_trees.py",
        "policy": {
            "only_explicitly_approved_families_emitted": True,
            "only_individually_accepted_edges_emitted": True,
            "multi_parent_paths_preserved": True,
            "cycles_block_family": True,
            "all_members_must_be_reachable_from_an_anchor": True,
            "placeholder_members_blocked": True,
            "inflectional_edges_excluded": True,
            "accepted_edges_require_supported_relation_kind": True,
            "accepted_edges_require_exact_pos_match": True,
            "accepted_edges_require_complete_source_provenance": True,
            "shared_etymological_base_supports_multiple_anchors": True,
            "shared_base_does_not_auto_accept_direct_edges": True,
        },
        "stats": {
            "approved_families_emitted": len(families),
            "families_blocked": len(blocked),
            "accepted_edges_emitted": sum(len(family["accepted_edges"]) for family in families),
        },
        "families": families,
        "blocked_families": blocked,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", type=Path, required=True)
    parser.add_argument("--ledger", type=Path, required=True)
    parser.add_argument("--out", type=Path, default=Path("build/word-family-trees.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-trees.md"))
    args = parser.parse_args()

    result = build(
        json.loads(args.graph.read_text(encoding="utf-8")),
        json.loads(args.ledger.read_text(encoding="utf-8")),
    )
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Approved learner-facing word-family graph", "",
        "Only explicitly approved boundaries and individually accepted source edges are emitted.",
        "All members must be reachable from a declared anchor. Multiple parents are preserved.",
        "Cyclic or structurally incomplete families are blocked, not silently repaired.", "",
        f"- Approved families emitted: **{result['stats']['approved_families_emitted']:,}**",
        f"- Families blocked: **{result['stats']['families_blocked']:,}**",
        f"- Accepted edges emitted: **{result['stats']['accepted_edges_emitted']:,}**", "",
    ]
    if not result["families"]:
        lines += [
            "No approved families are available yet. This is expected while the boundary decision ledger contains no human-approved families.",
            "",
        ]
    for item in result["blocked_families"]:
        lines.append(f"- {item['family_id']}: {', '.join(item['errors'])}")
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
