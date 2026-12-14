#!/usr/bin/env python3
"""Validate research dataset provenance and feature-specific lineage declarations."""
from __future__ import annotations
import argparse, json, re
from pathlib import Path

def reject_duplicate_json_keys(pairs):
    result={}
    for key,value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON object key: {key}")
        result[key]=value
    return result

EXPECTED_PRIVATE_SNAPSHOT={
    "private_huggingface_repository":"Gwizdo/Boku-Datasets",
    "revision":"7251b0194967b607fb8126efce2d09b7c068e7ca",
    "audited_at":"2026-12-12",
}
EXPECTED_IDS={
    "catvar","fixie","etymology_db","linguabase","morphoseg",
    "morphynet","open_english_wordnet","unimorph",
}
EXPECTED_SOURCE_DECLARATIONS={
 "catvar":("CatVar 2.1","Habash & Dorr (2003), CatVar 2.1","catvar"),
 "fixie":("Fixie English Morpheme Segmentation Lexicon","Fixie Tools (2026), DOI 10.5281/zenodo.24264741; derived from MorphyNet by Batsuren, Bella & Giunchiglia (2021)","morphynet-unimorph-english-derivations"),
 "etymology_db":("Etymology-DB","Etymology-DB project; Wiktionary-derived data","wiktionary-etymology"),
 "linguabase":("Linguabase","Linguabase project (provenance retained internally)","linguabase"),
 "morphoseg":("MorphoSeg English","browndw/morphoseg-en and Prazak et al. (2021), DOI 10.5281/zenodo.5172856","morphoseg-wiktionary"),
 "morphynet":("MorphyNet English derivational forms","Batsuren, Bella & Giunchiglia (2021), DOI 10.18653/v1/2021.sigmorphon-1.5; English Wiktionary provenance","morphynet-unimorph-english-derivations"),
 "open_english_wordnet":("Open English WordNet","Princeton WordNet and Open English WordNet team","open-english-wordnet"),
 "unimorph":("UniMorph English","UniMorph English repository and source attribution in its README","mixed"),
}
EXPECTED_UPSTREAM_IDENTITIES={
 "catvar":{
  "upstream_repository":"https://github.com/nizarhabash1/catvar",
  "upstream_default_branch":"master",
  "upstream_commit":"849925e11458ee59c77175759a21d023698d2255",
  "upstream_file_blob_shas":{
   "catvar21.signed":"7d3c11b6e71425a35a1fba555595931ff334eedc",
   "catvar2.prep.signed":"9e51f3d3699d8c7f2666d13c98fec0e913f4f29f",
   "English-Morph.txt":"42412416fce41d6bc5e26c395e2c7c9e992334f5",
  },
 },
 "morphynet":{
  "upstream_repository":"https://github.com/kbatsuren/MorphyNet",
  "upstream_default_branch":"main",
  "upstream_commit":"378144f64df58c78db5245af19d16a511ccecf3a",
  "upstream_file_blob_shas":{
   "eng/eng.derivational.v1.tsv":"fb0955d1a7b02f03e3e289555137d692ad972127",
   "eng/eng.inflectional.v1.tsv":"e6554a86035c5a68935236e650dabf97c3611054",
  },
  "upstream_dependencies":[{
   "id":"cognet",
   "version":"v2.0",
   "repository":"https://github.com/kbatsuren/CogNet",
   "historical_candidate_commit":"819c3aeb373ec66621a7ea6b74ff082a91d8b03a",
   "current_reference_commit":"1601560b85a27bd42f1b463ccb9a2e4d2cab41d1",
   "archive_path":"CogNet-v2.0.zip",
   "archive_git_blob_sha":"b09638b53749e78a643859e8aad63eb7970efe3d",
   "archive_size_bytes":47162529,
   "license":"CC BY-NC-SA 4.0",
   "role":"Cognate evidence used by MorphyNet derivation enrichment",
   "paper_reported_english_enrichment":"3% (reported by MorphyNet paper; not a row count)",
   "row_level_source_flag_available":False,
   "exact_historical_release_used_by_morphynet":"not proven; v2.0 is a strong historical candidate because its 8.1 million-pair scale matches the paper"
  }],
  "public_distribution_gate":"Do not import the English derivation file into Boku until the CogNet CC BY-NC-SA 4.0 compatibility and Boku's non-commercial status are reviewed. Non-commercial use may be possible under CogNet terms; commercial use is not cleared. MorphyNet's six-column derivation rows do not provide a documented per-row CogNet-enrichment/source marker, so affected rows cannot currently be isolated."
 },
 "unimorph":{
  "upstream_repository":"https://github.com/unimorph/eng",
  "upstream_default_branch":"master",
  "upstream_commit":"66e0e9e8e2dcd196da081a25a48e5c1fe3d8b49b",
  "upstream_file_blob_shas":{
   "eng":"8eae5ed242e87e50f6bd182133277f50fe93cef3",
   "eng.args":"aa1f9e975d810038d7611e8eccf3c6145fbb3838",
   "eng.derivations.tsv":"16f721ea85638b32cde27b20ead61365df38d078",
   "eng.segmentations":"b1db231a4427de06992cbf590abc6326188dfc5b",
  },
 },
 "linguabase":{
  "upstream_repository":"https://huggingface.co/datasets/linguabase/linguabase",
  "upstream_commit":"5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e",
  "upstream_release":"v1.1 (November 2026)",
  "previous_release":"v1.0 (June 2026)",
  "previous_release_commit":"7530924830447516554bc9643d7b7b90ef6d3dd3",
  "private_mirror_version_status":"modified_or_mixed_not_byte_identical_to_v1_0_or_v1_1",
  "private_mirror_verification":{
   "repository":"Gwizdo/Boku-Datasets",
   "revision":"7251b0194967b607fb8126efce2d09b7c068e7ca",
   "workflow_run_id":49257969714,
   "private_files_compared":60,
   "v1_0_files_byte_identical":8,
   "v1_1_files_byte_identical":20,
   "identical_in_both_releases":8,
   "v1_0_only":0,
   "v1_1_only":12,
   "neither_release_or_modified":40,
   "verification_scope":"File-level SHA-256 for Git LFS objects and Git blob SHA-1 for ordinary files. The private snapshot is not a byte-identical copy of either pinned release."
  },
  "upstream_zenodo_concept_doi":"10.5281/zenodo.20788427",
  "related_words_release_repository":"https://github.com/michaeldouma/linguabase",
  "related_words_release_tag":"v1.1.0",
  "related_words_release_commit":"348785ea6e388c186eadf2b25fbd4c16131efad0",
  "related_words_release_assets":{
   "related-words.txt":"sha256:1c6ee05c2384c845f8b5a57dc215df8bcbdc82aa7ee43a89df2b19948c956dbb",
   "related-words-400k.txt.gz":"sha256:587589807691a40c682951b28efe30800970e23e8380fa488350530878a59152",
   "related-words-deep.txt.gz":"sha256:1f012d72523aefce9610f04225a2318cb6c397fcae0c9c39f812db1f023f5cca",
  },
 },
 "fixie":{
  "upstream_version":"1.0",
  "upstream_zenodo_record_id":24264741,
  "upstream_zenodo_publication_date":"2026-11-15",
  "upstream_zenodo_file_metadata":[
   {"key":"fixie-morpheme-segmentations.csv","size_bytes":434767,"zenodo_md5":"md5:1dd013695c252a271b922484c2fd3eb1","sha256":"b2f0f6213cd735e0472e6fb97d6bd9c89cd3d6a56ba6ab407437775a0fbdf29f"},
   {"key":"fixie-morpheme-affixes.csv","size_bytes":11164,"zenodo_md5":"md5:d98ab2ab918beee32d2604007f121ce8","sha256":"13ead6131452556e07eaa5babfd61625a623354d5cf87e0643efcc22007c7d31"},
   {"key":"morphology-lexicon.json","size_bytes":706547,"zenodo_md5":"md5:3dad8b302c21becba4d0f39bf6c74db4","sha256":"5666b87c2f35d8a484a5fb3b0277c2e8922a212bb3593fc643c457201790d682"},
   {"key":"README.md","size_bytes":3453,"zenodo_md5":"md5:f34103b15a19f90cf85b194a4e5e759d","sha256":"4d9f2a6df5042f6157a6166f4656092693ca53df9bcbf4c020f9344551d724c0"}
  ],
  "upstream_doi":"10.5281/zenodo.24264741",
  "upstream_repository":"https://huggingface.co/datasets/rodrigolmirco/english-morpheme-segmentation",
  "publisher_dataset_page":"https://ling.fixie.tools/morphology/data",
  "segmentation_rows":8740,
  "affix_sense_rows":171,
  "upstream_commit":"fd619a80317b66db947ca4a2b86b62dcb657c1ea",
  "private_mirror_verification":{
   "repository":"Gwizdo/Boku-Datasets",
   "revision":"7251b0194967b607fb8126efce2d09b7c068e7ca",
   "workflow_run_id":49258928524,
   "files_compared":3,
   "files_matched":3,
   "files_mismatched":0,
   "verification_scope":"All three source files in the private Fixie folder match the public Hugging Face repository's immutable commit byte-for-byte using Git blob SHA-1."
  },
 },
 "morphoseg":{
  "upstream_doi":"10.5281/zenodo.5172856",
  "processed_dataset_repository":"https://huggingface.co/datasets/browndw/morphoseg-en",
  "upstream_repository":"https://huggingface.co/datasets/browndw/morphoseg-en",
  "upstream_commit":"b09130939d0e3fa453e50e80617f9383a0e6fd29",
  "upstream_file_sha256":{
   "data/train-00000-of-00001.parquet":"71da0f94b1844029f2214b364eea6294280193849076f14001fec007670e0d6f",
   "data/validation-00000-of-00001.parquet":"d6f6b8fca7f3d4e37a60dd79c50b58a224a6a99145471e2c15426406130bafc0",
   "data/test-00000-of-00001.parquet":"6268a6db402741ee8cef0c1e71fa29135d62eed4f827e2a424870ca0b196bf60",
  },
  "private_mirror_verification":{
   "repository":"Gwizdo/Boku-Datasets",
   "revision":"7251b0194967b607fb8126efce2d09b7c068e7ca",
   "workflow_run_id":49254299079,
   "canonical_current_splits_byte_identical":True,
   "separately_pinned_historical_val_byte_identical":True,
   "verified_files":4,
   "verification_scope":"SHA-256 comparison of private mirror Parquet bytes against upstream Hugging Face LFS identities; historical val uses its separately pinned older source commit."
  },
 },
 "etymology_db":{
  "upstream_repository":"https://github.com/droher/etymology-db",
  "upstream_commit":"35bf42b83b5911e7778e3ed0d0837dc9d12537f9",
  "upstream_parquet_sha256":"8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1",
  "upstream_parquet_bytes":140335454,
  "upstream_parquet_rows":4222599,
 },
 "open_english_wordnet":{
  "version":"2025-edition",
  "upstream_commit":"dc343f2683279ecbb13fab4e2fd778d7b162d287",
  "upstream_archive_sha256":"7d749f6e2c39e6970e4997839dcf6e42fd281f3c2fae0171d2192bae8cfa4b51",
 },
}
SHARED_DERIVATION_LINEAGE="morphynet-unimorph-english-derivations"
MORPHOSEG_HISTORICAL_VAL_SHA256="83324245b4bd2ff75a322132a7b2cc0a9b1de7f7ae365528827d0c5f0a71ffdb"
MORPHOSEG_HISTORICAL_VAL_COMMIT="91d52022c47ffb61509ff7e1868bb9a05dd1ab4d"
UNIMORPH_FEATURE_LINEAGES={
    "derivation_reformat":SHARED_DERIVATION_LINEAGE,
    "inflection_paradigms":"unimorph-english-inflection",
    "segmentation":"unimorph-english-segmentation",
}
EXPECTED_MORPHYNET_COGNET_DEPENDENCY="CogNet v2.0 (strong historical candidate for MorphyNet derivation enrichment; exact build-input release not proven)"
EXPECTED_SOURCE_STATUSES={
 "catvar":"blocked_pending_osl_external_deployment_and_embedded_source_rights_review",
 "fixie":"available",
 "etymology_db":"normalization_preview_passed_review_pending",
 "linguabase":"available",
 "morphoseg":"official_splits_verified_historical_val_identity_verified_excluded_role_unresolved",
 "morphynet":"available",
 "open_english_wordnet":"verified_exact_2025_edition",
 "unimorph":"available",
}
EXPECTED_LICENCES={
    "catvar":"Open Software License 1.1",
    "fixie":"CC BY-SA 3.0",
    "etymology_db":"CC BY-SA 3.0 for data; Apache 2.0 for code",
    "linguabase":"CC0 1.0 Universal",
    "morphoseg":"CC BY-SA 3.0",
    "morphynet":"CC BY-SA 3.0",
    "open_english_wordnet":"CC BY 4.0",
    "unimorph":"CC BY-SA 3.0",
}
EXPECTED_LICENCE_IDS={
    "catvar":"OSL-1.1",
    "fixie":"CC-BY-SA-3.0",
    "etymology_db":"CC-BY-SA-3.0-data;Apache-2.0-code",
    "linguabase":"CC0-1.0",
    "morphoseg":"CC-BY-SA-3.0",
    "morphynet":"CC-BY-SA-3.0",
    "open_english_wordnet":"CC-BY-4.0",
    "unimorph":"CC-BY-SA-3.0",
}

def validate_manifest(data):
    errors=[]
    if not isinstance(data,dict):
        return ["Manifest must be a JSON object."]
    if data.get("schema_version")!="1.0.0":
        errors.append("Unsupported or missing manifest schema_version.")
    snapshot=data.get("snapshot")
    if not isinstance(snapshot,dict):
        errors.append("snapshot must be an object.")
        snapshot={}
    revision=snapshot.get("revision","")
    if not re.fullmatch(r"[0-9a-f]{40}",revision):
        errors.append("snapshot.revision must be a full 40-character commit SHA.")
    for field,expected_value in EXPECTED_PRIVATE_SNAPSHOT.items():
        if snapshot.get(field)!=expected_value:
            errors.append(f"snapshot.{field} differs from the pinned private dataset audit snapshot.")
    if snapshot.get("raw_payloads_committed_to_public_boku") is not False:
        errors.append("Raw private payloads must remain uncommitted.")
    if snapshot.get("production_import_authorized") is not False:
        errors.append("Production import must remain unauthorized in this research manifest.")
    sources=data.get("sources")
    if not isinstance(sources,list):
        return errors+["sources must be an array."]
    by_id={}
    for index,source in enumerate(sources):
        if not isinstance(source,dict):
            errors.append(f"sources[{index}] must be an object.")
            continue
        sid=source.get("id")
        if not isinstance(sid,str) or not sid.strip():
            errors.append(f"sources[{index}].id must be a non-empty string.")
            continue
        if sid in by_id:
            errors.append(f"Duplicate source id: {sid}.")
        by_id[sid]=source
        for field in ("name","licence","licence_id","attribution","lineage_group","status"):
            if not source.get(field):
                errors.append(f"{sid}: missing required {field}.")
        if sid in EXPECTED_SOURCE_STATUSES and source.get("status")!=EXPECTED_SOURCE_STATUSES[sid]:
            errors.append(f"{sid}: status differs from the reviewed research disposition.")
        if sid in EXPECTED_SOURCE_DECLARATIONS:
            expected_name,expected_attribution,expected_lineage=EXPECTED_SOURCE_DECLARATIONS[sid]
            if source.get("name")!=expected_name:
                errors.append(f"{sid}: source name differs from the reviewed declaration.")
            if source.get("attribution")!=expected_attribution:
                errors.append(f"{sid}: attribution differs from the reviewed source declaration.")
            if source.get("lineage_group")!=expected_lineage:
                errors.append(f"{sid}: lineage_group differs from the reviewed source declaration.")
        if sid in EXPECTED_UPSTREAM_IDENTITIES:
            for field,expected_value in EXPECTED_UPSTREAM_IDENTITIES[sid].items():
                if source.get(field)!=expected_value:
                    errors.append(f"{sid}: {field} differs from the pinned upstream identity.")
        if sid in EXPECTED_LICENCE_IDS and source.get("licence_id")!=EXPECTED_LICENCE_IDS[sid]:
            errors.append(f"{sid}: licence_id differs from the reviewed source licence declaration.")
        if sid in EXPECTED_LICENCES and source.get("licence")!=EXPECTED_LICENCES[sid]:
            errors.append(f"{sid}: licence description differs from the reviewed source licence declaration.")
        if not isinstance(source.get("features"),list) or not source["features"]:
            errors.append(f"{sid}: features must be a non-empty array.")
        if not isinstance(source.get("cautions"),list) or not source["cautions"]:
            errors.append(f"{sid}: cautions must be a non-empty array.")
        if sid in {"fixie","etymology_db","morphoseg","morphynet","open_english_wordnet","unimorph"}:
            deps=source.get("upstream_data_dependencies")
            if not isinstance(deps,list) or not deps or not all(isinstance(x,str) and x.strip() for x in deps):
                errors.append(f"{sid}: upstream_data_dependencies must be a non-empty string array.")
    if set(by_id)!=EXPECTED_IDS:
        errors.append("Source IDs mismatch: missing="+",".join(sorted(EXPECTED_IDS-set(by_id)))+
                      "; unexpected="+",".join(sorted(set(by_id)-EXPECTED_IDS))+".")
    for sid in ("fixie","morphynet"):
        if sid in by_id and by_id[sid]["lineage_group"]!=SHARED_DERIVATION_LINEAGE:
            errors.append(f"{sid}: derivation lineage must match {SHARED_DERIVATION_LINEAGE}.")
    if "morphynet" in by_id:
        deps=by_id["morphynet"].get("upstream_data_dependencies",[])
        if EXPECTED_MORPHYNET_COGNET_DEPENDENCY not in deps:
            errors.append("morphynet: CogNet derivation-enrichment dependency and unresolved release identity must be recorded.")
    if {"morphynet","morphoseg","etymology_db"}.issubset(by_id):
        if "Wiktionary" not in by_id["morphynet"].get("upstream_data_dependencies",[]):
            errors.append("morphynet: shared Wiktionary upstream dependency is not recorded.")
        if "Wiktionary" not in by_id["morphoseg"].get("upstream_data_dependencies",[]):
            errors.append("morphoseg: shared Wiktionary upstream dependency is not recorded.")
        if "Wiktionary" not in by_id["etymology_db"].get("upstream_data_dependencies",[]):
            errors.append("etymology_db: Wiktionary upstream dependency is not recorded.")
    if "unimorph" in by_id:
        uni=by_id["unimorph"]
        lineage_groups=uni.get("lineage_groups",[])
        if not isinstance(lineage_groups,list) or not all(isinstance(x,dict) for x in lineage_groups):
            errors.append("unimorph: lineage_groups must be an array of objects.")
            lineage_groups=[]
        features=[x.get("feature") for x in lineage_groups]
        if (not all(isinstance(feature,str) for feature in features) or
            len(features)!=len(set(features))):
            errors.append("unimorph: lineage_groups must contain unique string feature declarations.")
        mapping={x.get("feature"):x.get("lineage_group") for x in lineage_groups}
        if uni.get("lineage_group")!="mixed":
            errors.append("unimorph: dataset-wide lineage_group must be 'mixed'.")
        if mapping!=UNIMORPH_FEATURE_LINEAGES:
            errors.append("unimorph: feature-specific lineage map does not match normalizer assertions.")
        deriv=[x for x in lineage_groups if x.get("feature")=="derivation_reformat"]
        if deriv and deriv[0].get("independent_corroboration") is not False:
            errors.append("unimorph derivation must not claim independent corroboration of MorphyNet/Fixie.")
    if "etymology_db" in by_id:
        ety=by_id["etymology_db"]
        lic=ety.get("licence_id")
        if lic!="CC-BY-SA-3.0-data;Apache-2.0-code":
            errors.append("Etymology-DB data and code licenses must remain explicitly separate.")
        taxonomy=ety.get("boku_scope_relation_taxonomy")
        if not isinstance(taxonomy,dict):
            errors.append("Etymology-DB relation taxonomy must be an object.")
            taxonomy={}
        if taxonomy.get("boku_scope_relation_types_observed")!=29:
            errors.append("Etymology-DB Boku-scoped relation taxonomy must declare 29 observed labels.")
        if taxonomy.get("adapter_preserves_upstream_labels_verbatim") is not True:
            errors.append("Etymology-DB adapter must preserve upstream relation labels verbatim.")
        symmetric=taxonomy.get("symmetric_relation_types")
        if (not isinstance(symmetric,list) or
            not all(isinstance(label,str) for label in symmetric) or
            len(symmetric)!=len(set(symmetric))):
            errors.append("Etymology-DB symmetric relation list must contain unique string labels.")
        if (not isinstance(symmetric,list) or
            not all(isinstance(label,str) for label in symmetric) or
            set(symmetric)!={"cognate_of","doublet_with","etymologically_related_to"}):
            errors.append("Etymology-DB symmetric relation list does not match adapter policy.")
        structural=taxonomy.get("structural_relation_types")
        if (not isinstance(structural,list) or
            not all(isinstance(label,str) for label in structural) or
            len(structural)!=len(set(structural))):
            errors.append("Etymology-DB structural relation list must contain unique string labels.")
        if (not isinstance(structural,list) or
            not all(isinstance(label,str) for label in structural) or
            set(structural)!={"group_affix_root","group_derived_root","group_related_root"}):
            errors.append("Etymology-DB structural relation list does not match adapter policy.")
        if "has_prefix_with_root" not in taxonomy.get("ambiguous_relation_labels",[]):
            errors.append("Etymology-DB ambiguous has_prefix_with_root label must remain flagged.")
    if "catvar" in by_id and by_id["catvar"].get("status")!="blocked_pending_osl_external_deployment_and_embedded_source_rights_review":
        errors.append("CatVar must remain blocked pending OSL-1.1 external-deployment and embedded-source rights review.")
    if "linguabase" in by_id:
        coverage=by_id["linguabase"].get("normalization_coverage") or {}
        groups=coverage.get("group_resource_preview") or {}
        expected_group_total=sum((groups.get("resource_counts") or {}).get(k,0) for k in (
            "category_antonym_group_resources","category_group_core","category_group_full",
            "category_group_loose","opposite_topic_pair_resources","topic_group_resources"))
        if groups:
            if groups.get("schema_validation_failures")!=0:
                errors.append("Linguabase group-resource preview must have zero schema failures.")
            if groups.get("structural_review_queue_items")!=0:
                errors.append("Linguabase group-resource structural review queue count changed; refresh the audit.")
            if (groups.get("resource_counts") or {}).get("total")!=expected_group_total:
                errors.append("Linguabase group-resource total does not equal its resource-type counts.")
            if groups.get("automatic_approval") is not False:
                errors.append("Linguabase group resources must never be automatically approved.")
            if groups.get("audience_review_status")!="pending":
                errors.append("Linguabase group resources must remain audience-review pending.")
            if groups.get("raw_group_payloads_exported") is not False:
                errors.append("Raw Linguabase group payloads must not be exported.")
        semantic=coverage.get("semantic_preview") or {}
        if semantic:
            counts=semantic.get("assertion_counts") or {}
            expected_total=sum(counts.get(k,0) for k in (
                "antonym","association","sense_association","sense_label"))
            expected_review=sum(counts.get(k,0) for k in (
                "antonym_review_only","association_review_only",
                "sense_association_review_only","sense_label_review_only"))
            if semantic.get("schema_validation_failures")!=0:
                errors.append("Linguabase semantic preview must have zero schema failures.")
            if counts.get("total_assertions")!=expected_total:
                errors.append("Linguabase semantic assertion total does not equal per-kind counts.")
            if counts.get("candidate_status_assertions",0)+counts.get("insufficient_evidence_assertions",0)!=expected_total:
                errors.append("Linguabase semantic candidate and insufficient-evidence totals do not reconcile.")
            if counts.get("insufficient_evidence_assertions")!=expected_review:
                errors.append("Linguabase semantic review-only totals do not equal per-kind review counts.")
            if semantic.get("automatic_approval") is not False:
                errors.append("Linguabase semantic assertions must never be automatically approved.")
            if semantic.get("raw_lexical_forms_or_payloads_exported") is not False:
                errors.append("Raw Linguabase semantic forms and payloads must not be exported.")
            if semantic.get("local_semantic_relation_jsonl_written") is not False:
                errors.append("Linguabase semantic relation JSONL must remain runner-local and absent from the preview artifact.")
        clues=coverage.get("clue_bundle_preview") or {}
        if clues:
            if clues.get("total_bundles")!=clues.get("core_bundles",0)+clues.get("full_bundles",0):
                errors.append("Linguabase clue-bundle total does not equal core plus full bundles.")
            if clues.get("schema_validation_failures")!=0:
                errors.append("Linguabase clue-bundle preview must have zero schema failures.")
            if clues.get("all_bundles_needs_review") is not True:
                errors.append("All Linguabase clue bundles must remain needs_review.")
            if clues.get("audience_review_status")!="pending":
                errors.append("Linguabase clue bundles must remain audience-review pending.")
            if clues.get("raw_clue_text_exported") is not False:
                errors.append("Raw Linguabase clue text must not be exported.")
    if "morphoseg" in by_id:
        extra=(by_id["morphoseg"].get("normalization_coverage") or {}).get("extra_val") or {}
        upstream=extra.get("upstream_identity") or {}
        if extra.get("status")!="historical_upstream_val_excluded_pending_role_review":
            errors.append("MorphoSeg historical val file must remain separate from current official splits pending role review.")
        if extra.get("raw_rows_exported") is not False:
            errors.append("MorphoSeg historical val raw rows must remain excluded from public exports.")
        if upstream.get("identity_verified") is not True:
            errors.append("MorphoSeg historical val upstream identity must remain verified.")
        if upstream.get("sha256")!=MORPHOSEG_HISTORICAL_VAL_SHA256:
            errors.append("MorphoSeg historical val SHA-256 does not match the verified upstream file.")
        if upstream.get("revision")!=MORPHOSEG_HISTORICAL_VAL_COMMIT:
            errors.append("MorphoSeg historical val upstream commit does not match the verified file history.")
        if upstream.get("current_configured_split") is not False:
            errors.append("MorphoSeg historical val must not be treated as a current configured split.")
    return errors

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--manifest",default="data/research/dataset_source_manifest_2026-12-12.json")
    args=ap.parse_args()
    data=json.loads(Path(args.manifest).read_text(encoding="utf-8"),object_pairs_hook=reject_duplicate_json_keys)
    errors=validate_manifest(data)
    if errors:
        raise SystemExit("\n".join(errors))
    print(json.dumps({"valid":True,"source_count":len(data["sources"]),
                      "source_revision":data["snapshot"]["revision"],
                      "unimorph_lineage_groups":len(next(x for x in data["sources"] if x["id"]=="unimorph").get("lineage_groups",[]))},indent=2))

if __name__=="__main__":
    main()
