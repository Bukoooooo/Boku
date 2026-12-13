#!/usr/bin/env python3
"""Build a deterministic, provenance-preserving candidate edge graph.

This is a controlled local-review tool. It emits lexical forms, so execution
requires the explicit --allow-lexical-output flag. It never approves edges.
"""
from __future__ import annotations
import argparse, hashlib, json
from collections import Counter, defaultdict
from pathlib import Path

GRAPH_KINDS={"derivation","inflection","family_candidate","etymology","semantic_relation"}

def canonical(value):
    return json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":"),default=str)

def digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def language_key(value):
    raw=str(value or "unknown").strip().casefold()
    return "en" if raw in {"en","eng","english"} else raw

def endpoint_record(endpoint):
    if not isinstance(endpoint,dict):
        return None
    form=str(endpoint.get("form") or "")
    normalized=str(endpoint.get("normalized_form") or "").strip().casefold()
    if not form or not normalized:
        return None
    result={
        "form":form,
        "normalized_form":normalized,
        "language":language_key(endpoint.get("language")),
        "source_pos":sorted(set(endpoint.get("source_pos") or [])),
        "boku_pos":sorted(set(endpoint.get("boku_pos") or [])),
        "source_pos":sorted(set(endpoint.get("source_pos") or [])),
    }
    for key in ("sense_id","synset_id"):
        if endpoint.get(key) is not None:
            result[key]=str(endpoint[key])
    return result

def edge_identity(assertion):
    kind=assertion.get("assertion_kind")
    if kind not in GRAPH_KINDS:
        return None
    subject=endpoint_record(assertion.get("subject"))
    obj=endpoint_record(assertion.get("object"))
    relation=assertion.get("relation")
    if subject is None or obj is None or not isinstance(relation,dict):
        return None
    direction=relation.get("direction","unknown")
    if direction=="none":
        return None
    if direction not in {"subject_to_object","symmetric"}:
        raise ValueError(f"Unsupported relation direction: {direction}")
    if direction=="symmetric":
        subject,obj=sorted((subject,obj),key=canonical)
    status=(assertion.get("validation") or {}).get("status","unknown")
    identity={
        "assertion_kind":kind,
        "subject":subject,
        "object":obj,
        "relation":relation,
        "validation_status":status,
    }
    return identity

def provenance_record(assertion):
    source=assertion.get("source") or {}
    required=("dataset_id","dataset_version","source_file","source_record_locator",
              "source_record_hash","licence_id","attribution_id","lineage_group")
    missing=[key for key in required if not source.get(key)]
    if missing:
        raise ValueError(f"Assertion {assertion.get('assertion_id')} missing provenance fields: {missing}")
    return {
        "assertion_id":assertion.get("assertion_id"),
        "dataset_id":source["dataset_id"],
        "dataset_version":source["dataset_version"],
        "source_file":source["source_file"],
        "source_record_locator":source["source_record_locator"],
        "source_record_hash":source["source_record_hash"],
        "licence_id":source["licence_id"],
        "attribution_id":source["attribution_id"],
        "lineage_group":source["lineage_group"],
        "source_url":source.get("source_url"),
        "subject_source_pos":sorted(set((assertion.get("subject") or {}).get("source_pos") or [])),
        "object_source_pos":sorted(set((assertion.get("object") or {}).get("source_pos") or [])),
        "evidence":assertion.get("evidence") or {"source_fields":{}},
        "etymology":assertion.get("etymology"),
    }

def build_graph(assertions):
    groups={}
    seen_ids={}
    seen_source_records={}
    counts=Counter()
    for assertion in assertions:
        counts["input_assertions"]+=1
        aid=assertion.get("assertion_id")
        if not aid:
            raise ValueError("Every assertion must have an assertion_id.")
        signature=canonical(assertion)
        if aid in seen_ids:
            if seen_ids[aid]!=signature:
                raise ValueError(f"Conflicting payloads share assertion_id {aid}.")
            counts["duplicate_assertions_skipped"]+=1
            continue
        seen_ids[aid]=signature
        identity=edge_identity(assertion)
        if identity is None:
            counts["non_edge_or_structural_assertions_skipped"]+=1
            continue
        key=canonical(identity)
        group=groups.setdefault(key,{
            "identity":identity,
            "provenance":{},
            "warnings":set(),
            "review_reasons":set(),
        })
        provenance=provenance_record(assertion)
        record_key=(provenance["dataset_id"],provenance["dataset_version"],provenance["source_file"],provenance["source_record_locator"])
        prior_hash=seen_source_records.get(record_key)
        if prior_hash is not None and prior_hash!=provenance["source_record_hash"]:
            raise ValueError(f"Conflicting source_record_hash values for source locator {record_key}.")
        seen_source_records[record_key]=provenance["source_record_hash"]
        group["provenance"][aid]=provenance
        validation=assertion.get("validation") or {}
        for warning in validation.get("warnings") or []:
            group["warnings"].add(str(warning))
        reason=validation.get("review_reason")
        if reason:
            group["review_reasons"].add(str(reason))
        lineage=provenance["lineage_group"]
        counts["edge_assertions"]+=1
    edges=[]
    lineage_support=Counter()
    licence_set_counts=Counter()
    by_kind=Counter()
    by_status=Counter()
    for key,group in sorted(groups.items()):
        identity=group["identity"]
        provenance=sorted(group["provenance"].values(),
                          key=lambda p:(p["lineage_group"],p["dataset_id"],p["source_file"],p["source_record_locator"],p["assertion_id"] or ""))
        lineages=sorted({p["lineage_group"] for p in provenance})
        datasets=sorted({p["dataset_id"] for p in provenance})
        unique_source_records={(p["dataset_id"],p["dataset_version"],p["source_file"],p["source_record_locator"]) for p in provenance}
        unique_source_payloads={(p["dataset_id"],p["dataset_version"],p["source_file"],p["source_record_hash"]) for p in provenance}
        status=identity["validation_status"]
        by_kind[identity["assertion_kind"]]+=1
        by_status[status]+=1
        lineage_support[len(lineages)]+=1
        licence_set_counts[canonical(sorted({p["licence_id"] for p in provenance}))]+=1
        edges.append({
            "edge_id":digest(key),
            **identity,
            "provenance":provenance,
            "source_assertion_count":len(provenance),
            "source_dataset_count":len(datasets),
            "unique_source_record_count":len(unique_source_records),
            "unique_source_payload_count":len(unique_source_payloads),
            "repeated_source_record_assertion_count":len(provenance)-len(unique_source_records),
            "duplicate_source_payload_record_count":len(unique_source_records)-len(unique_source_payloads),
            "repeated_source_payload_assertion_count":len(provenance)-len(unique_source_payloads),
            "distinct_lineage_groups":lineages,
            "distinct_lineage_group_count":len(lineages),
            "warnings":sorted(group["warnings"]),
            "review_reasons":sorted(group["review_reasons"]),
            "automatic_approval":False,
        })
    report={
        "schema_version":"1.0.0",
        "hash_algorithm":"sha256",
        "counts":{
            **dict(sorted(counts.items())),
            "unique_edges":len(edges),
            "unique_candidate_edges":by_status.get("candidate",0),
            "unique_accepted_edges":by_status.get("accepted",0),
            "unique_rejected_edges":by_status.get("rejected",0),
            "unique_review_edges":sum(v for k,v in by_status.items() if k not in {"candidate","accepted","rejected"}),
            "edges_by_assertion_kind":dict(sorted(by_kind.items())),
            "edges_by_validation_status":dict(sorted(by_status.items())),
            "edge_count_by_distinct_lineage_group_count":{
                str(k):v for k,v in sorted(lineage_support.items())
            },
            "edge_count_by_licence_set":{
                k:v for k,v in sorted(licence_set_counts.items())
            },
        },
        "deduplication_contract":[
            "Only exact matches on assertion kind, source surface and normalized endpoint forms, endpoint language, source POS, Boku POS, available sense IDs, full relation payload, direction and validation status are grouped.",
            "Directional edges preserve orientation; symmetric edges canonicalize endpoint metadata together.",
            "Derivation, inflection, broad family, semantic and etymological assertion kinds remain distinct.",
            "Validation statuses remain separate; a conflict or insufficient-evidence assertion is never silently merged into a candidate edge.",
            "Duplicate source assertion IDs with identical payloads are skipped; conflicting payloads sharing an ID stop the build.",
            "Distinct lineage groups are counted separately from dataset IDs and row counts; distinct groups do not prove independent upstream evidence.",
            "All source provenance and licence/attribution identifiers are retained on each edge; aggregate licence-set counts are reported separately.",
            "No edge is approved automatically and no production dictionary is modified.",
        ],
        "edges":edges,
    }
    return report

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input",action="append",required=True,
                    help="Normalized assertion JSONL; repeat for each local source file.")
    ap.add_argument("--output",required=True)
    ap.add_argument("--allow-lexical-output",action="store_true",
                    help="Required because the output contains lexical forms and provenance.")
    args=ap.parse_args()
    if not args.allow_lexical_output:
        raise SystemExit("Refusing to write lexical graph output without --allow-lexical-output.")

    # The graph contains lexical forms and provenance. Never let its output
    # overwrite any normalized input, including through symlink or hard-link aliases.
    output_path=Path(args.output).resolve()
    protected_paths={Path(name).resolve() for name in args.input}
    path_collision=output_path in protected_paths
    if not path_collision and output_path.exists():
        for protected_path in protected_paths:
            if protected_path.exists() and output_path.samefile(protected_path):
                path_collision=True
                break
    if path_collision:
        ap.error("--output must not point to any input JSONL file")

    assertions=[]
    for name in args.input:
        with Path(name).open(encoding="utf-8") as handle:
            for line_no,line in enumerate(handle,1):
                if not line.strip():
                    continue
                try:
                    assertions.append(json.loads(line))
                except json.JSONDecodeError as exc:
                    raise ValueError(f"Invalid JSON in {name} line {line_no}: {exc}") from exc
    report=build_graph(assertions)
    Path(args.output).write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    summary={k:v for k,v in report["counts"].items()}
    print(json.dumps(summary,indent=2))

if __name__=="__main__":
    main()
