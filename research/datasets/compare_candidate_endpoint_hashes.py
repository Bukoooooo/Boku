#!/usr/bin/env python3
"""Compare aggregate candidate endpoint hash sets without exposing lexical forms."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

def read(path: Path):
    raw=path.read_bytes()
    obj=json.loads(raw)
    return obj,hashlib.sha256(raw).hexdigest(),len(raw)

def stats(a,b):
    a=set(a);b=set(b)
    return {
        "left_count":len(a),"right_count":len(b),
        "overlap_count":len(a&b),"union_count":len(a|b),
        "left_only_count":len(a-b),"right_only_count":len(b-a)
    }

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--general",required=True,help="general normalization candidate-form-hashes.json")
    ap.add_argument("--etymology",required=True,help="Etymology-DB candidate-form-hashes.json")
    ap.add_argument("--output",default="candidate-endpoint-overlap.json")
    args=ap.parse_args()
    output_path=Path(args.output).resolve()
    protected_paths={Path(args.general).resolve(),Path(args.etymology).resolve()}
    path_collision=output_path in protected_paths
    if not path_collision and output_path.exists():
        path_collision=any(p.exists() and output_path.samefile(p) for p in protected_paths)
    if path_collision:
        ap.error("--output must not point to either input hash file")
    g,gh,gb=read(Path(args.general));e,eh,eb=read(Path(args.etymology))
    if g.get("hash_algorithm")!="sha256(normalized_form)" or e.get("hash_algorithm")!="sha256(normalized_form)":
        raise SystemExit("Input hash algorithms do not match sha256(normalized_form).")
    report={
        "hash_algorithm":"sha256(normalized_form)",
        "inputs":{
            "general":{"sha256":gh,"bytes":gb,
                       "source_revision":g.get("source_revision"),"scope":g.get("scope")},
            "etymology_db":{"sha256":eh,"bytes":eb,
                            "source_commit":e.get("source_commit"),"source_file_sha256":e.get("source_file_sha256")}
        },
        "all_non_target_english_endpoint_forms":stats(
            g["unique_non_target_forms_union"],e["unique_non_target_english_forms_union"]),
        "single_token_forms":stats(
            g["single_token_non_target_forms_union"],e["single_token_non_target_english_forms"]),
        "multiword_forms":stats(
            g["multiword_non_target_forms_union"],e["multiword_non_target_english_forms"]),
        "etymology_overlap_by_general_source_and_kind":{
            key:stats(values,e["unique_non_target_english_forms_union"])
            for key,values in sorted(g["unique_non_target_forms_by_source_and_kind"].items())
        },
        "interpretation":[
            "Counts are unique normalized endpoint-form hashes, not lexical forms.",
            "Input hashes are stable and potentially guessable, not anonymization; keep the hash-array inputs local and publish only this aggregate report.",
            "These are unreviewed candidates, not approved Boku dictionary headwords.",
            "The Etymology-DB set includes English endpoints from its non-structural relation types; the general set includes derivation, inflection and broad-family candidates.",
            "Form overlap does not establish relation-pair equivalence or independent evidence.",
            "MorphyNet and UniMorph derivation form sets share lineage and must not be added as independent source coverage."
        ]
    }
    Path(args.output).write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2,ensure_ascii=False))

if __name__=="__main__":
    main()
