import json, unittest
from pathlib import Path
from research.datasets.validate_source_manifest import validate_manifest, EXPECTED_PRIVATE_SNAPSHOT, EXPECTED_SOURCE_DECLARATIONS, EXPECTED_UPSTREAM_IDENTITIES, reject_duplicate_json_keys

MANIFEST=Path("data/research/dataset_source_manifest_2026-12-12.json")

class SourceManifestTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_checked_in_manifest_passes(self):
        self.assertEqual(validate_manifest(self.data),[])

    def test_duplicate_json_keys_are_rejected_at_nested_levels(self):
        with self.assertRaisesRegex(ValueError,"Duplicate JSON object key"):
            json.loads('{"sources":[{"id":"a","nested":{"status":"pending","status":"approved"}}]}',
                       object_pairs_hook=reject_duplicate_json_keys)

    def test_non_object_manifest_is_reported_without_exception(self):
        self.assertEqual(validate_manifest([]),["Manifest must be a JSON object."])

    def test_malformed_snapshot_and_source_entries_are_reported_without_exception(self):
        self.data["snapshot"]="not-an-object"
        self.data["sources"].append("not-an-object")
        errors=validate_manifest(self.data)
        self.assertTrue(any("snapshot must be an object" in x for x in errors))
        self.assertTrue(any("sources[8] must be an object" in x for x in errors))

    def test_malformed_unimorph_lineage_groups_are_reported_without_exception(self):
        uni=next(x for x in self.data["sources"] if x["id"]=="unimorph")
        uni["lineage_groups"]="not-an-array"
        self.assertTrue(any("lineage_groups must be an array of objects" in x for x in validate_manifest(self.data)))

    def test_non_string_source_id_is_reported_without_exception(self):
        self.data["sources"][0]["id"]=[]
        self.assertTrue(any("sources[0].id must be a non-empty string" in x for x in validate_manifest(self.data)))

    def test_missing_etymology_licence_id_is_reported_without_exception(self):
        source=next(x for x in self.data["sources"] if x["id"]=="etymology_db")
        del source["licence_id"]
        self.assertTrue(any("licenses must remain explicitly separate" in x for x in validate_manifest(self.data)))

    def test_malformed_etymology_taxonomy_is_reported_without_exception(self):
        source=next(x for x in self.data["sources"] if x["id"]=="etymology_db")
        source["boku_scope_relation_taxonomy"]["symmetric_relation_types"]=None
        self.assertTrue(any("symmetric relation list does not match" in x for x in validate_manifest(self.data)))

    def test_duplicate_unimorph_feature_lineage_declarations_are_rejected(self):
        uni=next(x for x in self.data["sources"] if x["id"]=="unimorph")
        uni["lineage_groups"].append(dict(uni["lineage_groups"][0]))
        self.assertTrue(any("unique string feature declarations" in x for x in validate_manifest(self.data)))

    def test_duplicate_etymology_taxonomy_labels_are_rejected(self):
        source=next(x for x in self.data["sources"] if x["id"]=="etymology_db")
        source["boku_scope_relation_taxonomy"]["symmetric_relation_types"].append("cognate_of")
        self.assertTrue(any("must contain unique string labels" in x for x in validate_manifest(self.data)))
        source["boku_scope_relation_taxonomy"]["symmetric_relation_types"].pop()
        source["boku_scope_relation_taxonomy"]["structural_relation_types"].append("group_affix_root")
        self.assertTrue(any("must contain unique string labels" in x for x in validate_manifest(self.data)))

    def test_private_dataset_snapshot_identity_is_pinned(self):
        for field,expected in EXPECTED_PRIVATE_SNAPSHOT.items():
            original=self.data["snapshot"][field]
            self.data["snapshot"][field]="changed" if isinstance(expected,str) else expected+1
            errors=validate_manifest(self.data)
            self.assertTrue(any("snapshot.{}".format(field) in error for error in errors),
                            msg="Snapshot identity mutation was not rejected: {}".format(field))
            self.data["snapshot"][field]=original

    def test_private_payload_and_production_gates_cannot_be_open(self):
        self.data["snapshot"]["raw_payloads_committed_to_public_boku"]=True
        self.assertTrue(any("Raw private payloads" in x for x in validate_manifest(self.data)))
        self.data["snapshot"]["raw_payloads_committed_to_public_boku"]=False
        self.data["snapshot"]["production_import_authorized"]=True
        self.assertTrue(any("Production import" in x for x in validate_manifest(self.data)))

    def test_morphynet_cognet_enrichment_dependency_is_recorded(self):
        source=next(x for x in self.data["sources"] if x["id"]=="morphynet")
        dependency="CogNet v2.0 (strong historical candidate for MorphyNet derivation enrichment; exact build-input release not proven)"
        self.assertIn(dependency,source["upstream_data_dependencies"])
        source["upstream_data_dependencies"].remove(dependency)
        self.assertTrue(any("CogNet derivation-enrichment dependency" in x for x in validate_manifest(self.data)))

    def test_unimorph_derivation_lineage_cannot_claim_independent_support(self):
        uni=next(x for x in self.data["sources"] if x["id"]=="unimorph")
        uni["lineage_groups"][0]["independent_corroboration"]=True
        self.assertTrue(any("independent corroboration" in x for x in validate_manifest(self.data)))

    def test_all_eight_research_dispositions_are_pinned(self):
        for source in self.data["sources"]:
            sid=source["id"]
            original=source["status"]
            source["status"]="approved"
            errors=validate_manifest(self.data)
            self.assertTrue(any(sid in error and "status" in error for error in errors),
                            msg="Disposition mutation was not rejected: {}".format(sid))
            source["status"]=original

    def test_all_eight_source_names_attributions_and_lineages_are_pinned(self):
        for source in self.data["sources"]:
            sid=source["id"]
            for field,index in (("name",0),("attribution",1),("lineage_group",2)):
                original=source[field]
                source[field]="changed declaration"
                errors=validate_manifest(self.data)
                self.assertTrue(any(sid in error for error in errors),
                                msg="Mutation was not rejected: {} / {}".format(sid,field))
                source[field]=original

    def test_exact_upstream_snapshot_metadata_is_pinned(self):
        for sid,fields in EXPECTED_UPSTREAM_IDENTITIES.items():
            source=next(x for x in self.data["sources"] if x["id"]==sid)
            for field,expected in fields.items():
                original=source[field]
                source[field]=({"tampered": True} if isinstance(expected,dict) else
                               expected+["tampered"] if isinstance(expected,list) else
                               "0"*64 if "sha256" in field else
                               "0"*40 if "commit" in field else
                               "changed" if isinstance(expected,str) else expected+1)
                self.assertTrue(any(
                    "{}: {} differs".format(sid,field) in error
                    for error in validate_manifest(self.data)
                ))
                source[field]=original

    def test_all_eight_licence_identifiers_are_pinned(self):
        source=next(x for x in self.data["sources"] if x["id"]=="open_english_wordnet")
        source["licence_id"]="CC-BY-SA-3.0"
        self.assertTrue(any("licence_id differs" in x for x in validate_manifest(self.data)))

    def test_all_eight_human_readable_licences_are_pinned(self):
        for source in self.data["sources"]:
            original=source["licence"]
            source["licence"]="MIT"
            self.assertTrue(any(
                "{}: licence description differs".format(source["id"]) in error
                for error in validate_manifest(self.data)
            ))
            source["licence"]=original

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

    def test_morphoseg_historical_val_identity_is_pinned_and_excluded(self):
        source=next(x for x in self.data["sources"] if x["id"]=="morphoseg")
        extra=source["normalization_coverage"]["extra_val"]
        self.assertEqual(extra["status"],"historical_upstream_val_excluded_pending_role_review")
        self.assertFalse(extra["raw_rows_exported"])
        self.assertTrue(extra["upstream_identity"]["identity_verified"])
        self.assertEqual(extra["upstream_identity"]["sha256"],
          "83324245b4bd2ff75a322132a7b2cc0a9b1de7f7ae365528827d0c5f0a71ffdb")
        self.assertEqual(extra["upstream_identity"]["revision"],
          "91d52022c47ffb61509ff7e1868bb9a05dd1ab4d")
        self.assertEqual(extra["upstream_identity"]["path"],"data/val-00000-of-00001.parquet")
        self.assertFalse(extra["upstream_identity"]["current_configured_split"])
        self.assertIn("91d52022c47ffb61509ff7e1868bb9a05dd1ab4d",
          extra["upstream_identity"]["url"])
        extra["upstream_identity"]["sha256"]="0"*64
        self.assertTrue(any("MorphoSeg historical val SHA-256" in x for x in validate_manifest(self.data)))

    def test_linguabase_group_resources_remain_unapproved_and_aggregate_only(self):
        source=next(x for x in self.data["sources"] if x["id"]=="linguabase")
        preview=source["normalization_coverage"]["group_resource_preview"]
        self.assertEqual(preview["resource_counts"]["total"],465485)
        self.assertFalse(preview["automatic_approval"])
        self.assertEqual(preview["audience_review_status"],"pending")
        self.assertFalse(preview["raw_group_payloads_exported"])
        preview["automatic_approval"]=True
        self.assertTrue(any("never be automatically approved" in x for x in validate_manifest(self.data)))

    def test_linguabase_clue_bundles_remain_unapproved_and_text_free(self):
        source=next(x for x in self.data["sources"] if x["id"]=="linguabase")
        preview=source["normalization_coverage"]["clue_bundle_preview"]
        self.assertEqual(preview["total_bundles"],60097)
        self.assertEqual(preview["locator_hash_review_queue_items"],17176)
        self.assertTrue(preview["all_bundles_needs_review"])
        self.assertEqual(preview["audience_review_status"],"pending")
        self.assertFalse(preview["raw_clue_text_exported"])
        preview["raw_clue_text_exported"]=True
        self.assertTrue(any("Raw Linguabase clue text" in x for x in validate_manifest(self.data)))

    def test_linguabase_semantic_preview_counts_and_review_status_reconcile(self):
        source=next(x for x in self.data["sources"] if x["id"]=="linguabase")
        preview=source["normalization_coverage"]["semantic_preview"]
        counts=preview["assertion_counts"]
        self.assertEqual(counts["total_assertions"],3781826)
        self.assertEqual(counts["candidate_status_assertions"]+counts["insufficient_evidence_assertions"],3781826)
        self.assertEqual(counts["insufficient_evidence_assertions"],658942)
        self.assertEqual(preview["locator_hash_review_queue_items"],32264)
        self.assertFalse(preview["automatic_approval"])
        self.assertFalse(preview["raw_lexical_forms_or_payloads_exported"])
        counts["insufficient_evidence_assertions"]=0
        self.assertTrue(any("review-only totals" in x for x in validate_manifest(self.data)))

    def test_catvar_remains_release_gated(self):
        source=next(x for x in self.data["sources"] if x["id"]=="catvar")
        source["status"]="available"
        self.assertTrue(any("CatVar must remain blocked" in x for x in validate_manifest(self.data)))

if __name__=="__main__":
    unittest.main()
