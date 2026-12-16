#!/usr/bin/env python3
"""Audit Linguabase duplicate definition word keys without exporting lexical text."""
from __future__ import annotations
import json, os
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import HfApi, hf_hub_download
try:
    from research.datasets.linguabase_definition_duplicate_logic import (
        analyze_definition_rows, normalize_word,
    )
except ModuleNotFoundError:
    from linguabase_definition_duplicate_logic import analyze_definition_rows, normalize_word

REPO="Gwizdo/Boku-Datasets"
PINNED_REVISION="7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN=os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
api=HfApi(token=TOKEN)
revision=os.environ.get("HF_DATASET_REVISION",PINNED_REVISION).strip()
resolved=api.dataset_info(REPO,revision=revision).sha
if resolved!=revision:
    raise SystemExit(f"Dataset revision mismatch: requested {revision}, resolved {resolved}.")

with open("vocabulary.json",encoding="utf-8") as handle:
    vocab=json.load(handle)
vocab_words={normalize_word(row[0]) for row in vocab if isinstance(row,list) and row and normalize_word(row[0])}
with open("word-families.json",encoding="utf-8") as handle:
    families=json.load(handle)
family_words={normalize_word(word) for group in families.get("groups",[])
              for word in group.get("words",[]) if normalize_word(word)}
target_words=vocab_words|family_words
target_scope={
    "vocabulary_word_count":len(vocab_words),
    "curated_family_anchor_word_count":len(family_words),
    "family_only_anchor_word_count":len(family_words-vocab_words),
    "target_union_word_count":len(target_words),
}

def download(path):
    return hf_hub_download(repo_id=REPO,filename=path,repo_type="dataset",
                           revision=revision,token=TOKEN)

def iter_target_rows(path, excluded_words=None):
    parquet=pq.ParquetFile(download(path))
    row_no=0
    for batch in parquet.iter_batches(batch_size=20000,columns=["word","definition"]):
        cols=batch.to_pydict()
        for word,definition in zip(cols["word"],cols["definition"]):
            row_no+=1
            key=normalize_word(word)
            if not key or key not in target_words:
                continue
            if excluded_words is not None and key in excluded_words:
                continue
            yield row_no,word,definition

core_path="Linguabase/definitions/definitions.core.parquet"
full_path="Linguabase/definitions/definitions.full.parquet"
core_rows=list(iter_target_rows(core_path))
core_word_keys={normalize_word(word) for _,word,_ in core_rows}
core_summary,core_queue=analyze_definition_rows(core_rows,"core",core_path)
full_rows=list(iter_target_rows(full_path,excluded_words=core_word_keys))
full_summary,full_queue=analyze_definition_rows(full_rows,"full_fallback",full_path)

report={
    "schema_version":"1.0.0",
    "source_dataset":"linguabase",
    "source_repository":REPO,
    "source_revision":revision,
    "hash_contract":{
        "word_key_sha256":"sha256(canonical JSON object with key_columns=['word'] and normalized word tuple; compatible with duplicate-payload audit)",
        "source_record_hash":"sha256(json.dumps([source_word,source_definition],ensure_ascii=False))",
        "normalized_definition_hash":"sha256(NFKC + casefold + collapsed whitespace definition text)",
        "exact_definition_hash":"sha256(json.dumps(source_definition,ensure_ascii=False))",
    },
    "target_word_count":len(target_words),
    "target_scope":target_scope,
    "core_words_present":len(core_word_keys),
    "full_fallback_words_absent_from_core":len({normalize_word(w) for _,w,_ in full_rows}),
    "tiers":{"core":core_summary,"full_fallback":full_summary},
    "interpretation":[
        "The existing normalizer treats any repeated target word key as ambiguous and withholds all rows for that word.",
        "This audit separates exact repeated definitions, normalization-equivalent variants, and multiple distinct definition texts.",
        "Multiple distinct definitions are not automatically conflicts; they may represent separate senses or alternative definitions.",
        "Only hashes, source file names, row locators and aggregate counts are exported; no words or definition text are included.",
        "No source rows are selected, merged, approved or imported by this audit."
    ],
    "raw_lexical_forms_exported":False,
    "hashes_are_anonymization":False,
}
out=Path("linguabase-definition-duplicate-audit")
out.mkdir(parents=True,exist_ok=True)
(out/"definition-duplicate-audit.json").write_text(
    json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
(out/"definition-duplicate-review-queue.json").write_text(
    json.dumps({"groups":core_queue+full_queue},indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
md=[
    "# Linguabase definition duplicate audit",
    "",
    f"Source revision: `{revision}`",
    f"Target words in scope: {len(target_words):,}",
    f"Vocabulary words: {len(vocab_words):,}",
    f"Curated family anchors: {len(family_words):,} ({len(family_words-vocab_words):,} family-only)",
    "",
    "| Tier | Target rows | Word keys | Duplicate word keys | Same definition repeated | Normalization variants | Multiple distinct definitions |",
    "|---|---:|---:|---:|---:|---:|---:|",
]
for tier in ("core","full_fallback"):
    x=report["tiers"][tier]
    md.append(f"| {tier} | {x['target_rows_seen']:,} | {x['target_word_keys_with_rows']:,} | {x['duplicate_word_key_count']:,} | {x['same_definition_repeated_group_count']:,} | {x['normalization_equivalent_variant_group_count']:,} | {x['multiple_distinct_definition_group_count']:,} |")
md.extend(["","All queue entries are hash/locator-only. Multiple distinct definitions are not automatically conflicts. No rows were selected or merged."])
(out/"definition-duplicate-audit.md").write_text("\n".join(md)+"\n",encoding="utf-8")
print(json.dumps({"target_word_count":len(target_words),"target_scope":target_scope,"core":core_summary,"full_fallback":full_summary,
                  "review_queue_items":len(core_queue)+len(full_queue),
                  "raw_lexical_forms_exported":False},indent=2))
