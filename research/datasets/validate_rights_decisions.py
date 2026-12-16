#!/usr/bin/env python3
"""Validate private rights decisions against an exact requested distribution scope."""
from __future__ import annotations
import argparse, json, re, sys
from collections import Counter
from pathlib import Path
from jsonschema import Draft202012Validator, FormatChecker

SCOPE_FIELDS = (
    "dataset_id", "dataset_version", "source_snapshot_sha256", "source_partition",
    "transformation_id", "output_channel", "distribution_model", "commercial_use",
    "jurisdiction",
)

def reject_duplicate_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object key")
        result[key] = value
    return result

def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=reject_duplicate_keys)

def validate(records, schema, required_scope):
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors, counts = [], {}
    decision_id_counts = Counter(
        record.get("decision_id") for record in records
        if isinstance(record, dict) and isinstance(record.get("decision_id"), str)
    )
    duplicate_ids = {decision_id for decision_id, count in decision_id_counts.items() if count > 1}
    for line, record in enumerate(records, 1):
        if not isinstance(record, dict):
            errors.append({"line":line,"category":"record_not_object"})
            continue
        issues = list(validator.iter_errors(record))
        if issues:
            for issue in issues:
                errors.append({"line":line,"category":"schema_validation","path":".".join(map(str,issue.path))})
            continue
        decision_id = record["decision_id"]
        if decision_id in duplicate_ids:
            errors.append({"line":line,"category":"duplicate_decision_id"})
            continue
        scope = record["scope"]
        if required_scope is not None and any(scope.get(k) != required_scope.get(k) for k in SCOPE_FIELDS):
            errors.append({"line":line,"category":"exact_scope_mismatch"})
            continue
        status = record["status"]
        if status == "cleared_for_scope" and record["reviewer_role"] != "qualified_rights_reviewer":
            errors.append({"line":line,"category":"clearance_requires_qualified_rights_reviewer"})
            continue
        if status == "cleared_for_scope" and scope["distribution_model"] == "undecided":
            errors.append({"line":line,"category":"cannot_clear_undecided_distribution_model"})
            continue
        if status == "cleared_for_scope" and scope["commercial_use"] == "unknown":
            errors.append({"line":line,"category":"cannot_clear_unknown_commercial_use"})
            continue
        if status == "conditional" and not record["conditions"]:
            errors.append({"line":line,"category":"conditional_decision_requires_conditions"})
            continue
        counts[status] = counts.get(status, 0) + 1
    return {"records_seen":len(records),"valid_decisions":sum(counts.values()),
            "status_counts":dict(sorted(counts.items())),"error_count":len(errors),
            "error_categories":{k:sum(e["category"]==k for e in errors) for k in sorted({e["category"] for e in errors})},
            "raw_decisions_exported":False,"scope_values_exported":False}, errors

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("decisions_jsonl",type=Path)
    ap.add_argument("--schema",type=Path,default=Path("schemas/rights-decision.schema.json"))
    ap.add_argument("--required-scope",type=Path,help="Private JSON object containing all nine exact scope fields")
    ap.add_argument("--summary",type=Path,help="Optional new aggregate-only summary file")
    args=ap.parse_args()
    try:
        schema=load_json(args.schema)
        Draft202012Validator.check_schema(schema)
        required=load_json(args.required_scope) if args.required_scope else None
        if required is not None and (not isinstance(required,dict) or set(required)!=set(SCOPE_FIELDS)):
            ap.error("--required-scope must contain exactly the nine documented scope fields")
        records=[]
        for line_no,line in enumerate(args.decisions_jsonl.read_text(encoding="utf-8").splitlines(),1):
            if line.strip():
                try: records.append(json.loads(line,object_pairs_hook=reject_duplicate_keys))
                except ValueError: records.append(None)
        summary, errors=validate(records,schema,required)
        summary["invalid_json_or_non_object_records"]=sum(e["category"]=="record_not_object" for e in errors)
        if args.summary:
            if args.summary.exists() or args.summary.is_symlink() or args.summary.resolve() in {args.decisions_jsonl.resolve(),args.schema.resolve()}:
                ap.error("--summary must be a distinct new file")
            args.summary.parent.mkdir(parents=True,exist_ok=True)
            with args.summary.open("x",encoding="utf-8") as f: json.dump(summary,f,indent=2); f.write("\n")
        print(json.dumps(summary,indent=2))
        return 1 if errors else 0
    except (OSError,ValueError,json.JSONDecodeError) as exc:
        ap.error(f"invalid input: {type(exc).__name__}")
if __name__=="__main__":
    raise SystemExit(main())
