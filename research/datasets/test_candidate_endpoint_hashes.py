import unittest
import json, subprocess, sys, tempfile
from pathlib import Path
from research.datasets.compare_candidate_endpoint_hashes import stats

class CandidateEndpointOverlapTests(unittest.TestCase):
    def test_cli_refuses_output_path_equal_to_input(self):
        general={"hash_algorithm":"sha256(normalized_form)"}
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory); source=root/"general.json"
            source.write_text(json.dumps(general),encoding="utf-8")
            original=source.read_bytes()
            etymology=root/"etymology.json"
            etymology.write_text("{}",encoding="utf-8")
            result=subprocess.run(
                [sys.executable,"research/datasets/compare_candidate_endpoint_hashes.py",
                 "--general",str(source),"--etymology",str(etymology),
                 "--output",str(source)],
                capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,2)
            self.assertEqual(source.read_bytes(),original)

    def test_form_overlap_cli_refuses_output_path_equal_to_input(self):
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory); general=root/"general.json"; etymology=root/"etymology.json"
            general.write_text("{}",encoding="utf-8")
            etymology.write_text("{}",encoding="utf-8")
            original=general.read_bytes()
            result=subprocess.run(
                [sys.executable,"research/datasets/audit_candidate_form_overlap.py",
                 "--general",str(general),"--etymology",str(etymology),
                 "--output",str(general)],
                capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,2)
            self.assertEqual(general.read_bytes(),original)

    def test_overlap_union_and_directional_only_counts(self):
        report=stats(["a","b","c"],["b","c","d"])
        self.assertEqual(report,{
            "left_count":3,"right_count":3,"overlap_count":2,
            "union_count":4,"left_only_count":1,"right_only_count":1
        })

    def test_empty_inputs(self):
        self.assertEqual(stats([],[]),{
            "left_count":0,"right_count":0,"overlap_count":0,
            "union_count":0,"left_only_count":0,"right_only_count":0
        })

if __name__=="__main__":
    unittest.main()
