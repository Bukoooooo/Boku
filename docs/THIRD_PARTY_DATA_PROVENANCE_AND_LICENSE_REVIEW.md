# Third-party data provenance and licence review

**Scope:** current Boku research branch, especially syllable counts and part-of-speech metadata. This is a provenance audit, not legal advice. No vocabulary or metadata rows were changed.

## CMU Pronouncing Dictionary and pysyllables

- Boku's current `word-metadata.json` identifies CMUdict vowel-phoneme counts as the source of syllable counts, with manually reviewed estimates for words absent from CMUdict.
- The `pysyllables` project packages syllable counts derived from CMUdict and is MIT-licensed. Its README says it ships a word-to-syllable-count file generated from CMUdict pronunciations.
- The underlying CMUdict repository has its own BSD 3-Clause licence and copyright notice (Carnegie Mellon University, 1993-2015). Its README states research and commercial use are unrestricted and requests acknowledgement of CMUdict as the source.
- Therefore, the pysyllables MIT licence is not a substitute for the underlying CMUdict licence. The distribution should retain both notices and include the upstream CMUdict LICENSE text whenever CMUdict-derived syllable data are distributed.

Sources:
- https://github.com/voberoi/pysyllables
- https://github.com/cmusphinx/cmudict
- https://github.com/cmusphinx/cmudict/blob/master/LICENSE

## CMUdict reproducibility gap

The current `word-metadata.json` names CMUdict as the syllable-count source but does not record the exact upstream commit, release, or checksum used to create the committed counts. The current third-party notice points to the moving upstream repository rather than a pinned revision. This is a provenance/reproducibility gap, not evidence that the data is invalid. Before refreshing any syllable counts, identify the historical snapshot if possible; otherwise regenerate from a deliberately pinned CMUdict commit, record its checksum and the derivation method, preserve manually estimated entries, and review differences before replacing the current metadata.

## Brown Corpus and syllpos

- The `syllpos` README explicitly says its wordlists are taken from the Brown Corpus; it uses CMUdict for syllable counts.
- The `syllpos` MIT LICENSE says the code is MIT-licensed. It does not separately establish a permissive licence for the Brown-Corpus-derived wordlists.
- NLTK's Brown package metadata says the Brown Corpus may be used for non-commercial purposes. The Brown Corpus manual further limits printouts to bona fide non-profit research and says commercial publishers and other non-academic organisations must obtain permission.
- The current Boku repository has no standalone `syllpos` or Brown wordlist directory. Current `word-metadata.json` says POS data come from WordNet 3.1 and manually tagged function words. This means the old Brown reference in `THIRD_PARTY_NOTICES.md` is not confirmed as a current production dependency.
- Decision: do not assume the Brown-derived wordlists are MIT-licensed, and do not import or redistribute them for commercial Boku use without written permission. Keep the notice as a legacy provenance warning until the history of any Brown-derived POS values is conclusively cleared.

Sources:
- https://github.com/mewo2/syllpos
- https://github.com/mewo2/syllpos/blob/master/LICENSE.md
- https://github.com/nltk/nltk_data/blob/gh-pages/packages/corpora/brown.xml
- https://github.com/nltk/nltk_data/blob/gh-pages/DATASET-LICENSES.md
- https://listings.lib.msu.edu/public-corpora/cd421/manuals/brown/INDEX.HTM

## WordNet 3.1 packaging and licence label

The `moos/wordnet-db` README identifies its database files as WordNet 3.1. The repository's LICENSE file is headed `WordNet Release 3.0`, because that is the upstream Princeton licence text supplied with the package. Boku's use of WordNet 3.1 data with the Princeton WordNet licence notice is therefore not a version mismatch. The package wrapper's MIT licence is separate from the underlying WordNet database licence. For WordNet 3.1 POS data, retain the separate copyright line “WordNet 3.1 Copyright 2011 by Princeton University. All rights reserved.” NLTK's wordnet31 package manifest lists that notice with the Princeton permission terms; the existing WordNet 3.0 dictionary definitions retain the 2006 copyright notice.

Sources:
- https://github.com/moos/wordnet-db
- https://github.com/moos/wordnet-db/blob/master/LICENSE

## Repository-level licence boundary

The repository root currently has no `LICENSE` file. `THIRD_PARTY_NOTICES.md` records selected third-party terms but does not declare a licence for Boku's own code or data. Do not infer an overall Boku licence or source compatibility from the repository being public. The project owner must make a separate licensing decision before adopting reciprocal, share-alike, or non-commercial datasets.

## Action items

1. Keep the CMUdict BSD 3-Clause notice alongside the pysyllables MIT notice in all distributions that include derived syllable counts.
2. Audit the history of POS labels for any Brown/syllpos-derived values. If none remain, remove the legacy Brown notice; if any remain, document their exact scope and do not use them commercially without permission.
3. Continue using WordNet 3.1 for POS metadata only with its existing Princeton notice.
4. Do not add a repository-wide licence without the project owner's explicit choice.


## Vocabulary frequency and dictionary-definition sources

### Google Books Ngram wordlist

Boku's README identifies `david47k/top-english-wordlists` as the source of word-frequency ordering. Its README says the compilation derives from Google Books Ngram English data set version 20120701, years 1950-2012, and is licensed CC BY 3.0. Boku uses a filtered selection. Attribution should name David47k and the Ngram dataset/version, link the CC BY 3.0 licence, and identify Boku's filtering.

Sources:
- https://github.com/david47k/top-english-wordlists
- https://creativecommons.org/licenses/by/3.0/

### Dictionary definitions and related lexical fields

The Boku README points to `nightblade9/simple-english-dictionary`. That repository's README says its files are outputs from `tusharlock10/Dictionary`. Tushar's `data_maker.py` imports `nltk.corpus.wordnet` and builds meanings, hypernym context, examples, synonyms, and antonyms from WordNet synsets. NLTK's `wordnet` corpus manifest identifies the corpus as WordNet 3.0.

The nightblade9 and Tushar repositories each display MIT licences for their own repositories/code. Those MIT notices do not supersede the underlying Princeton WordNet licence for the generated lexical data. The WordNet 3.0 licence is already reproduced in section 3 of `THIRD_PARTY_NOTICES.md`. The Tushar generator does not pin the NLTK corpus release or exact corpus snapshot, so the source lineage is WordNet 3.0 but the precise extraction snapshot remains unknown.

Sources:
- https://github.com/nightblade9/simple-english-dictionary
- https://github.com/nightblade9/simple-english-dictionary/blob/main/LICENSE
- https://github.com/tusharlock10/Dictionary
- https://github.com/tusharlock10/Dictionary/blob/master/data_maker.py
- https://github.com/tusharlock10/Dictionary/blob/master/LICENSE
- https://github.com/nltk/nltk_data/blob/gh-pages/packages/corpora/wordnet.xml

### Actions

1. Preserve CC BY 3.0 attribution for the Google Books Ngram-derived frequency list and identify the filtered selection.
2. Preserve the Princeton WordNet 3.0 notice for definitions and related lexical fields, separately from WordNet 3.1 POS metadata.
3. Treat the exact NLTK WordNet snapshot used by the upstream definition generator as unpinned. Do not claim a precise build revision unless it can be recovered from historical source files or regenerated with a pinned NLTK corpus snapshot.
4. Do not treat the wrapper repositories' MIT licences as replacing the WordNet data licence.


## CMUdict/pysyllables syllable-count alignment audit

- Boku `word-metadata.json` contains 10,255 syllable-count entries. Compared them against the pinned current `pysyllables/syllable-counts.txt` snapshot at repository commit `e1950ac306975f5d197bca7ad5ed9b0c680b0fb2`, blob `bc56e6c7bcdf9d642fe0db789b68e67e257fea07`.
- 10,191 Boku entries occur in that source list; 10,187 match exactly. The four differences are `entrepreneurialism` (Boku 7, source 8; already flagged as estimated), `separatism` (Boku 4, source 5; already flagged as estimated), `our` (Boku 1, source 2), and `ours` (Boku 1, source 2).
- The `our` and `ours` values are valid one-syllable alternatives in the CMUdict 0.7b file: both have alternate one-syllable pronunciations as well as the two-syllable first-listed pronunciation. Do not overwrite these values just to match pysyllables' first-pronunciation rule.
- The remaining 64 Boku entries are absent from the pysyllables snapshot; all 64 are explicitly marked `syllablesEstimated: true`.
- The pysyllables generation script downloads `Alexir/CMUdict/master/cmudict-0.7b` without pinning a commit. The audited CMUdict file is at commit `042e84a2afdae37ab91723dd552dc52aa5616a28`, identifies itself as CMUdict 0.07, and carries the 1993-2015 Carnegie Mellon copyright notice. This is the audit snapshot, not necessarily the exact revision used for the original Boku import.
- Decision: no syllable counts changed. Updated only the source description in `word-metadata.json` and the provenance/licence notes. Keep the two estimated exceptions flagged, retain the valid `our/ours` pronunciation variants, and pin exact upstream revisions before any future regeneration.

Sources:
- https://github.com/voberoi/pysyllables/tree/e1950ac306975f5d197bca7ad5ed9b0c680b0fb2
- https://github.com/voberoi/pysyllables/blob/e1950ac306975f5d197bca7ad5ed9b0c680b0fb2/pysyllables/syllable-counts.txt
- https://github.com/voberoi/pysyllables/blob/e1950ac306975f5d197bca7ad5ed9b0c680b0fb2/scripts/download_syllable_counts.sh
- https://github.com/Alexir/CMUdict/blob/042e84a2afdae37ab91723dd552dc52aa5616a28/cmudict-0.7b
- https://github.com/Alexir/CMUdict/blob/042e84a2afdae37ab91723dd552dc52aa5616a28/LICENSE


## Current Boku syllable metadata coverage

See BOKU_SYLLABLE_COVERAGE_AUDIT.md. The workflow downloads pinned pysyllables and CMUdict 0.7b snapshots and regenerates a machine-readable coverage queue as a workflow artifact. This is research-only; no syllable values are auto-applied.
