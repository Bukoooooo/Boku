import unittest
import json
from research.datasets.validate_legacy_source_manifest import validate, NOTICE_MARKERS, EXPECTED_SOURCE_IDENTITY, EXPECTED_RIGHTS_STATUS, EXPECTED_NOTICE_STATUS, EXPECTED_SYLLPOS_PRONOUNCING_CANDIDATE, reject_duplicate_json_keys

def valid_source(sid,status="notice_present"):
 licenses={"top_english_wordlists":"CC BY 3.0",
           "simple_english_dictionary":"MIT","tushar_dictionary":"MIT",
           "pysyllables":"MIT",
           "cmudict":"Carnegie Mellon University redistribution licence (custom terms)",
           "syllpos":"MIT","wordnet_db":"Princeton WordNet licence"}
 repository,revision=EXPECTED_SOURCE_IDENTITY[sid]
 record={"id":sid,"name":sid,"repository":repository,
         "reviewed_revision":revision,"license":licenses[sid],"license_evidence":"verified",
         "use_in_boku":"fixture","rights_status":status,"notice_status":"present","notes":["fixture note"]}
 if sid=="syllpos":
  from research.datasets.validate_legacy_source_manifest import EXPECTED_SYLLPOS_GENERATOR, EXPECTED_SYLLPOS_BROWN_REGISTRY, EXPECTED_SYLLPOS_PRONOUNCING_CANDIDATE
  record["generation_script"]=EXPECTED_SYLLPOS_GENERATOR
  record["data_dependencies"]=[dict(EXPECTED_SYLLPOS_BROWN_REGISTRY),dict(EXPECTED_SYLLPOS_PRONOUNCING_CANDIDATE)]
 if sid=="tushar_dictionary":
  from research.datasets.validate_legacy_source_manifest import EXPECTED_TUSHAR_GENERATOR, EXPECTED_TUSHAR_NLTK, EXPECTED_TUSHAR_WORDLIST, EXPECTED_TUSHAR_GENERATION_SNAPSHOT
  record["generator_script"]=EXPECTED_TUSHAR_GENERATOR
  record["data_dependencies"]=[{"id":"nltk_default_wordnet_corpus",**EXPECTED_TUSHAR_NLTK}]
  record["input_wordlist"]=dict(EXPECTED_TUSHAR_WORDLIST)
  record["generation_snapshot"]=dict(EXPECTED_TUSHAR_GENERATION_SNAPSHOT)
 if sid=="wordnet_db":
  from research.datasets.validate_legacy_source_manifest import EXPECTED_WORDNET_DATA
  record["data_release"]=EXPECTED_WORDNET_DATA["data_release"]
  record["data_copyright"]=EXPECTED_WORDNET_DATA["data_copyright"]
  record["data_notice_evidence"]={"package_code_license":EXPECTED_WORDNET_DATA["package_code_license"],"upstream_data_archive":{"git_blob_sha":EXPECTED_WORDNET_DATA["archive_blob_sha"]}}
 if sid=="cmudict":
  from research.datasets.validate_legacy_source_manifest import EXPECTED_GENERATOR_INPUT
  record["generator_input"]=dict(EXPECTED_GENERATOR_INPUT)
 return record

class LegacySourceManifestTests(unittest.TestCase):
 def fixture_notices(self):
  return "\n".join(marker for markers in NOTICE_MARKERS.values() for marker in markers)

 def test_all_required_sources_validate_without_granting_clearance(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary",
       "pysyllables","cmudict","syllpos","wordnet_db"]
  statuses={"top_english_wordlists":"notice_present",
            "simple_english_dictionary":"data_chain_rights_confirmation_required",
            "tushar_dictionary":"data_chain_rights_confirmation_required",
            "pysyllables":"notice_present",
            "cmudict":"notice_present","syllpos":"data_chain_rights_confirmation_required",
            "wordnet_db":"release_version_reconciliation_required"}
  data={"schema_version":"1.0.0","sources":[valid_source(x,statuses[x]) for x in ids]}
  self.assertEqual(validate(data,self.fixture_notices()),[])

 def test_all_legacy_rights_and_notice_dispositions_are_pinned(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary",
       "pysyllables","cmudict","syllpos","wordnet_db"]
  data={"schema_version":"1.0.0",
        "sources":[valid_source(x,EXPECTED_RIGHTS_STATUS[x]) for x in ids]}
  for source in data["sources"]:
   sid=source["id"]
   original=source["rights_status"]
   source["rights_status"]="notice_missing"
   errors=validate(data,self.fixture_notices())
   self.assertTrue(any(sid in error and "disposition" in error for error in errors),
                   msg="Rights disposition mutation was not rejected: {}".format(sid))
   source["rights_status"]=original
   original=source["notice_status"]
   source["notice_status"]="missing"
   errors=validate(data,self.fixture_notices())
   self.assertTrue(any(sid in error and "notice_status" in error for error in errors),
                   msg="Notice disposition mutation was not rejected: {}".format(sid))
   source["notice_status"]=original

 def test_all_seven_upstream_repositories_and_revisions_are_pinned(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary",
       "pysyllables","cmudict","syllpos","wordnet_db"]
  statuses={"top_english_wordlists":"notice_present",
            "simple_english_dictionary":"data_chain_rights_confirmation_required",
            "tushar_dictionary":"data_chain_rights_confirmation_required",
            "pysyllables":"notice_present","cmudict":"notice_present",
            "syllpos":"data_chain_rights_confirmation_required","wordnet_db":"release_version_reconciliation_required"}
  data={"schema_version":"1.0.0",
        "sources":[valid_source(x,statuses[x]) for x in ids]}
  for source in data["sources"]:
   sid=source["id"]
   original=source["repository"]
   source["repository"]="https://example.invalid/replaced"
   self.assertTrue(any("{}: repository differs".format(sid) in e for e in validate(data,self.fixture_notices())))
   source["repository"]=original
   original=source["reviewed_revision"]
   source["reviewed_revision"]="0"*40
   self.assertTrue(any("{}: reviewed_revision differs".format(sid) in e for e in validate(data,self.fixture_notices())))
   source["reviewed_revision"]=original

 def test_all_seven_human_readable_licences_are_pinned(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary",
       "pysyllables","cmudict","syllpos","wordnet_db"]
  statuses={"top_english_wordlists":"notice_present",
            "simple_english_dictionary":"data_chain_rights_confirmation_required",
            "tushar_dictionary":"data_chain_rights_confirmation_required",
            "pysyllables":"notice_present","cmudict":"notice_present",
            "syllpos":"data_chain_rights_confirmation_required","wordnet_db":"release_version_reconciliation_required"}
  data={"schema_version":"1.0.0",
        "sources":[valid_source(x,statuses[x]) for x in ids]}
  for source in data["sources"]:
   original=source["license"]
   source["license"]="CC0"
   self.assertTrue(any(
    "{}: licence description differs".format(source["id"]) in error
    for error in validate(data,self.fixture_notices())
   ))
   source["license"]=original


 def test_cmudict_actual_generator_input_is_pinned(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary","pysyllables","cmudict","syllpos","wordnet_db"]
  data={"schema_version":"1.0.0","sources":[valid_source(x,EXPECTED_RIGHTS_STATUS[x]) for x in ids]}
  self.assertEqual(validate(data,self.fixture_notices()),[])
  cmu=next(x for x in data["sources"] if x["id"]=="cmudict")
  cmu["generator_input"]["revision"]="0"*40
  errors=validate(data,self.fixture_notices())
  self.assertTrue(any("actual pysyllables generator input" in e for e in errors))


 def test_syllpos_generator_script_is_pinned(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary","pysyllables","cmudict","syllpos","wordnet_db"]
  data={"schema_version":"1.0.0","sources":[valid_source(x,EXPECTED_RIGHTS_STATUS[x]) for x in ids]}
  self.assertEqual(validate(data,self.fixture_notices()),[])
  syllpos=next(x for x in data["sources"] if x["id"]=="syllpos")
  syllpos["generation_script"]="https://example.invalid/generate.py"
  errors=validate(data,self.fixture_notices())
  self.assertTrue(any("syllpos: generator script differs" in e for e in errors))


 def test_syllpos_historical_pronouncing_cmu_distribution_candidate_is_pinned(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary","pysyllables","cmudict","syllpos","wordnet_db"]
  data={"schema_version":"1.0.0","sources":[valid_source(x,EXPECTED_RIGHTS_STATUS[x]) for x in ids]}
  self.assertEqual(validate(data,self.fixture_notices()),[])
  syllpos=next(x for x in data["sources"] if x["id"]=="syllpos")
  dep=next(x for x in syllpos["data_dependencies"] if x["id"]=="pronouncing_0_1_2_cmu_dictionary_distribution")
  dep["source_distribution_sha256"]="0"*64
  errors=validate(data,self.fixture_notices())
  self.assertTrue(any("historical pronouncing 0.1.2 CMU distribution candidate" in e for e in errors))

 def test_syllpos_brown_registry_package_evidence_is_pinned(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary","pysyllables","cmudict","syllpos","wordnet_db"]
  data={"schema_version":"1.0.0","sources":[valid_source(x,EXPECTED_RIGHTS_STATUS[x]) for x in ids]}
  self.assertEqual(validate(data,self.fixture_notices()),[])
  syllpos=next(x for x in data["sources"] if x["id"]=="syllpos")
  syllpos["data_dependencies"][0]["package_sha256"]="0"*64
  errors=validate(data,self.fixture_notices())
  self.assertTrue(any("NLTK Brown Corpus registry corroboration" in e for e in errors))


 def test_wordnet_data_release_notice_and_code_data_licences_are_pinned(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary","pysyllables","cmudict","syllpos","wordnet_db"]
  data={"schema_version":"1.0.0","sources":[valid_source(x,EXPECTED_RIGHTS_STATUS[x]) for x in ids]}
  self.assertEqual(validate(data,self.fixture_notices()),[])
  wordnet=next(x for x in data["sources"] if x["id"]=="wordnet_db")
  wordnet["data_copyright"]="WordNet 3.0 Copyright 2006 by Princeton University."
  errors=validate(data,self.fixture_notices())
  self.assertTrue(any("WordNet 3.1 embedded data notice" in e for e in errors))


 def test_tushar_wordnet_generator_and_nltk_corpus_are_pinned(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary","pysyllables","cmudict","syllpos","wordnet_db"]
  data={"schema_version":"1.0.0","sources":[valid_source(x,EXPECTED_RIGHTS_STATUS[x]) for x in ids]}
  self.assertEqual(validate(data,self.fixture_notices()),[])
  tushar=next(x for x in data["sources"] if x["id"]=="tushar_dictionary")
  tushar["data_dependencies"][0]["package_version"]="3.1"
  errors=validate(data,self.fixture_notices())
  self.assertTrue(any("NLTK default WordNet 3.0 dependency" in e for e in errors))


 def test_tushar_deleted_wordlist_is_pinned_to_exact_moby_source_blob(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary","pysyllables","cmudict","syllpos","wordnet_db"]
  data={"schema_version":"1.0.0","sources":[valid_source(x,EXPECTED_RIGHTS_STATUS[x]) for x in ids]}
  self.assertEqual(validate(data,self.fixture_notices()),[])
  tushar=next(x for x in data["sources"] if x["id"]=="tushar_dictionary")
  tushar["input_wordlist"]["source_blob_sha"]="0"*40
  errors=validate(data,self.fixture_notices())
  self.assertTrue(any("byte-identical pinned Moby-derived source snapshot" in e for e in errors))


 def test_tushar_initial_generator_and_wordlist_coexist(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary","pysyllables","cmudict","syllpos","wordnet_db"]
  data={"schema_version":"1.0.0","sources":[valid_source(x,EXPECTED_RIGHTS_STATUS[x]) for x in ids]}
  self.assertEqual(validate(data,self.fixture_notices()),[])
  tushar=next(x for x in data["sources"] if x["id"]=="tushar_dictionary")
  tushar["generation_snapshot"]["co_present_in_same_commit"]=False
  errors=validate(data,self.fixture_notices())
  self.assertTrue(any("original generator and words.txt co-presence" in e for e in errors))


 def test_tushar_moby_word_count_discrepancy_is_preserved(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary","pysyllables","cmudict","syllpos","wordnet_db"]
  data={"schema_version":"1.0.0","sources":[valid_source(x,EXPECTED_RIGHTS_STATUS[x]) for x in ids]}
  self.assertEqual(validate(data,self.fixture_notices()),[])
  tushar=next(x for x in data["sources"] if x["id"]=="tushar_dictionary")
  tushar["input_wordlist"]["upstream_count_note"]="Only 354,984 entries, exact source count verified."
  errors=validate(data,self.fixture_notices())
  self.assertTrue(any("byte-identical pinned Moby-derived source snapshot" in e for e in errors))

 def test_duplicate_json_keys_are_rejected_at_nested_levels(self):
  with self.assertRaisesRegex(ValueError,"Duplicate JSON object key"):
   json.loads('{"sources":[{"id":"x","rights":{"status":"pending","status":"cleared"}}]}',
              object_pairs_hook=reject_duplicate_json_keys)

 def test_non_string_source_id_is_reported_without_exception(self):
  data={"schema_version":"1.0.0","sources":[{"id":[]}]}
  errors=validate(data)
  self.assertTrue(any("sources[0].id must be a non-empty string" in x for x in errors))

 def test_non_object_manifest_is_reported_without_exception(self):
  self.assertEqual(validate([]),["Manifest must be a JSON object."])

 def test_non_object_source_record_is_reported_without_exception(self):
  data={"schema_version":"1.0.0","sources":["not-an-object"]}
  errors=validate(data)
  self.assertTrue(any("sources[0] must be an object" in x for x in errors))

 def test_bad_revision_and_missing_notice_are_rejected(self):
  data={"schema_version":"1.0.0","sources":[valid_source("top_english_wordlists","notice_present")]}
  data["sources"][0]["reviewed_revision"]="main"
  data["sources"][0]["rights_status"]="attribution_notice_missing"
  errors=validate(data,self.fixture_notices())
  self.assertTrue(any("full commit SHA" in x for x in errors))
  self.assertTrue(any("Top-English" in x for x in errors))
  self.assertTrue(any("Source IDs mismatch" in x for x in errors))

 def test_every_required_notice_marker_is_enforced(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary",
       "pysyllables","cmudict","syllpos","wordnet_db"]
  statuses={"top_english_wordlists":"notice_present",
            "simple_english_dictionary":"data_chain_rights_confirmation_required",
            "tushar_dictionary":"data_chain_rights_confirmation_required",
            "pysyllables":"notice_present","cmudict":"notice_present",
            "syllpos":"data_chain_rights_confirmation_required","wordnet_db":"release_version_reconciliation_required"}
  data={"schema_version":"1.0.0",
        "sources":[valid_source(x,statuses[x]) for x in ids]}
  for sid, markers in NOTICE_MARKERS.items():
   for marker in markers:
    notices=self.fixture_notices().replace(marker,"")
    errors=validate(data,notices)
    self.assertTrue(any(
     "{}: active third-party notice is missing markers".format(sid) in error
     for error in errors
    ),msg="Missing marker was not detected: {} / {}".format(sid,marker))

 def test_notice_status_present_requires_active_notice_markers(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary",
       "pysyllables","cmudict","syllpos","wordnet_db"]
  data={"schema_version":"1.0.0","sources":[valid_source(x) for x in ids]}
  notices=self.fixture_notices().replace("Carnegie Mellon University","Missing CMU attribution")
  errors=validate(data,notices)
  self.assertTrue(any("cmudict: active third-party notice is missing markers" in x for x in errors))

if __name__=="__main__":
 unittest.main()
