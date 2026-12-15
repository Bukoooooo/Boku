#!/usr/bin/env python3
"""Normalize Etymology-DB rows touching Boku English targets, aggregate-only by default."""
from __future__ import annotations
import argparse, hashlib, json, tempfile
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
try:
    from research.datasets.safe_output_path import ensure_distinct_output_path
except ModuleNotFoundError:
    from safe_output_path import ensure_distinct_output_path

import pyarrow.parquet as pq
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from jsonschema import Draft202012Validator
try:
    from research.datasets.audit_relation_pair_hashes import pair_record
except ModuleNotFoundError:
    from audit_relation_pair_hashes import pair_record

try:
    from research.datasets.source_snapshot_identity import load_snapshot_digest_index, TRANSFORMATION_ID
except ModuleNotFoundError:
    from source_snapshot_identity import load_snapshot_digest_index, TRANSFORMATION_ID

UPSTREAM_REPOSITORY = "https://github.com/droher/etymology-db"
UPSTREAM_COMMIT = "35bf42b83b5911e7778e3ed0d0837dc9d12537f9"
UPSTREAM_DATE = "2023-12-05"
DOWNLOAD_URL = "https://1drv.ms/u/s!AtpEocFNRNBWhhP6w5D9XfdtPH9I?e=jWRwnI&download=1"
EXPECTED_SHA256 = "8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1"
EXPECTED_BYTES = 140335454
LICENCE = "CC-BY-SA-3.0"
ATTRIBUTION = "Etymology-DB project; Wiktionary-derived data"
LINEAGE = "wiktionary-etymology"
SOURCE_FILE = "upstream:etymology-db.parquet"
SOURCE_SNAPSHOT_SHA256 = load_snapshot_digest_index()["etymology_db"]
COLUMNS = ["term_id","lang","term","reltype","related_term_id","related_lang",
           "related_term","position","group_tag","parent_tag","parent_position"]
SYMMETRIC = {"cognate_of","doublet_with","etymologically_related_to"}
STRUCTURAL = {"group_affix_root","group_derived_root","group_related_root"}
OUT = Path("etymology-db-normalization")
OUT.mkdir(exist_ok=True)

def norm(value):
    return " ".join(str(value or "").strip().casefold().split())

def sha256_text(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def direction(reltype):
    if reltype in SYMMETRIC:
        return "symmetric"
    if reltype in STRUCTURAL:
        return "none"
    return "subject_to_object"

def read_targets():
    with open("vocabulary.json", encoding="utf-8") as h:
        vocab = json.load(h)
    with open("word-families.json", encoding="utf-8") as h:
        families = json.load(h)
    words = {norm(x[0]) for x in vocab if isinstance(x,list) and x and norm(x[0])}
    words |= {norm(w) for g in families.get("groups",[])
              for w in g.get("words",[]) if norm(w)}
    return words

def download_verified():
    with tempfile.NamedTemporaryFile(prefix="etymology-db-", suffix=".parquet", delete=False) as tmp:
        digest = hashlib.sha256()
        size = 0
        # The upstream OneDrive share intermittently returns 503. Retry only
        # transient GET failures; checksum and byte-count validation below remain
        # mandatory, so a retry can never weaken source pinning.
        retry = Retry(
            total=6, connect=6, read=6, status=6, backoff_factor=2,
            status_forcelist=(429, 500, 502, 503, 504),
            allowed_methods=frozenset({"GET"}),
            respect_retry_after_header=True,
        )
        session = requests.Session()
        session.mount("https://", HTTPAdapter(max_retries=retry))
        with session.get(DOWNLOAD_URL, stream=True, allow_redirects=True,
                         timeout=(30,180),
                         headers={"User-Agent":"Mozilla/5.0 BokuDatasetResearch/1.0"}) as response:
            response.raise_for_status()
            for chunk in response.iter_content(chunk_size=1024*1024):
                if chunk:
                    tmp.write(chunk)
                    digest.update(chunk)
                    size += len(chunk)
        tmp.flush()
        if size != EXPECTED_BYTES:
            raise RuntimeError(f"Unexpected Etymology-DB size: {size} bytes.")
        actual = digest.hexdigest()
        if actual != EXPECTED_SHA256:
            raise RuntimeError(f"Etymology-DB SHA-256 mismatch: {actual}")
        tmp.seek(0)
        if tmp.read(4) != b"PAR1":
            raise RuntimeError("Verified download is not a Parquet file.")
        tmp.flush()
        return tmp.name, actual, size

def lexeme(form, language):
    return {"form":str(form), "normalized_form":norm(form),
            "language":str(language or "unknown"), "source_pos":[], "boku_pos":[]}

def build_assertion(row, row_no, row_hash, target_words, related_id_status):
    term_id, lang, term, reltype, related_id, related_lang, related_term, position, group_tag, parent_tag, parent_position = row
    is_structural = reltype in STRUCTURAL and not str(related_term or "").strip() and group_tag is not None
    subject = lexeme(term, lang)
    obj = None if is_structural or not str(related_term or "").strip() else lexeme(related_term, related_lang)
    relation = {"relation_type":str(reltype or "unknown"), "direction":direction(str(reltype or ""))}
    etymology = {
        "etymology_note":"Wiktionary-parsed Etymology-DB relationship. Upstream states individual rows have not been validated; preserve source labels and hierarchy."
    }
    source_fields = {
        "term_id":None if term_id is None else str(term_id),
        "lang":lang, "term":term, "reltype":reltype,
        "related_term_id":None if related_id is None else str(related_id),
        "related_lang":related_lang, "related_term":related_term,
        "position":position, "group_tag":group_tag,
        "parent_tag":parent_tag, "parent_position":parent_position
    }
    warnings = ["Upstream README states that individual parsed relationship rows are not validated."]
    status = "candidate"
    review_reason = "Unreviewed upstream etymology candidate; not approved for learner-facing use."
    checks = ["source_row_parsed","provenance_attached"]
    if is_structural:
        warnings.append("Structural etymology group node; not an ordinary lexical edge.")
    if related_id_status == "missing_related_term":
        status = "insufficient_evidence"
        review_reason = "Source relation has an empty related_term and no structural group node."
        warnings.append(review_reason)
    elif related_id_status == "conflict":
        status = "conflict"
        review_reason = "Related Boku English endpoint has an absent or inconsistent related_term_id."
        warnings.append(review_reason)
    elif related_id_status == "insufficient_evidence":
        status = "insufficient_evidence"
        review_reason = "Related Boku English endpoint has no matching English subject term record."
        warnings.append(review_reason)
    elif related_id_status in {"exact_match","normalized_variant_match"}:
        checks.append("related_endpoint_id_resolved")
    identity = "|".join([UPSTREAM_COMMIT, str(row_no), str(reltype), norm(term), norm(related_term)])
    assertion = {
        "schema_version":"1.1.0",
        "assertion_id":sha256_text(identity)[:32],
        "assertion_kind":"etymology",
        "source":{
            "dataset_id":"etymology_db",
            "dataset_version":UPSTREAM_COMMIT,
            "source_file":SOURCE_FILE,
            "source_record_locator":f"row:{row_no}",
            "source_record_hash":row_hash,
            "source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,
            "licence_id":LICENCE,
            "attribution_id":ATTRIBUTION,
            "lineage_group":LINEAGE,
            "source_url":UPSTREAM_REPOSITORY
        },
        "subject":subject,
        "relation":relation,
        "etymology":etymology,
        "evidence":{
            "source_fields":source_fields,
            "source_relation_label":str(reltype or ""),
            "independent_source_count":1,
            "lineage_warning":"Wiktionary-derived source; individual relationship rows are not validated upstream."
        },
        "validation":{
            "status":status,"checks":checks,"warnings":warnings,
            "review_reason":review_reason
        }
    }
    if obj is not None:
        assertion["object"] = obj
    return assertion, is_structural

def self_test(schema):
    assert direction("cognate_of") == "symmetric"
    assert direction("doublet_with") == "symmetric"
    assert direction("derived_from") == "subject_to_object"
    assert direction("group_derived_root") == "none"
    row = ["id1","English","word","derived_from","id2","Latin","verbum",1,None,None,None]
    a, structural = build_assertion(row,1,"a"*64,{"word"},"exact_match")
    assert not structural and a["object"]["language"] == "Latin"
    assert a["relation"]["direction"] == "subject_to_object"
    g = ["id1","English","word","group_derived_root",None,None,None,1,"g1",None,None]
    a, structural = build_assertion(g,2,"b"*64,{"word"},None)
    assert structural and "object" not in a and a["relation"]["direction"] == "none"
    validator = Draft202012Validator(schema)
    validator.validate(a)
    validator.validate(build_assertion(row,1,"a"*64,{"word"},"conflict")[0])
    empty = ["id1","English","word","derived_from",None,None,"",1,None,None,None]
    empty_assertion, empty_structural = build_assertion(empty,3,"c"*64,{"word"},"missing_related_term")
    assert not empty_structural and "object" not in empty_assertion
    assert empty_assertion["validation"]["status"] == "insufficient_evidence"
    validator.validate(empty_assertion)
    return {"direction_rules":True,"structural_group_rule":True,"language_preservation":True,
            "empty_endpoint_review_rule":True,"schema_fixtures_valid":True}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--schema", default="schemas/dataset-assertion.schema.json")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--jsonl", help="Optional candidate assertion JSONL output; do not commit raw lexical assertions.")
    args = ap.parse_args()
    if args.jsonl:
        protected = [
            args.schema, "vocabulary.json", "word-families.json",
            OUT / "candidate-form-hashes.json", OUT / "relation-pair-hashes.json",
            OUT / "normalization-preview.json", OUT / "normalization-review-queue.json",
            OUT / "normalization-preview.md",
        ]
        try:
            args.jsonl = str(ensure_distinct_output_path(args.jsonl, protected))
        except ValueError as error:
            ap.error(str(error))
    schema = json.loads(Path(args.schema).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema)
    if args.self_test:
        print(json.dumps(self_test(schema), indent=2))
        return
    targets = read_targets()
    path, file_hash, byte_count = download_verified()
    pf = pq.ParquetFile(path)
    if set(COLUMNS) - set(pf.schema_arrow.names):
        raise RuntimeError("Etymology-DB Parquet schema does not match the audited 11-column contract.")

    # First pass: build English term-ID indexes and the set of structural group tags.
    target_ids = {}
    exact_ids = {}
    all_english_ids = {}
    group_tags = set()
    for batch in pf.iter_batches(batch_size=50000, columns=COLUMNS):
        d = batch.to_pydict()
        for term_id, lang, term, group_tag in zip(d["term_id"],d["lang"],d["term"],d["group_tag"]):
            if group_tag is not None:
                group_tags.add(str(group_tag))
            if norm(lang) == "english" and term_id is not None:
                tid = str(term_id)
                form = str(term or "")
                all_english_ids.setdefault(tid,set()).add(norm(form))
                exact_ids.setdefault(form,set()).add(tid)
                if norm(form) in targets:
                    target_ids.setdefault(norm(form),set()).add(tid)

    counts = Counter()
    relation_counts = Counter()
    candidate_form_hashes = set()
    candidate_form_hashes_by_side = {"subject":set(),"related":set()}
    candidate_form_hashes_by_relation = {}
    candidate_single_token_hashes = set()
    candidate_multiword_hashes = set()
    relation_pair_hashes = set()
    endpoint_pair_hashes = set()
    unordered_endpoint_pair_hashes = set()
    relation_pair_hashes_by_status = defaultdict(set)
    endpoint_pair_hashes_by_status = defaultdict(set)
    unordered_endpoint_pair_hashes_by_status = defaultdict(set)
    relation_pair_counts_by_validation_status = Counter()
    review = []
    failures = []
    jsonl = open(args.jsonl,"w",encoding="utf-8") if args.jsonl else None
    row_no = 0
    for batch in pf.iter_batches(batch_size=50000, columns=COLUMNS):
        d = batch.to_pydict()
        for values in zip(*(d[c] for c in COLUMNS)):
            row_no += 1
            record = dict(zip(COLUMNS,values))
            lang, term = record["lang"], record["term"]
            related_lang, related_term = record["related_lang"], record["related_term"]
            subject_target = norm(lang) == "english" and norm(term) in targets
            related_target = norm(related_lang) == "english" and norm(related_term) in targets
            if not subject_target and not related_target:
                continue
            is_structural = (record["reltype"] in STRUCTURAL and not str(related_term or "").strip()
                             and record["group_tag"] is not None and subject_target)
            related_status = None
            if related_target and not str(term or "").strip():
                counts["missing_subject_form_rows"] += 1
                row_hash = sha256_text(json.dumps(record,ensure_ascii=False,default=str,sort_keys=True))
                review.append({"source_file":SOURCE_FILE,"source_record_locator":f"row:{row_no}",
                    "source_record_hash":row_hash,"source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,"reason":"Boku English related endpoint has no source subject form.",
                    "status":"needs_review"})
                continue
            if subject_target and not str(related_term or "").strip() and not is_structural:
                related_status = "missing_related_term"
            if related_target:
                related_norm = norm(related_term)
                related_id = str(record["related_term_id"])
                exact = exact_ids.get(str(related_term),set())
                normalized = target_ids.get(related_norm,set())
                if related_id in exact:
                    related_status = "exact_match"
                elif related_id in normalized:
                    related_status = "normalized_variant_match"
                elif not normalized:
                    related_status = "insufficient_evidence"
                else:
                    related_status = "conflict"
            row_hash = sha256_text(json.dumps(record,ensure_ascii=False,default=str,sort_keys=True))
            assertion, structural = build_assertion(values,row_no,row_hash,targets,related_status)
            errors = list(validator.iter_errors(assertion))
            if errors:
                failures.append({"row":row_no,"path":list(errors[0].path),"validator":errors[0].validator,
                    "schema_path":list(errors[0].absolute_schema_path)})
                counts["schema_validation_failures"] += 1
                continue
            counts["candidate_assertions"] += 1
            relation_type=str(record["reltype"] or "unknown")
            pair = pair_record(assertion)
            if pair is not None and norm(assertion["subject"].get("language","")) == "english" and norm(assertion.get("object",{}).get("language","")) == "english":
                relation_pair_hashes.add(pair["pair_hash"])
                endpoint_pair_hashes.add(pair["pair_only_hash"])
                unordered_endpoint_pair_hashes.add(pair["unordered_pair_hash"])
                validation_status = assertion["validation"]["status"]
                relation_pair_hashes_by_status[validation_status].add(pair["pair_hash"])
                endpoint_pair_hashes_by_status[validation_status].add(pair["pair_only_hash"])
                unordered_endpoint_pair_hashes_by_status[validation_status].add(pair["unordered_pair_hash"])
                relation_pair_counts_by_validation_status[validation_status] += 1
            relation_counts[relation_type] += 1
            if not structural:
                for side,form,language in (
                    ("subject",record["term"],record["lang"]),
                    ("related",record["related_term"],record["related_lang"])
                ):
                    normalized=norm(form)
                    if norm(language)=="english" and normalized and normalized not in targets:
                        form_hash=sha256_text(normalized)
                        candidate_form_hashes.add(form_hash)
                        candidate_form_hashes_by_side[side].add(form_hash)
                        candidate_form_hashes_by_relation.setdefault(side+":"+relation_type,set()).add(form_hash)
                        if len(normalized.split())>1:
                            candidate_multiword_hashes.add(form_hash)
                        else:
                            candidate_single_token_hashes.add(form_hash)
            if subject_target and related_target:
                counts["both_endpoints_in_boku_scope"] += 1
            elif subject_target:
                counts["subject_endpoint_only"] += 1
            else:
                counts["related_endpoint_only"] += 1
            if structural:
                counts["structural_group_nodes"] += 1
            if related_status == "exact_match":
                counts["related_id_exact_matches"] += 1
            elif related_status == "normalized_variant_match":
                counts["related_id_normalized_variant_matches"] += 1
            elif related_status in {"conflict","insufficient_evidence","missing_related_term"}:
                counts["endpoint_review_items"] += 1
                review.append({
                    "source_file":SOURCE_FILE,"source_record_locator":f"row:{row_no}",
                    "source_record_hash":row_hash,"source_snapshot_sha256":SOURCE_SNAPSHOT_SHA256,"transformation_id":TRANSFORMATION_ID,"reason":assertion["validation"]["review_reason"],
                    "status":"needs_review"
                })
            if jsonl:
                jsonl.write(json.dumps(assertion,ensure_ascii=False)+"\n")
    if jsonl:
        jsonl.close()
    if failures:
        raise RuntimeError(f"{len(failures)} assertion schema failures; first: {failures[0]}")
    report = {
        "generated_at_utc":datetime.now(timezone.utc).isoformat(),
        "source":{
            "repository":UPSTREAM_REPOSITORY,"commit":UPSTREAM_COMMIT,
            "generated_date":UPSTREAM_DATE,"file_sha256":file_hash,
            "file_bytes":byte_count,"file_rows":pf.metadata.num_rows,
            "licence":LICENCE,"lineage_group":LINEAGE
        },
        "scope":"Rows where either source endpoint is an English Boku vocabulary or curated-family target; non-English subject languages are retained when the related endpoint is a Boku English word.",
        "target_word_count":len(targets),
        "english_target_words_with_source_term_ids":len(target_ids),
        "candidate_assertions":counts["candidate_assertions"],
        "counts":dict(sorted(counts.items())),
        "relation_type_counts":dict(sorted(relation_counts.items())),
        "candidate_endpoint_form_counts":{
            "unique_non_target_english_forms_union":len(candidate_form_hashes),
            "unique_non_target_english_subject_forms":len(candidate_form_hashes_by_side["subject"]),
            "unique_non_target_english_related_forms":len(candidate_form_hashes_by_side["related"]),
            "single_token_non_target_english_forms":len(candidate_single_token_hashes),
            "multiword_non_target_english_forms":len(candidate_multiword_hashes),
            "unique_non_target_english_forms_by_endpoint_and_relation":{
                key:len(values) for key,values in sorted(candidate_form_hashes_by_relation.items())
            },
            "interpretation":"Unique normalized English endpoint forms outside the Boku target set, counted by source endpoint and relation type. Hash counts only; no forms exported. These are unreviewed candidates, not approved dictionary headwords."
        },
        "review_queue_items":len(review),
        "schema_validation_failures":len(failures),
        "jsonl_written":bool(args.jsonl),
        "automatic_approval":False,
        "notes":[
            "Source relation labels and language labels are preserved verbatim.",
            "Only cognate_of, doublet_with and etymologically_related_to are treated as symmetric; other non-structural labels preserve source subject-to-object direction.",
            "group_* rows with null related_term are structural nodes, not ordinary lexical edges.",
            "Rows with unresolved related_term_id remain conflict or insufficient_evidence candidates and are listed in a locator/hash-only review queue.",
            "No assertion is automatically approved and no production data is modified."
        ]
    }
    (OUT/"candidate-form-hashes.json").write_text(json.dumps({
        "source_commit":UPSTREAM_COMMIT,
        "source_file_sha256":file_hash,
        "hash_algorithm":"sha256(normalized_form)",
        "unique_non_target_english_forms_union":sorted(candidate_form_hashes),
        "unique_non_target_english_forms_by_endpoint":{
            key:sorted(values) for key,values in sorted(candidate_form_hashes_by_side.items())
        },
        "unique_non_target_english_forms_by_endpoint_and_relation":{
            key:sorted(values) for key,values in sorted(candidate_form_hashes_by_relation.items())
        },
        "single_token_non_target_english_forms":sorted(candidate_single_token_hashes),
        "multiword_non_target_english_forms":sorted(candidate_multiword_hashes)
    },indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (OUT/"relation-pair-hashes.json").write_text(json.dumps({
        "schema_version":"1.0.0",
        "source_commit":UPSTREAM_COMMIT,
        "source_file_sha256":file_hash,
        "hash_algorithm":"sha256",
        "english_to_english_only":True,
        "unique_typed_relation_pairs":len(relation_pair_hashes),
        "unique_endpoint_pairs":len(endpoint_pair_hashes),
        "typed_pair_hashes":sorted(relation_pair_hashes),
        "endpoint_pair_hashes":sorted(endpoint_pair_hashes),
        "unordered_endpoint_pair_hashes":sorted(unordered_endpoint_pair_hashes),
        "typed_pair_hashes_by_validation_status":{k:sorted(v) for k,v in sorted(relation_pair_hashes_by_status.items())},
        "endpoint_pair_hashes_by_validation_status":{k:sorted(v) for k,v in sorted(endpoint_pair_hashes_by_status.items())},
        "unordered_endpoint_pair_hashes_by_validation_status":{k:sorted(v) for k,v in sorted(unordered_endpoint_pair_hashes_by_status.items())},
        "pair_counts_by_validation_status":dict(sorted(relation_pair_counts_by_validation_status.items())),
        "language_policy":"Only assertions with both endpoints explicitly English are included; language is also included in the fingerprints."
    },indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (OUT/"normalization-preview.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    (OUT/"normalization-review-queue.json").write_text(json.dumps({
        "source_file":SOURCE_FILE,"source_sha256":file_hash,"items":review
    },indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    lines=["# Etymology-DB normalization preview","",
           f"- Upstream commit: {UPSTREAM_COMMIT}",
           f"- Source SHA-256: {file_hash}",
           f"- Boku target words: {len(targets):,}",
           f"- Candidate assertions: {counts['candidate_assertions']:,}",
           f"- Review queue items: {len(review):,}",
           f"- Schema failures: {len(failures):,}","","## Scope counts","","| Metric | Rows |","|---|---:|"]
    for key,value in sorted(counts.items()):
        lines.append(f"| {key} | {value:,} |")
    lines += ["","## Relation types","","| Source relation label | Rows |","|---|---:|"]
    for key,value in sorted(relation_counts.items()):
        lines.append(f"| {key} | {value:,} |")
    lines += ["","No raw source records or lexical forms are written to this aggregate report. All assertions remain candidates."]
    (OUT/"normalization-preview.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2,ensure_ascii=False))

if __name__ == "__main__":
    main()
