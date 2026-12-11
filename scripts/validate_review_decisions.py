#!/usr/bin/env python3
"""Validate research review decisions against one pinned directed graph artifact.

This tool is research-only. It never exports or approves production data.
"""
import argparse
import json
import sys
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


ARTIFACT_FIELDS = (
    "branch", "commit_sha", "workflow_run_id", "artifact_id",
    "artifact_filename", "artifact_sha256",
)


def load_json(path):
    with Path(path).open(encoding="utf-8") as handle:
        return json.load(handle)


def records_from(value, label):
    if isinstance(value, list):
        return value
    if isinstance(value, dict):
        for key in ("decisions", "records", "entries"):
            if isinstance(value.get(key), list):
                return value[key]
    raise ValueError("%s must be a JSON array or an object containing decisions/records/entries" % label)


def stable_value(value):
    return (type(value).__name__, str(value))


def exact_set_equal(left, right):
    return {stable_value(value) for value in left} == {stable_value(value) for value in right}


def validate_schema(record, validator, label, errors):
    for error in validator.iter_errors(record):
        location = ".".join(str(part) for part in error.absolute_path) or "<record>"
        errors.append("%s: schema violation at %s: %s" % (label, location, error.message))


def validate_provenance(record, manifest, datasets, label, errors):
    provenance = record.get("provenance", {})
    for field in ARTIFACT_FIELDS:
        if provenance.get(field) != manifest.get(field):
            errors.append("%s: provenance mismatch for %s" % (label, field))
    dataset_name = provenance.get("dataset_name")
    dataset = datasets.get(dataset_name)
    if not isinstance(dataset, dict):
        errors.append("%s: dataset %r is absent from the pinned manifest" % (label, dataset_name))
        return
    for field in ("version", "sha256", "license"):
        record_field = {"version": "dataset_version", "sha256": "dataset_sha256", "license": "license"}[field]
        if provenance.get(record_field) != dataset.get(field):
            errors.append("%s: dataset provenance mismatch for %s" % (label, field))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--graph", required=True, type=Path)
    parser.add_argument("--manifest", required=True, type=Path)
    parser.add_argument("--edge-schema", default="schemas/edge-review-decision.schema.json", type=Path)
    parser.add_argument("--membership-schema", default="schemas/family-membership-review-decision.schema.json", type=Path)
    parser.add_argument("--edge-decisions", required=True, type=Path)
    parser.add_argument("--membership-decisions", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()

    graph = load_json(args.graph)
    manifest = load_json(args.manifest)
    if not isinstance(graph, dict) or not isinstance(manifest, dict):
        raise ValueError("graph and manifest inputs must be JSON objects")
    edge_records = records_from(load_json(args.edge_decisions), "edge decisions")
    membership_records = records_from(load_json(args.membership_decisions), "membership decisions")
    edge_schema = load_json(args.edge_schema)
    membership_schema = load_json(args.membership_schema)
    Draft202012Validator.check_schema(edge_schema)
    Draft202012Validator.check_schema(membership_schema)
    edge_validator = Draft202012Validator(edge_schema, format_checker=FormatChecker())
    membership_validator = Draft202012Validator(membership_schema, format_checker=FormatChecker())

    errors = []
    warnings = []
    datasets = manifest.get("datasets", {})
    if not isinstance(datasets, dict):
        errors.append("manifest: datasets must be an object keyed by dataset name")
        datasets = {}
    for field in ARTIFACT_FIELDS:
        if not manifest.get(field):
            errors.append("manifest: missing required artifact field %s" % field)
    if graph.get("generated_by") != "scripts/export_directed_word_family_graph.py":
        errors.append("graph: unexpected generated_by identifier")
    policy = graph.get("policy", {})
    if policy.get("review_only") is not True or policy.get("automatic_family_approval") is not False:
        errors.append("graph: missing review-only/no-automatic-approval policy flags")
    graph_edges = {}
    duplicate_graph_edges = set()
    for edge_index, edge in enumerate(graph.get("edges", [])):
        if not isinstance(edge, dict):
            errors.append("graph: edge[%d] is not an object" % edge_index)
            continue
        edge_id = edge.get("edge_id")
        if edge_id in graph_edges:
            duplicate_graph_edges.add(edge_id)
        graph_edges[edge_id] = edge
    graph_nodes = {}
    duplicate_graph_nodes = set()
    for node_index, node in enumerate(graph.get("nodes", [])):
        if not isinstance(node, dict):
            errors.append("graph: node[%d] is not an object" % node_index)
            continue
        node_id = node.get("node_id")
        if node_id in graph_nodes:
            duplicate_graph_nodes.add(node_id)
        graph_nodes[node_id] = node
    for edge_id in sorted(duplicate_graph_edges):
        errors.append("graph: duplicate edge_id %s" % edge_id)
    for node_id in sorted(duplicate_graph_nodes):
        errors.append("graph: duplicate node_id %s" % node_id)

    edge_by_id = {}
    edge_decision_ids = set()
    for index, record in enumerate(edge_records):
        label = "edge decision[%d]" % index
        if not isinstance(record, dict):
            errors.append("%s: record is not an object" % label)
            continue
        validate_schema(record, edge_validator, label, errors)
        decision_id = record.get("decision_id")
        edge_id = record.get("edge_id")
        if decision_id in edge_decision_ids:
            errors.append("%s: duplicate decision_id %s" % (label, decision_id))
        edge_decision_ids.add(decision_id)
        if edge_id in edge_by_id:
            errors.append("%s: multiple active decisions for edge %s" % (label, edge_id))
        edge_by_id[edge_id] = record
        validate_provenance(record, manifest, datasets, label, errors)
        source = graph_edges.get(edge_id)
        if source is None:
            errors.append("%s: stale edge_id %s is absent from pinned graph" % (label, edge_id))
            continue
        for field in ("source_node_id", "target_node_id", "source_lemma", "target_lemma", "source_pos", "target_pos"):
            if record.get(field) != source.get(field):
                errors.append("%s: graph identity mismatch for %s on %s" % (label, field, edge_id))
        for endpoint in ("source_node_id", "target_node_id"):
            if source.get(endpoint) not in graph_nodes:
                errors.append("%s: graph edge endpoint %s is absent from graph nodes" % (label, endpoint))
        graph_rows = source.get("source_evidence", {}).get("source_rows", [])
        decision_rows = record.get("source_rows", [])
        if not exact_set_equal(decision_rows, graph_rows):
            errors.append("%s: source_rows are not an exact match for %s" % (label, edge_id))
        evidence = source.get("source_evidence", {})
        source_hash = evidence.get("source_sha256")
        dataset = datasets.get(record.get("provenance", {}).get("dataset_name"), {})
        if source_hash and source_hash != dataset.get("sha256"):
            errors.append("%s: dataset hash does not match edge source evidence for %s" % (label, edge_id))
        if evidence.get("license") and evidence.get("license") != dataset.get("license"):
            errors.append("%s: dataset license does not match edge source evidence for %s" % (label, edge_id))

    membership_ids = set()
    active_memberships = set()
    for index, record in enumerate(membership_records):
        label = "membership decision[%d]" % index
        if not isinstance(record, dict):
            errors.append("%s: record is not an object" % label)
            continue
        validate_schema(record, membership_validator, label, errors)
        decision_id = record.get("decision_id")
        if decision_id in membership_ids:
            errors.append("%s: duplicate decision_id %s" % (label, decision_id))
        membership_ids.add(decision_id)
        key = (record.get("family_id"), record.get("node_id"))
        if key in active_memberships:
            errors.append("%s: multiple active decisions for family/node %r" % (label, key))
        active_memberships.add(key)
        validate_provenance(record, manifest, datasets, label, errors)
        node_id = record.get("node_id")
        if node_id not in graph_nodes:
            errors.append("%s: stale node_id %s is absent from pinned graph" % (label, node_id))
        else:
            node = graph_nodes[node_id]
            if record.get("lemma") != node.get("lemma") or record.get("pos") != node.get("pos"):
                errors.append("%s: lemma/POS does not match graph node %s" % (label, node_id))
        for anchor_id in record.get("anchor_node_ids", []):
            if anchor_id not in graph_nodes:
                errors.append("%s: stale anchor_node_id %s" % (label, anchor_id))
        membership_edge_ids = record.get("accepted_edge_ids", [])
        membership_edges = []
        for edge_id in membership_edge_ids:
            source_edge = graph_edges.get(edge_id)
            if source_edge is None:
                errors.append("%s: accepted_edge_id %s is absent from graph" % (label, edge_id))
                continue
            decision = edge_by_id.get(edge_id)
            if not decision or decision.get("decision") != "accept":
                errors.append("%s: accepted_edge_id %s lacks an independently accepted edge decision" % (label, edge_id))
                continue
            membership_edges.append(source_edge)

        # A derivational membership must be connected to one of its declared
        # anchors by a directed path made only from the edge IDs cited here.
        # This prevents unrelated accepted edges from being used as a family
        # membership justification. Shared-root-only memberships rely on
        # etymological evidence instead and do not fabricate a directed path.
        if record.get("membership_basis") in ("derivational_network", "mixed"):
            adjacency = {}
            for source_edge in membership_edges:
                adjacency.setdefault(source_edge.get("source_node_id"), []).append(
                    source_edge.get("target_node_id")
                )
            target_id = record.get("node_id")
            reachable = set()
            frontier = list(record.get("anchor_node_ids", []))
            while frontier:
                current = frontier.pop()
                if current == target_id:
                    break
                if current in reachable:
                    continue
                reachable.add(current)
                frontier.extend(
                    neighbor for neighbor in adjacency.get(current, [])
                    if neighbor not in reachable
                )
            else:
                errors.append(
                    "%s: accepted_edge_ids do not form a directed path from any anchor to member %s"
                    % (label, target_id)
                )

    counts = {
        "graph_edges": len(graph_edges),
        "graph_nodes": len(graph_nodes),
        "edge_decisions": len(edge_records),
        "membership_decisions": len(membership_records),
        "errors": len(errors),
        "warnings": len(warnings),
    }
    report = {
        "schema_version": 1,
        "validator": "scripts/validate_review_decisions.py",
        "research_only": True,
        "production_approved": False,
        "manifest": {field: manifest.get(field) for field in ARTIFACT_FIELDS},
        "counts": counts,
        "errors": sorted(errors),
        "warnings": sorted(warnings),
        "valid": not errors,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(counts, sort_keys=True))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
