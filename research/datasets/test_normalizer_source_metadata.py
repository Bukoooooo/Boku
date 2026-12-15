import ast, json, unittest
from pathlib import Path
from research.datasets.source_snapshot_identity import load_snapshot_digest_index, build_dataset_version_index

MANIFEST=Path("data/research/dataset_source_manifest_2026-12-12.json")
DATASET_NORMALIZER=Path("research/datasets/normalize_dataset_assertions.py")
ETYM_NORMALIZER=Path("research/datasets/normalize_etymology_db.py")
LINGUABASE_SEMANTICS=Path("research/datasets/normalize_linguabase_semantics.py")
LINGUABASE_NORMALIZERS=[
    Path("research/datasets/normalize_linguabase_semantics.py"),
    Path("research/datasets/normalize_linguabase_clue_bundles.py"),
    Path("research/datasets/normalize_linguabase_group_resources.py"),
]

def literal_assignments(path):
    tree=ast.parse(path.read_text(encoding="utf-8"),filename=str(path))
    result={}
    for node in tree.body:
        if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
            try:
                result[node.targets[0].id]=ast.literal_eval(node.value)
            except (ValueError,TypeError):
                pass
    return result

class NormalizerSourceMetadataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
        cls.sources={x["id"]:x for x in cls.manifest["sources"]}


    def test_snapshot_digest_index_covers_all_manifest_sources(self):
        digests = load_snapshot_digest_index(MANIFEST)
        self.assertEqual(set(digests), set(self.sources))
        self.assertTrue(all(len(value) == 64 and all(c in "0123456789abcdef" for c in value)
                            for value in digests.values()))

    def test_general_normalizer_metadata_matches_reviewed_manifest(self):
        values=literal_assignments(DATASET_NORMALIZER)
        for source_id,source in self.sources.items():
            if source_id=="etymology_db":
                continue
            alias="oewn" if source_id=="open_english_wordnet" else source_id
            self.assertEqual(values["LICENCES"][alias],source["licence_id"],source_id+" licence")
            self.assertEqual(values["ATTRIBUTION"][alias],source["attribution"],source_id+" attribution")
            if source_id=="unimorph":
                self.assertEqual(source["lineage_group"],"mixed")
                self.assertNotIn("unimorph",values["LINEAGE"])
            else:
                self.assertEqual(values["LINEAGE"][alias],source["lineage_group"],source_id+" lineage")



    def test_manifest_version_index_matches_every_assertion_normalizer(self):
        versions = build_dataset_version_index(self.manifest)
        self.assertEqual(versions["etymology_db"], self.sources["etymology_db"]["upstream_commit"])
        self.assertEqual(versions["open_english_wordnet"], self.sources["open_english_wordnet"]["version"])
        for dataset_id in ("catvar", "fixie", "linguabase", "morphoseg", "morphynet", "unimorph"):
            self.assertEqual(versions[dataset_id], self.manifest["snapshot"]["revision"])

    def test_normalizer_versions_match_pinned_manifest_snapshots(self):
        generic = literal_assignments(DATASET_NORMALIZER)
        self.assertEqual(generic["PINNED_DATASET_REVISION"], self.manifest["snapshot"]["revision"])
        self.assertEqual(generic["OEWN_RELEASE_TAG"], self.sources["open_english_wordnet"]["version"])
        etym = literal_assignments(ETYM_NORMALIZER)
        self.assertEqual(etym["UPSTREAM_COMMIT"], self.sources["etymology_db"]["upstream_commit"])
        self.assertEqual(etym["EXPECTED_SHA256"], self.sources["etymology_db"]["upstream_parquet_sha256"])
        for path in LINGUABASE_NORMALIZERS:
            values = literal_assignments(path)
            revision = values.get("REVISION", values.get("HF_REVISION"))
            self.assertEqual(revision, self.manifest["snapshot"]["revision"], str(path))

    def test_unimorph_assertions_use_feature_specific_manifest_lineages(self):
        source=self.sources["unimorph"]
        expected={x["feature"]:x["lineage_group"] for x in source["lineage_groups"]}
        functions={
            "unimorph_derivations":"derivation_reformat",
            "unimorph_inflections":"inflection_paradigms",
            "unimorph_segmentations":"segmentation",
        }
        tree=ast.parse(DATASET_NORMALIZER.read_text(encoding="utf-8"))
        found={}
        for node in tree.body:
            if isinstance(node,ast.FunctionDef) and node.name in functions:
                for child in ast.walk(node):
                    if not isinstance(child,ast.Call) or not isinstance(child.func,ast.Name) or child.func.id!="make_assertion":
                        continue
                    keywords={x.arg:x.value for x in child.keywords}
                    if "licence_key" in keywords and isinstance(keywords["licence_key"],ast.Constant) and keywords["licence_key"].value=="unimorph":
                        value=keywords.get("lineage_group")
                        self.assertIsInstance(value,ast.Constant,node.name+" must pin a feature lineage")
                        found[functions[node.name]]=value.value
        self.assertEqual(found,expected)

    def test_etymology_normalizer_metadata_matches_reviewed_manifest(self):
        values=literal_assignments(ETYM_NORMALIZER)
        source=self.sources["etymology_db"]
        self.assertEqual(values["LICENCE"],"CC-BY-SA-3.0")
        self.assertIn("CC BY-SA 3.0 for data",source["licence"])
        self.assertIn("Apache 2.0 for code",source["licence"])
        self.assertIn("CC-BY-SA-3.0-data",source["licence_id"])
        self.assertIn("Apache-2.0-code",source["licence_id"])
        self.assertEqual(values["ATTRIBUTION"],source["attribution"])
        self.assertEqual(values["LINEAGE"],source["lineage_group"])


    def test_assertion_normalizers_bind_pinned_snapshot_descriptor(self):
        for path in (DATASET_NORMALIZER, ETYM_NORMALIZER, *LINGUABASE_NORMALIZERS):
            text = path.read_text(encoding="utf-8")
            self.assertIn("source_snapshot_sha256", text, str(path))
            self.assertIn("TRANSFORMATION_ID", text, str(path))
            self.assertIn("transformation_id", text, str(path))
            self.assertIn("load_snapshot_digest_index", text, str(path))

    def test_all_linguabase_normalizers_match_reviewed_manifest(self):
        source=self.sources["linguabase"]
        for path in LINGUABASE_NORMALIZERS:
            values=literal_assignments(path)
            self.assertEqual(values["LICENCE"],source["licence_id"],str(path)+" licence")
            self.assertEqual(values["ATTRIBUTION"],source["attribution"],str(path)+" attribution")
            self.assertEqual(values["LINEAGE"],source["lineage_group"],str(path)+" lineage")

if __name__=="__main__":
    unittest.main()
