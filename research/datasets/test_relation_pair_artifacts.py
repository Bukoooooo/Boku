import unittest
import json, subprocess, sys, tempfile
from pathlib import Path
from research.datasets.compare_relation_pair_artifacts import compare

H1="a"*64
H2="b"*64
H3="c"*64

class RelationArtifactComparisonTests(unittest.TestCase):
    def test_cli_refuses_output_path_equal_to_input(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory); general=root/"general.json"; etymology=root/"etymology.json"
            general.write_text("{}",encoding="utf-8")
            etymology.write_text("{}",encoding="utf-8")
            original=general.read_bytes()
            result=subprocess.run(
                [sys.executable,"research/datasets/compare_relation_pair_artifacts.py",
                 "--general",str(general),"--etymology",str(etymology),
                 "--output",str(general)],
                capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,2)
            self.assertEqual(general.read_bytes(),original)

    def test_overlap_is_reported_without_claiming_equivalence(self):
        general={
            "hash_algorithm":"sha256","source_revision":"rev",
            "typed_pair_hashes_by_source":{"morphynet":[H1,H2],"catvar":[H3]},
            "endpoint_pair_hashes_by_source":{"morphynet":[H2,H3],"catvar":[H3]},
            "unordered_endpoint_pair_hashes_by_source":{"morphynet":[H2,H3],"catvar":[H3]},
            "lineage_group_by_source":{"morphynet":"shared-lineage","catvar":"shared-lineage"}
        }
        etymology={
            "hash_algorithm":"sha256","english_to_english_only":True,
            "source_commit":"commit","typed_pair_hashes":[H1,H2],
            "endpoint_pair_hashes":[H2,H3],
            "typed_pair_hashes_by_validation_status":{"candidate":[H1],"conflict":[H1,H2]},
            "endpoint_pair_hashes_by_validation_status":{"candidate":[H3],"conflict":[H2,H3]},
            "unordered_endpoint_pair_hashes_by_validation_status":{"candidate":[H3],"conflict":[H2,H3]}
        }
        report=compare(general,etymology)["comparison_by_general_source"]["morphynet"]
        self.assertEqual(report["typed_pair_overlap"],1)
        self.assertEqual(report["endpoint_pair_overlap"],1)
        self.assertEqual(report["endpoint_pair_jaccard"],0.5)
        self.assertEqual(report["review_only_typed_pair_overlap"],1)
        self.assertEqual(report["review_only_endpoint_pair_overlap"],1)
        self.assertEqual(report["unordered_endpoint_pair_overlap"],1)
        self.assertEqual(report["review_only_unordered_endpoint_pair_overlap"],1)
        cross=compare(general,etymology)["cross_general_source_overlap"]["catvar|morphynet"]
        self.assertEqual(cross["endpoint_pair_overlap"],1)
        self.assertEqual(cross["unordered_endpoint_pair_overlap"],1)
        self.assertTrue(cross["same_lineage"])
        self.assertEqual(cross["shared_lineage_group"],"shared-lineage")

    def test_rejects_non_english_scoped_artifact(self):
        general={"hash_algorithm":"sha256","typed_pair_hashes_by_source":{},
                 "endpoint_pair_hashes_by_source":{}}
        etymology={"hash_algorithm":"sha256","english_to_english_only":False,
                   "typed_pair_hashes":[],"endpoint_pair_hashes":[],
                   "typed_pair_hashes_by_validation_status":{"candidate":[]},
                   "endpoint_pair_hashes_by_validation_status":{"candidate":[]},
                   "unordered_endpoint_pair_hashes_by_validation_status":{"candidate":[]}}
        with self.assertRaises(ValueError):
            compare(general,etymology)

    def test_rejects_malformed_hashes(self):
        general={"hash_algorithm":"sha256","typed_pair_hashes_by_source":{"x":["not-a-hash"]},
                 "endpoint_pair_hashes_by_source":{"x":[]},"unordered_endpoint_pair_hashes_by_source":{"x":[]},
                 "lineage_group_by_source":{"x":"x"}}
        etymology={"hash_algorithm":"sha256","english_to_english_only":True,
                   "typed_pair_hashes":[],"endpoint_pair_hashes":[],
                   "typed_pair_hashes_by_validation_status":{"candidate":[]},
                   "endpoint_pair_hashes_by_validation_status":{"candidate":[]},
                   "unordered_endpoint_pair_hashes_by_validation_status":{"candidate":[]}}
        with self.assertRaises(ValueError):
            compare(general,etymology)

if __name__ == "__main__":
    unittest.main()
