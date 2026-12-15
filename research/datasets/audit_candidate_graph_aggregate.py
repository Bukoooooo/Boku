#!/usr/bin/env python3
"""Stream normalized private assertions into a local SQLite graph audit.

The SQLite database and input JSONL may contain lexical forms. They are temporary
runner-local files only. The JSON report contains aggregate counts, source IDs,
license IDs and lineage labels, never words or source payloads.
"""
from __future__ import annotations
import argparse, hashlib, json, sqlite3, tempfile
from collections import Counter
from pathlib import Path
try:
    from research.datasets.build_candidate_graph import edge_identity, provenance_record, canonical
except ModuleNotFoundError:
    from build_candidate_graph import edge_identity, provenance_record, canonical

def sha(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def add_assertions(db, path, counters):
    with Path(path).open(encoding="utf-8") as handle:
        for line_no,line in enumerate(handle,1):
            if not line.strip():
                continue
            assertion=json.loads(line)
            counters["input_assertions"]+=1
            aid=assertion.get("assertion_id")
            if not aid:
                raise ValueError(f"{path} line {line_no}: assertion_id missing.")
            signature=sha(canonical(assertion))
            prior=db.execute("SELECT signature FROM assertion_ids WHERE assertion_id=?",(aid,)).fetchone()
            if prior:
                if prior[0]!=signature:
                    raise ValueError(f"Conflicting payloads share assertion_id {aid}.")
                counters["duplicate_assertions_skipped"]+=1
                continue
            db.execute("INSERT INTO assertion_ids VALUES (?,?)",(aid,signature))
            identity=edge_identity(assertion)
            if identity is None:
                counters["non_edge_or_structural_assertions_skipped"]+=1
                continue
            prov=provenance_record(assertion)
            identity_json=canonical(identity)
            edge_id=sha(identity_json)
            existing=db.execute("SELECT identity_json FROM edges WHERE edge_id=?",(edge_id,)).fetchone()
            if existing and existing[0]!=identity_json:
                raise ValueError("SHA-256 edge ID collision detected.")
            db.execute("INSERT OR IGNORE INTO edges(edge_id,identity_json,assertion_kind,validation_status) VALUES (?,?,?,?)",
                       (edge_id,identity_json,identity["assertion_kind"],identity["validation_status"]))
            db.execute("INSERT OR IGNORE INTO edge_lineages VALUES (?,?)",(edge_id,prov["lineage_group"]))
            db.execute("INSERT OR IGNORE INTO edge_datasets VALUES (?,?)",(edge_id,prov["dataset_id"]))
            db.execute("INSERT OR IGNORE INTO edge_licenses VALUES (?,?)",(edge_id,prov["licence_id"]))
            record_key=(prov["dataset_id"],prov["dataset_version"],prov["source_file"],prov["source_record_locator"])
            prior_hash=db.execute("SELECT source_record_hash FROM source_record_hashes WHERE dataset_id=? AND dataset_version=? AND source_file=? AND source_record_locator=?",record_key).fetchone()
            if prior_hash and prior_hash[0]!=prov["source_record_hash"]:
                raise ValueError(f"Conflicting source_record_hash values for source locator {record_key}.")
            db.execute("INSERT OR IGNORE INTO source_record_hashes VALUES (?,?,?,?,?)",
                       (prov["dataset_id"],prov["dataset_version"],prov["source_file"],prov["source_record_locator"],prov["source_record_hash"]))
            db.execute("INSERT OR IGNORE INTO edge_records VALUES (?,?,?,?,?,?)",
                       (edge_id,prov["dataset_id"],prov["dataset_version"],prov["source_file"],prov["source_record_locator"],prov["source_record_hash"]))
            db.execute("INSERT OR IGNORE INTO edge_payloads VALUES (?,?,?,?,?)",
                       (edge_id,prov["dataset_id"],prov["dataset_version"],prov["source_file"],prov["source_record_hash"]))
            db.execute("INSERT OR IGNORE INTO edge_assertions VALUES (?,?)",(edge_id,aid))
            counters["edge_assertions"]+=1
        db.commit()

def aggregate(db, counters, excluded_sources, excluded_assertion_kinds):
    def grouped(sql):
        return {str(k):int(v) for k,v in db.execute(sql)}
    by_kind=grouped("SELECT assertion_kind,COUNT(*) FROM edges GROUP BY assertion_kind")
    by_status=grouped("SELECT validation_status,COUNT(*) FROM edges GROUP BY validation_status")
    lineage_support=grouped("""SELECT CAST(n AS TEXT),COUNT(*) FROM
        (SELECT edge_id,COUNT(*) AS n FROM edge_lineages GROUP BY edge_id) GROUP BY n""")
    dataset_support=grouped("""SELECT CAST(n AS TEXT),COUNT(*) FROM
        (SELECT edge_id,COUNT(*) AS n FROM edge_datasets GROUP BY edge_id) GROUP BY n""")
    lineage_edges=grouped("SELECT lineage_group,COUNT(*) FROM edge_lineages GROUP BY lineage_group")
    dataset_edges=grouped("SELECT dataset_id,COUNT(*) FROM edge_datasets GROUP BY dataset_id")
    licence_edges=grouped("SELECT licence_id,COUNT(*) FROM edge_licenses GROUP BY licence_id")
    licence_sets=Counter()
    edge_licence_map={}
    for edge_id,licence_id in db.execute("SELECT edge_id,licence_id FROM edge_licenses ORDER BY edge_id,licence_id"):
        edge_licence_map.setdefault(edge_id,[]).append(licence_id)
    for licences in edge_licence_map.values():
        licence_sets[canonical(licences)]+=1
    exact_overlap=grouped("""SELECT d1.dataset_id || '|' || d2.dataset_id,COUNT(*)
        FROM edge_datasets d1 JOIN edge_datasets d2
          ON d1.edge_id=d2.edge_id AND d1.dataset_id<d2.dataset_id
        GROUP BY d1.dataset_id,d2.dataset_id""")
    exact_candidate_overlap=grouped("""SELECT d1.dataset_id || '|' || d2.dataset_id,COUNT(*)
        FROM edge_datasets d1 JOIN edge_datasets d2
          ON d1.edge_id=d2.edge_id AND d1.dataset_id<d2.dataset_id
        JOIN edges e ON e.edge_id=d1.edge_id
        WHERE e.validation_status='candidate'
        GROUP BY d1.dataset_id,d2.dataset_id""")
    multi_lineage=int(db.execute("""SELECT COUNT(*) FROM
        (SELECT l.edge_id,COUNT(*) AS n FROM edge_lineages l
         JOIN edges e ON e.edge_id=l.edge_id
         WHERE e.validation_status='candidate'
         GROUP BY l.edge_id HAVING n>1)""").fetchone()[0])
    multi_dataset=int(db.execute("""SELECT COUNT(*) FROM
        (SELECT edge_id,COUNT(*) AS n FROM edge_datasets GROUP BY edge_id HAVING n>1)""").fetchone()[0])
    repeated_records=int(db.execute("""SELECT
        (SELECT COUNT(*) FROM edge_assertions) -
        (SELECT COUNT(*) FROM edge_records)""").fetchone()[0])
    duplicate_payload_records=int(db.execute("""SELECT
        (SELECT COUNT(*) FROM edge_records) -
        (SELECT COUNT(*) FROM edge_payloads)""").fetchone()[0])
    repeated_payload_assertions=int(db.execute("""SELECT
        (SELECT COUNT(*) FROM edge_assertions) -
        (SELECT COUNT(*) FROM edge_payloads)""").fetchone()[0])
    repeated_edges=int(db.execute("""SELECT COUNT(*) FROM (
        SELECT a.edge_id,
          COUNT(DISTINCT a.assertion_id) AS assertion_count,
          COUNT(DISTINCT r.dataset_id || '|' || r.dataset_version || '|' || r.source_file || '|' || r.source_record_locator) AS record_count
        FROM edge_assertions a JOIN edge_records r ON r.edge_id=a.edge_id
        GROUP BY a.edge_id HAVING assertion_count>record_count
    )""").fetchone()[0])
    duplicate_payload_edges=int(db.execute("""SELECT COUNT(*) FROM (
        SELECT r.edge_id,
          COUNT(DISTINCT r.dataset_id || '|' || r.dataset_version || '|' || r.source_file || '|' || r.source_record_locator) AS record_count,
          COUNT(DISTINCT p.dataset_id || '|' || p.dataset_version || '|' || p.source_file || '|' || p.source_record_hash) AS payload_count
        FROM edge_records r JOIN edge_payloads p ON p.edge_id=r.edge_id
        GROUP BY r.edge_id HAVING record_count>payload_count
    )""").fetchone()[0])
    duplicate_payload_by_dataset={}
    for dataset_id,dataset_version,record_count,payload_count,duplicate_excess,edge_count in db.execute("""
        SELECT dataset_id,dataset_version,SUM(record_count),SUM(payload_count),
               SUM(record_count-payload_count),COUNT(*)
        FROM (
            SELECT dataset_id,dataset_version,edge_id,COUNT(*) AS record_count,
                   COUNT(DISTINCT source_file || '|' || source_record_hash) AS payload_count
            FROM edge_records GROUP BY dataset_id,dataset_version,edge_id
        ) GROUP BY dataset_id,dataset_version ORDER BY dataset_id,dataset_version
    """):
        duplicate_payload_by_dataset[dataset_id+"|"+dataset_version]={
            "source_record_count":int(record_count),
            "distinct_edge_payload_count":int(payload_count),
            "duplicate_payload_record_excess":int(duplicate_excess),
            "edges_with_records":int(edge_count),
        }
    duplicate_payload_by_source_file={}
    for dataset_id,dataset_version,source_file,record_count,payload_count,duplicate_excess,edge_count in db.execute("""
        SELECT dataset_id,dataset_version,source_file,SUM(record_count),SUM(payload_count),
               SUM(record_count-payload_count),COUNT(*)
        FROM (
            SELECT dataset_id,dataset_version,source_file,edge_id,COUNT(*) AS record_count,
                   COUNT(DISTINCT source_record_hash) AS payload_count
            FROM edge_records GROUP BY dataset_id,dataset_version,source_file,edge_id
        ) GROUP BY dataset_id,dataset_version,source_file ORDER BY dataset_id,dataset_version,source_file
    """):
        duplicate_payload_by_source_file[dataset_id+"|"+dataset_version+"|"+source_file]={
            "source_record_count":int(record_count),
            "distinct_payload_count":int(payload_count),
            "duplicate_payload_record_excess":int(duplicate_excess),
            "edges_with_records":int(edge_count),
        }
    duplicate_payload_by_edge_source={}
    for dataset_id,dataset_version,source_file,edge_id,record_count,payload_count in db.execute("""
        SELECT dataset_id,dataset_version,source_file,edge_id,COUNT(*),COUNT(DISTINCT source_record_hash)
        FROM edge_records GROUP BY dataset_id,dataset_version,source_file,edge_id
        HAVING COUNT(*)>COUNT(DISTINCT source_record_hash)
    """):
        key=dataset_id+"|"+dataset_version+"|"+source_file
        item=duplicate_payload_by_edge_source.setdefault(key,{
            "affected_edges":0,"duplicate_payload_record_excess":0
        })
        item["affected_edges"]+=1
        item["duplicate_payload_record_excess"]+=int(record_count-payload_count)
    repeated_payload_group_counts_by_source_file={}
    for dataset_id,dataset_version,source_file,multiplicity,group_count in db.execute("""
        SELECT dataset_id,dataset_version,source_file,multiplicity,COUNT(*)
        FROM (
            SELECT dataset_id,dataset_version,source_file,edge_id,source_record_hash,
                   COUNT(*) AS multiplicity
            FROM edge_records
            GROUP BY dataset_id,dataset_version,source_file,edge_id,source_record_hash
            HAVING COUNT(*)>1
        )
        GROUP BY dataset_id,dataset_version,source_file,multiplicity
        ORDER BY dataset_id,dataset_version,source_file,multiplicity
    """):
        key=dataset_id+"|"+dataset_version+"|"+source_file
        item=repeated_payload_group_counts_by_source_file.setdefault(key,{
            "repeated_payload_groups":0,
            "rows_in_repeated_payload_groups":0,
            "duplicate_payload_record_excess":0,
            "multiplicity_distribution":{}
        })
        multiplicity=int(multiplicity); group_count=int(group_count)
        item["repeated_payload_groups"]+=group_count
        item["rows_in_repeated_payload_groups"]+=multiplicity*group_count
        item["duplicate_payload_record_excess"]+=(multiplicity-1)*group_count
        item["multiplicity_distribution"][str(multiplicity)]=group_count
    total=int(db.execute("SELECT COUNT(*) FROM edges").fetchone()[0])
    return {
        "schema_version":"1.0.0",
        "report_type":"aggregate_only_candidate_graph_audit",
        "hash_algorithm":"sha256",
        "input_assertions":counters["input_assertions"],
        "duplicate_assertions_skipped":counters["duplicate_assertions_skipped"],
        "non_edge_or_structural_assertions_skipped":counters["non_edge_or_structural_assertions_skipped"],
        "edge_assertions":counters["edge_assertions"],
        "unique_edges":total,
        "unique_candidate_edges":by_status.get("candidate",0),
        "unique_accepted_edges":by_status.get("accepted",0),
        "unique_rejected_edges":by_status.get("rejected",0),
        "unique_review_edges":sum(v for k,v in by_status.items() if k not in {"candidate","accepted","rejected"}),
        "edges_by_assertion_kind":dict(sorted(by_kind.items())),
        "edges_by_validation_status":dict(sorted(by_status.items())),
        "edge_count_by_distinct_lineage_group_support":dict(sorted(lineage_support.items(),key=lambda x:int(x[0]))),
        "edge_count_by_source_dataset_support":dict(sorted(dataset_support.items(),key=lambda x:int(x[0]))),
        "candidate_edges_with_multiple_distinct_lineage_groups":multi_lineage,
        "edges_with_multiple_source_datasets":multi_dataset,
        "repeated_source_record_assertion_count":repeated_records,
        "edges_with_repeated_source_record_assertions":repeated_edges,
        "duplicate_source_payload_record_count":duplicate_payload_records,
        "repeated_source_payload_assertion_count":repeated_payload_assertions,
        "edges_with_duplicate_source_payload_records":duplicate_payload_edges,
        "duplicate_payload_records_by_dataset":duplicate_payload_by_dataset,
        "duplicate_payload_records_by_source_file":duplicate_payload_by_source_file,
        "duplicate_payload_records_by_edge_source_file":duplicate_payload_by_edge_source,
        "repeated_payload_group_counts_by_source_file":repeated_payload_group_counts_by_source_file,
        "edges_by_source_lineage":dict(sorted(lineage_edges.items())),
        "edges_by_source_dataset":dict(sorted(dataset_edges.items())),
        "edges_by_source_licence_id":dict(sorted(licence_edges.items())),
        "edge_count_by_licence_set":dict(sorted(licence_sets.items())),
        "cross_source_exact_edge_overlap":dict(sorted(exact_overlap.items())),
        "cross_source_exact_candidate_edge_overlap":dict(sorted(exact_candidate_overlap.items())),
        "excluded_sources":sorted(excluded_sources),
        "excluded_assertion_kinds":sorted(excluded_assertion_kinds),
        "safety":{
            "lexical_forms_exported":False,
            "source_payloads_exported":False,
            "raw_jsonl_uploaded":False,
            "automatic_approval":False,
            "production_import":False,
            "hashes_are_anonymization":False,
        },
        "interpretation":[
            "Exact identity requires assertion kind, source surface and normalized endpoints, language, source POS, Boku POS, available sense IDs, full relation payload, direction and validation status.",
            "Directional edges preserve orientation; symmetric edges canonicalize endpoint metadata together.",
            "Distinct lineage groups are counted separately from dataset IDs and row counts; shared upstream dependencies may still make groups non-independent.",
            "Candidate, accepted, rejected and review statuses remain separate.",
            "Repeated assertions within one source row are counted separately from distinct row locators; identical row payload hashes are reported separately.",
            "Cross-source overlap counts require exact edge identity, including relation label, direction, POS and validation status; no semantic equivalence is inferred.",
            "Dataset and licence support counts are non-exclusive because one exact edge may have provenance from multiple sources or licence identifiers. Licence-set counts retain the complete sorted set per exact edge.",
            "This is an aggregate research audit. It does not approve any edge or determine legal compatibility."
        ]
    }

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input",action="append",required=True,help="Local normalized assertion JSONL; repeat per source file.")
    ap.add_argument("--output",required=True)
    ap.add_argument("--excluded-source",action="append",default=[])
    ap.add_argument("--excluded-assertion-kind",action="append",default=[])
    args=ap.parse_args()
    # The report is aggregate-only, but must never replace a lexical input JSONL.
    output_path=Path(args.output).resolve()
    protected_paths={Path(name).resolve() for name in args.input}
    path_collision=output_path in protected_paths
    if not path_collision and output_path.exists():
        for protected_path in protected_paths:
            if protected_path.exists() and output_path.samefile(protected_path):
                path_collision=True
                break
    if path_collision:
        ap.error("--output must not point to any input JSONL file")
    counters=Counter()
    with tempfile.TemporaryDirectory(prefix="boku-candidate-graph-audit-") as tmp:
        db=sqlite3.connect(str(Path(tmp)/"graph.sqlite3"))
        db.executescript("""
        PRAGMA journal_mode=OFF;
        PRAGMA synchronous=OFF;
        CREATE TABLE assertion_ids(assertion_id TEXT PRIMARY KEY,signature TEXT NOT NULL);
        CREATE TABLE edges(edge_id TEXT PRIMARY KEY,identity_json TEXT NOT NULL,assertion_kind TEXT NOT NULL,validation_status TEXT NOT NULL);
        CREATE TABLE edge_lineages(edge_id TEXT NOT NULL,lineage_group TEXT NOT NULL,PRIMARY KEY(edge_id,lineage_group));
        CREATE TABLE edge_datasets(edge_id TEXT NOT NULL,dataset_id TEXT NOT NULL,PRIMARY KEY(edge_id,dataset_id));
        CREATE TABLE edge_licenses(edge_id TEXT NOT NULL,licence_id TEXT NOT NULL,PRIMARY KEY(edge_id,licence_id));
        CREATE TABLE source_record_hashes(dataset_id TEXT NOT NULL,dataset_version TEXT NOT NULL,source_file TEXT NOT NULL,source_record_locator TEXT NOT NULL,source_record_hash TEXT NOT NULL,PRIMARY KEY(dataset_id,dataset_version,source_file,source_record_locator));
        CREATE TABLE edge_records(edge_id TEXT NOT NULL,dataset_id TEXT NOT NULL,dataset_version TEXT NOT NULL,source_file TEXT NOT NULL,source_record_locator TEXT NOT NULL,source_record_hash TEXT NOT NULL,PRIMARY KEY(edge_id,dataset_id,dataset_version,source_file,source_record_locator));
        CREATE TABLE edge_payloads(edge_id TEXT NOT NULL,dataset_id TEXT NOT NULL,dataset_version TEXT NOT NULL,source_file TEXT NOT NULL,source_record_hash TEXT NOT NULL,PRIMARY KEY(edge_id,dataset_id,dataset_version,source_file,source_record_hash));
        CREATE TABLE edge_assertions(edge_id TEXT NOT NULL,assertion_id TEXT NOT NULL,PRIMARY KEY(edge_id,assertion_id));
        """)
        for path in args.input:
            add_assertions(db,path,counters)
        report=aggregate(db,counters,args.excluded_source,args.excluded_assertion_kind)
        db.close()
    Path(args.output).write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k not in {"interpretation","safety"}},indent=2))

if __name__=="__main__":
    main()
