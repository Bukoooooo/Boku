#!/usr/bin/env python3
"""Export the exploratory audit into a directed, provenance-preserving graph.

The export is review-only. It does not approve families or edit Boku production data.
"""
import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path


def norm(value):
    return str(value or "").strip().lower().replace("_", " ")


def node_id(lemma, pos):
    return "%s#%s" % (norm(lemma), norm(pos) or "unknown")


def stable_id(prefix, payload):
    encoded = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return "%s:%s" % (prefix, hashlib.sha256(encoded.encode("utf-8")).hexdigest()[:20])


def normalize_morpheme(value):
    return norm(value).strip("-").split("#", 1)[0].replace("-", "")


def edit_distance(left, right):
    previous = list(range(len(right) + 1))
    for i, char_left in enumerate(left, 1):
        current = [i]
        for j, char_right in enumerate(right, 1):
            current.append(min(
                current[-1] + 1,
                previous[j] + 1,
                previous[j - 1] + (char_left != char_right),
            ))
        previous = current
    return previous[-1]


def prefix_surface_triage(source, target, morpheme):
    """Heuristic queue label only; never evidence that an edge is genuine."""
    base = norm(source).replace("-", "")
    derived = norm(target).replace("-", "")
    affix = norm(morpheme).split("#", 1)[0].replace("-", "")
    if base == "prefix":
        category, remainder, distance = "generic_placeholder_source", "", None
    elif affix and derived.startswith(affix):
        remainder = derived[len(affix):]
        distance = edit_distance(base, remainder)
        if distance == 0:
            category = "prefix_plus_exact_base"
        elif distance == 1:
            category = "prefix_plus_near_base_edit_1"
        elif distance == 2:
            category = "prefix_plus_near_base_edit_2"
        else:
            category = "prefix_present_but_stem_far"
    else:
        category, remainder, distance = "no_obvious_surface_alignment", "", None
    return {
        "category": category,
        "prefix_morpheme_normalized": affix,
        "target_remainder_after_prefix": remainder,
        "edit_distance_from_source_base": distance,
        "warning": "String-based triage only. This is not lexical or morphological proof.",
    }


def member_pos_values(member):
    values = member.get("pos") or []
    if not values:
        values = member.get("lexical_validation", {}).get("morphynet_pos", [])
    return sorted({norm(value) for value in values if norm(value)}) or ["unknown"]


def resolve_edge_pos(edge_value, member):
    original = norm(edge_value) or "unknown"
    positions = member_pos_values(member)
    if original != "unknown":
        return original, original, "source_annotation"
    if len(positions) == 1 and positions[0] != "unknown":
        return positions[0], original, "single_member_pos_fallback"
    if len(positions) > 1:
        return "unknown", original, "ambiguous_member_pos"
    return "unknown", original, "no_pos_evidence"


def make_edge(edge, source_member, target_member, component_index,
              cluster_index, partition_status, source_manifest):
    source_pos, source_pos_original, source_pos_resolution = resolve_edge_pos(
        edge.get("source_pos"), source_member
    )
    target_pos, target_pos_original, target_pos_resolution = resolve_edge_pos(
        edge.get("target_pos"), target_member
    )
    source_word = norm(edge.get("source"))
    target_word = norm(edge.get("target"))
    rows = sorted(set(edge.get("source_rows", [])))
    identity = {
        "source": source_word, "target": target_word,
        "source_pos": source_pos, "target_pos": target_pos,
        "type": edge.get("type"), "morpheme": edge.get("morpheme", ""),
        "source_rows": rows, "evidence": edge.get("evidence", ""),
    }
    is_curated_seed = edge.get("type") == "curated_seed"
    source_name = edge.get("evidence", "unknown") if is_curated_seed else source_manifest.get("name")
    source_url = None if is_curated_seed else source_manifest.get("url")
    source_license = None if is_curated_seed else source_manifest.get("license")
    source_hash = None if is_curated_seed else source_manifest.get("sha256")
    record = {
        "edge_id": stable_id("edge", identity),
        "source_node_id": node_id(source_word, source_pos),
        "target_node_id": node_id(target_word, target_pos),
        "source_lemma": source_word,
        "target_lemma": target_word,
        "source_pos": source_pos,
        "target_pos": target_pos,
        "source_pos_original": source_pos_original,
        "target_pos_original": target_pos_original,
        "source_pos_resolution": source_pos_resolution,
        "target_pos_resolution": target_pos_resolution,
        "relation_kind": "derivation" if edge.get("type") in {"prefix", "suffix"} else edge.get("type", "unknown"),
        "morpheme_type": edge.get("type", "unknown"),
        "morpheme": edge.get("morpheme", ""),
        "source_evidence": {
            "dataset": edge.get("evidence", "unknown"),
            "source_name": source_name,
            "source_url": source_url,
            "license": source_license,
            "source_sha256": source_hash,
            "source_rows": rows,
        },
        "validation": edge.get("validation", {
            "status": edge.get("validation_status", "not_available"),
            "review_required": edge.get("review_required", True),
            "review_reasons": edge.get("review_reasons", []),
        }),
        "partition_status": partition_status,
        "partition_reason": edge.get("partition_reason"),
        "connectivity_excluded": bool(edge.get("connectivity_excluded", False)),
        "source_component_index": component_index,
        "source_cluster_index": edge.get("source_cluster", cluster_index),
        "target_cluster_index": edge.get("target_cluster", cluster_index),
        "review_status": "candidate",
        "approved": False,
    }
    if partition_status in {"cross_cluster_review", "intra_cluster_quarantined_review", "cluster_assignment_unresolved_review"}:
        record["surface_form_triage"] = prefix_surface_triage(
            source_word, target_word, edge.get("morpheme", "")
        )
    return record


def add_node(nodes, member, lemma, pos, component_index, cluster_id):
    key = node_id(lemma, pos)
    lexical = member.get("lexical_validation", {})
    record = nodes.get(key)
    if record is None:
        record = {
            "node_id": key,
            "lemma": norm(lemma),
            "display_lemma": member.get("word", lemma),
            "normalized_lemma": norm(lemma),
            "pos": pos,
            "boku_status": member.get("status", member.get("boku_status", "unknown")),
            "lexical_evidence": lexical,
            "review_status": "candidate",
            "sense_status": "unchecked",
            "exploratory_cluster_ids": [],
            "source_component_indices": [],
            "placeholder": False,
        }
        nodes[key] = record
    if cluster_id and cluster_id not in record["exploratory_cluster_ids"]:
        record["exploratory_cluster_ids"].append(cluster_id)
    if component_index not in record["source_component_indices"]:
        record["source_component_indices"].append(component_index)
    return key


def ensure_placeholder(nodes, lemma, pos, component_index, cluster_id, member=None):
    key = node_id(lemma, pos)
    candidate_pos = member_pos_values(member) if member else []
    if member and pos == "unknown":
        reason = "ambiguous_pos" if len(candidate_pos) > 1 else "missing_pos_evidence"
    else:
        reason = "missing_from_member_list"
    if key not in nodes:
        nodes[key] = {
            "node_id": key, "lemma": norm(lemma), "display_lemma": lemma,
            "normalized_lemma": norm(lemma), "pos": pos,
            "candidate_pos": candidate_pos,
            "placeholder_reason": reason,
            "boku_status": member.get("status", member.get("boku_status", "unknown")) if member else "missing_from_member_list",
            "lexical_evidence": member.get("lexical_validation", {}) if member else {},
            "review_status": "needs_review", "sense_status": "unchecked",
            "exploratory_cluster_ids": [cluster_id] if cluster_id else [],
            "source_component_indices": [component_index],
            "placeholder": True,
        }
    else:
        existing = nodes[key]
        if candidate_pos:
            existing["candidate_pos"] = sorted(set(existing.get("candidate_pos", [])) | set(candidate_pos))
        if cluster_id and cluster_id not in existing["exploratory_cluster_ids"]:
            existing["exploratory_cluster_ids"].append(cluster_id)
    return key


def find_articulation_points(node_ids, edges):
    """Find structural bridge nodes in the undirected view of one cluster."""
    adjacency = {node: set() for node in node_ids}
    for edge in edges:
        source, target = edge["source_node_id"], edge["target_node_id"]
        if source in adjacency and target in adjacency and source != target:
            adjacency[source].add(target)
            adjacency[target].add(source)
    discovery, low, articulation = {}, {}, set()
    clock = [0]

    def visit(node, parent=None):
        clock[0] += 1
        discovery[node] = low[node] = clock[0]
        children = 0
        for neighbor in adjacency[node]:
            if neighbor not in discovery:
                children += 1
                visit(neighbor, node)
                low[node] = min(low[node], low[neighbor])
                if parent is None and children > 1:
                    articulation.add(node)
                if parent is not None and low[neighbor] >= discovery[node]:
                    articulation.add(node)
            elif neighbor != parent:
                low[node] = min(low[node], discovery[neighbor])

    for node in adjacency:
        if node not in discovery:
            visit(node)
    return sorted(articulation), adjacency


def anchor_groups_after_removal(adjacency, removed_node, anchor_node_ids, nodes):
    """Return POS-specific anchor node IDs in each component after removing one node."""
    seen, groups = set(), []
    for start in adjacency:
        if start == removed_node or start in seen:
            continue
        stack, component = [start], set()
        seen.add(start)
        while stack:
            current = stack.pop()
            component.add(current)
            for neighbor in adjacency[current]:
                if neighbor != removed_node and neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
        anchor_ids = sorted(component & anchor_node_ids)
        if anchor_ids:
            groups.append(anchor_ids)
    return groups


def detect_cycle_edges(nodes, edges):
    adjacency = defaultdict(list)
    for edge in edges:
        if edge["source_node_id"] in nodes and edge["target_node_id"] in nodes:
            adjacency[edge["source_node_id"]].append(edge)
    color, parent, cycle_edges = {}, {}, set()
    for start in nodes:
        if color.get(start, 0):
            continue
        color[start] = 1
        stack = [(start, iter(adjacency.get(start, [])))]
        while stack:
            current, iterator = stack[-1]
            try:
                edge = next(iterator)
            except StopIteration:
                color[current] = 2
                stack.pop()
                continue
            target = edge["target_node_id"]
            state = color.get(target, 0)
            if state == 0:
                parent[target] = (current, edge["edge_id"])
                color[target] = 1
                stack.append((target, iter(adjacency.get(target, []))))
            elif state == 1:
                cycle_edges.add(edge["edge_id"])
                cursor = current
                while cursor != target and cursor in parent:
                    cursor, parent_edge = parent[cursor]
                    cycle_edges.add(parent_edge)
    return sorted(cycle_edges)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph-audit", required=True, type=Path)
    parser.add_argument("--out", type=Path, default=Path("build/word-family-directed-graph.json"))
    parser.add_argument("--report", type=Path, default=Path("build/word-family-directed-graph.md"))
    parser.add_argument("--prefix-review-report", type=Path,
                        default=Path("build/word-family-prefix-review.md"))
    parser.add_argument("--multiple-parent-report", type=Path,
                        default=Path("build/word-family-multiple-parent-review.md"))
    parser.add_argument("--cluster-review-report", type=Path,
                        default=Path("build/word-family-cluster-review.md"))
    parser.add_argument("--sense-review-report", type=Path,
                        default=Path("build/word-family-multiple-parent-sense-review.md"))
    parser.add_argument("--prefix-sense-review-report", type=Path,
                        default=Path("build/word-family-prefix-sense-review.md"))
    parser.add_argument("--combining-form-candidates", type=Path,
                        default=Path("data/research/combining_forms_candidates.json"))
    parser.add_argument("--combining-form-report", type=Path,
                        default=Path("build/word-family-combining-form-review.md"))
    parser.add_argument("--reviewed-combining-form-inventory", type=Path,
                        default=Path("data/research/combining_forms_reviewed.json"))
    parser.add_argument("--reviewed-combining-form-report", type=Path,
                        default=Path("build/word-family-reviewed-combining-form-edge-review.md"))
    args = parser.parse_args()

    audit = json.loads(args.graph_audit.read_text(encoding="utf-8"))
    source_manifest = audit.get("source", {})
    combining_inventory = json.loads(
        args.combining_form_candidates.read_text(encoding="utf-8")
    )
    combining_inventory_source = combining_inventory.get("source", {})
    combining_candidates = {
        normalize_morpheme(record["form"]): record
        for record in combining_inventory.get("records", [])
    }
    reviewed_combining_inventory = json.loads(
        args.reviewed_combining_form_inventory.read_text(encoding="utf-8")
    )
    reviewed_combining_forms = {
        normalize_morpheme(record["form"]): record
        for record in reviewed_combining_inventory.get("records", [])
    }
    nodes, edges, clusters, components = {}, [], [], []
    edge_ids = set()
    stats = Counter()
    integrity_warnings = []

    for group in audit.get("groups", []):
        component_index = group.get("source_component_index", -1)
        component_cluster_ids = []
        for cluster in group.get("clusters", []):
            cluster_index = cluster.get("cluster_index", -1)
            cluster_id = "cluster:%s:%s" % (component_index, cluster_index)
            component_cluster_ids.append(cluster_id)
            member_by_word = {norm(m.get("word")): m for m in cluster.get("members", [])}
            member_node_ids = []
            cluster_node_ids_by_lemma = defaultdict(list)
            for member in cluster.get("members", []):
                lemma = member.get("word", "")
                for pos in member_pos_values(member):
                    key = add_node(nodes, member, lemma, pos, component_index, cluster_id)
                    member_node_ids.append(key)
                    cluster_node_ids_by_lemma[norm(lemma)].append(key)
            cluster_edge_ids = []
            for edge in cluster.get("relationships", []):
                source_word, target_word = norm(edge.get("source")), norm(edge.get("target"))
                source_member = member_by_word.get(source_word, {})
                target_member = member_by_word.get(target_word, {})
                record = make_edge(edge, source_member, target_member, component_index,
                                   cluster_index, "connected", source_manifest)
                for endpoint, lemma, pos in (
                    ("source_node_id", source_word, record["source_pos"]),
                    ("target_node_id", target_word, record["target_pos"]),
                ):
                    if record[endpoint] not in nodes:
                        ensure_placeholder(nodes, lemma, pos, component_index, cluster_id, member_by_word.get(lemma))
                        warning_type = (
                            "edge_endpoint_pos_unresolved"
                            if lemma in member_by_word
                            else "edge_endpoint_missing_from_cluster_members"
                        )
                        integrity_warnings.append({
                            "type": warning_type,
                            "edge_id": record["edge_id"], "node_id": record[endpoint],
                        })
                if record["edge_id"] not in edge_ids:
                    edges.append(record)
                    edge_ids.add(record["edge_id"])
                cluster_edge_ids.append(record["edge_id"])
            anchors = []
            for anchor in cluster.get("base_candidates", []):
                anchors.extend(cluster_node_ids_by_lemma.get(norm(anchor), []))
            anchor_lemmas = sorted({nodes[key]["lemma"] for key in anchors})
            clusters.append({
                "cluster_id": cluster_id,
                "source_component_index": component_index,
                "source_cluster_index": cluster_index,
                "anchor_node_ids": sorted(set(anchors)),
                "anchor_lemmas": anchor_lemmas,
                "member_node_ids": sorted(set(member_node_ids)),
                "edge_ids": sorted(set(cluster_edge_ids)),
                "member_count": cluster.get("member_count", len(member_node_ids)),
                "review_reasons": cluster.get("review_reasons", []),
                "boundary_status": "exploratory",
                "approved": False,
            })
        group_member_by_word = {}
        for cluster in group.get("clusters", []):
            for member in cluster.get("members", []):
                group_member_by_word.setdefault(norm(member.get("word")), member)
        cross_edge_ids = []
        intra_cluster_edge_ids = []
        unresolved_cluster_edge_ids = []
        quarantined_edge_ids = []
        for edge in group.get("quarantined_cross_cluster_edges", []):
            source_word, target_word = norm(edge.get("source")), norm(edge.get("target"))
            source_member = group_member_by_word.get(source_word, {})
            target_member = group_member_by_word.get(target_word, {})
            source_cluster = edge.get("source_cluster")
            target_cluster = edge.get("target_cluster")
            if source_cluster is None or target_cluster is None:
                partition_status = "cluster_assignment_unresolved_review"
            elif source_cluster == target_cluster:
                partition_status = "intra_cluster_quarantined_review"
            else:
                partition_status = "cross_cluster_review"
            record = make_edge(edge, source_member, target_member, component_index, None,
                               partition_status, source_manifest)
            # MorphyNet sometimes uses the literal "prefix" as a generic
            # placeholder source for an affix analysis, not as a lexical parent.
            # Give each such unresolved record its own endpoint so unrelated
            # cross-cluster edges cannot reconnect through one shared prefix node.
            if source_word == "prefix" and edge.get("type") == "prefix":
                isolated_id = "unresolved-source:" + record["edge_id"].split(":", 1)[1]
                record["source_node_id"] = isolated_id
                record["source_endpoint_status"] = "generic_placeholder_not_lexical_parent"
                nodes[isolated_id] = {
                    "node_id": isolated_id,
                    "lemma": None,
                    "display_lemma": "[unresolved generic prefix source]",
                    "normalized_lemma": None,
                    "pos": None,
                    "source_lemma_annotation": source_word,
                    "source_pos_annotation": record["source_pos"],
                    "source_edge_id": record["edge_id"],
                    "placeholder_reason": "generic_morphology_placeholder_source",
                    "boku_status": "not_a_lexical_item",
                    "lexical_evidence": {},
                    "review_status": "needs_review",
                    "sense_status": "not_applicable",
                    "exploratory_cluster_ids": [],
                    "source_component_indices": [component_index],
                    "placeholder": True,
                    "generic_placeholder": True,
                }
            else:
                ensure_placeholder(nodes, source_word, record["source_pos"], component_index, None, source_member)
            ensure_placeholder(nodes, target_word, record["target_pos"], component_index, None, target_member)
            if record["edge_id"] not in edge_ids:
                edges.append(record)
                edge_ids.add(record["edge_id"])
            quarantined_edge_ids.append(record["edge_id"])
            if partition_status == "cross_cluster_review":
                cross_edge_ids.append(record["edge_id"])
            elif partition_status == "intra_cluster_quarantined_review":
                intra_cluster_edge_ids.append(record["edge_id"])
            else:
                unresolved_cluster_edge_ids.append(record["edge_id"])
        components.append({
            "source_component_index": component_index,
            "source_base_candidates": group.get("source_base_candidates", []),
            "cluster_ids": component_cluster_ids,
            "cross_cluster_edge_ids": cross_edge_ids,
            "intra_cluster_quarantined_edge_ids": intra_cluster_edge_ids,
            "unresolved_cluster_assignment_edge_ids": unresolved_cluster_edge_ids,
            "quarantined_edge_ids": quarantined_edge_ids,
            "boundary_status": "exploratory",
            "approved": False,
        })

    combining_form_edge_candidates = []
    reviewed_combining_form_edge_candidates = []
    for edge in edges:
        if edge["morpheme_type"] != "prefix":
            continue
        form = normalize_morpheme(edge.get("morpheme", ""))
        candidate = combining_candidates.get(form)
        if candidate:
            edge["morpheme_classification_candidate"] = {
                "form": candidate["form"],
                "candidate_class": candidate["candidate_class"],
                "review_status": candidate["review_status"],
                "source_meanings": candidate.get("source_meanings", []),
                "source_examples": candidate.get("source_examples", []),
                "inventory_blob_sha": combining_inventory_source.get("git_blob_sha"),
                "inventory_license": combining_inventory_source.get("license"),
                "approved": False,
            }
            combining_form_edge_candidates.append(edge)
        reviewed = reviewed_combining_forms.get(form) if edge["morpheme_type"] == "prefix" else None
        if reviewed:
            edge["reviewed_morpheme_classification"] = {
                "form": reviewed["form"],
                "reviewed_class": reviewed["reviewed_class"],
                "position": reviewed.get("position", []),
                "senses": reviewed.get("senses", []),
                "confidence": reviewed.get("confidence"),
                "review_status": reviewed.get("review_status"),
                "sources": reviewed.get("sources", []),
                "edge_review_status": "unreviewed",
                "edge_approved": False,
                "policy": "morpheme-sense classification only; does not validate this relationship",
            }
            reviewed_combining_form_edge_candidates.append(edge)

    incoming_edges = defaultdict(list)
    for edge in edges:
        incoming_edges[edge["target_node_id"]].append(edge)
    incoming = Counter({node: len(records) for node, records in incoming_edges.items()})
    multiple_parent_nodes = sorted(node for node, count in incoming.items() if count > 1)
    multiple_parent_details = []
    multiple_edges_from_same_parent = 0
    for node in multiple_parent_nodes:
        records = sorted(incoming_edges[node], key=lambda edge: (
            edge["source_node_id"], edge["morpheme_type"], edge["morpheme"],
            edge["source_evidence"]["source_rows"]
        ))
        distinct_parents = len({edge["source_node_id"] for edge in records})
        multiple_edges_from_same_parent += len(records) - distinct_parents
        multiple_parent_details.append({
            "node_id": node,
            "incoming_edge_count": len(records),
            "distinct_parent_count": distinct_parents,
            "multiple_edges_from_same_parent": len(records) - distinct_parents,
            "incoming_edge_ids": [edge["edge_id"] for edge in records],
        })
    multiple_parent_details.sort(key=lambda item: (-item["incoming_edge_count"], item["node_id"]))
    large_clusters = [cluster for cluster in clusters if cluster["member_count"] > 100]
    multiple_anchor_clusters = [cluster for cluster in clusters if len(cluster["anchor_lemmas"]) > 1]
    cluster_review_details = []
    edge_by_id = {edge["edge_id"]: edge for edge in edges}
    incoming_edge_counts_for_bridges = Counter(edge["target_node_id"] for edge in edges)
    incoming_parent_sets_for_bridges = defaultdict(set)
    for edge in edges:
        incoming_parent_sets_for_bridges[edge["target_node_id"]].add(edge["source_node_id"])
    for cluster in clusters:
        if cluster["member_count"] <= 100 and len(cluster["anchor_lemmas"]) <= 1:
            continue
        degree = Counter()
        cluster_edges = [edge_by_id[edge_id] for edge_id in cluster["edge_ids"]]
        for edge in cluster_edges:
            degree[edge["source_node_id"]] += 1
            degree[edge["target_node_id"]] += 1
        bridge_nodes, cluster_adjacency = find_articulation_points(
            cluster["member_node_ids"], cluster_edges
        )
        anchor_node_ids = set(cluster["anchor_node_ids"])
        anchor_separating_bridges = []
        for bridge in bridge_nodes:
            separated_groups = anchor_groups_after_removal(
                cluster_adjacency, bridge, anchor_node_ids, nodes
            )
            distinct_anchor_node_ids = {node_id for group in separated_groups for node_id in group}
            distinct_anchor_lemmas = {
                nodes[node_id]["lemma"] for node_id in distinct_anchor_node_ids if node_id in nodes
            }
            if len(separated_groups) >= 2 and len(distinct_anchor_node_ids) >= 2:
                group_sizes = [len(set(group)) for group in separated_groups]
                anchor_separating_bridges.append({
                    "node_id": bridge,
                    "degree": degree[bridge],
                    "is_anchor": bridge in anchor_node_ids,
                    "incoming_edge_count": incoming_edge_counts_for_bridges[bridge],
                    "distinct_parent_count": len(incoming_parent_sets_for_bridges[bridge]),
                    "separated_component_count": len(separated_groups),
                    "separated_anchor_lemma_count": len(distinct_anchor_lemmas),
                    "separated_anchor_node_count": len(distinct_anchor_node_ids),
                    "anchor_balance_score": min(group_sizes) if group_sizes else 0,
                    "separated_anchor_groups": separated_groups,
                })
        cluster_review_details.append({
            "cluster_id": cluster["cluster_id"],
            "source_component_index": cluster["source_component_index"],
            "source_cluster_index": cluster["source_cluster_index"],
            "member_count": cluster["member_count"],
            "edge_count": len(cluster["edge_ids"]),
            "anchor_lemmas": cluster["anchor_lemmas"],
            "review_reasons": cluster["review_reasons"],
            "high_degree_nodes": [
                {"node_id": node, "degree": count}
                for node, count in degree.most_common(10) if count >= 5
            ],
            "potential_bridge_node_count": len(bridge_nodes),
            "anchor_separating_bridge_nodes": anchor_separating_bridges,
            "multi_parent_anchor_bridge_nodes": [
                bridge for bridge in anchor_separating_bridges
                if bridge["distinct_parent_count"] > 1
            ],
            "potential_bridge_nodes": [
                {"node_id": node, "degree": degree[node],
                 "is_anchor": node in cluster["anchor_node_ids"]}
                for node in bridge_nodes
            ],
        })
    cluster_review_details.sort(key=lambda item: (
        -item["member_count"], -len(item["anchor_lemmas"]), item["cluster_id"]
    ))
    cycle_edge_ids = detect_cycle_edges(nodes, edges)
    triage_counts = Counter(
        edge.get("surface_form_triage", {}).get("category", "unclassified")
        for edge in edges if edge["partition_status"] == "cross_cluster_review"
    )
    intra_cluster_triage_counts = Counter(
        edge.get("surface_form_triage", {}).get("category", "unclassified")
        for edge in edges if edge["partition_status"] == "intra_cluster_quarantined_review"
    )
    unresolved_cluster_triage_counts = Counter(
        edge.get("surface_form_triage", {}).get("category", "unclassified")
        for edge in edges if edge["partition_status"] == "cluster_assignment_unresolved_review"
    )
    stats.update({
        "nodes": len(nodes),
        "directed_relationships": len(edges),
        "exploratory_clusters": len(clusters),
        "source_components": len(components),
        "cross_cluster_review_edges": sum(e["partition_status"] == "cross_cluster_review" for e in edges),
        "intra_cluster_quarantined_edges": sum(e["partition_status"] == "intra_cluster_quarantined_review" for e in edges),
        "unresolved_cluster_assignment_review_edges": sum(e["partition_status"] == "cluster_assignment_unresolved_review" for e in edges),
        "connectivity_excluded_edges": sum(e.get("connectivity_excluded", False) for e in edges),
        "large_exploratory_clusters": len(large_clusters),
        "clusters_with_multiple_boku_anchors": len(multiple_anchor_clusters),
        "clusters_needing_boundary_review": len(cluster_review_details),
        "prefix_edges_matching_morpheme_classification_candidates": len(combining_form_edge_candidates),
        "distinct_morpheme_candidates_matched": len({
            edge["morpheme_classification_candidate"]["form"]
            for edge in combining_form_edge_candidates
        }),
        "reviewed_clusters_with_potential_bridge_nodes": sum(bool(item["potential_bridge_nodes"]) for item in cluster_review_details),
        "potential_bridge_nodes_in_reviewed_clusters": sum(len(item["potential_bridge_nodes"]) for item in cluster_review_details),
        "clusters_with_anchor_separating_bridges": sum(bool(item["anchor_separating_bridge_nodes"]) for item in cluster_review_details),
        "anchor_separating_bridge_nodes": sum(len(item["anchor_separating_bridge_nodes"]) for item in cluster_review_details),
        "clusters_with_multi_parent_anchor_bridges": sum(bool(item["multi_parent_anchor_bridge_nodes"]) for item in cluster_review_details),
        "multi_parent_anchor_bridge_nodes": sum(len(item["multi_parent_anchor_bridge_nodes"]) for item in cluster_review_details),
        "nodes_with_multiple_incoming_edges": len(multiple_parent_nodes),
        "nodes_with_three_or_more_incoming_edges": sum(item["incoming_edge_count"] >= 3 for item in multiple_parent_details),
        "nodes_with_multiple_edges_from_same_parent": sum(item["multiple_edges_from_same_parent"] > 0 for item in multiple_parent_details),
        "multiple_edges_from_same_parent": multiple_edges_from_same_parent,
        "cycle_edges": len(cycle_edge_ids),
        "placeholder_nodes": sum(n["placeholder"] for n in nodes.values()),
        "isolated_generic_source_placeholders": sum(n.get("generic_placeholder", False) for n in nodes.values()),
        "integrity_warnings": len(integrity_warnings),
    })

    result = {
        "schema_version": 1,
        "generated_by": "scripts/export_directed_word_family_graph.py",
        "policy": {
            "review_only": True,
            "automatic_family_approval": False,
            "connected_components_define_families": False,
            "multiple_incoming_edges_allowed": True,
            "cycles_are_reviewed_not_silently_removed": True,
            "source_relationships_are_preserved": True,
            "generic_placeholder_sources_are_isolated": True,
            "quarantined_links_classified_by_endpoint_cluster_membership": True,
            "intra_cluster_quarantined_links_are_not_boundary_proposals": True,
            "unresolved_cluster_assignments_are_separately_reported": True,
        },
        "input_provenance": {
            "primary_source": source_manifest,
            "validation_sources": audit.get("validation_sources", {}),
        },
        "stats": dict(stats),
        "cross_cluster_surface_triage_counts": dict(triage_counts),
        "intra_cluster_quarantined_surface_triage_counts": dict(intra_cluster_triage_counts),
        "unresolved_cluster_assignment_surface_triage_counts": dict(unresolved_cluster_triage_counts),
        "nodes": sorted(nodes.values(), key=lambda item: item["node_id"]),
        "edges": sorted(edges, key=lambda item: item["edge_id"]),
        "exploratory_clusters": clusters,
        "source_components": components,
        "nodes_with_multiple_incoming_edges": multiple_parent_nodes,
        "multiple_parent_details": multiple_parent_details,
        "cluster_review_details": cluster_review_details,
        "morpheme_classification_candidate_edge_ids": [
            edge["edge_id"] for edge in combining_form_edge_candidates
        ],
        "morpheme_classification_inventory_source": combining_inventory_source,
        "reviewed_morpheme_classification_edge_ids": [
            edge["edge_id"] for edge in reviewed_combining_form_edge_candidates
        ],
        "reviewed_morpheme_classification_status": reviewed_combining_inventory.get("status"),
        "cycle_edge_ids": cycle_edge_ids,
        "integrity_warnings": integrity_warnings,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.prefix_review_report.parent.mkdir(parents=True, exist_ok=True)
    args.multiple_parent_report.parent.mkdir(parents=True, exist_ok=True)
    args.cluster_review_report.parent.mkdir(parents=True, exist_ok=True)
    args.combining_form_report.parent.mkdir(parents=True, exist_ok=True)
    args.reviewed_combining_form_report.parent.mkdir(parents=True, exist_ok=True)
    args.sense_review_report.parent.mkdir(parents=True, exist_ok=True)
    args.prefix_sense_review_report.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Directed word-family graph export", "",
        "Review-only graph. No family is approved and no production data is modified.", "",
        "## Model", "",
        "- Nodes are lexical items keyed by normalized lemma + POS.",
        "- Edges preserve directed source-to-target morphology and provenance.",
        "- Exploratory clusters are retained as groupings, not approved family boundaries.",
        "- Multiple incoming edges are allowed; cycle edges and missing endpoints are reported for review.",
        "", "## Counts", "",
    ]
    lines.extend("- **%s:** %s" % (key.replace("_", " "), format(value, ","))
                 for key, value in sorted(stats.items()))
    lines.extend(["", "## Cross-cluster surface-form triage", "",
                  "These are string-based review queue labels only, not evidence that an edge is genuine."])
    lines.extend("- **%s:** %s" % (key.replace("_", " "), format(value, ","))
                 for key, value in sorted(triage_counts.items()))
    args.report.write_text("\n".join(lines) + "\n", encoding="utf-8")

    review_groups = defaultdict(list)
    for edge in edges:
        if edge["partition_status"] in {"cross_cluster_review", "intra_cluster_quarantined_review", "cluster_assignment_unresolved_review"}:
            category = edge.get("surface_form_triage", {}).get("category", "unclassified")
            review_groups[category].append(edge)
    review_lines = [
        "# Quarantined prefix relationship review queue", "",
        "All entries below are unresolved source relationships, not rejected edges.",
        "Surface-form categories are string-only triage labels and must not be treated as proof.",
        "Every entry retains its original MorphyNet source row and validation warnings.", "",
        "**Review status:** pending. No edge is approved or deleted.", "",
    ]
    for category in sorted(review_groups):
        review_lines.extend(["## " + category.replace("_", " "), ""])
        for edge in sorted(review_groups[category],
                           key=lambda item: (item["source_lemma"], item["target_lemma"],
                                             item["source_evidence"]["source_rows"])):
            rows = ",".join(str(row) for row in edge["source_evidence"]["source_rows"]) or "not supplied"
            reasons = ", ".join(edge.get("validation", {}).get("review_reasons", [])) or "no edge-level warning"
            triage = edge.get("surface_form_triage", {})
            distance = triage.get("edit_distance_from_source_base")
            distance_text = "n/a" if distance is None else str(distance)
            review_lines.append(
                "- `%s#%s -> %s#%s`; morpheme `%s`; row(s) %s; "
                "partition %s; component %s; clusters %s -> %s; edit distance %s; warnings: %s."
                % (edge["source_lemma"], edge["source_pos"], edge["target_lemma"],
                   edge["target_pos"], edge["morpheme"], rows, edge["partition_status"],
                   edge["source_component_index"], edge["source_cluster_index"],
                   edge["target_cluster_index"], distance_text, reasons)
            )
        review_lines.append("")
    args.prefix_review_report.write_text("\n".join(review_lines) + "\n", encoding="utf-8")


    # Pair all quarantined prefix edges with available WordNet sense evidence.
    # Glosses are context only; they never automatically approve or reject an edge.
    prefix_cross_edges = [
        edge for edge in edges
        if edge["partition_status"] in {"cross_cluster_review", "intra_cluster_quarantined_review", "cluster_assignment_unresolved_review"}
    ]
    prefix_sense_lines = [
        "# Quarantined prefix sense review", "",
        "This report pairs every quarantined prefix edge with available WordNet sense evidence.",
        "WordNet glosses are sense context only. They do not prove or disprove derivation.",
        "Missing glosses are not evidence that a word or relationship is invalid.",
        "Surface-form triage is string-based only. No edge is approved or rejected here.", "",
        "**Quarantined edges:** %s" % len(prefix_cross_edges),
        "**Edges with source WordNet glosses:** %s" % sum(
            bool(nodes.get(edge["source_node_id"], {}).get("lexical_evidence", {}).get("wordnet_senses"))
            for edge in prefix_cross_edges
        ),
        "**Edges with target WordNet glosses:** %s" % sum(
            bool(nodes.get(edge["target_node_id"], {}).get("lexical_evidence", {}).get("wordnet_senses"))
            for edge in prefix_cross_edges
        ),
        "**Review status:** all edges remain pending human review.", "",
        "## Edge-by-edge sense evidence", "",
    ]

    def append_prefix_node_senses(lines, node_id_value, label):
        node = nodes.get(node_id_value, {})
        senses = node.get("lexical_evidence", {}).get("wordnet_senses", [])
        lines.append("**%s: `%s` (%s)**" % (
            label, node.get("lemma") or node.get("display_lemma") or node_id_value,
            node.get("pos") or "unresolved POS"
        ))
        if not senses:
            lines.append("- WordNet glosses: none available.")
            return
        for sense in senses:
            lines.append("- **%s** [%s]: %s" % (
                sense.get("pos", "unknown"),
                sense.get("synset_offset", "offset unavailable"),
                sense.get("gloss", "")
            ))
            if sense.get("lemmas"):
                lines.append("  - Synset lemmas: " + ", ".join(
                    "`%s`" % lemma for lemma in sense["lemmas"]
                ))

    for edge in sorted(prefix_cross_edges, key=lambda item: (
        item["source_lemma"], item["target_lemma"],
        item["source_evidence"]["source_rows"]
    )):
        triage = edge.get("surface_form_triage", {})
        rows = ", ".join(str(row) for row in edge["source_evidence"]["source_rows"]) or "not supplied"
        warnings = ", ".join(edge.get("validation", {}).get("review_reasons", [])) or "none recorded"
        prefix_sense_lines.extend([
            "### `%s#%s -> %s#%s`" % (
                edge["source_lemma"], edge["source_pos"],
                edge["target_lemma"], edge["target_pos"]
            ),
            "- **Partition status:** %s." % edge["partition_status"],
            "- **MorphyNet analysis:** %s `%s`; source row(s): %s." % (
                edge["morpheme_type"], edge["morpheme"], rows
            ),
            "- **Surface triage:** %s; edit distance: %s. This is not proof." % (
                triage.get("category", "unclassified"),
                triage.get("edit_distance_from_source_base", "n/a")
            ),
            "- **Validation warnings:** %s." % warnings,
            "- **Human decision:** pending. Do not import or delete based on this report alone.",
        ])
        append_prefix_node_senses(prefix_sense_lines, edge["source_node_id"], "Source")
        append_prefix_node_senses(prefix_sense_lines, edge["target_node_id"], "Target")
        prefix_sense_lines.append("")
    args.prefix_sense_review_report.write_text(
        "\n".join(prefix_sense_lines) + "\n", encoding="utf-8"
    )

    parent_lines = [
        "# Multiple-parent relationship review", "",
        "Multiple incoming edges are retained as separate source evidence.",
        "Different parents may represent legitimate alternative derivations; multiple edges from one parent may represent alternate affix analyses or repeated source evidence.",
        "This report is a review aid, not a rejection or approval list.", "",
        "**Nodes with exactly two incoming edges:** %s" % sum(item["incoming_edge_count"] == 2 for item in multiple_parent_details),
        "**Nodes with three or more incoming edges:** %s" % sum(item["incoming_edge_count"] >= 3 for item in multiple_parent_details),
        "**Additional incoming edge records from a parent already represented:** %s" % multiple_edges_from_same_parent,
        "", "## Nodes with three or more incoming edges", "",
    ]
    edge_by_id = {edge["edge_id"]: edge for edge in edges}
    for item in multiple_parent_details:
        if item["incoming_edge_count"] < 3:
            continue
        parent_lines.append(
            "### `%s` (%s incoming edges, %s distinct parents)"
            % (item["node_id"], item["incoming_edge_count"], item["distinct_parent_count"])
        )
        for edge_id in item["incoming_edge_ids"]:
            edge = edge_by_id[edge_id]
            rows = ",".join(str(row) for row in edge["source_evidence"]["source_rows"]) or "not supplied"
            reasons = ", ".join(edge.get("validation", {}).get("review_reasons", [])) or "no edge-level warning"
            parent_lines.append(
                "- `%s -> %s`; %s `%s`; row(s) %s; warnings: %s."
                % (edge["source_node_id"], edge["target_node_id"],
                   edge["morpheme_type"], edge["morpheme"], rows, reasons)
            )
        parent_lines.append("")
    args.multiple_parent_report.write_text("\n".join(parent_lines) + "\n", encoding="utf-8")

    sense_lines = [
        "# Multiple-parent sense review", "",
        "Review aid for nodes with three or more incoming edge records.",
        "WordNet glosses provide sense context only. They do not prove or disprove a morphological relationship.",
        "Missing WordNet senses are not evidence that a word or edge is invalid.",
        "No relationship is approved or rejected by this report.", "",
        "**Nodes reviewed:** %s" % len([item for item in multiple_parent_details if item["incoming_edge_count"] >= 3]),
        "**Distinct-parent distribution:** %s nodes with one distinct parent, %s with two, and %s with three or more."
        % (
            sum(item["distinct_parent_count"] == 1 for item in multiple_parent_details if item["incoming_edge_count"] >= 3),
            sum(item["distinct_parent_count"] == 2 for item in multiple_parent_details if item["incoming_edge_count"] >= 3),
            sum(item["distinct_parent_count"] >= 3 for item in multiple_parent_details if item["incoming_edge_count"] >= 3),
        ),
        "", "## Sense and relationship details", "",
    ]

    def append_senses(lines, node_id_value, prefix=""):
        node = nodes.get(node_id_value, {})
        evidence = node.get("lexical_evidence", {})
        senses = evidence.get("wordnet_senses", [])
        if not senses:
            lines.append(prefix + "WordNet glosses: none available.")
            return
        for sense in senses:
            lines.append(prefix + "- **%s:** %s" % (sense.get("pos", "unknown"), sense.get("gloss", "")))
            lemmas = sense.get("lemmas", [])
            if lemmas:
                lines.append(prefix + "  - Synset lemmas: " + ", ".join("`%s`" % lemma for lemma in lemmas))

    for item in multiple_parent_details:
        if item["incoming_edge_count"] < 3:
            continue
        target_id = item["node_id"]
        sense_lines.append("### `%s` (%s incoming records, %s distinct parents)" % (
            target_id, item["incoming_edge_count"], item["distinct_parent_count"]
        ))
        sense_lines.append("**Target senses:**")
        append_senses(sense_lines, target_id, "  ")
        for edge_id in item["incoming_edge_ids"]:
            edge = edge_by_id[edge_id]
            source_id = edge["source_node_id"]
            rows = ", ".join(str(row) for row in edge["source_evidence"]["source_rows"]) or "not supplied"
            warnings = ", ".join(edge.get("validation", {}).get("review_reasons", [])) or "none recorded"
            sense_lines.append(
                "- `%s -> %s`; %s `%s`; POS %s -> %s; source row(s) %s; warnings: %s."
                % (source_id, target_id, edge["morpheme_type"], edge["morpheme"],
                   edge["source_pos"], edge["target_pos"], rows, warnings)
            )
            source_node = nodes.get(source_id, {})
            if source_node.get("lexical_evidence", {}).get("wordnet_senses"):
                sense_lines.append("  - Parent sense evidence:")
                append_senses(sense_lines, source_id, "    ")
        sense_lines.append("")
    args.sense_review_report.write_text("\n".join(sense_lines) + "\n", encoding="utf-8")

    cluster_lines = [
        "# Exploratory cluster and family-boundary review", "",
        "These are source-connected clusters, not approved word families.",
        "Multiple Boku base candidates and large cluster size are review signals only.",
        "Anchor lemmas are Boku base candidates found inside the cluster; they are not automatically linguistic roots.", "",
        "**Clusters over 100 members:** %s" % len(large_clusters),
        "**Clusters with multiple Boku base candidates:** %s" % len(multiple_anchor_clusters),
        "**Total clusters listed for boundary review:** %s" % len(cluster_review_details),
        "", "## Clusters requiring review", "",
    ]
    for item in cluster_review_details:
        cluster_lines.append(
            "### `%s` (%s members, %s edges)"
            % (item["cluster_id"], item["member_count"], item["edge_count"])
        )
        cluster_lines.append("- **Boku base candidates:** %s" % (
            ", ".join("`%s`" % lemma for lemma in item["anchor_lemmas"]) or "none"
        ))
        cluster_lines.append("- **Review reasons:** %s" % (
            ", ".join(item["review_reasons"]) or "large cluster / boundary review"
        ))
        if item["high_degree_nodes"]:
            cluster_lines.append("- **High-degree nodes:** %s" % (
                ", ".join("`%s` (%s)" % (node["node_id"], node["degree"])
                          for node in item["high_degree_nodes"])
            ))
        if item["anchor_separating_bridge_nodes"]:
            separating_preview = sorted(
                item["anchor_separating_bridge_nodes"],
                key=lambda node: (-node["anchor_balance_score"],
                                  -node["distinct_parent_count"],
                                  -node["incoming_edge_count"],
                                  node["is_anchor"], node["degree"], node["node_id"])
            )[:5]
            cluster_lines.append("- **Bridge nodes separating Boku anchors:** %s total; prioritizing balanced splits and multiple parents: %s" % (
                len(item["anchor_separating_bridge_nodes"]),
                "; ".join("`%s` (balance %s, %s parents) separates %s" % (
                    node["node_id"], node["anchor_balance_score"], node["distinct_parent_count"],
                    " / ".join("[" + ", ".join(group) + "]"
                               for group in node["separated_anchor_groups"])
                ) for node in separating_preview)
            ))
        if item["multi_parent_anchor_bridge_nodes"]:
            multi_parent_preview = sorted(
                item["multi_parent_anchor_bridge_nodes"],
                key=lambda node: (-node["anchor_balance_score"],
                                  -node["distinct_parent_count"],
                                  -node["incoming_edge_count"], node["node_id"])
            )[:10]
            cluster_lines.append("- **Multi-parent bridges separating Boku anchors:** %s total; examples: %s" % (
                len(item["multi_parent_anchor_bridge_nodes"]),
                "; ".join("`%s` (%s parents, balance %s)" % (
                    node["node_id"], node["distinct_parent_count"], node["anchor_balance_score"]
                ) for node in multi_parent_preview)
            ))
        if item["potential_bridge_nodes"]:
            bridge_preview = sorted(
                item["potential_bridge_nodes"],
                key=lambda node: (-node["degree"], node["node_id"])
            )[:12]
            cluster_lines.append("- **Potential bridge nodes:** %s total; showing up to 12 highest-degree: %s" % (
                item["potential_bridge_node_count"],
                ", ".join("`%s` (degree %s%s)" % (
                    node["node_id"], node["degree"],
                    ", anchor" if node["is_anchor"] else ""
                ) for node in bridge_preview)
            ))
        cluster_lines.append("- **Source component:** %s; cluster index: %s" % (
            item["source_component_index"], item["source_cluster_index"]
        ))
        cluster_lines.append("")
    args.cluster_review_report.write_text("\n".join(cluster_lines) + "\n", encoding="utf-8")

    combining_lines = [
        "# Morpheme-classification candidate edge review", "",
        "These are prefix-labelled source edges whose morpheme matches an unreviewed candidate in the separate morpheme-classification inventory, which includes combining-form, ambiguous-prefix, bound-root, and free/clipped-base candidates.",
        "The original MorphyNet edge type and morpheme are unchanged. No edge is reclassified or approved.",
        "Candidate classes come from a research-only inventory and require individual review.", "",
        "**Matched prefix edges:** %s" % len(combining_form_edge_candidates),
        "**Distinct candidate forms matched:** %s" % len({
            edge["morpheme_classification_candidate"]["form"]
            for edge in combining_form_edge_candidates
        }),
        "**Inventory license:** %s" % combining_inventory_source.get("license", "not supplied"),
        "**Inventory blob SHA:** %s" % combining_inventory_source.get("git_blob_sha", "not supplied"),
        "",
    ]
    by_candidate_form = defaultdict(list)
    for edge in combining_form_edge_candidates:
        by_candidate_form[edge["morpheme_classification_candidate"]["form"]].append(edge)
    for form in sorted(by_candidate_form):
        candidate = by_candidate_form[form][0]["morpheme_classification_candidate"]
        combining_lines.extend([
            "## `%s` (%s)" % (form, candidate["candidate_class"]),
            "- **Source meanings:** %s" % (", ".join(candidate["source_meanings"]) or "none supplied"),
            "- **Source examples:** %s" % (", ".join(candidate["source_examples"][:20]) or "none supplied"),
        ])
        for edge in sorted(by_candidate_form[form], key=lambda item: (
            item["source_lemma"], item["target_lemma"], item["source_evidence"]["source_rows"]
        )):
            rows = ",".join(str(row) for row in edge["source_evidence"]["source_rows"]) or "not supplied"
            reasons = ", ".join(edge.get("validation", {}).get("review_reasons", [])) or "no edge-level warning"
            combining_lines.append(
                "- `%s#%s -> %s#%s`; original source relation: `%s` / `%s`; "
                "row(s) %s; validation: %s."
                % (edge["source_lemma"], edge["source_pos_original"],
                   edge["target_lemma"], edge["target_pos_original"],
                   edge["morpheme_type"], edge["morpheme"], rows, reasons)
            )
        combining_lines.append("")
    args.combining_form_report.write_text("\n".join(combining_lines) + "\n", encoding="utf-8")

    reviewed_lines = [
        "# Edge-level review queue for curated combining-form senses", "",
        "This report overlays curated morpheme-sense classifications onto matching MorphyNet prefix-labelled edges.",
        "A reviewed morpheme class does **not** approve any edge. Each relationship remains unreviewed until its endpoints, senses, POS, and derivational or compound analysis are checked.",
        "The original MorphyNet relation type, morpheme, source rows, and validation evidence are unchanged.", "",
        "**Matched edge records:** %s" % len(reviewed_combining_form_edge_candidates),
        "**Distinct reviewed morpheme forms:** %s" % len({
            edge["reviewed_morpheme_classification"]["form"]
            for edge in reviewed_combining_form_edge_candidates
        }),
        "**All matched edge decisions:** pending.", "",
    ]
    reviewed_by_form = defaultdict(list)
    for edge in reviewed_combining_form_edge_candidates:
        reviewed_by_form[edge["reviewed_morpheme_classification"]["form"]].append(edge)
    for form in sorted(reviewed_by_form):
        classification = reviewed_by_form[form][0]["reviewed_morpheme_classification"]
        reviewed_lines.extend([
            "## `%s` (%s)" % (form, classification["reviewed_class"]),
            "- **Position:** %s" % (", ".join(classification.get("position", [])) or "not specified"),
            "- **Confidence:** %s" % (classification.get("confidence") or "not specified"),
            "- **Senses:** %s" % "; ".join(
                "%s (%s)" % (sense.get("meaning", ""), sense.get("origin", "origin not specified"))
                for sense in classification.get("senses", [])
            ),
            "- **Classification sources:** %s" % "; ".join(
                source.get("name", "unnamed source") + " - " + source.get("url", "")
                for source in classification.get("sources", [])
            ),
            "- **Matched edge records:** %s" % len(reviewed_by_form[form]),
            "",
        ])
        for edge in sorted(reviewed_by_form[form], key=lambda item: (
            item["source_lemma"], item["target_lemma"], item["source_evidence"]["source_rows"]
        )):
            rows = ", ".join(str(row) for row in edge["source_evidence"]["source_rows"]) or "not supplied"
            warnings = ", ".join(edge.get("validation", {}).get("review_reasons", [])) or "no edge-level warning"
            reviewed_lines.append(
                "- `%s#%s -> %s#%s`; source row(s): %s; validation: %s; "
                "**edge status: pending review**."
                % (edge["source_lemma"], edge["source_pos_original"],
                   edge["target_lemma"], edge["target_pos_original"], rows, warnings)
            )
        reviewed_lines.append("")
    args.reviewed_combining_form_report.write_text(
        "\n".join(reviewed_lines) + "\n", encoding="utf-8"
    )




if __name__ == "__main__":
    main()
