import unittest
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from research.datasets.build_candidate_graph import build_graph, edge_identity

def assertion(aid,source,relation="derived_from",direction="subject_to_object",
              status="candidate",subject="alpha",obj="beta",kind="derivation",
              lineage="lineage-a",subject_pos=None,object_pos=None):
    return {
        "assertion_id":aid,"assertion_kind":kind,
        "source":{"dataset_id":source,"dataset_version":"v1","source_file":"fixture.tsv",
                  "source_record_locator":"row:1","source_record_hash":aid.ljust(64,"0")[:64],
                  "licence_id":"CC-BY-SA-3.0","attribution_id":source,"lineage_group":lineage},
        "subject":{"form":subject,"normalized_form":subject.casefold(),"language":"en","boku_pos":subject_pos or []},
        "object":{"form":obj,"normalized_form":obj.casefold(),"language":"English","boku_pos":object_pos or []},
        "relation":{"relation_type":relation,"direction":direction},
        "validation":{"status":status,"warnings":[],"review_reason":"fixture"}
    }

class CandidateGraphTests(unittest.TestCase):
    def test_exact_edges_deduplicate_but_lineage_is_not_source_count(self):
        a=assertion("a1","morphynet",lineage="shared")
        b=assertion("b1","unimorph",lineage="shared")
        c=assertion("c1","independent",lineage="independent")
        report=build_graph([a,b,c])
        self.assertEqual(report["counts"]["unique_candidate_edges"],1)
        edge=report["edges"][0]
        self.assertEqual(edge["source_assertion_count"],3)
        self.assertEqual(edge["source_dataset_count"],3)
        self.assertEqual(edge["distinct_lineage_group_count"],2)
        self.assertFalse(edge["automatic_approval"])
        self.assertEqual(report["counts"]["edge_count_by_licence_set"]['["CC-BY-SA-3.0"]'],1)

    def test_mixed_licence_edges_keep_all_source_licences(self):
        a=assertion("a1","source",lineage="lineage-a")
        b=assertion("b1","other",lineage="lineage-b")
        b["source"]["licence_id"]="CC0-1.0"
        report=build_graph([a,b])
        edge=report["edges"][0]
        self.assertEqual(edge["source_assertion_count"],2)
        self.assertEqual({p["licence_id"] for p in edge["provenance"]},{"CC-BY-SA-3.0","CC0-1.0"})
        self.assertEqual(report["counts"]["edge_count_by_licence_set"]['["CC-BY-SA-3.0","CC0-1.0"]'],1)

    def test_surface_form_variants_are_not_silently_merged(self):
        a=assertion("a1","source",subject="alpha")
        b=assertion("b1","other",subject="Alpha")
        self.assertEqual(a["subject"]["normalized_form"],b["subject"]["normalized_form"])
        self.assertEqual(build_graph([a,b])["counts"]["unique_candidate_edges"],2)

    def test_source_pos_differences_do_not_silently_merge_edges(self):
        a=assertion("a1","source")
        b=assertion("b1","other")
        a["subject"]["source_pos"]=["NN"]
        b["subject"]["source_pos"]=["VB"]
        self.assertEqual(build_graph([a,b])["counts"]["unique_candidate_edges"],2)

    def test_source_evidence_and_etymology_are_preserved(self):
        a=assertion("a1","etymology",kind="etymology",relation="compound_of")
        a["evidence"]={"source_fields":{"term_id":"123","reltype":"compound_of","position":2},
                       "source_relation_label":"compound_of","independent_source_count":1}
        a["etymology"]={"etymology_note":"upstream parsed relation"}
        edge=build_graph([a])["edges"][0]
        provenance=edge["provenance"][0]
        self.assertEqual(provenance["evidence"]["source_fields"]["term_id"],"123")
        self.assertEqual(provenance["evidence"]["source_relation_label"],"compound_of")
        self.assertEqual(provenance["etymology"]["etymology_note"],"upstream parsed relation")

    def test_repeated_assertions_from_same_source_record_are_counted_once(self):
        a=assertion("a1","source")
        b=assertion("b1","source")
        b["source"]["source_record_hash"]=a["source"]["source_record_hash"]
        edge=build_graph([a,b])["edges"][0]
        self.assertEqual(edge["source_assertion_count"],2)
        self.assertEqual(edge["unique_source_record_count"],1)
        self.assertEqual(edge["unique_source_payload_count"],1)
        self.assertEqual(edge["repeated_source_record_assertion_count"],1)
        self.assertEqual(edge["duplicate_source_payload_record_count"],0)
        self.assertEqual(edge["repeated_source_payload_assertion_count"],1)

    def test_identical_payloads_at_distinct_source_rows_remain_two_records(self):
        a=assertion("a1","source")
        b=assertion("b1","source")
        b["source"]["source_record_hash"]=a["source"]["source_record_hash"]
        b["source"]["source_record_locator"]="row:2"
        edge=build_graph([a,b])["edges"][0]
        self.assertEqual(edge["unique_source_record_count"],2)
        self.assertEqual(edge["unique_source_payload_count"],1)
        self.assertEqual(edge["repeated_source_record_assertion_count"],0)
        self.assertEqual(edge["duplicate_source_payload_record_count"],1)
        self.assertEqual(edge["repeated_source_payload_assertion_count"],1)

    def test_conflicting_hash_for_same_source_locator_stops_build(self):
        a=assertion("a1","source")
        b=assertion("b1","source",obj="gamma")
        b["source"]["source_record_locator"]=a["source"]["source_record_locator"]
        with self.assertRaises(ValueError):
            build_graph([a,b])

    def test_source_pos_differences_keep_edges_distinct(self):
        a=assertion("a1","source",subject="alpha",obj="beta")
        b=assertion("b1","other",subject="alpha",obj="beta")
        a["subject"]["source_pos"]=["NN"]
        b["subject"]["source_pos"]=["VB"]
        self.assertNotEqual(edge_identity(a),edge_identity(b))
        self.assertEqual(build_graph([a,b])["counts"]["unique_edges"],2)

    def test_source_pos_is_preserved_in_provenance(self):
        a=assertion("a1","source",subject_pos=["noun"])
        a["subject"]["source_pos"]=["NN"]
        a["object"]["source_pos"]=["VB"]
        edge=build_graph([a])["edges"][0]
        self.assertEqual(edge["provenance"][0]["subject_source_pos"],["NN"])
        self.assertEqual(edge["provenance"][0]["object_source_pos"],["VB"])

    def test_relation_kinds_and_labels_are_not_collapsed(self):
        deriv=assertion("a1","morphynet")
        infl=assertion("b1","unimorph",kind="inflection",relation="unimorph_inflection")
        ety=assertion("c1","etymology",kind="etymology",relation="derived_from")
        report=build_graph([deriv,infl,ety])
        self.assertEqual(report["counts"]["unique_candidate_edges"],3)

    def test_directional_orientation_is_preserved(self):
        a=assertion("a1","source",subject="alpha",obj="beta")
        b=assertion("b1","source",subject="beta",obj="alpha")
        self.assertNotEqual(edge_identity(a),edge_identity(b))

    def test_symmetric_edges_canonicalize_endpoint_metadata(self):
        a=assertion("a1","source",relation="cognate_of",direction="symmetric",
                    subject="alpha",obj="beta",subject_pos=["noun"],object_pos=["verb"])
        b=assertion("b1","other",relation="cognate_of",direction="symmetric",
                    subject="beta",obj="alpha",subject_pos=["verb"],object_pos=["noun"])
        a["subject"]["source_pos"]=["NN"]
        a["object"]["source_pos"]=["VB"]
        b["subject"]["source_pos"]=["VB"]
        b["object"]["source_pos"]=["NN"]
        self.assertEqual(edge_identity(a),edge_identity(b))

    def test_linguabase_semantic_relation_types_are_preserved(self):
        assoc=assertion("a1","linguabase",kind="semantic_relation",
                        relation="association",direction="subject_to_object")
        antonym=assertion("b1","linguabase",kind="semantic_relation",
                          relation="antonym",direction="symmetric")
        sense_assoc=assertion("c1","linguabase",kind="semantic_relation",
                              relation="sense_association",direction="subject_to_object")
        antonym["source"]["source_record_hash"]=assoc["source"]["source_record_hash"]
        sense_assoc["source"]["source_record_hash"]=assoc["source"]["source_record_hash"]
        report=build_graph([assoc,antonym,sense_assoc])
        self.assertEqual(report["counts"]["unique_candidate_edges"],3)
        self.assertEqual(report["counts"]["edges_by_assertion_kind"],{"semantic_relation":3})

    def test_accepted_and_rejected_statuses_are_not_counted_as_review(self):
        a=assertion("a1","source",status="candidate")
        b=assertion("b1","accepted",status="accepted")
        c=assertion("c1","rejected",status="rejected")
        d=assertion("d1","review",status="insufficient_evidence")
        counts=build_graph([a,b,c,d])["counts"]
        self.assertEqual(counts["unique_candidate_edges"],1)
        self.assertEqual(counts["unique_accepted_edges"],1)
        self.assertEqual(counts["unique_rejected_edges"],1)
        self.assertEqual(counts["unique_review_edges"],1)

    def test_validation_statuses_remain_separate(self):
        a=assertion("a1","source",status="candidate")
        b=assertion("b1","other",status="conflict")
        counts=build_graph([a,b])["counts"]
        self.assertEqual(counts["unique_edges"],2)
        self.assertEqual(counts["unique_candidate_edges"],1)
        self.assertEqual(counts["unique_review_edges"],1)

    def test_structural_and_non_graph_assertions_are_skipped(self):
        a=assertion("a1","source",direction="none")
        b=assertion("b1","source",kind="segmentation")
        c=assertion("c1","source",kind="group_resource")
        report=build_graph([a,b,c])
        self.assertEqual(report["counts"]["unique_candidate_edges"],0)
        self.assertEqual(report["counts"]["non_edge_or_structural_assertions_skipped"],3)

    def test_cli_refuses_output_path_equal_to_input(self):
        record=assertion("cli1","source")
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            input_path=root/"normalized.jsonl"
            input_path.write_text(json.dumps(record)+"\\n",encoding="utf-8")
            original=input_path.read_bytes()
            result=subprocess.run(
                [sys.executable,"research/datasets/build_candidate_graph.py",
                 "--input",str(input_path),"--output",str(input_path),
                 "--allow-lexical-output"],
                capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,2)
            self.assertEqual(input_path.read_bytes(),original)

    def test_cli_refuses_output_hard_link_to_input(self):
        record=assertion("cli2","source")
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            input_path=root/"normalized.jsonl"
            input_path.write_text(json.dumps(record)+"\\n",encoding="utf-8")
            output_path=root/"graph.json"
            try:
                output_path.hardlink_to(input_path)
            except (OSError,NotImplementedError):
                self.skipTest("Hard links are unavailable on this filesystem")
            original=input_path.read_bytes()
            result=subprocess.run(
                [sys.executable,"research/datasets/build_candidate_graph.py",
                 "--input",str(input_path),"--output",str(output_path),
                 "--allow-lexical-output"],
                capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,2)
            self.assertEqual(input_path.read_bytes(),original)
            self.assertEqual(output_path.read_bytes(),original)

    def test_duplicate_id_conflict_stops_build(self):
        a=assertion("a1","source")
        b=assertion("a1","source",obj="gamma")
        with self.assertRaises(ValueError):
            build_graph([a,b])

if __name__=="__main__":
    unittest.main()
