import unittest
import json, subprocess, sys, tempfile
from pathlib import Path
from research.datasets.audit_relation_pair_hashes import pair_record

def assertion(subject, obj, direction="subject_to_object", relation="derived_from",
              subject_pos=None, object_pos=None, subject_sense=None, object_sense=None):
    s={"normalized_form":subject,"source_pos":subject_pos or [],"language":"en"}
    o={"normalized_form":obj,"source_pos":object_pos or [],"language":"en"}
    if subject_sense: s["sense_id"]=subject_sense
    if object_sense: o["sense_id"]=object_sense
    return {"source":{"dataset_id":"fixture","lineage_group":"fixture-lineage"},
            "assertion_kind":"semantic_relation","subject":s,"object":o,
            "relation":{"relation_type":relation,"direction":direction}}

class RelationPairHashTests(unittest.TestCase):
    def test_directional_pair_preserves_orientation(self):
        a=pair_record(assertion("alpha","beta"))
        b=pair_record(assertion("beta","alpha"))
        self.assertNotEqual(a["pair_hash"],b["pair_hash"])
        self.assertNotEqual(a["pair_only_hash"],b["pair_only_hash"])
        self.assertEqual(a["unordered_pair_hash"],b["unordered_pair_hash"])

    def test_symmetric_pair_canonicalizes_endpoints_and_metadata(self):
        a=pair_record(assertion("alpha","beta","symmetric","cognate_of",
                                ["noun"],["verb"],"sense-a","sense-b"))
        b=pair_record(assertion("beta","alpha","symmetric","cognate_of",
                                ["verb"],["noun"],"sense-b","sense-a"))
        self.assertEqual(a["pair_hash"],b["pair_hash"])
        self.assertEqual(a["pair_only_hash"],b["pair_only_hash"])

    def test_relation_label_is_part_of_typed_hash(self):
        a=pair_record(assertion("alpha","beta","symmetric","cognate_of"))
        b=pair_record(assertion("alpha","beta","symmetric","doublet_with"))
        self.assertNotEqual(a["pair_hash"],b["pair_hash"])
        self.assertEqual(a["pair_only_hash"],b["pair_only_hash"])

    def test_english_language_labels_canonicalize(self):
        a=assertion("alpha","beta")
        b=assertion("alpha","beta")
        a["subject"]["language"]="en"
        a["object"]["language"]="en"
        b["subject"]["language"]="English"
        b["object"]["language"]="English"
        self.assertEqual(pair_record(a)["pair_hash"],pair_record(b)["pair_hash"])
        self.assertEqual(pair_record(a)["pair_only_hash"],pair_record(b)["pair_only_hash"])

    def test_language_is_part_of_pair_identity(self):
        a=assertion("alpha","beta")
        b=assertion("alpha","beta")
        b["object"]["language"]="Latin"
        self.assertNotEqual(pair_record(a)["pair_hash"],pair_record(b)["pair_hash"])
        self.assertNotEqual(pair_record(a)["pair_only_hash"],pair_record(b)["pair_only_hash"])

    def test_cli_refuses_output_path_equal_to_input(self):
        record=assertion("alpha","beta")
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory); source=root/"input.jsonl"
            source.write_text(json.dumps(record)+"\n",encoding="utf-8")
            original=source.read_bytes()
            result=subprocess.run(
                [sys.executable,"research/datasets/audit_relation_pair_hashes.py",
                 "--input",str(source),"--output",str(source)],
                capture_output=True,text=True,check=False)
            self.assertEqual(result.returncode,2)
            self.assertEqual(source.read_bytes(),original)

    def test_structural_and_missing_endpoints_are_skipped(self):
        self.assertIsNone(pair_record(assertion("alpha","beta","none")))
        self.assertIsNone(pair_record(assertion("alpha",None)))

if __name__ == "__main__":
    unittest.main()
