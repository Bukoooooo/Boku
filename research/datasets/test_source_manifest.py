import json, unittest
from pathlib import Path
from research.datasets.validate_source_manifest import validate_manifest

MANIFEST=Path("data/research/dataset_source_manifest_2026-12-12.json")

class SourceManifestTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_checked_in_manifest_passes(self):
        self.assertEqual(validate_manifest(self.data),[])

    def test_private_payload_and_production_gates_cannot_be_open(self):
        self.data["snapshot"]["raw_payloads_committed_to_public_boku"]=True
        self.assertTrue(any("Raw private payloads" in x for x in validate_manifest(self.data)))
        self.data["snapshot"]["raw_payloads_committed_to_public_boku"]=False
        self.data["snapshot"]["production_import_authorized"]=True
        self.assertTrue(any("Production import" in x for x in validate_manifest(self.data)))

    def test_unimorph_derivation_lineage_cannot_claim_independent_support(self):
        uni=next(x for x in self.data["sources"] if x["id"]=="unimorph")
        uni["lineage_groups"][0]["independent_corroboration"]=True
        self.assertTrue(any("independent corroboration" in x for x in validate_manifest(self.data)))

    def test_all_eight_licence_identifiers_are_pinned(self):
        source=next(x for x in self.data["sources"] if x["id"]=="open_english_wordnet")
        source["licence_id"]="CC-BY-SA-3.0"
        self.assertTrue(any("licence_id differs" in x for x in validate_manifest(self.data)))

    def test_etymology_data_and_code_licences_stay_separate(self):
        source=next(x for x in self.data["sources"] if x["id"]=="etymology_db")
        source["licence_id"]="Apache-2.0"
        self.assertTrue(any("licenses must remain explicitly separate" in x for x in validate_manifest(self.data)))

    def test_etymology_ambiguous_relation_label_stays_flagged(self):
        source=next(x for x in self.data["sources"] if x["id"]=="etymology_db")
        source["boku_scope_relation_taxonomy"]["ambiguous_relation_labels"]=[]
        self.assertTrue(any("ambiguous has_prefix_with_root" in x for x in validate_manifest(self.data)))

    def test_shared_upstream_dependencies_are_recorded(self):
        source=next(x for x in self.data["sources"] if x["id"]=="morphoseg")
        source["upstream_data_dependencies"]=[]
        self.assertTrue(any("upstream_data_dependencies" in x for x in validate_manifest(self.data)))

    def test_catvar_remains_release_gated(self):
        source=next(x for x in self.data["sources"] if x["id"]=="catvar")
        source["status"]="available"
        self.assertTrue(any("CatVar must remain gated" in x for x in validate_manifest(self.data)))

if __name__=="__main__":
    unittest.main()
