#!/usr/bin/env python3
"""Validate legacy third-party source provenance without granting licence clearance."""
from __future__ import annotations
import argparse,json,re
from pathlib import Path

def reject_duplicate_json_keys(pairs):
 result={}
 for key,value in pairs:
  if key in result:
   raise ValueError(f"Duplicate JSON object key: {key}")
  result[key]=value
 return result

REQUIRED_IDS={"top_english_wordlists","simple_english_dictionary","tushar_dictionary","pysyllables","cmudict","syllpos","wordnet_db"}
EXPECTED_SOURCE_IDENTITY={
 "top_english_wordlists":("https://github.com/david47k/top-english-wordlists","b7585f32cee8e140001054ad5b0bbf373245c360"),
 "simple_english_dictionary":("https://github.com/nightblade9/simple-english-dictionary","f862723761f803c1f4dbc9ac1e632a07dbcc8255"),
 "tushar_dictionary":("https://github.com/tusharlock10/Dictionary","feb3a96c0c32c82bf24d633f628e18839d88a3e6"),
 "pysyllables":("https://github.com/voberoi/pysyllables","e1950ac306975f5d197bca7ad5ed9b0c680b0fb2"),
 "cmudict":("https://github.com/cmusphinx/cmudict","74790861f652b15e4ac49015a90074ad62a27690"),
 "syllpos":("https://github.com/mewo2/syllpos","768ded57432b8f1724fa42f7b851b73bcfbf7456"),
 "wordnet_db":("https://github.com/moos/wordnet-db","9e5cbc56523450c50d6655c8ba47bcb9fabf7935"),
}
EXPECTED_LICENSES={
 "top_english_wordlists":"CC BY 3.0",
 "simple_english_dictionary":"MIT",
 "tushar_dictionary":"MIT",
 "pysyllables":"MIT",
 "cmudict":"Carnegie Mellon University redistribution licence (custom terms)",
 "syllpos":"MIT",
 "wordnet_db":"Princeton WordNet licence",
}
EXPECTED_RIGHTS_STATUS={
 "top_english_wordlists":"notice_present",
 "simple_english_dictionary":"data_chain_rights_confirmation_required",
 "tushar_dictionary":"data_chain_rights_confirmation_required",
 "pysyllables":"notice_present",
 "cmudict":"notice_present",
 "syllpos":"data_chain_rights_confirmation_required",
 "wordnet_db":"release_version_reconciliation_required",
}
EXPECTED_NOTICE_STATUS={sid:"present" for sid in REQUIRED_IDS}
EXPECTED_SYLLPOS_GENERATOR="https://github.com/mewo2/syllpos/blob/768ded57432b8f1724fa42f7b851b73bcfbf7456/generate.py"
EXPECTED_SYLLPOS_BROWN_REGISTRY={"id":"nltk_brown_corpus_registry_package","repository":"https://github.com/nltk/nltk_data","registry_revision":"550b6625bcef1f2abff2ff770a5a0d272c9c6b2a","registry_path":"index.xml","package_id":"brown","package_name":"Brown Corpus","author":"W. N. Francis and H. Kucera","package_url":"https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/brown.zip","package_sha256":"9b275f9b3b95d7bd66ccfb7cd259f445a13bbe5d1f4107aba09fd3e8364bafa6","license_declaration":"May be used for non-commercial purposes.","evidence_scope":"Current NLTK registry package identity and checksum only; not proof of the exact Brown archive or NLTK runtime used to generate syllpos wordlists."}
EXPECTED_SYLLPOS_PRONOUNCING_CANDIDATE={"id":"pronouncing_0_1_2_cmu_dictionary_distribution","repository":"https://pypi.org/project/pronouncing/0.1.2/","package_name":"pronouncing","package_version":"0.1.2","release_date":"2015-06-23","source_distribution":"pronouncing-0.1.2.tar.gz","source_distribution_displayed_size":"912.8 kB","source_distribution_sha256":"9d55afd69f27e2220524af19c6dc0e781c4fccd70b2bdea510dd8551f1fe103c","syllpos_reviewed_commit_date":"2015-10-24T17:19:54Z","status":"historical_candidate_not_confirmed","evidence_scope":"A historically available candidate distribution containing CMU data, not proof that syllpos installed or used this exact pronouncing version or source archive. The syllpos repository has no dependency pin or lockfile."}
EXPECTED_TUSHAR_GENERATOR="https://github.com/tusharlock10/Dictionary/blob/feb3a96c0c32c82bf24d633f628e18839d88a3e6/data_maker.py"
EXPECTED_TUSHAR_GENERATION_SNAPSHOT={"repository":"https://github.com/tusharlock10/Dictionary","initial_commit":"bd85104c4db5e1f6a45913f4974cc323a2dee150","script_path":"exp.py","script_blob_sha":"e43bd862deadcf0e2a09fbef48f0b124f301775b","wordlist_path":"words.txt","wordlist_blob_sha":"57afd41899b593a8795d6fd3c798266bca0ccea4","co_present_in_same_commit":True,"later_script_path":"data_maker.py","later_script_revision":"feb3a96c0c32c82bf24d633f628e18839d88a3e6","later_script_blob_sha":"e43bd862deadcf0e2a09fbef48f0b124f301775b","script_content_identical":True}
EXPECTED_TUSHAR_WORDLIST={"path":"words.txt","tushar_initial_commit":"bd85104c4db5e1f6a45913f4974cc323a2dee150","tushar_blob_sha":"57afd41899b593a8795d6fd3c798266bca0ccea4","size_bytes":4862976,"deleted_in_commit":"1025f88ba8497602f93fc1bfa476f24b11417d30","byte_identical_source_repository":"https://github.com/dwyl/english-words","byte_identical_source_revision":"37e6fe53d6a3c14f5a2864285f82f1cacc74915f","source_blob_sha":"57afd41899b593a8795d6fd3c798266bca0ccea4","upstream_count_note":"The recovered Tushar/dwyl words.txt has 466,547 non-empty entries. The pinned InfoChimps ICSS metadata describes 354,984 single words and the Moby Word II header separately lists additional categories such as compounds, acronyms, names and crossword entries. The original InfoChimps spreadsheet/archive payload was not available for an exact row-by-row comparison, so do not claim that the 466,547-entry extracted file is identical to the 354,984-entry single-word subset."}
EXPECTED_TUSHAR_NLTK={"repository":"https://github.com/nltk/nltk_data","registry_revision":"550b6625bcef1f2abff2ff770a5a0d272c9c6b2a","registry_path":"index.xml","package_id":"wordnet","package_version":"3.0","package_url":"https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora/wordnet.zip","package_sha256":"cbda5ea6eef7f36a97a43d4a75f85e07fccbb4f23657d27b4ccbc93e2646ab59","copyright":"WordNet 3.0 Copyright 2006 by Princeton University. All rights reserved.","license":"Princeton University WordNet license","historical_registry_revision":"d0704bafcaa5c189fffb53fec222b77acc9b2992","historical_registry_blob_sha":"44e9b87d6e1b2d91716e85b455d71ee975454838","historical_registry_date":"2018-10-20","historical_package_md5":"b3f38606f626e54c6f060548546f71f0"}
EXPECTED_WORDNET_DATA={"data_release":"WordNet 3.1","data_copyright":"WordNet 3.1 Copyright 2011 by Princeton University. All rights reserved.","package_code_license":"MIT","archive_blob_sha":"a4e4acba2841e1245d1e88368346ff563500bca1"}
EXPECTED_GENERATOR_INPUT={"repository":"https://github.com/Alexir/CMUdict","revision":"19b353184ea5fe46ba8b833e7ed2cd7e1d0bf9fa","path":"cmudict-0.7b","blob_sha":"7efeb18b5bd77083f7b0db67f9133f3fbac453eb","generation_script":"https://github.com/voberoi/pysyllables/blob/e1950ac306975f5d197bca7ad5ed9b0c680b0fb2/scripts/download_syllable_counts.sh","generation_script_input":"https://raw.githubusercontent.com/Alexir/CMUdict/master/cmudict-0.7b"}
ALLOWED_STATUS={
 "attribution_notice_missing",
 "data_chain_rights_confirmation_required",
 "notice_present_but_upstream_data_notice_incomplete",
 "notice_missing",
 "notice_present",
 "release_version_reconciliation_required",
}
NOTICE_MARKERS={
 "top_english_wordlists":("https://github.com/david47k/top-english-wordlists","CC BY 3.0","https://creativecommons.org/licenses/by/3.0/","googlebooks-eng-all-20120701","Google Books Ngram Viewer"),
 "simple_english_dictionary":("https://github.com/nightblade9/simple-english-dictionary","Copyright (c) 2021 nightblade9","MIT License","Permission is hereby granted"),
 "tushar_dictionary":("https://github.com/tusharlock10/Dictionary","Copyright (c) 2019 Tushar Jain","MIT License","Permission is hereby granted","data_maker.py","exp.py","bd85104c4db5e1f6a45913f4974cc323a2dee150","nltk.corpus.wordnet","wn.synsets(word)","WordNet Release 3.0","WordNet 3.0 Copyright 2006","cbda5ea6eef7f36a97a43d4a75f85e07fccbb4f23657d27b4ccbc93e2646ab59","Moby Word II","Grady Ward","Project Gutenberg","InfoChimps","57afd41899b593a8795d6fd3c798266bca0ccea4","466,547","354,984"),
 "pysyllables":("https://github.com/voberoi/pysyllables","Copyright (c) 2019 Vikram Oberoi","MIT License","Permission is hereby granted"),
 "cmudict":("https://github.com/cmusphinx/cmudict","https://github.com/Alexir/CMUdict","https://github.com/Alexir/CMUdict/blob/19b353184ea5fe46ba8b833e7ed2cd7e1d0bf9fa/cmudict-0.7b","https://github.com/voberoi/pysyllables/blob/e1950ac306975f5d197bca7ad5ed9b0c680b0fb2/scripts/download_syllable_counts.sh","19b353184ea5fe46ba8b833e7ed2cd7e1d0bf9fa","7efeb18b5bd77083f7b0db67f9133f3fbac453eb","Carnegie Mellon University","Copyright (C) 1993-2015","Redistribution and use in source and binary forms","THIS SOFTWARE IS PROVIDED BY CARNEGIE MELLON UNIVERSITY"),
 "syllpos":("https://github.com/mewo2/syllpos","https://github.com/mewo2/syllpos/blob/768ded57432b8f1724fa42f7b851b73bcfbf7456/generate.py","nltk.corpus import brown","import pronouncing","pronouncing.init_cmu()","brown.tagged_words()","Copyright (c) 2015 Martin O'Leary","MIT License","Permission is hereby granted"),
 "wordnet_db":("https://github.com/moos/wordnet-db","WordNet 3.1 lexical database files","WordNet 3.1 Copyright 2011","WNdb-3.1.tar.gz","a4e4acba2841e1245d1e88368346ff563500bca1","Princeton University"),
}

def validate(data,notices_text=None):
 errors=[]
 if not isinstance(data,dict):
  return ["Manifest must be a JSON object."]
 if data.get("schema_version")!="1.0.0":
  errors.append("schema_version must be 1.0.0.")
 if not isinstance(data.get("sources"),list):
  return errors+["sources must be an array."]
 by_id={}
 for index,source in enumerate(data["sources"]):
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
  for key in ("name","repository","reviewed_revision","license","license_evidence","use_in_boku","rights_status","notice_status"):
   if not source.get(key):
    errors.append(f"{sid}: missing {key}.")
  if not re.fullmatch(r"[0-9a-f]{40}",str(source.get("reviewed_revision",""))):
   errors.append(f"{sid}: reviewed_revision must be a full commit SHA.")
  if sid in EXPECTED_LICENSES and source.get("license")!=EXPECTED_LICENSES[sid]:
   errors.append(f"{sid}: licence description differs from the reviewed source licence declaration.")
  if sid in EXPECTED_SOURCE_IDENTITY:
   expected_repository,expected_revision=EXPECTED_SOURCE_IDENTITY[sid]
   if source.get("repository")!=expected_repository:
    errors.append(f"{sid}: repository differs from the reviewed upstream source identity.")
   if source.get("reviewed_revision")!=expected_revision:
    errors.append(f"{sid}: reviewed_revision differs from the pinned provenance snapshot.")
  if sid=="syllpos":
   if source.get("generation_script")!=EXPECTED_SYLLPOS_GENERATOR:
    errors.append("syllpos: generator script differs from the pinned source snapshot.")
   deps=source.get("data_dependencies")
   dep=next((item for item in deps if isinstance(item,dict) and item.get("id")=="nltk_brown_corpus_registry_package"),None) if isinstance(deps,list) else None
   if not isinstance(dep,dict) or any(dep.get(k)!=v for k,v in EXPECTED_SYLLPOS_BROWN_REGISTRY.items()):
    errors.append("syllpos: NLTK Brown Corpus registry corroboration differs from the pinned package snapshot.")
   pronouncing=next((item for item in deps if isinstance(item,dict) and item.get("id")== "pronouncing_0_1_2_cmu_dictionary_distribution"),None) if isinstance(deps,list) else None
   if not isinstance(pronouncing,dict) or any(pronouncing.get(k)!=v for k,v in EXPECTED_SYLLPOS_PRONOUNCING_CANDIDATE.items()):
    errors.append("syllpos: historical pronouncing 0.1.2 CMU distribution candidate differs from the pinned PyPI evidence.")
  if sid=="tushar_dictionary":
   if source.get("generator_script")!=EXPECTED_TUSHAR_GENERATOR:
    errors.append("tushar_dictionary: WordNet-backed generator script differs from the pinned source snapshot.")
   deps=source.get("data_dependencies")
   dep=next((item for item in deps if isinstance(item,dict) and item.get("id")=="nltk_default_wordnet_corpus"),None) if isinstance(deps,list) else None
   if not isinstance(dep,dict) or any(dep.get(k)!=v for k,v in EXPECTED_TUSHAR_NLTK.items()):
    errors.append("tushar_dictionary: NLTK default WordNet 3.0 dependency evidence differs from the pinned registry snapshot.")
   snapshot=source.get("generation_snapshot")
   if not isinstance(snapshot,dict) or any(snapshot.get(k)!=v for k,v in EXPECTED_TUSHAR_GENERATION_SNAPSHOT.items()):
    errors.append("tushar_dictionary: original generator and words.txt co-presence snapshot differs from the pinned initial commit.")
   wordlist=source.get("input_wordlist")
   if not isinstance(wordlist,dict) or any(wordlist.get(k)!=v for k,v in EXPECTED_TUSHAR_WORDLIST.items()):
    errors.append("tushar_dictionary: recovered words.txt input differs from the byte-identical pinned Moby-derived source snapshot.")
  if sid=="wordnet_db":
   evidence=source.get("data_notice_evidence")
   actual={"data_release":source.get("data_release"),"data_copyright":source.get("data_copyright"),"package_code_license":evidence.get("package_code_license") if isinstance(evidence,dict) else None,"archive_blob_sha":evidence.get("upstream_data_archive",{}).get("git_blob_sha") if isinstance(evidence,dict) and isinstance(evidence.get("upstream_data_archive"),dict) else None}
   if actual!=EXPECTED_WORDNET_DATA:
    errors.append("wordnet_db: WordNet 3.1 embedded data notice and package/data licence separation differ from the pinned source snapshot.")
  if sid=="cmudict":
   actual=source.get("generator_input")
   if not isinstance(actual,dict) or any(actual.get(k)!=v for k,v in EXPECTED_GENERATOR_INPUT.items()):
    errors.append("cmudict: actual pysyllables generator input differs from the pinned file-level provenance snapshot.")
  if source.get("notice_status") not in {"present","missing","draft"}:
   errors.append(f"{sid}: notice_status must be present, missing or draft.")
  if source.get("notice_status")=="present" and notices_text is not None:
   missing_markers=[marker for marker in NOTICE_MARKERS.get(sid,()) if marker not in notices_text]
   if missing_markers:
    errors.append(f"{sid}: active third-party notice is missing markers: {missing_markers}.")
  if sid in EXPECTED_RIGHTS_STATUS and source.get("rights_status")!=EXPECTED_RIGHTS_STATUS[sid]:
   errors.append(f"{sid}: rights_status differs from the reviewed unresolved-rights disposition.")
  if sid in EXPECTED_NOTICE_STATUS and source.get("notice_status")!=EXPECTED_NOTICE_STATUS[sid]:
   errors.append(f"{sid}: notice_status differs from the audited notice-file coverage.")
  if source.get("rights_status") not in ALLOWED_STATUS:
   errors.append(f"{sid}: unknown rights_status.")
  if source.get("rights_status") in {"notice_missing","attribution_notice_missing","data_chain_rights_confirmation_required","notice_present_but_upstream_data_notice_incomplete","release_version_reconciliation_required"} and not source.get("notes"):
   errors.append(f"{sid}: unresolved rights status requires explanatory notes.")
 if set(by_id)!=REQUIRED_IDS:
  errors.append("Source IDs mismatch: missing="+",".join(sorted(REQUIRED_IDS-set(by_id)))+
                "; unexpected="+",".join(sorted(set(by_id)-REQUIRED_IDS))+".")
 for sid in ("simple_english_dictionary","tushar_dictionary"):
  if sid in by_id and by_id[sid].get("notice_status")!="present":
   errors.append(f"{sid}: repository MIT notice must remain present.")
 if "simple_english_dictionary" in by_id and by_id["simple_english_dictionary"].get("rights_status")!="data_chain_rights_confirmation_required":
  errors.append("Simple English Dictionary corpus must remain gated pending data-chain rights confirmation.")
 if "tushar_dictionary" in by_id and by_id["tushar_dictionary"].get("rights_status")!="data_chain_rights_confirmation_required":
  errors.append("Tushar Dictionary corpus must remain gated pending data-chain rights confirmation.")
 if "cmudict" in by_id and by_id["cmudict"].get("rights_status")!="notice_present":
  errors.append("CMU dictionary notice must be marked present after adding the verified upstream text.")
 if "top_english_wordlists" in by_id and by_id["top_english_wordlists"].get("rights_status")!="notice_present":
  errors.append("Top-English word-list attribution must be marked present after adding the verified notice.")
 if "pysyllables" in by_id and by_id["pysyllables"].get("rights_status")!="notice_present":
  errors.append("pysyllables upstream data notice must be marked present after adding the CMU notice.")
 return errors

def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--manifest",default="data/research/legacy_third_party_source_manifest_2026-12-13.json")
 ap.add_argument("--notices",default="THIRD_PARTY_NOTICES.md")
 args=ap.parse_args()
 data=json.loads(Path(args.manifest).read_text(encoding="utf-8"),object_pairs_hook=reject_duplicate_json_keys)
 notices=Path(args.notices).read_text(encoding="utf-8")
 errors=validate(data,notices)
 if errors:
  raise SystemExit("\n".join(errors))
 print(json.dumps({"valid":True,"source_count":len(data["sources"]),"rights_clearance_granted":False},indent=2))

if __name__=="__main__":
 main()
