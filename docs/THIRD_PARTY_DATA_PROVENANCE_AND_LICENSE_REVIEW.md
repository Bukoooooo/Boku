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

The `moos/wordnet-db` README identifies its database files as WordNet 3.1. The repository's LICENSE file is headed `WordNet Release 3.0`, because that is the upstream Princeton licence text supplied with the package. Boku's use of WordNet 3.1 data with the Princeton WordNet licence notice is therefore not a version mismatch. The package wrapper's MIT licence is separate from the underlying WordNet database licence.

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
