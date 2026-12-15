#!/usr/bin/env python3
"""Validate the Boku normalized assertion schema and optional JSONL candidate stream."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from jsonschema import Draft202012Validator
try:
    from research.datasets.source_snapshot_identity import TRANSFORMATION_ID
except ModuleNotFoundError:
    from source_snapshot_identity import TRANSFORMATION_ID

def sample():
    return {
        "schema_version":"1.1.0",
        "assertion_id":"0123456789abcdef0123456789abcdef",
        "assertion_kind":"derivation",
        "source":{
            "dataset_id":"example-source","dataset_version":"test-revision",
            "source_file":"example.tsv","source_record_locator":"row:2",
            "source_record_hash":"a"*64,"source_snapshot_sha256":"b"*64,"transformation_id":TRANSFORMATION_ID,"licence_id":"CC-BY-SA-3.0",
            "attribution_id":"Example attribution","lineage_group":"example-lineage"
        },
        "subject":{"form":"create","normalized_form":"create","language":"en","boku_pos":[]},
        "object":{"form":"creation","normalized_form":"creation","language":"en","boku_pos":[]},
        "relation":{"relation_type":"suffix","direction":"subject_to_object",
                    "affix_surface":"ion","affix_canonical":"ion"},
        "evidence":{"source_fields":{"base":"create","derived":"creation"},
                    "source_pos_tags":["V","N"],"source_morphology_tags":[],
                    "independent_source_count":1,"lineage_warning":""},
        "validation":{"status":"candidate","checks":["source_row_parsed"],
                      "warnings":[],"review_reason":"Test fixture only."}
    }

def has_embedded_human_disposition(assertion):
    """Human acceptance/rejection belongs in the separate decision ledger."""
    validation = assertion.get("validation", {}) if isinstance(assertion, dict) else {}
    return isinstance(validation, dict) and validation.get("status") in {"accepted", "rejected"}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--schema",default="schemas/dataset-assertion.schema.json")
    ap.add_argument("--jsonl")
    ap.add_argument("--self-test",action="store_true")
    args=ap.parse_args()
    schema=json.loads(Path(args.schema).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator=Draft202012Validator(schema)
    if args.self_test:
        validator.validate(sample())
        morpheme=sample()
        morpheme["assertion_kind"]="morpheme_entry"
        morpheme.pop("object",None)
        morpheme.pop("relation",None)
        morpheme["morpheme"]={"role":"root","canonical_form":"believe"}
        validator.validate(morpheme)
        semantic=sample()
        semantic["assertion_kind"]="semantic_relation"
        semantic["relation"]={"relation_type":"hypernym","direction":"subject_to_object"}
        semantic["subject"]["sense_id"]="example%1:00:00::"
        semantic["subject"]["synset_id"]="00000001-n"
        semantic["object"]["sense_id"]="example%1:00:00::"
        semantic["object"]["synset_id"]="00000002-n"
        validator.validate(semantic)
        segmentation=sample()
        segmentation["assertion_kind"]="segmentation"
        segmentation.pop("object",None)
        segmentation.pop("relation",None)
        segmentation["segmentation"]={"surface_segments":[{"form":"un","role":"prefix"},{"form":"kind","role":"root"}],
                                      "underlying_segments":[{"form":"un-"},{"form":"kind"}]}
        validator.validate(segmentation)
        definition=sample()
        definition["assertion_kind"]="lexical_definition"
        definition.pop("object",None)
        definition.pop("relation",None)
        definition["definition"]={"text":"Example definition","language":"en","sense_id":"example%1"}
        validator.validate(definition)
        sense_label=sample()
        sense_label["assertion_kind"]="sense_label"
        sense_label.pop("object",None)
        sense_label.pop("relation",None)
        sense_label["sense_label"]={"label":"financial institution","ordinal":1,"source_language":"en"}
        validator.validate(sense_label)
        family=sample()
        family["assertion_kind"]="family_candidate"
        family["relation"]={"relation_type":"catvar_cluster_membership","direction":"symmetric"}
        validator.validate(family)
        inflection=sample()
        inflection["assertion_kind"]="inflection"
        inflection["relation"]={"relation_type":"unimorph_inflection","direction":"subject_to_object",
                                "feature_bundle":["V","PST"]}
        validator.validate(inflection)
        bad_morpheme=sample()
        bad_morpheme["assertion_kind"]="morpheme_entry"
        bad_morpheme.pop("object",None)
        bad_morpheme.pop("relation",None)
        if not list(validator.iter_errors(bad_morpheme)):
            raise SystemExit("Negative self-test failed: morpheme entry without role data was accepted.")
        bad=sample()
        del bad["source"]["licence_id"]
        if not list(validator.iter_errors(bad)):
            raise SystemExit("Negative self-test failed: missing licence was accepted.")
        bad=sample()
        bad["validation"]["status"]="approved"
        if not list(validator.iter_errors(bad)):
            raise SystemExit("Negative self-test failed: unknown validation status was accepted.")
        # Human decisions are stored separately. Candidate assertion streams must
        # never encode accepted/rejected dispositions in the assertion itself.
        for disposition in ("accepted", "rejected"):
            bad=sample()
            bad["validation"]["status"]=disposition
            if not has_embedded_human_disposition(bad):
                raise SystemExit(
                    f"Negative self-test failed: {disposition} assertion disposition was not blocked."
                )
    checked=0
    failures=[]
    if args.jsonl:
        with open(args.jsonl,encoding="utf-8") as h:
            for line_no,line in enumerate(h,1):
                if not line.strip():
                    continue
                checked+=1
                try:
                    obj=json.loads(line)
                    errors=sorted(validator.iter_errors(obj),key=lambda e:list(e.path))
                    for error in errors[:10]:
                        failures.append({"line":line_no,"path":list(error.path),"validator":error.validator,"schema_path":list(error.absolute_schema_path)})
                    if not errors and has_embedded_human_disposition(obj):
                        failures.append({
                            "line": line_no,
                            "path": ["validation", "status"],
                            "error_type": "human_disposition_must_use_separate_decision_record"
                        })
                except Exception as e:
                    failures.append({"line":line_no,"error_type":type(e).__name__})
    if failures:
        print(json.dumps({"checked":checked,"failures":failures[:100]},indent=2))
        return 1
    print(json.dumps({"schema_valid":True,"self_test":args.self_test,
                      "assertions_checked":checked,"valid":True},indent=2))
    return 0
if __name__=="__main__":
    raise SystemExit(main())
