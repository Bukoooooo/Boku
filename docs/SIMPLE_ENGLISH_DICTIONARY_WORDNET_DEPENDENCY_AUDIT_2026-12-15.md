# Simple English Dictionary and Tushar Dictionary: WordNet data-lineage audit

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Scope: public upstream source-code and licence evidence for the existing Simple English Dictionary definition source. This is a provenance audit, not a legal opinion or distribution approval.

## Provenance chain confirmed

Boku's cited `nightblade9/simple-english-dictionary` README says its JSON files are outputs from `tusharlock10/Dictionary`, uploaded to Dropbox. The nightblade9 repository has an MIT root licence, but the README describes a data-repackaging chain rather than claiming authorship of the underlying lexical content.

The Tushar repository is public at https://github.com/tusharlock10/Dictionary. Its reviewed default-branch commit is `feb3a96c0c32c82bf24d633f628e18839d88a3e6` (2020-01-06). The repository has a root MIT licence (Copyright 2019 Tushar Jain). Its README is only 13 bytes and does not explain the dictionary data's provenance or grant separate data rights.

At that pinned commit, `data_maker.py`:
- imports `wordnet` from `nltk.corpus`;
- reads an external `words.txt` input;
- calls `wn.synsets(word)`;
- extracts WordNet synset definitions, examples and POS;
- extracts lemma names as synonyms and antonym lemma names;
- extracts hypernym lemma names as contextual information;
- serializes those fields into per-letter JSON files.

The generation code therefore directly copies substantial lexical content from the NLTK-accessed WordNet corpus into the dictionary records. This is not merely a use of WordNet as a spelling list or a statistical training input.

## WordNet version: likely 3.0, exact historical archive not proven

NLTK's current official data registry identifies the default `wordnet` corpus package as Princeton WordNet 3.0 and records the Princeton copyright notice. This supports WordNet 3.0 as the likely dependency for Tushar's generator.

However, Tushar's repository does not pin an NLTK version, corpus package revision, archive checksum, or generation environment. Its `data_maker.py` uses the generic NLTK `wordnet` corpus name. The exact WordNet archive used to produce the historical Dropbox JSON remains unverified. Do not silently upgrade the provenance statement from “likely WordNet 3.0” to “verified WordNet 3.0”.

Princeton's official WordNet 3.0 licence permits use, copying, modification and distribution for any purpose without fee or royalty, subject to retaining the required copyright notice, statements and disclaimer on all copies and modifications. It also preserves Princeton's copyright and restricts use of Princeton's name in advertising/publicity. The exact obligations for Boku's transformed JSON outputs should be assessed against the actual source release and distribution model.

## MIT repository licences do not settle the corpus chain

The MIT files in the Tushar and nightblade9 repositories are verified repository-level notices. They do not, by themselves, establish that either repository author owns or has authority to relicense WordNet's extracted definitions, examples, lemma names, antonyms and hypernym-derived context. The Princeton WordNet notice must be evaluated for the extracted data, and its notice requirements must be preserved where applicable.

A public issue in the Tushar repository, issue #2, asks whether the data source is compatible with the repository's MIT licence. It remains open and has no comments in the public issue record checked on 2026-12-15. This is evidence that the corpus-rights question was raised, not an answer or a legal determination.

## Separate wordlist lineage

The generator also reads `words.txt`, which is absent from the reviewed final repository tree but was recovered from the initial commit in the earlier source investigation. Its exact blob matches `dwyl/english-words` at the reviewed revision, whose README traces the list to Moby Word II / Grady Ward and records public-domain and attribution context. That wordlist lineage is a separate component from the WordNet-derived definitions. Preserve the existing Moby/Project Gutenberg header and attribution review item; do not treat the wordlist's status as clearing the definition corpus.

## Required Boku handling

- Keep both `simple_english_dictionary` and `tushar_dictionary` at `data_chain_rights_confirmation_required`.
- Preserve attribution to nightblade9, Tushar Jain, Princeton WordNet and the separate Moby wordlist lineage as applicable.
- Do not apply the MIT repository licence as a blanket licence for the extracted dictionary records.
- Do not claim the historical Dropbox archive is byte-identical to the current or pinned source code output.
- Do not claim exact WordNet archive identity without a generation log, environment lock, or source archive hash.
- Keep the dataset out of public redistribution/production until the underlying data rights and required WordNet notices are reviewed.
- No data rows were changed, imported or approved in this audit.

## Primary evidence

- nightblade9 repository and README: https://github.com/nightblade9/simple-english-dictionary
- Tushar Dictionary pinned repository: https://github.com/tusharlock10/Dictionary/tree/feb3a96c0c32c82bf24d633f628e18839d88a3e6
- Tushar generator: https://github.com/tusharlock10/Dictionary/blob/feb3a96c0c32c82bf24d633f628e18839d88a3e6/data_maker.py
- Tushar repository issue #2: https://github.com/tusharlock10/Dictionary/issues/2
- NLTK data registry, WordNet 3.0 package: https://github.com/nltk/nltk_data/blob/gh-pages/index.xml
- Princeton WordNet licence: https://wordnet.princeton.edu/license-and-commercial-use
- Existing Moby wordlist reconciliation: `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md`

## Disposition

This audit strengthens the source lineage: the Simple English Dictionary's definitions and related lexical fields are generated from NLTK WordNet. It does not resolve the exact historical WordNet archive, the Dropbox archive's byte identity, the scope of the MIT grants, or Boku's obligations for transformed WordNet content. LIC-04 remains open. No licence or rights status is upgraded.
