#!/usr/bin/env python3
"""Hash-only structural audit of two malformed UniMorph segmentation rows."""
from __future__ import annotations
import csv, hashlib, json, os
from collections import Counter
from pathlib import Path
from huggingface_hub import HfApi, hf_hub_download
try:
    from research.datasets.unimorph_segmentation_field_logic import classify_segmentation_fields
except ModuleNotFoundError:
    from unimorph_segmentation_field_logic import classify_segmentation_fields

REPO="Gwizdo/Boku-Datasets"
REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
SOURCE_FILE="UniMorph/eng-master/eng.segmentations"
EXPECTED={
    222127:"316da1be62fc40c092854a14862e2ac1f73ba51f9ccc2558146afadb2bcbdd5a",
    222128:"3c6ea57959f29b9d09b07a270f8a8c4403acb0276ad96fb9cb514e221cb40a69",
}
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
api=HfApi(token=TOKEN)
resolved=api.dataset_info(REPO,revision=REVISION).sha
if resolved!=REVISION:
    raise SystemExit(f"Dataset revision mismatch: {resolved} != {REVISION}")
path=hf_hub_download(repo_id=REPO,filename=SOURCE_FILE,repo_type="dataset",
                     revision=REVISION,token=TOKEN)
rows=[]
counts=Counter()
with open(path,encoding="utf-8",errors="replace",newline="") as handle:
    for row_no,row in enumerate(csv.reader(handle,delimiter="\t"),1):
        counts[str(len(row))]+=1
        if row_no not in EXPECTED:
            continue
        raw="\t".join(row)
        actual=hashlib.sha256(raw.encode("utf-8")).hexdigest()
        shape=classify_segmentation_fields(row)
        rows.append({
            "row_locator":f"row:{row_no}",
            "expected_source_record_hash":EXPECTED[row_no],
            "source_record_hash":actual,
            "expected_hash_matches":actual==EXPECTED[row_no],
            **shape,
        })
if len(rows)!=len(EXPECTED):
    raise SystemExit(f"Expected {len(EXPECTED)} review rows, found {len(rows)}.")
report={
    "schema_version":"1.0.0",
    "source_dataset":"unimorph",
    "source_revision":REVISION,
    "source_file":SOURCE_FILE,
    "total_rows_scanned":sum(counts.values()),
    "field_count_distribution":dict(sorted(counts.items(),key=lambda x:int(x[0]))),
    "review_rows":rows,
    "raw_lexical_forms_exported":False,
    "hashes_are_anonymization":False,
    "interpretation":[
        "Only the two pre-existing review locators are inspected in detail.",
        "An extra trailing empty field is structurally safe to trim, but the source row is not modified by this audit.",
        "Extra nonempty fields or missing fields remain unresolved and require source-level review.",
        "No lexical field values are exported."
    ],
}
out=Path("unimorph-segmentation-field-audit")
out.mkdir(parents=True,exist_ok=True)
(out/"field-audit.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
md=["# UniMorph segmentation field-count audit","",
    f"Source revision: `{REVISION}`","",
    "| Review case | Field count | Classification | Empty positions | Expected hash matches | Safe to trim |",
    "|---|---:|---|---|---|---|"]
for index, row in enumerate(rows, 1):
    md.append(f"| Case {index} | {row['field_count']} | {row['classification']} | {row['empty_field_positions']} | {row['expected_hash_matches']} | {row['safe_to_trim']} |")
(out/"field-audit.md").write_text("\n".join(md)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2))
