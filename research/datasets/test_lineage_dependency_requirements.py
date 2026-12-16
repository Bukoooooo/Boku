"""Tests for source-manifest-derived upstream dependency requirements."""
import json
import unittest
from pathlib import Path

from research.datasets.build_lineage_dependency_requirements import build_requirements, condition_type, matched_dependency_components, strict_json_loads

ROOT = Path(__file__).resolve().parents[2]
MANIFEST_PATH = ROOT / "data/research/dataset_source_manifest_2026-12-12.json"
LICENSE_PATH = ROOT / "research/datasets/source_license_register.json"


class LineageDependencyRequirementTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest_bytes = MANIFEST_PATH.read_bytes()
        cls.license_bytes = LICENSE_PATH.read_bytes()
        cls.manifest = json.loads(cls.manifest_bytes)
        cls.license_register = json.loads(cls.license_bytes)

    def test_duplicate_json_keys_in_source_registers_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"sources":[],"sources":[{"id":"morphynet"}]}')
        with self.assertRaisesRegex(ValueError, "duplicate JSON object key"):
            strict_json_loads('{"datasets":{"MorphyNet":{},"MorphyNet":{"conditions":[]}}}')

    def test_inventory_covers_all_pinned_sources(self):
        result = build_requirements(self.manifest, self.license_register)
        self.assertEqual(len(result["sources"]), 8)
        self.assertEqual({row["dataset_id"] for row in result["sources"]},
                         {row["id"] for row in self.manifest["sources"]})

    def test_known_dependency_inventory_count_is_stable(self):
        result = build_requirements(self.manifest, self.license_register)
        self.assertEqual(len(result["requirements"]), 23)

    def test_catvar_embedded_sources_are_individual_requirements(self):
        result = build_requirements(self.manifest, self.license_register)
        labels = {row["dependency_label"] for row in result["requirements"]
                  if row["dependent_dataset_id"] == "catvar"}
        self.assertEqual(labels, {
            "WordNet 1.6", "Brown Corpus", "ENGLEX", "NOMLEX",
            "LCS Verb Lexicon", "LDOCE",
        })
        self.assertTrue(all(row["dependency_contexts"] for row in result["requirements"]
                            if row["dependent_dataset_id"] == "catvar"))

    def test_linguabase_historical_inputs_are_individual_requirements(self):
        result = build_requirements(self.manifest, self.license_register)
        labels = {row["dependency_label"] for row in result["requirements"]
                  if row["dependent_dataset_id"] == "linguabase"}
        self.assertTrue({
            "WordNet", "Roget's Thesaurus", "NASA Thesaurus",
            "Library of Congress classifications",
        }.issubset(labels))

    def test_unimorph_feature_sources_are_separate_requirements(self):
        result = build_requirements(self.manifest, self.license_register)
        labels = {row["dependency_label"] for row in result["requirements"]
                  if row["dependent_dataset_id"] == "unimorph"}
        self.assertEqual(labels, {
            "MorphyNet English derivation export",
            "UniMorph English inflection source",
            "UniMorph English segmentation source",
        })

    def test_dependency_component_matcher_does_not_guess_unnamed_inputs(self):
        self.assertEqual(matched_dependency_components(
            "CogNet v2.0 transitive inputs: wordnets and dictionaries in UKC"
        ), [])

    def test_unproven_and_unenumerated_lineage_require_explicit_resolution_gates(self):
        result = build_requirements(self.manifest, self.license_register)
        by_label = {row["dependency_label"]: row for row in result["requirements"]}
        self.assertEqual(
            by_label["CogNet v2.0 (strong historical candidate for MorphyNet derivation enrichment; exact build-input release not proven)"]["resolution_gate"],
            "source_provenance_required",
        )
        self.assertEqual(
            by_label["CogNet v2.0 transitive inputs: wordnets and dictionaries in UKC; exact component resources and record-level lineage are not enumerated"]["resolution_gate"],
            "component_enumeration_required",
        )
        linguabase = next(row for row in result["requirements"]
                          if row["dependent_dataset_id"] == "linguabase"
                          and "does not map" in row["dependency_label"].lower())
        self.assertEqual(linguabase["resolution_gate"], "component_enumeration_required")
        morphoseg = next(row for row in result["requirements"]
                         if row["dependent_dataset_id"] == "morphoseg"
                         and "morph_candidates" in row["dependency_label"])
        self.assertEqual(morphoseg["resolution_gate"], "source_provenance_required")

    def test_morphynet_cognet_and_wiktionary_dependencies_are_present(self):
        result = build_requirements(self.manifest, self.license_register)
        labels = [row["dependency_label"] for row in result["requirements"]
                  if row["dependent_dataset_id"] == "morphynet"]
        self.assertTrue(any("Wiktionary" in label for label in labels))
        self.assertTrue(any("CogNet" in label for label in labels))

    def test_oewn_2026_refresh_is_tracked_without_changing_the_2025_pin(self):
        result = build_requirements(self.manifest, self.license_register)
        source = next(row for row in self.manifest["sources"] if row["id"] == "open_english_wordnet")
        self.assertTrue(any("2026 core release" in item and "2025 snapshot" in item
                            for item in source["cautions"]))
        conditions = [row["condition"] for row in result["review_conditions"]
                      if row["dataset_id"] == "open_english_wordnet"]
        self.assertTrue(any("2026 archive provenance" in item and "2025 target model" in item
                            for item in conditions))

    def test_cognet_transitive_ukc_inputs_are_a_separate_requirement(self):
        result = build_requirements(self.manifest, self.license_register)
        labels = [row["dependency_label"] for row in result["requirements"]
                  if row["dependent_dataset_id"] == "morphynet"]
        self.assertTrue(any("transitive inputs" in label and "UKC" in label for label in labels))
        conditions = [row["condition"] for row in result["review_conditions"]
                      if row["dataset_id"] == "morphynet"]
        self.assertTrue(any("wordnets and dictionaries" in condition and "UKC" in condition
                            for condition in conditions))

    def test_ambiguous_linguabase_lineage_is_preserved_as_requirements(self):
        result = build_requirements(self.manifest, self.license_register)
        labels = [row["dependency_label"] for row in result["requirements"]
                  if row["dependent_dataset_id"] == "linguabase"]
        self.assertTrue(any("do not map" in label.lower() or "does not map" in label.lower()
                            for label in labels))
        self.assertGreaterEqual(len(labels), 2)


    def test_morph_candidates_is_separate_upstream_asset_requirement(self):
        result = build_requirements(self.manifest, self.license_register)
        labels = [row["dependency_label"] for row in result["requirements"]
                  if row["dependent_dataset_id"] == "morphoseg"]
        self.assertTrue(any("morph_candidates" in label for label in labels))

    def test_license_and_lineage_cautions_are_not_mislabelled_as_dependencies(self):
        result = build_requirements(self.manifest, self.license_register)
        requirements = [row["dependency_label"] for row in result["requirements"]]
        conditions = [row["condition"] for row in result["review_conditions"]]
        self.assertFalse(any(label.startswith("Credit MorphyNet") for label in requirements))
        self.assertFalse(any("3%" in label for label in requirements))
        self.assertTrue(any(label.startswith("Credit MorphyNet") for label in conditions))
        self.assertTrue(any("3%" in label for label in conditions))


    def test_every_source_license_condition_is_preserved_for_review(self):
        result = build_requirements(self.manifest, self.license_register)
        from research.datasets.build_lineage_dependency_requirements import SOURCE_REGISTER_KEYS
        expected = []
        for source in self.manifest["sources"]:
            register_name = SOURCE_REGISTER_KEYS[source["id"]]
            expected.extend(
                (source["id"], condition)
                for condition in self.license_register["datasets"][register_name].get("conditions", [])
            )
        actual = [(row["dataset_id"], row["condition"]) for row in result["review_conditions"]]
        self.assertCountEqual(actual, expected)
        self.assertEqual(len(actual), 45)

    def test_requirement_ids_are_unique_and_source_bound(self):
        result = build_requirements(self.manifest, self.license_register)
        ids = [row["requirement_id"] for row in result["requirements"]]
        self.assertEqual(len(ids), len(set(ids)))
        for row in result["requirements"]:
            self.assertTrue(row["requirement_id"].startswith(f"req:{row['dependent_dataset_id']}:"))


    def test_lineage_independence_and_provenance_conditions_are_classified(self):
        self.assertEqual(
            condition_type("MorphoSeg and MorphyNet share Wiktionary-derived lineage."),
            "lineage_independence_caution",
        )
        self.assertEqual(
            condition_type("Verify provenance of the derivations export separately."),
            "provenance_or_scope_caution",
        )

    def test_inventory_never_claims_clearance(self):
        result = build_requirements(self.manifest, self.license_register)
        self.assertFalse(result["requirements_are_clearance"])
        self.assertFalse(result["production_authorized"])
        self.assertTrue(all(row["review_status"] == "requires_lineage_review"
                            for row in result["requirements"]))
        self.assertTrue(all(row["review_status"] == "requires_rights_or_editorial_review"
                            for row in result["review_conditions"]))



    def test_duplicate_manifest_dataset_ids_fail_closed(self):
        manifest = {"sources": [{"id": "morphynet"}, {"id": "morphynet"}]}
        with self.assertRaisesRegex(ValueError, "duplicate dataset IDs"):
            build_requirements(manifest, self.license_register)

    def test_malformed_manifest_source_entry_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "objects with dataset IDs"):
            build_requirements({"sources": [None]}, self.license_register)

    def test_missing_source_register_mapping_fails_closed(self):
        manifest = {"sources": [{"id": "unmapped-dataset"}]}
        with self.assertRaisesRegex(ValueError, "no source-license-register mapping"):
            build_requirements(manifest, self.license_register)

    def test_missing_source_register_entry_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "entry is missing"):
            build_requirements(self.manifest, {"datasets": {}})

    def test_generation_is_deterministic(self):
        first = build_requirements(self.manifest, self.license_register)
        second = build_requirements(self.manifest, self.license_register)
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
