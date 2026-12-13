import unittest
from research.datasets.validate_legacy_source_manifest import validate

def valid_source(sid,status="notice_present"):
 return {"id":sid,"name":sid,"repository":"https://example.invalid/repo",
         "reviewed_revision":"a"*40,"license":"MIT","license_evidence":"verified",
         "use_in_boku":"fixture","rights_status":status,"notice_status":"present","notes":["fixture note"]}

class LegacySourceManifestTests(unittest.TestCase):
 def test_all_required_sources_validate_without_granting_clearance(self):
  ids=["top_english_wordlists","simple_english_dictionary","tushar_dictionary",
       "pysyllables","cmudict","syllpos","wordnet_db"]
  statuses={"top_english_wordlists":"notice_present",
            "simple_english_dictionary":"data_chain_rights_confirmation_required",
            "tushar_dictionary":"data_chain_rights_confirmation_required",
            "pysyllables":"notice_present",
            "cmudict":"notice_present","syllpos":"notice_present",
            "wordnet_db":"release_version_reconciliation_required"}
  data={"schema_version":"1.0.0","sources":[valid_source(x,statuses[x]) for x in ids]}
  self.assertEqual(validate(data),[])

 def test_bad_revision_and_missing_notice_are_rejected(self):
  data={"schema_version":"1.0.0","sources":[valid_source("top_english_wordlists","notice_present")]}
  data["sources"][0]["reviewed_revision"]="main"
  data["sources"][0]["rights_status"]="attribution_notice_missing"
  errors=validate(data)
  self.assertTrue(any("full commit SHA" in x for x in errors))
  self.assertTrue(any("Top-English" in x for x in errors))
  self.assertTrue(any("Source IDs mismatch" in x for x in errors))

if __name__=="__main__":
 unittest.main()
