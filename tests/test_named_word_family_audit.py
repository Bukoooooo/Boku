import json, subprocess, sys, tempfile, unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
SCRIPT=ROOT/"scripts/audit_named_word_families.py"

class NamedWordFamilyAuditTests(unittest.TestCase):
    def test_detects_missing_forms_and_cross_cluster_families(self):
        graph={
            "nodes":[
                {"node_id":"necessary#adjective","lemma":"necessary","pos":"adjective","boku_status":"in_boku_vocabulary","lexical_evidence":{"wordnet_pos":["adjective"],"morphynet_pos":["adjective"]},"exploratory_cluster_ids":["cluster-a"]},
                {"node_id":"necessity#noun","lemma":"necessity","pos":"noun","boku_status":"in_boku_vocabulary","lexical_evidence":{"wordnet_pos":["noun"],"morphynet_pos":["noun"]},"exploratory_cluster_ids":["cluster-b"]},
            ],
            "edges":[
                {"edge_id":"edge-1","source_node_id":"necessary#adjective","target_node_id":"necessarily#adverb","source_lemma":"necessary","target_lemma":"necessarily","morpheme":"ly","source_evidence":{"dataset":"MorphyNet","source_rows":[1]},"validation":{"review_reasons":[]},"partition_status":"connected","approved":False},
            ],
            "exploratory_clusters":[
                {"cluster_id":"cluster-a","member_node_ids":["necessary#adjective","necessarily#adverb"],"member_count":2,"edge_ids":["edge-1"],"anchor_node_ids":["necessary#adjective"],"review_reasons":[],"boundary_status":"exploratory"},
                {"cluster_id":"cluster-b","member_node_ids":["necessity#noun"],"member_count":1,"edge_ids":[],"anchor_node_ids":["necessity#noun"],"review_reasons":[],"boundary_status":"exploratory"},
            ],
        }
        seeds={"families":[{"family_id":"necessary","display_name":"necessary","expected_lemmas":["necessary","necessarily","necessity","necessitate"]}]}
        evidence={"evidence_notes":[{"family_id":"necessary","etymological_base":"Latin necesse","interpretation":"Separate English branches share a historical base.","review_recommendation":"Use a shared root record, not an invented direct edge.","human_decision":"pending","sources":[{"source_name":"Oxford","url":"https://example.test/oxford","claim":"necessitate is based on Latin necesse"}]}]}
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp); (tmp/"g.json").write_text(json.dumps(graph)); (tmp/"s.json").write_text(json.dumps(seeds))
            (tmp/"e.json").write_text(json.dumps(evidence))
            subprocess.run([sys.executable,str(SCRIPT),"--graph",str(tmp/"g.json"),"--seeds",str(tmp/"s.json"),"--external-evidence",str(tmp/"e.json"),"--out-json",str(tmp/"o.json"),"--report",str(tmp/"r.md")],check=True)
            out=json.loads((tmp/"o.json").read_text()); f=out["families"][0]
            self.assertEqual(f["expected_lemmas_missing"],["necessarily","necessitate"])
            self.assertIn("expected_forms_span_multiple_exploratory_clusters",f["review_flags"])
            self.assertEqual(f["cluster_groups"][0]["edge_count"],1)
            self.assertEqual(f["external_evidence_note"]["etymological_base"],"Latin necesse")
            self.assertEqual(f["boundary_edges_total"],0)
            self.assertEqual(f["cluster_groups"][0]["member_validation_status_counts"],{"missing":1})
            self.assertEqual(len(f["cluster_member_node_profiles"]),2)
            self.assertEqual(f["cluster_groups"][0]["edge_validation_summary"]["validation_status_counts"],{"missing":1})
            self.assertFalse(f["approved"])
            self.assertEqual(f["expected_form_edge_records"][0]["source_evidence"]["source_rows"],[1])
            self.assertIn("cluster-a",(tmp/"r.md").read_text())
            self.assertIn("External etymological evidence",(tmp/"r.md").read_text())


    def test_extended_named_family_seeds_have_external_evidence_and_no_approval(self):
        seeds = json.loads((ROOT/"data/research/named_family_audit_seeds.json").read_text(encoding="utf-8"))
        evidence = json.loads((ROOT/"data/research/named_family_external_evidence.json").read_text(encoding="utf-8"))
        by_family = {item["family_id"]: item for item in seeds["families"]}
        notes = {item["family_id"]: item for item in evidence["evidence_notes"]}
        expected = {
            "connect": 11,
            "create": 15,
            "different": 13,
            "educate": 13,
            "nation": 18,
            "happy": 6,
            "possible": 8,
            "value": 13,
            "employ": 10,
            "decide": 10,
            "move": 11,
            "form": 20,
            "use": 17,
            "care": 10,
            "help": 11,
            "govern": 9,
            "organize": 10,
            "communicate": 9,
            "develop": 10,
            "manage": 11,
            "play": 9,
            "work": 12,
            "run": 8,
            "read": 10,
            "write": 9,
            "learn": 9,
        }
        self.assertTrue(set(expected).issubset(by_family))
        for family_id, expected_count in expected.items():
            seed = by_family[family_id]
            note = notes[family_id]
            self.assertEqual(len(seed["expected_lemmas"]), expected_count)
            self.assertEqual(len(seed["expected_lemmas"]), len(set(seed["expected_lemmas"])))
            self.assertTrue(note["sources"])
            self.assertEqual(note["human_decision"], "pending")
            self.assertTrue(note["review_recommendation"])

if __name__=="__main__": unittest.main()
