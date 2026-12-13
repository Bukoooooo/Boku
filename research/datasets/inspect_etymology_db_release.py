#!/usr/bin/env python3
"""Download and inspect the published Etymology-DB Parquet release, aggregate-only."""
from __future__ import annotations
import hashlib, json, tempfile
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import requests
import pyarrow.parquet as pq

UPSTREAM_REPO = "https://github.com/droher/etymology-db"
UPSTREAM_COMMIT = "35bf42b83b5911e7778e3ed0d0837dc9d12537f9"
README_URL = f"https://github.com/droher/etymology-db/blob/{UPSTREAM_COMMIT}/README.md"
try:
    from research.datasets.etymology_release_integrity import (
        EXPECTED_SHA256, EXPECTED_BYTES, verify_download, normalize_label,
        is_structural_group_node, has_missing_nonstructural_related_endpoint,
    )
except ModuleNotFoundError:
    from etymology_release_integrity import (
        EXPECTED_SHA256, EXPECTED_BYTES, verify_download, normalize_label,
        is_structural_group_node, has_missing_nonstructural_related_endpoint,
    )
PARQUET_URL = "https://1drv.ms/u/s!AtpEocFNRNBWhhP6w5D9XfdtPH9I?e=jWRwnI"
def norm(x):
    return " ".join(str(x or "").strip().casefold().split())

with open("vocabulary.json",encoding="utf-8") as h:
    vocab=json.load(h)
with open("word-families.json",encoding="utf-8") as h:
    families=json.load(h)
target={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
target|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}
report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),
        "upstream_repository":UPSTREAM_REPO,"upstream_commit":UPSTREAM_COMMIT,
        "readme_url":README_URL,"dataset_generated_date":"2023-12-05",
        "data_license":"CC BY-SA 3.0","code_license":"Apache-2.0",
        "target_word_count":len(target),"raw_lexical_records_exported":False}
graph_review_items=[]
try:
    with tempfile.NamedTemporaryFile(prefix="etymology-db-",suffix=".parquet") as tmp:
        response=requests.get(PARQUET_URL+"&download=1",stream=True,allow_redirects=True,
                              timeout=(30,180),headers={"User-Agent":"Mozilla/5.0 BokuDatasetResearch/1.0"})
        response.raise_for_status()
        digest=hashlib.sha256(); size=0
        for chunk in response.iter_content(chunk_size=1024*1024):
            if chunk:
                tmp.write(chunk); digest.update(chunk); size+=len(chunk)
        tmp.flush(); tmp.seek(0)
        if size<8 or tmp.read(4)!=b"PAR1":
            raise RuntimeError("The upstream share link did not return a Parquet file.")
        actual_sha256 = digest.hexdigest()
        verify_download(size, actual_sha256)
        report["download"]={"status":"verified","bytes":size,
                            "sha256":actual_sha256,
                            "expected_bytes":EXPECTED_BYTES,
                            "expected_sha256":EXPECTED_SHA256,
                            "content_type":response.headers.get("content-type",""),
                            "final_host":requests.utils.urlparse(response.url).netloc}
        response.close()
        tmp.seek(0)
        pf=pq.ParquetFile(tmp.name)
        columns=pf.schema_arrow.names
        report["parquet"]={"rows":pf.metadata.num_rows,
                           "row_groups":pf.metadata.num_row_groups,"columns":columns}
        required={"term_id","lang","term","reltype","related_term_id","related_lang",
                  "related_term","position","group_tag","parent_tag","parent_position"}
        missing=required-set(columns)
        if missing:
            report["inspection"]={"status":"schema_mismatch","missing_columns":sorted(missing)}
        else:
            reltypes=Counter(); languages=Counter(); related_languages=Counter()
            target_rows=0; target_terms=set(); related_target_terms=set(); target_relation_types=Counter()
            target_related_english=0; target_related_boku=0
            related_target_rows=0; related_target_only_rows=0
            related_target_only_languages=Counter(); related_target_only_types=Counter()
            null_related=0; group_rows=0; parent_rows=0
            term_ids_by_target={}; exact_ids_by_form={}; all_english_id_to_terms={}
            target_surface_forms={}; all_group_tags=set()
            first_cols=["term_id","lang","term","reltype","related_lang","related_term","group_tag"]
            for batch in pf.iter_batches(batch_size=50000,columns=first_cols):
                d=batch.to_pydict()
                for term_id,lang,term,reltype,related_lang,related_term,group_tag in zip(
                    d["term_id"],d["lang"],d["term"],d["reltype"],
                    d["related_lang"],d["related_term"],d["group_tag"]):
                    if normalize_label(lang): languages[normalize_label(lang)] += 1
                    if normalize_label(related_lang): related_languages[normalize_label(related_lang)] += 1
                    if normalize_label(reltype): reltypes[normalize_label(reltype)] += 1
                    if group_tag is not None: all_group_tags.add(str(group_tag))
                    word=norm(term)
                    if norm(lang)=="english" and term_id is not None:
                        tid=str(term_id)
                        all_english_id_to_terms.setdefault(tid,set()).add(word)
                        exact_ids_by_form.setdefault(str(term),set()).add(tid)
                        if word in target:
                            term_ids_by_target.setdefault(word,set()).add(tid)
                            target_surface_forms.setdefault(word,set()).add(str(term))
                    subject_is_target=(norm(lang)=="english" and word in target)
                    related_is_target=(norm(related_lang)=="english" and norm(related_term) in target)
                    if related_is_target:
                        related_target_rows+=1
                        related_target_terms.add(norm(related_term))
                        if not subject_is_target:
                            related_target_only_rows+=1
                            related_target_only_languages[normalize_label(lang) or "null"]+=1
                            related_target_only_types[normalize_label(reltype) or "null"]+=1
                    if subject_is_target:
                        target_rows+=1; target_terms.add(word)
                        target_relation_types[normalize_label(reltype) or "null"] += 1
                        if related_term is None: null_related+=1
                        if related_lang is not None and norm(related_lang)=="english":
                            target_related_english+=1
                            if norm(related_term) in target: target_related_boku+=1
                        if group_tag is not None: group_rows+=1
            checked_edges=subject_target_related_edges=matched_edges=exact_matches=normalized_variant_matches=0
            mismatched_edges=missing_target_ids=ids_pointing_elsewhere=ids_absent_from_english=0
            checked_parent_refs=resolved_parent_refs=missing_parent_refs=parent_pos_null=0
            target_group_roots=0; empty_nonstructural_related_endpoints=0; row_no=0
            source_columns=["term_id","lang","term","reltype","related_term_id","related_lang",
                            "related_term","position","group_tag","parent_tag","parent_position"]
            for batch in pf.iter_batches(batch_size=50000,columns=source_columns):
                d=batch.to_pydict()
                for i,(lang,term,reltype,related_lang,related_term,related_id,parent_tag,parent_pos,group_tag) in enumerate(zip(
                    d["lang"],d["term"],d["reltype"],d["related_lang"],d["related_term"],
                    d["related_term_id"],d["parent_tag"],d["parent_position"],d["group_tag"])):
                    row_no+=1
                    subject_is_target=(norm(lang)=="english" and norm(term) in target)
                    related_is_target=(norm(related_lang)=="english" and norm(related_term) in target)
                    if subject_is_target:
                        structural_node = is_structural_group_node(reltype, related_term, group_tag)
                        if structural_node:
                            target_group_roots+=1
                        if has_missing_nonstructural_related_endpoint(reltype, related_term, group_tag):
                            empty_nonstructural_related_endpoints+=1
                            record={column:d[column][i] for column in source_columns}
                            row_hash=hashlib.sha256(json.dumps(record,ensure_ascii=False,default=str).encode()).hexdigest()
                            graph_review_items.append({
                                "source_file":"upstream:etymology-db.parquet",
                                "source_record_locator":f"row:{row_no}",
                                "source_record_hash":row_hash,
                                "reason":"Boku English subject has an empty related endpoint and is not a structural group node.",
                                "status":"needs_review"})
                        if parent_tag is not None:
                            checked_parent_refs+=1
                            if str(parent_tag) in all_group_tags: resolved_parent_refs+=1
                            else: missing_parent_refs+=1
                            if parent_pos is None: parent_pos_null+=1
                    if related_is_target:
                        checked_edges+=1
                        if subject_is_target: subject_target_related_edges+=1
                        related_norm=norm(related_term)
                        expected=term_ids_by_target.get(related_norm,set())
                        exact_expected=exact_ids_by_form.get(str(related_term),set())
                        if str(related_id) in exact_expected:
                            matched_edges+=1; exact_matches+=1
                        elif str(related_id) in expected:
                            matched_edges+=1; normalized_variant_matches+=1
                        else:
                            mismatched_edges+=1
                            if not expected: missing_target_ids+=1
                            id_terms=all_english_id_to_terms.get(str(related_id),set())
                            if id_terms and related_norm not in id_terms:
                                ids_pointing_elsewhere+=1
                            elif not id_terms:
                                ids_absent_from_english+=1
                            reason=("Related Boku target has no English subject term record."
                                    if not expected else
                                    "Related Boku target exists as an English subject, but related_term_id is absent or inconsistent.")
                            record={column:d[column][i] for column in source_columns}
                            row_hash=hashlib.sha256(json.dumps(record,ensure_ascii=False,default=str).encode()).hexdigest()
                            graph_review_items.append({
                                "source_file":"upstream:etymology-db.parquet",
                                "source_record_locator":f"row:{row_no}",
                                "source_record_hash":row_hash,
                                "reason":reason,"status":"needs_review"})
            report["inspection"]={
                "status":"success","distinct_languages_in_subject_column":len(languages),
                "distinct_related_language_labels":len(related_languages),
                "distinct_relation_types":len(reltypes),
                "relation_type_counts":dict(sorted(reltypes.items())),
                "boku_target_english_rows":target_rows,
                "unique_boku_target_terms_with_etymology_as_subject":len(target_terms),
                "unique_boku_target_terms_with_etymology_as_related_endpoint":len(related_target_terms),
                "unique_boku_target_terms_with_any_etymology_endpoint":len(target_terms|related_target_terms),
                "target_terms_seen_only_as_related_endpoint":len(related_target_terms-target_terms),
                "target_relation_type_counts":dict(sorted(target_relation_types.items())),
                "target_rows_with_null_related_term":null_related,
                "target_rows_with_empty_nonstructural_related_endpoint":empty_nonstructural_related_endpoints,
                "target_rows_with_english_related_term":target_related_english,
                "target_rows_linking_to_another_boku_word":target_related_boku,
                "rows_with_boku_word_as_related_english_endpoint":related_target_rows,
                "related_endpoint_only_rows_subject_not_boku_english":related_target_only_rows,
                "rows_with_either_endpoint_in_boku_english_scope":target_rows+related_target_only_rows,
                "related_endpoint_only_subject_language_counts":dict(sorted(related_target_only_languages.items())),
                "related_endpoint_only_relation_type_counts":dict(sorted(related_target_only_types.items())),
                "target_rows_with_group_tag":group_rows,
                "target_rows_with_parent_tag":parent_rows}
            report["graph_integrity"]={
                "unique_target_english_terms_with_term_id":len(term_ids_by_target),
                "target_terms_with_multiple_term_ids":sum(len(v)>1 for v in term_ids_by_target.values()),
                "target_terms_with_multiple_surface_forms_after_normalization":sum(
                    len(v)>1 for v in target_surface_forms.values()),
                "target_terms_with_multiple_ids_but_one_surface_form":sum(
                    len(term_ids_by_target.get(word,set()))>1 and len(forms)==1
                    for word,forms in target_surface_forms.items()),
                "related_endpoint_edges_to_boku_words_checked":checked_edges,
                "of_which_subject_is_also_boku_target":subject_target_related_edges,
                "related_term_id_matches":matched_edges,
                "related_term_id_exact_form_matches":exact_matches,
                "related_term_id_normalized_variant_matches":normalized_variant_matches,
                "related_term_id_mismatches":mismatched_edges,
                "related_boku_terms_without_subject_term_id":missing_target_ids,
                "mismatched_ids_resolving_to_other_english_terms":ids_pointing_elsewhere,
                "mismatched_ids_absent_from_english_subject_index":ids_absent_from_english,
                "distinct_group_tags_in_entire_dataset":len(all_group_tags),
                "target_group_roots_with_null_related_term":target_group_roots,
                "empty_nonstructural_related_endpoint_review_items":empty_nonstructural_related_endpoints,
                "target_parent_tag_references_checked":checked_parent_refs,
                "target_parent_tag_references_resolved":resolved_parent_refs,
                "target_parent_tag_references_missing":missing_parent_refs,
                "target_parent_refs_with_null_parent_position":parent_pos_null,
                "review_queue_items":len(graph_review_items)}
except Exception as exc:
    report["download"]={"status":"unavailable_or_failed",
                        "error_type":type(exc).__name__,"error":str(exc)[:500]}
out=Path("etymology-db-release-audit");out.mkdir(exist_ok=True)
(out/"etymology-db-release-audit.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
(out/"etymology-db-release-audit.md").write_text("# Etymology-DB upstream release audit\n\n"+json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
(out/"etymology-db-graph-review-queue.json").write_text(json.dumps({
    "source_sha256":report.get("download",{}).get("sha256"),
    "items":graph_review_items
},indent=2)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2,ensure_ascii=False))
if report.get("download", {}).get("status") != "verified":
    raise SystemExit("Etymology-DB release audit failed: source bytes were unavailable or did not match the pinned release.")
