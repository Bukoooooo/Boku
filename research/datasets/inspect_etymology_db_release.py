#!/usr/bin/env python3
"""Download and inspect the published Etymology-DB Parquet release, aggregate-only."""
from __future__ import annotations
import base64, hashlib, html, json, os, re, tempfile
from urllib.parse import urlparse
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import requests
import pyarrow.parquet as pq

UPSTREAM_REPO = "https://github.com/droher/etymology-db"
UPSTREAM_COMMIT = "35bf42b83b5911e7778e3ed0d0837dc9d12537f9"
README_URL = "https://github.com/droher/etymology-db/blob/master/README.md"
PARQUET_URL = "https://1drv.ms/u/s!AtpEocFNRNBWhhP6w5D9XfdtPH9I?e=jWRwnI"
with open("vocabulary.json",encoding="utf-8") as h: vocab=json.load(h)
with open("word-families.json",encoding="utf-8") as h: families=json.load(h)
def norm(x): return " ".join(str(x or "").strip().casefold().split())
target={norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
target|={norm(w) for g in families.get("groups",[]) for w in g.get("words",[]) if norm(w)}
report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),
        "upstream_repository":UPSTREAM_REPO,"upstream_commit":UPSTREAM_COMMIT,
        "readme_url":README_URL,"dataset_generated_date":"2023-12-05",
        "data_license":"CC BY-SA 3.0","code_license":"Apache-2.0",
        "target_word_count":len(target),"raw_lexical_records_exported":False}
out=Path("etymology-db-release-audit");out.mkdir(exist_ok=True)
def attempt_download(url, tmp):
    tmp.seek(0); tmp.truncate()
    response=requests.get(url,stream=True,allow_redirects=True,timeout=(30,180),
                          headers={"User-Agent":"Mozilla/5.0 BokuDatasetResearch/1.0"})
    meta={"http_status":response.status_code,
          "final_host":urlparse(response.url).netloc,
          "content_type":response.headers.get("content-type","")}
    if response.status_code < 200 or response.status_code >= 300:
        response.close()
        meta.update({"bytes":0,"is_parquet":False})
        return meta
    digest=hashlib.sha256(); size=0
    for chunk in response.iter_content(chunk_size=1024*1024):
        if chunk:
            tmp.write(chunk); digest.update(chunk); size+=len(chunk)
    tmp.flush(); tmp.seek(0)
    magic=tmp.read(4)
    meta.update({"bytes":size,"sha256":digest.hexdigest(),"is_parquet":magic==b"PAR1"})
    if magic!=b"PAR1" and size<2_000_000:
        tmp.seek(0); body=tmp.read().decode("utf-8",errors="replace")
        title=re.search(r"<title[^>]*>(.*?)</title>",body,re.I|re.S)
        meta["html_title"]=html.unescape(re.sub(r"\s+"," ",title.group(1)).strip())[:180] if title else None
        meta["contains_download_url"]=bool(re.search(r"downloadUrl|download_url",body,re.I))
        found=re.findall(r'"(?:downloadUrl|download_url)"\s*:\s*"([^"]+)"',body,re.I)
        meta["embedded_download_candidates"]=len(found)
        meta["_candidates"]=[html.unescape(x).replace("\\u0026","&").replace("\\/", "/") for x in found[:5]]
    response.close()
    return meta

try:
    with tempfile.NamedTemporaryFile(prefix="etymology-db-",suffix=".parquet") as tmp:
        share_token=base64.urlsafe_b64encode(PARQUET_URL.encode()).decode().rstrip("=")
        candidates=[
            ("share_link",PARQUET_URL),
            ("share_link_download",PARQUET_URL+"&download=1"),
            ("share_link_download_web0",PARQUET_URL+"&download=1&web=0"),
            ("onedrive_share_api",f"https://api.onedrive.com/v1.0/shares/u!{share_token}/root/content")
        ]
        attempts=[]; downloaded=False
        for label,url in candidates:
            try:
                meta=attempt_download(url,tmp)
            except Exception as exc:
                attempts.append({"method":label,"error_type":type(exc).__name__,"error":str(exc)[:240]})
                continue
            attempts.append({"method":label,**{k:v for k,v in meta.items() if not k.startswith("_")}})
            if meta.get("is_parquet"):
                downloaded=True
                report["download"]={"status":"downloaded","method":label,
                                    "bytes":meta["bytes"],"sha256":meta["sha256"],
                                    "content_type":meta["content_type"],
                                    "final_host":meta["final_host"]}
                break
            for embedded in meta.get("_candidates",[]):
                try:
                    extra=attempt_download(embedded,tmp)
                    attempts.append({"method":label+"_embedded_download",**{k:v for k,v in extra.items() if not k.startswith("_")}})
                    if extra.get("is_parquet"):
                        downloaded=True
                        report["download"]={"status":"downloaded","method":label+"_embedded_download",
                                            "bytes":extra["bytes"],"sha256":extra["sha256"],
                                            "content_type":extra["content_type"],
                                            "final_host":extra["final_host"]}
                        break
                except Exception as exc:
                    attempts.append({"method":label+"_embedded_download","error_type":type(exc).__name__})
            if downloaded: break
        report["download_attempts"]=attempts
        if not downloaded:
            report["download"]={"status":"not_parquet_or_unavailable",
                                "note":"All documented OneDrive share/download routes returned non-Parquet content."}
        else:
            tmp.seek(0)
            pf=pq.ParquetFile(tmp.name)
            report["parquet"]={"rows":pf.metadata.num_rows,
                               "row_groups":pf.metadata.num_row_groups,
                               "columns":pf.schema_arrow.names}
            required={"lang","term","reltype","related_lang","related_term"}
            missing=required-set(pf.schema_arrow.names)
            if missing:
                report["inspection"]={"status":"schema_mismatch","missing_columns":sorted(missing)}
            else:
                reltypes=Counter(); languages=Counter(); related_languages=Counter()
                target_rows=0; target_terms=set(); target_relation_types=Counter()
                target_related_english=0; target_related_boku=0
                null_related=0; group_rows=0; parent_rows=0
                cols=["lang","term","reltype","related_lang","related_term"]
                for batch in pf.iter_batches(batch_size=50000,columns=cols+
                    [c for c in ["group_tag","parent_tag"] if c in pf.schema_arrow.names]):
                    d=batch.to_pydict()
                    for i,(lang,term,reltype,related_lang,related_term) in enumerate(zip(
                        d["lang"],d["term"],d["reltype"],d["related_lang"],d["related_term"])):
                        if lang is not None: languages[str(lang)] += 1
                        if related_lang is not None: related_languages[str(related_lang)] += 1
                        if reltype is not None: reltypes[str(reltype)] += 1
                        if norm(lang)=="english" and norm(term) in target:
                            target_rows+=1; target_terms.add(norm(term))
                            target_relation_types[str(reltype or "null")] += 1
                            if related_term is None: null_related+=1
                            if norm(related_lang)=="english":
                                target_related_english+=1
                                if norm(related_term) in target: target_related_boku+=1
                            if "group_tag" in d and d["group_tag"][i] is not None: group_rows+=1
                            if "parent_tag" in d and d["parent_tag"][i] is not None: parent_rows+=1
                report["inspection"]={
                    "status":"success","distinct_languages_in_subject_column":len(languages),
                    "distinct_related_language_labels":len(related_languages),
                    "distinct_relation_types":len(reltypes),
                    "relation_type_counts":dict(sorted(reltypes.items())),
                    "boku_target_english_rows":target_rows,
                    "unique_boku_target_terms_with_etymology":len(target_terms),
                    "target_relation_type_counts":dict(sorted(target_relation_types.items())),
                    "target_rows_with_null_related_term":null_related,
                    "target_rows_with_english_related_term":target_related_english,
                    "target_rows_linking_to_another_boku_word":target_related_boku,
                    "target_rows_with_group_tag":group_rows,
                    "target_rows_with_parent_tag":parent_rows
                }
                # Verify stable lexical IDs and nested-group parent references.
                term_ids_by_target={}
                exact_ids_by_form={}
                all_english_ids=set()
                all_english_id_to_terms={}
                target_surface_forms={}
                all_group_tags=set()
                duplicate_term_id_words=0
                for batch in pf.iter_batches(batch_size=50000,columns=["term_id","lang","term","group_tag"]):
                    d=batch.to_pydict()
                    for term_id,lang,term,group_tag in zip(d["term_id"],d["lang"],d["term"],d["group_tag"]):
                        if group_tag is not None: all_group_tags.add(str(group_tag))
                        word=norm(term)
                        if norm(lang)=="english" and term_id is not None:
                            tid=str(term_id)
                            all_english_ids.add(tid)
                            all_english_id_to_terms.setdefault(tid,set()).add(word)
                            exact_ids_by_form.setdefault(str(term),set()).add(tid)
                            if word in target:
                                term_ids_by_target.setdefault(word,set()).add(tid)
                                target_surface_forms.setdefault(word,set()).add(str(term))
                duplicate_term_id_words=sum(len(v)>1 for v in term_ids_by_target.values())
                target_terms_with_multiple_surface_forms=sum(len(v)>1 for v in target_surface_forms.values())
                target_terms_multiple_ids_same_surface_form=sum(
                    len(term_ids_by_target.get(word,set()))>1 and len(forms)==1
                    for word,forms in target_surface_forms.items())
                checked_edges=matched_edges=exact_matches=normalized_variant_matches=0
                mismatched_edges=missing_target_ids=ids_pointing_elsewhere=ids_absent_from_english=0
                checked_parent_refs=resolved_parent_refs=missing_parent_refs=parent_pos_null=0
                target_group_roots=0
                graph_review_items=[]
                row_no=0
                source_columns=["term_id","lang","term","reltype","related_term_id","related_lang",
                                "related_term","position","group_tag","parent_tag","parent_position"]
                for batch in pf.iter_batches(batch_size=50000,columns=source_columns):
                    d=batch.to_pydict()
                    for i,(lang,term,reltype,related_lang,related_term,related_id,parent_tag,parent_pos,group_tag) in enumerate(zip(
                        d["lang"],d["term"],d["reltype"],d["related_lang"],d["related_term"],
                        d["related_term_id"],d["parent_tag"],d["parent_position"],d["group_tag"])):
                        row_no+=1
                        if norm(lang)!="english" or norm(term) not in target: continue
                        if related_term is None and group_tag is not None:
                            target_group_roots+=1
                        if parent_tag is not None:
                            checked_parent_refs+=1
                            if str(parent_tag) in all_group_tags: resolved_parent_refs+=1
                            else: missing_parent_refs+=1
                            if parent_pos is None: parent_pos_null+=1
                        if norm(related_lang)=="english" and norm(related_term) in target:
                            checked_edges+=1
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
                                if related_norm in id_terms:
                                    pass
                                elif id_terms:
                                    ids_pointing_elsewhere+=1
                                else:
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
                report["graph_integrity"]={
                    "unique_target_english_terms_with_term_id":len(term_ids_by_target),
                    "target_terms_with_multiple_term_ids":duplicate_term_id_words,
                    "target_terms_with_multiple_surface_forms_after_normalization":target_terms_with_multiple_surface_forms,
                    "target_terms_with_multiple_ids_but_one_surface_form":target_terms_multiple_ids_same_surface_form,
                    "target_english_edges_to_boku_words_checked":checked_edges,
                    "related_term_id_matches":matched_edges,
                    "related_term_id_exact_form_matches":exact_matches,
                    "related_term_id_normalized_variant_matches":normalized_variant_matches,
                    "related_term_id_mismatches":mismatched_edges,
                    "related_boku_terms_without_subject_term_id":missing_target_ids,
                    "mismatched_ids_resolving_to_other_english_terms":ids_pointing_elsewhere,
                    "mismatched_ids_absent_from_english_subject_index":ids_absent_from_english,
                    "distinct_group_tags_in_entire_dataset":len(all_group_tags),
                    "target_group_roots_with_null_related_term":target_group_roots,
                    "target_parent_tag_references_checked":checked_parent_refs,
                    "target_parent_tag_references_resolved":resolved_parent_refs,
                    "target_parent_tag_references_missing":missing_parent_refs,
                    "target_parent_refs_with_null_parent_position":parent_pos_null,
                    "review_queue_items":len(graph_review_items)
                }
                report["graph_integrity_review_queue"]={
                    "source_file":"upstream:etymology-db.parquet",
                    "items":graph_review_items
                }
except Exception as exc:
    report["download"]={"status":"unavailable_or_failed",
                        "error_type":type(exc).__name__,
                        "error":str(exc)[:500]}
(out/"etymology-db-release-audit.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
(out/"etymology-db-release-audit.md").write_text("# Etymology-DB upstream release audit\n\n"+json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2,ensure_ascii=False))
