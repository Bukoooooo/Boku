#!/usr/bin/env python3
"""Aggregate-only data-quality audit for Linguabase semantic tables."""
from __future__ import annotations
import hashlib, json, os
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
import pyarrow.parquet as pq
from huggingface_hub import hf_hub_download

REPO = "Gwizdo/Boku-Datasets"
REVISION = "7251b0194967b607fb8126efce2d09b7c068e7ca"
TOKEN = os.environ.get("HF_TOKEN")
if not TOKEN:
    raise SystemExit("HF_TOKEN is not configured.")
revision = REVISION
def getfile(path):
    return hf_hub_download(repo_id=REPO, repo_type="dataset", filename=path,
                           revision=revision, token=TOKEN)
def norm(value):
    return " ".join(str(value or "").strip().casefold().split())
with open("vocabulary.json", encoding="utf-8") as h:
    vocab = json.load(h)
with open("word-families.json", encoding="utf-8") as h:
    families = json.load(h)
TARGET = {norm(row[0]) for row in vocab if isinstance(row, list) and row and norm(row[0])}
TARGET |= {norm(w) for g in families.get("groups", [])
           for w in g.get("words", []) if norm(w)}
def scan(path, columns, batch_size=2000):
    pf = pq.ParquetFile(getfile(path))
    metrics = {"rows_in_file": pf.metadata.num_rows,
               "row_groups": pf.metadata.num_row_groups,
               "target_rows": 0}
    for batch in pf.iter_batches(batch_size=batch_size, columns=columns):
        yield batch.to_pydict(), metrics
def target_list_audit(path, key_col, list_col, *, rated=False, axis_col=None):
    counts = Counter()
    unique_edges = set()
    unique_words = set()
    seen_keys = {}
    for data, metrics in scan(path, [key_col, list_col] + ([axis_col] if axis_col else [])):
        for i, key in enumerate(data[key_col]):
            word = norm(key)
            if word not in TARGET:
                continue
            metrics["target_rows"] += 1
            unique_words.add(word)
            values = data[list_col][i] or []
            key = (word, norm(data[axis_col][i]) if axis_col else "")
            signature = hashlib.sha256(json.dumps(values, ensure_ascii=False).encode()).hexdigest()
            if key in seen_keys:
                counts["duplicate_key_rows"] += 1
                if seen_keys[key] != signature:
                    counts["conflicting_duplicate_key_rows"] += 1
            else:
                seen_keys[key] = signature
            counts["target_list_rows"] += 1
            counts["items"] += len(values)
            local = set()
            for rank, raw in enumerate(values, 1):
                token = str(raw or "").strip()
                if not token:
                    counts["empty_items"] += 1
                    continue
                term, rating = token, None
                if rated:
                    if ":" not in token:
                        counts["malformed_rating_tokens"] += 1
                        continue
                    term, raw_rating = token.rsplit(":", 1)
                    try:
                        rating = int(raw_rating)
                    except ValueError:
                        counts["malformed_rating_tokens"] += 1
                        continue
                    if not term.strip() or not 1 <= rating <= 7:
                        counts["malformed_rating_tokens"] += 1
                        continue
                    counts[f"rating_{rating}"] += 1
                    counts["valid_rated_items"] += 1
                term_key = norm(term)
                if not term_key:
                    counts["empty_terms"] += 1
                    continue
                if term_key == word:
                    counts["self_items"] += 1
                if term_key in TARGET:
                    counts["items_linking_to_target"] += 1
                edge = (word, norm(data[axis_col][i]) if axis_col else "", term_key)
                if edge in local:
                    counts["duplicate_items_within_row"] += 1
                local.add(edge)
                unique_edges.add(edge)
                if not rated:
                    if rank == 1: counts["rank_1_items"] += 1
                    if rank <= 5: counts["top_5_items"] += 1
                    if rank <= 10: counts["top_10_items"] += 1
            counts["unique_target_edges"] = len(unique_edges)
    counts["unique_target_words"] = len(unique_words)
    counts["unique_target_keys"] = len(seen_keys)
    return {"file": path, "rows_in_file": metrics["rows_in_file"],
            "row_groups": metrics["row_groups"], "target_rows": metrics["target_rows"],
            "metrics": dict(sorted(counts.items()))}
def scan_senses():
    path = "Linguabase/senses/senses.core.parquet"
    labels, metrics, signatures = {}, None, {}
    duplicate_rows = conflicting_rows = 0
    for data, m in scan(path, ["word", "sense_labels"], batch_size=5000):
        metrics = m
        for word, values in zip(data["word"], data["sense_labels"]):
            key = norm(word)
            if key in TARGET:
                row_labels = {norm(x) for x in (values or []) if norm(x)}
                signature = hashlib.sha256(json.dumps(sorted(row_labels)).encode()).hexdigest()
                if key in labels:
                    duplicate_rows += 1
                    if signatures[key] != signature:
                        conflicting_rows += 1
                else:
                    signatures[key] = signature
                labels.setdefault(key, set()).update(row_labels)
                metrics["target_rows"] += 1
    return labels, {"file":path,"rows_in_file":metrics["rows_in_file"],
                    "row_groups":metrics["row_groups"],"target_rows":metrics["target_rows"],
                    "target_words_with_senses":len(labels),
                    "target_words_with_multiple_senses":sum(len(v)>1 for v in labels.values()),
                    "sense_labels_for_targets":sum(len(v) for v in labels.values()),
                    "duplicate_word_rows":duplicate_rows,
                    "conflicting_duplicate_word_rows":conflicting_rows}
def scan_sense_associations(labels):
    path = "Linguabase/sense_associations/sense_associations.core.parquet"
    counts, metrics = Counter(), None
    unique_edges = set()
    seen_keys = {}
    unique_words = set()
    for data, m in scan(path, ["word","sense","associates"], batch_size=1000):
        metrics = m
        for word, sense, associates in zip(data["word"], data["sense"], data["associates"]):
            key = norm(word)
            if key not in TARGET:
                continue
            metrics["target_rows"] += 1
            counts["target_sense_rows"] += 1
            unique_words.add(key)
            row_key = (key, norm(sense))
            row_signature = hashlib.sha256(json.dumps(associates or [], ensure_ascii=False).encode()).hexdigest()
            if row_key in seen_keys:
                counts["duplicate_word_sense_rows"] += 1
                if seen_keys[row_key] != row_signature:
                    counts["conflicting_duplicate_word_sense_rows"] += 1
            else:
                seen_keys[row_key] = row_signature
            labelset = labels.get(key, set())
            if norm(sense) in labelset:
                counts["sense_label_matches"] += 1
            elif not labelset:
                counts["missing_sense_inventory_for_word"] += 1
            else:
                counts["sense_label_unmatched"] += 1
            vals = associates or []
            counts["associate_items"] += len(vals)
            local = set()
            for associate in vals:
                a = norm(associate)
                if not a: continue
                if a in TARGET: counts["associates_linking_to_target"] += 1
                if (key,norm(sense),a) in local:
                    counts["duplicate_associates_within_row"] += 1
                local.add((key,norm(sense),a))
                unique_edges.add((key,norm(sense),a))
            counts["unique_target_sense_edges"] = len(unique_edges)
    counts["unique_target_headwords"] = len(unique_words)
    counts["unique_target_word_sense_keys"] = len(seen_keys)
    return {"file":path,"rows_in_file":metrics["rows_in_file"],
            "row_groups":metrics["row_groups"],"target_rows":metrics["target_rows"],
            "metrics":dict(sorted(counts.items()))}
def scan_topics():
    path = "Linguabase/topics/topics.full.parquet"
    counts, verdicts, ratings = Counter(), Counter(), Counter()
    seen = set()
    for data, metrics in scan(path, ["headword","sense","members","verdict","quality_score","content_rating"], batch_size=5000):
        for head,sense,members,verdict,quality,rating in zip(
                data["headword"],data["sense"],data["members"],data["verdict"],
                data["quality_score"],data["content_rating"]):
            h = norm(head); ms = members or []
            target_members = sum(norm(x) in TARGET for x in ms if x)
            if h not in TARGET and not target_members:
                continue
            counts["topic_rows_relevant_to_target"] += 1
            if h in TARGET:
                counts["target_headword_rows"] += 1
                key=(h,norm(sense))
                if key in seen: counts["duplicate_headword_sense_keys"] += 1
                seen.add(key)
                counts["target_headword_member_items"] += len(ms)
                counts["target_headword_members_in_boku_scope"] += sum(norm(x) in TARGET for x in ms if x)
                if quality is not None:
                    counts["quality_score_present"] += 1
            counts["target_member_occurrences"] += target_members
            if verdict is not None: verdicts[str(verdict)] += 1
            if rating is not None: ratings[str(rating)] += 1
    counts["unique_headword_sense_keys"] = len(seen)
    return {"file":path,"rows_in_file":metrics["rows_in_file"],
            "row_groups":metrics["row_groups"],"metrics":dict(sorted(counts.items())),
            "verdict_distribution":dict(sorted(verdicts.items())),
            "content_rating_distribution":dict(sorted(ratings.items())),
            "content_ratings_not_listed_in_readme":sorted(set(ratings)-{"G","PG","PG-13","R","X","NR"})}
def scan_safety_labels():
    path="Linguabase/scores_labels/scores_labels.core.parquet"
    present=set(); kid=Counter(); sensitivity=Counter(); ratings=Counter()
    seen={}; duplicate_rows=conflicting_rows=0
    metrics=None
    for data,m in scan(path,["word","kid_appropriate","sensitivity","content_rating"],batch_size=5000):
        metrics=m
        for word,k,s,r in zip(data["word"],data["kid_appropriate"],data["sensitivity"],data["content_rating"]):
            key=norm(word)
            if key not in TARGET: continue
            present.add(key); metrics["target_rows"] += 1
            signature=hashlib.sha256(json.dumps([k,s,r],ensure_ascii=False).encode()).hexdigest()
            if key in seen:
                duplicate_rows += 1
                if seen[key] != signature: conflicting_rows += 1
            else: seen[key]=signature
            if k is not None: kid[str(k)] += 1
            if s is not None: sensitivity[str(s)] += 1
            if r is not None: ratings[str(r)] += 1
    return {"file":path,"rows_in_file":metrics["rows_in_file"],
            "row_groups":metrics["row_groups"],"target_rows":metrics["target_rows"],
            "unique_target_words_with_labels":len(present),
            "duplicate_word_rows":duplicate_rows,
            "conflicting_duplicate_word_rows":conflicting_rows,
            "kid_appropriate_distribution":dict(sorted(kid.items())),
            "sensitivity_distribution":dict(sorted(sensitivity.items())),
            "content_rating_distribution":dict(sorted(ratings.items()))}
reports = {
    "antonyms":target_list_audit("Linguabase/antonyms/antonyms.core.parquet","word","opposites",rated=True,axis_col="axis"),
    "associations":target_list_audit("Linguabase/associations/associations.core.parquet","word","associates"),
}
labels, senses_report = scan_senses()
reports["senses"] = senses_report
reports["sense_associations"] = scan_sense_associations(labels)
reports["topics"] = scan_topics()
reports["safety_labels"] = scan_safety_labels()
report={"generated_at_utc":datetime.now(timezone.utc).isoformat(),
        "source_revision":revision,"scope":"Boku vocabulary plus curated-family words",
        "target_word_count":len(TARGET),"raw_lexical_records_exported":False,
        "reports":reports,
        "notes":["Only aggregate counts and distributions are written; no word forms, sense labels, topic names or raw records are exported.",
                 "Core tiers are used for word-keyed tables; topics is single-tier.",
                 "Model-estimated ratings, ranks, sense labels and quality signals are not objective confidence values."]}
out=Path("linguabase-semantic-data-audit");out.mkdir(exist_ok=True)
(out/"linguabase-semantic-data-audit.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
md=["# Linguabase semantic data audit","",f"- Source revision: {revision}",
    f"- Target words: {len(TARGET):,}","- Scope: Boku vocabulary plus curated-family words",
    "- Aggregate-only: no lexical forms or raw records exported.",""]
for name,result in reports.items():
    md += [f"## {name.replace('_',' ').title()}","", "JSON summary",
           json.dumps(result,indent=2,ensure_ascii=False),""] 
(out/"linguabase-semantic-data-audit.md").write_text("\n".join(md),encoding="utf-8")
print(json.dumps({"source_revision":revision,"target_word_count":len(TARGET),
                  "reports_written":list(reports),"raw_lexical_records_exported":False},indent=2))
