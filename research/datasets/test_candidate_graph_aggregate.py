import json, tempfile, unittest, subprocess, sys
from pathlib import Path
from research.datasets.audit_candidate_graph_aggregate import aggregate, add_assertions
import sqlite3
from research.datasets.test_candidate_graph import assertion

class CandidateGraphAggregateTests(unittest.TestCase):
    def run_fixture(self, assertions):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/"assertions.jsonl"
            path.write_text("".join(json.dumps(x)+"\n" for x in assertions),encoding="utf-8")
            db=sqlite3.connect(":memory:")
            db.executescript("""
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
            from collections import Counter
            counters=Counter()
            add_assertions(db,path,counters)
            result=aggregate(db,counters,[],["segmentation","lexical_definition"])
            db.close()
            return result

    def test_cli_refuses_output_path_equal_to_input(self):
        record=assertion("aggregate-cli1","source")
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            input_path=root/"normalized.jsonl"
            input_path.write_text(json.dumps(record)+"\n",encoding="utf-8")
            original=input_path.read_bytes()
            result=subprocess.run(
                [sys.executable,"research/datasets/audit_candidate_graph_aggregate.py",
                 "--input",str(input_path),"--output",str(input_path)],
                capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,2)
            self.assertEqual(input_path.read_bytes(),original)

    def test_cli_refuses_output_hard_link_to_input(self):
        record=assertion("aggregate-cli2","source")
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            input_path=root/"normalized.jsonl"
            input_path.write_text(json.dumps(record)+"\n",encoding="utf-8")
            output_path=root/"aggregate.json"
            try:
                output_path.hardlink_to(input_path)
            except (OSError,NotImplementedError):
                self.skipTest("Hard links are unavailable on this filesystem")
            original=input_path.read_bytes()
            result=subprocess.run(
                [sys.executable,"research/datasets/audit_candidate_graph_aggregate.py",
                 "--input",str(input_path),"--output",str(output_path)],
                capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,2)
            self.assertEqual(input_path.read_bytes(),original)
            self.assertEqual(output_path.read_bytes(),original)

    def test_exact_edges_and_distinct_lineage_group_support(self):
        a=assertion("a1","morphynet",lineage="shared")
        b=assertion("b1","unimorph",lineage="shared")
        c=assertion("c1","independent",lineage="independent")
        result=self.run_fixture([a,b,c])
        self.assertEqual(result["unique_candidate_edges"],1)
        self.assertEqual(result["candidate_edges_with_multiple_distinct_lineage_groups"],1)
        self.assertEqual(result["edges_by_source_dataset"]["morphynet"],1)
        self.assertEqual(result["edges_by_source_dataset"]["unimorph"],1)
        self.assertEqual(result["cross_source_exact_candidate_edge_overlap"]["morphynet|unimorph"],1)
        self.assertEqual(result["cross_source_exact_candidate_edge_overlap"]["independent|morphynet"],1)

    def test_source_pos_difference_prevents_cross_source_edge_overlap(self):
        a=assertion("a1","source",lineage="lineage-a")
        b=assertion("b1","other",lineage="lineage-b")
        a["subject"]["source_pos"]=["NN"]
        b["subject"]["source_pos"]=["VB"]
        result=self.run_fixture([a,b])
        self.assertEqual(result["unique_edges"],2)
        self.assertEqual(result["cross_source_exact_edge_overlap"],{})

    def test_mixed_licence_exact_edge_reports_complete_licence_set(self):
        a=assertion("a1","source",lineage="lineage-a")
        b=assertion("b1","other",lineage="lineage-b")
        b["source"]["licence_id"]="CC0-1.0"
        result=self.run_fixture([a,b])
        self.assertEqual(result["unique_candidate_edges"],1)
        self.assertEqual(result["edge_count_by_licence_set"]['["CC-BY-SA-3.0","CC0-1.0"]'],1)
        self.assertEqual(result["edges_by_source_licence_id"],{"CC-BY-SA-3.0":1,"CC0-1.0":1})

    def test_review_status_remains_separate_from_candidate(self):
        a=assertion("a1","source",status="candidate")
        b=assertion("b1","other",status="conflict")
        result=self.run_fixture([a,b])
        self.assertEqual(result["unique_edges"],2)
        self.assertEqual(result["unique_candidate_edges"],1)
        self.assertEqual(result["unique_review_edges"],1)
        self.assertEqual(result["cross_source_exact_edge_overlap"],{})

    def test_repeated_assertions_within_one_source_row_are_counted_separately(self):
        a=assertion("a1","source")
        b=assertion("b1","source")
        b["source"]["source_record_hash"]=a["source"]["source_record_hash"]
        result=self.run_fixture([a,b])
        self.assertEqual(result["repeated_source_record_assertion_count"],1)
        self.assertEqual(result["edges_with_repeated_source_record_assertions"],1)
        self.assertEqual(result["duplicate_source_payload_record_count"],0)
        self.assertEqual(result["repeated_source_payload_assertion_count"],1)

    def test_identical_payloads_from_distinct_rows_are_not_same_source_record(self):
        a=assertion("a1","source")
        b=assertion("b1","source")
        b["source"]["source_record_hash"]=a["source"]["source_record_hash"]
        b["source"]["source_record_locator"]="row:2"
        result=self.run_fixture([a,b])
        self.assertEqual(result["repeated_source_record_assertion_count"],0)
        self.assertEqual(result["duplicate_source_payload_record_count"],1)
        self.assertEqual(result["repeated_source_payload_assertion_count"],1)
        self.assertEqual(result["edges_with_duplicate_source_payload_records"],1)

    def test_conflicting_hash_for_same_source_locator_is_rejected(self):
        a=assertion("a1","source")
        b=assertion("b1","source",obj="gamma")
        with self.assertRaises(ValueError):
            self.run_fixture([a,b])

    def test_duplicate_payload_diagnostics_are_grouped_by_dataset_and_source_file(self):
        a=assertion("a1","dataset-a")
        b=assertion("b1","dataset-a")
        b["source"]["source_record_locator"]="row:2"
        b["source"]["source_record_hash"]=a["source"]["source_record_hash"]
        c=assertion("c1","dataset-b")
        d=assertion("d1","dataset-a",obj="different-endpoint")
        d["source"]["source_record_locator"]="row:3"
        d["source"]["source_record_hash"]=a["source"]["source_record_hash"]
        e=assertion("e1","dataset-a")
        e["source"]["source_record_locator"]="row:4"
        e["source"]["source_record_hash"]=a["source"]["source_record_hash"]
        result=self.run_fixture([a,b,c,d,e])
        self.assertEqual(result["duplicate_source_payload_record_count"],2)
        self.assertEqual(result["duplicate_payload_records_by_dataset"]["dataset-a|v1"]["source_record_count"],4)
        self.assertEqual(result["duplicate_payload_records_by_dataset"]["dataset-a|v1"]["distinct_edge_payload_count"],2)
        self.assertEqual(result["duplicate_payload_records_by_dataset"]["dataset-a|v1"]["duplicate_payload_record_excess"],2)
        self.assertEqual(result["duplicate_payload_records_by_source_file"]["dataset-a|v1|fixture.tsv"]["source_record_count"],4)
        self.assertEqual(result["duplicate_payload_records_by_source_file"]["dataset-a|v1|fixture.tsv"]["distinct_payload_count"],2)
        self.assertEqual(result["duplicate_payload_records_by_source_file"]["dataset-a|v1|fixture.tsv"]["duplicate_payload_record_excess"],2)
        self.assertEqual(result["duplicate_payload_records_by_edge_source_file"]["dataset-a|v1|fixture.tsv"]["affected_edges"],1)
        groups=result["repeated_payload_group_counts_by_source_file"]["dataset-a|v1|fixture.tsv"]
        self.assertEqual(groups["repeated_payload_groups"],1)
        self.assertEqual(groups["rows_in_repeated_payload_groups"],3)
        self.assertEqual(groups["duplicate_payload_record_excess"],2)
        self.assertEqual(groups["multiplicity_distribution"],{"3":1})

    def test_identical_payloads_across_dataset_versions_are_not_duplicates(self):
        a=assertion("version-a","dataset-a")
        b=assertion("version-b","dataset-a")
        b["source"]["dataset_version"]="v2"
        b["source"]["source_record_locator"]="row:2"
        b["source"]["source_record_hash"]=a["source"]["source_record_hash"]
        result=self.run_fixture([a,b])
        self.assertEqual(result["duplicate_source_payload_record_count"],0)
        self.assertEqual(result["duplicate_payload_records_by_dataset"]["dataset-a|v1"]["duplicate_payload_record_excess"],0)
        self.assertEqual(result["duplicate_payload_records_by_dataset"]["dataset-a|v2"]["duplicate_payload_record_excess"],0)
        self.assertEqual(result["duplicate_payload_records_by_source_file"]["dataset-a|v1|fixture.tsv"]["duplicate_payload_record_excess"],0)
        self.assertEqual(result["duplicate_payload_records_by_source_file"]["dataset-a|v2|fixture.tsv"]["duplicate_payload_record_excess"],0)
        self.assertEqual(result["repeated_payload_group_counts_by_source_file"],{})

    def test_structural_nodes_are_not_edges(self):
        a=assertion("a1","source",direction="none")
        result=self.run_fixture([a])
        self.assertEqual(result["unique_edges"],0)
        self.assertEqual(result["non_edge_or_structural_assertions_skipped"],1)

    def test_report_has_no_lexical_payloads(self):
        a=assertion("a1","source",subject="privateword",obj="privateform")
        result=self.run_fixture([a])
        encoded=json.dumps(result)
        self.assertNotIn("privateword",encoded)
        self.assertNotIn("privateform",encoded)
        self.assertFalse(result["safety"]["lexical_forms_exported"])
        self.assertEqual(result["excluded_assertion_kinds"],["lexical_definition","segmentation"])

if __name__=="__main__":
    unittest.main()
