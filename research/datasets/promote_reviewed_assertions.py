#!/usr/bin/env python3
"""Promote assertion-level human decisions into the typed staging projection.

This is intentionally separate from the legacy family-pair CSV review format:
a pair-level decision is not sufficient to identify a pinned source assertion.
"""
from __future__ import annotations
import argparse, hashlib, json, re
from pathlib import Path
from datetime import datetime
from typing import Any

KINDS = {"derivation": "derivation", "inflection": "inflection", "semantic_relation": "semantic_relation"}
ALLOWED_CHANNELS = {"web_application", "public_repository", "mobile_application", "public_download", "internal_service"}
ALLOWED_DISTRIBUTIONS = {"noncommercial", "commercial", "mixed"}
ALLOWED_POS = {"noun", "verb", "adjective", "adverb", "other"}
TRANSFORMATION = "boku-dataset-assertion-normalization-v1"

def canonical(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

def promote(assertions: list[dict], decisions: list[dict], rights: list[dict], *,
            output_channel: str, distribution_model: str, commercial_use: str,
            jurisdiction: str) -> tuple[dict, dict]:
    if output_channel not in ALLOWED_CHANNELS or distribution_model not in ALLOWED_DISTRIBUTIONS:
        raise ValueError("unsupported output channel or distribution model")
    if commercial_use not in {"yes", "no"} or not isinstance(jurisdiction, str) or len(jurisdiction.strip()) < 2:
        raise ValueError("commercial_use and jurisdiction are required")
    by_id = {}
    for a in assertions:
        aid = a.get("assertion_id")
        if not aid or aid in by_id: raise ValueError("assertion IDs must be present and unique")
        by_id[aid] = a
    decision_by_id = {}
    for d in decisions:
        aid = d.get("assertion_id")
        if not aid or aid in decision_by_id: raise ValueError("each assertion must have at most one decision; duplicates/conflicts fail closed")
        decision_by_id[aid] = d
    rights_by_scope = {}
    for r in rights:
        scope = (r.get("dataset_id"), r.get("dataset_version"), r.get("source_snapshot_sha256"),
                 r.get("source_partition"), r.get("transformation_id"), r.get("output_channel"),
                 r.get("distribution_model"), r.get("commercial_use"), r.get("jurisdiction"))
        if any(not isinstance(x, str) or not x.strip() for x in scope):
            raise ValueError("rights decisions require a complete exact-scope identity")
        if scope in rights_by_scope: raise ValueError("duplicate rights decision scope")
        rights_by_scope[scope] = r

    rows, skipped = [], {}
    for aid, d in decision_by_id.items():
        if aid not in by_id: raise ValueError(f"decision references unknown assertion: {aid}")
        if d.get("status") != "accepted":
            skipped[d.get("status", "missing_status")] = skipped.get(d.get("status", "missing_status"), 0) + 1
            continue
        a = by_id[aid]
        kind = KINDS.get(a.get("assertion_kind"))
        if kind is None: raise ValueError(f"accepted assertion kind is not promotable: {a.get('assertion_kind')}")
        if a.get("validation", {}).get("status") not in {"accepted", "candidate", "unreviewed"}:
            raise ValueError(f"assertion validation status conflicts with explicit decision: {aid}")
        src, rel = a.get("source", {}), a.get("relation", {})
        if src.get("transformation_id") != TRANSFORMATION or not src.get("source_record_hash"):
            raise ValueError(f"assertion lacks pinned transformation or source-record hash: {aid}")
        subject, obj = a.get("subject", {}), a.get("object", {})
        def endpoint(value):
            form, lang = value.get("form"), value.get("language", "en")
            pos = value.get("boku_pos", [])
            if not isinstance(form, str) or not form.strip() or lang != "en":
                raise ValueError(f"invalid English endpoint in assertion {aid}")
            if not isinstance(pos, list) or not pos or any(p not in ALLOWED_POS for p in pos):
                raise ValueError(f"explicit supported Boku POS required for assertion {aid}")
            result = {"form": form, "language": "en", "part_of_speech": sorted(set(pos))}
            if value.get("sense_id"): result["sense_id"] = value["sense_id"]
            return result
        if not isinstance(subject, dict) or not isinstance(obj, dict) or not isinstance(rel, dict):
            raise ValueError(f"subject, object and relation must be objects: {aid}")
        if not isinstance(rel.get("relation_type"), str) or not rel["relation_type"].strip():
            raise ValueError(f"typed relation label missing: {aid}")
        direction = rel.get("direction")
        if direction not in {"subject_to_object", "symmetric"}:
            raise ValueError(f"unsupported relation direction: {aid}")
        evidence = d.get("evidence_refs")
        reviewer, reviewed_at, rationale = d.get("reviewer_ref"), d.get("reviewed_at"), d.get("rationale")
        if not isinstance(evidence, list) or not evidence or not all(isinstance(x,str) and x.strip() for x in evidence):
            raise ValueError(f"explicit evidence_refs required: {aid}")
        if not all(isinstance(x,str) and x.strip() for x in (reviewer, reviewed_at, rationale)):
            raise ValueError(f"reviewer, timestamp and rationale required: {aid}")
        try: datetime.fromisoformat(reviewed_at.replace("Z","+00:00"))
        except ValueError: raise ValueError(f"reviewed_at must be ISO-8601: {aid}")
        source_scope = (src.get("dataset_id"), src.get("dataset_version"), src.get("source_snapshot_sha256"),
                        src.get("source_file"), src.get("transformation_id"), output_channel,
                        distribution_model, commercial_use, jurisdiction)
        rights_row = rights_by_scope.get(source_scope)
        if not rights_row or rights_row.get("status") != "cleared_for_this_distribution":
            raise ValueError(f"no exact-scope cleared rights decision for assertion {aid}")
        if not isinstance(rights_row.get("decision_id"), str) or not re.fullmatch("[a-f0-9]{32,64}", rights_row["decision_id"]):
            raise ValueError(f"rights decision ID must be a 32-64 character lowercase hexadecimal digest: {aid}")
        for field in ("dataset_id", "dataset_version", "source_file", "source_record_locator", "source_record_hash", "source_snapshot_sha256", "licence_id", "attribution_id"):
            if not isinstance(src.get(field), str) or not src[field].strip():
                raise ValueError(f"source provenance field {field} is required: {aid}")
        for field in ("source_record_hash", "source_snapshot_sha256"):
            if not re.fullmatch("[a-f0-9]{64}", src[field]):
                raise ValueError(f"{field} must be a SHA-256 digest: {aid}")
        if not isinstance(src.get("source_file"), str) or not src["source_file"].strip():
            raise ValueError(f"assertion source_file is required to derive source_partition: {aid}")
        if d.get("source_partition") != src["source_file"]:
            raise ValueError(f"decision source_partition must exactly match assertion source_file: {aid}")
        if not isinstance(d.get("decision_id"), str) or not d["decision_id"].strip():
            raise ValueError(f"editorial decision_id is required: {aid}")
        provenance = {
            "dataset_id": src["dataset_id"], "dataset_version": src["dataset_version"],
            "source_file": src["source_file"], "source_record_locator": src["source_record_locator"],
            "source_record_hash": src["source_record_hash"], "source_snapshot_sha256": src["source_snapshot_sha256"],
            "transformation_id": src["transformation_id"], "licence_id": src["licence_id"],
            "attribution_id": src["attribution_id"], "lineage_group": src.get("lineage_group") or src["dataset_id"],
            "source_partition": src["source_file"]
        }
        rights_decision = {
            "status": "cleared_for_this_distribution", "decision_id": rights_row["decision_id"],
            "dataset_id": src["dataset_id"], "dataset_version": src["dataset_version"],
            "source_snapshot_sha256": src["source_snapshot_sha256"], "source_partition": src["source_file"],
            "transformation_id": src["transformation_id"], "output_channel": output_channel,
            "distribution_model": distribution_model, "commercial_use": commercial_use, "jurisdiction": jurisdiction
        }
        row = {
            "kind": kind, "subject": endpoint(subject), "object": endpoint(obj),
            "relation": {"label": rel["relation_type"], "direction": direction,
                         **({"affix_surface": rel["affix_surface"]} if isinstance(rel.get("affix_surface"), str) and rel["affix_surface"] else {}),
                         **({"affix_canonical": rel["affix_canonical"]} if isinstance(rel.get("affix_canonical"), str) and rel["affix_canonical"] else {}),
                         **({"feature_bundle": sorted(set(rel["feature_bundle"]))} if isinstance(rel.get("feature_bundle"), list) and all(isinstance(x, str) and x for x in rel["feature_bundle"]) else {}),
                         **({"semantic_label": rel["semantic_label"]} if isinstance(rel.get("semantic_label"), str) and rel["semantic_label"] else {})},
            "editorial_review": {"status":"accepted", "decision_id":d["decision_id"], "reviewer_ref":reviewer, "reviewed_at":reviewed_at,
                                "rationale":rationale, "evidence_ref":evidence},
            "rights_review": {"decisions":[rights_decision]}, "provenance":[provenance]
        }
        row["relationship_id"] = hashlib.sha256(canonical({"assertion_id":aid,"decision_id":d.get("decision_id"),"row":row}).encode()).hexdigest()
        rows.append(row)
    result = {"schema_version":"1.0.0","artifact_status":"staging_only","production_authorized":False,
              "relationships": sorted(rows,key=lambda x:x["relationship_id"])}
    return result, {"assertions":len(assertions),"decisions":len(decisions),"promoted":len(rows),"skipped_nonaccepted":skipped,
                    "production_authorized":False}

def read_jsonl(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--assertions",required=True); p.add_argument("--decisions",required=True); p.add_argument("--rights",required=True)
    p.add_argument("--output",required=True); p.add_argument("--output-channel",required=True,choices=sorted(ALLOWED_CHANNELS))
    p.add_argument("--distribution-model",required=True,choices=sorted(ALLOWED_DISTRIBUTIONS))
    p.add_argument("--commercial-use",required=True,choices=["yes","no"]); p.add_argument("--jurisdiction",required=True)
    a=p.parse_args()
    result,summary=promote(read_jsonl(a.assertions),read_jsonl(a.decisions),read_jsonl(a.rights),
        output_channel=a.output_channel,distribution_model=a.distribution_model,commercial_use=a.commercial_use,jurisdiction=a.jurisdiction)
    Path(a.output).write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(summary,indent=2))
if __name__=="__main__": main()
