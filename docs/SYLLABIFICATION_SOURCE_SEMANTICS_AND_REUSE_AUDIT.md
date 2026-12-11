# English syllabification source semantics and reuse audit

**Date:** 2026-12-11  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research-only source evaluation and WordCard data-model guidance. No syllable values, vocabulary, application files, approvals, or production records are changed.

## Executive finding

Boku should keep **syllable count**, **written/orthographic syllable division**, **phonetic syllabification**, and **visual spelling chunks** as separate concepts. They answer different questions and can legitimately disagree.

The existing pinned CMUdict + pysyllables pipeline is useful for syllable counts, but it does not provide syllable boundaries. Two promising boundary datasets were examined:

- **Wolfram's Syllabified English Words** provides more than 74,000 words with paired written and phonetic syllabification, but the resource page does not state a separate reuse licence. Wolfram's current general terms prohibit systematic extraction, bulk downloading, and use with AI-powered tools absent a separate licensing agreement. Do not ingest or bulk-copy this resource without written permission or a suitable separate licence.
- **RhymeNet** provides a larger mixed dataset, but its author explicitly describes subjective phonetic syllabification choices, its written and phonetic divisions are not consistently paired, and the public repository root has no licence file. Do not redistribute its dataset or code without permission and a rights review.

Neither source is promoted to Boku production.

## 1. What the different syllable fields mean

1. **Syllable count:** number of syllabic nuclei in a selected pronunciation. It can vary when a word has pronunciation variants.
2. **Orthographic syllable division:** where a written word is divided for spelling/reading instruction. Dictionary conventions can differ, and a written division is not a direct phonetic transcription.
3. **Phonetic syllabification:** grouping of phonemes into spoken syllables for a particular pronunciation and dialect. A word can have multiple valid pronunciations and potentially different boundaries.
4. **Visual spelling chunks:** learner-facing chunks selected to make spelling patterns easier to see. These are not necessarily linguistic syllables. Boku must not label them as true syllables.

The distinction matters for examples such as *edit*: RhymeNet's author says many dictionaries divide the written form as `ed-it`, while their chosen phonetic grouping is `EH1 - D AH0 T`. The same letters can therefore be grouped differently depending on whether the objective is orthography or sound.

## 2. Wolfram Data Repository: Syllabified English Words

**Resource:** https://datarepository.wolframcloud.com/resources/Syllabified-English-Words/  
**Creator:** Mark Greenberg  
**Created:** 25 February 2026  
**Published size:** more than 74,000 English words.

The resource stores two aligned values for each word:
- `ortho`: written spelling with a bullet at each syllable boundary.
- `phon`: phonetic form with corresponding syllable boundaries.

Its documented method follows the **Maximal Onset Principle**, except where pronunciation is strongly influenced by morphology (the page gives `dis•arm` as an example). It preserves the written `x` in cases where the two phonemes represented by x straddle a spoken boundary. The phonetic transcription is General American, biased toward Southwestern US, and uses [r] rather than IPA [ɹ]. It also documents stress-marking conventions.

### Reuse assessment

- The resource page provides creator and citation metadata but does not display a resource-specific open-data licence.
- Wolfram's current general Terms of Use say users may not systematically extract returned data into a new raw data table or source, and prohibit scraping or bulk downloading. They also restrict using Wolfram Services with AI-powered tools or services without a separate licensing agreement.
- The terms page says alternative licensing options may be available for other uses, including open-source distribution.

**Decision:** Do not bulk download, copy, cache, or adapt this dataset into Boku under the general service terms. It is useful as a methodological reference and possible source for a permission request. Obtain written permission or a separate licence before any data reuse.

### Linguistic assessment

This is the strongest candidate examined for a paired written/phonetic boundary comparison because the two representations align syllable by syllable. However:
- it is one General American pronunciation profile, not a universal English answer;
- its own method includes morphology-sensitive exceptions to maximal onset;
- stress and dialect differences still need to be represented;
- its output should not be mistaken for visual spelling chunks or for a universally mandated dictionary division.

## 3. RhymeNet

**Repository:** https://github.com/stevenwinnick/RhymeNet  
**Latest inspected commit:** `4dd29c3ea5db681a6655898f793a643ab5eccd31` (2023-05-29).

The README reports:
- 201,000 words overall;
- phonetic syllabification for 134,303 words, generated from CMUdict 0.7b using a Greedy Onset Clustering method;
- written syllabification for 91,057 words, taken from a Project Gutenberg edition of Webster's Unabridged Dictionary;
- only 24,360 words have both written and phonetic divisions;
- phonetic syllable divisions are also used to build rhyme and syllable indexes.

### Linguistic assessment

The author explicitly cautions that there is no single agreed-upon best syllabification for every word. The phonetic algorithm uses a selected set of legal consonant clusters informed by linguistic references and the author's own judgments about how examples sound. The author also notes that the resulting phonetic divisions can differ from written dictionary divisions.

This makes RhymeNet valuable as a **comparison and disagreement-discovery source**, not as a definitive source of written syllable breaks. The 24,360 overlap is particularly important: the headline total of 201,000 does not mean 201,000 words have both forms of syllabification.

### Licence and provenance

- The inspected public repository root contains README, source files, and a data folder, but no `LICENSE` file or explicit dataset licence.
- The README identifies CMUdict 0.7b as the pronunciation source and Webster's Unabridged Dictionary as the written-division source. The upstream rights and the creator's own rights in the assembled database must be considered separately.
- CMUdict's own README permits research and commercial use and requests acknowledgment of Carnegie Mellon University. That permission does not automatically license RhymeNet's added dataset, code, or selection/annotation work.
- The use of a Project Gutenberg edition does not by itself establish a licence for RhymeNet's compiled dataset.

**Decision:** Do not redistribute RhymeNet's data or code without permission from its author and a separate upstream-rights review. Its published methodology may be cited and studied.

## 4. Existing Boku syllable-count pipeline

The current research audit covers 10,865 vocabulary words:
- 9,698 already have a syllable count (89.3%).
- 1,167 are missing a count.
- 983 missing words have an unambiguous candidate count in the pinned pysyllables list, with no disagreement among CMUdict pronunciation variants.
- 8 words have pronunciation variants that disagree on syllable count.
- 176 are absent from both audited source snapshots and require manual pronunciation research.

The audit uses:
- pysyllables commit `e1950ac306975f5d197bca7ad5ed9b0c680b0fb2`, file blob `bc56e6c7bcdf9d642fe0db789b68e67e257fea07`;
- CMUdict commit `042e84a2afdae37ab91723dd552dc52aa5616a28`, file blob `7efeb18b5bd77083f7b0db67f9133f3fbac453eb`.

pysyllables derives counts by counting lexical stress markers in CMUdict pronunciations and uses the first pronunciation for its count file. It is therefore a count source, not a syllable-boundary source. The Boku audit correctly preserves CMUdict's distinct pronunciation counts for conflicts rather than silently choosing one.

The existing coverage audit is documented in `docs/BOKU_SYLLABLE_COVERAGE_AUDIT.md` and generated by `scripts/audit_boku_syllable_coverage.py`. It is review-only: it does not update production metadata or approve candidate values.

## 5. Recommended Boku data model and policy

Keep separate fields or linked records for:

- `syllable_count`: count for a named pronunciation/dialect or an explicitly selected default;
- `orthographic_syllables`: written segments and the method/source that supplied them;
- `phonetic_syllables`: phoneme segments tied to a pronunciation and dialect;
- `pronunciation_variant_id`: links a phonetic segmentation to the exact pronunciation variant;
- `syllabification_method`: for example, dictionary-attested, morphology-first plus maximal-onset, or algorithmic review candidate;
- `source_revision` and `source_record_id`: reproducible provenance;
- `review_status` and `uncertainty_notes`: distinguish candidate, reviewed, and accepted material.

Keep Boku's learner-oriented visual spelling chunks in a separate field and UI treatment. Do not generate them by copying syllable boundaries. Do not imply that a single written division is the only correct one where pronunciation, dialect, morphology, or dictionary conventions create legitimate variation.

### Suggested research pipeline

1. Preserve the current count-only audit and resolve missing counts separately from boundary work.
2. Use pinned CMUdict pronunciations to generate **phonetic** syllabification candidates with an explicit onset/coda method. Retain every pronunciation variant.
3. Build a distinct **orthographic** candidate layer. Compare independently licensed dictionary sources and document disagreements; do not infer written divisions from phonetic divisions by character position.
4. Keep morphology-sensitive cases (prefixes, suffixes, compounds, and transparent morpheme boundaries) as explicit review flags. Do not make the algorithm split every apparent morpheme if that conflicts with pronunciation or standard dictionary convention.
5. Validate a representative sample across short/long words, consonant clusters, silent letters, stress shifts, inflected forms, compounds, and dialect-sensitive pronunciations.
6. Keep every generated boundary as a candidate until the source/method and learner-facing convention are explicitly chosen.

## Source references

- Wolfram resource page: https://datarepository.wolframcloud.com/resources/Syllabified-English-Words/
- Wolfram general Terms of Use: https://legal.wolfram.com/terms/wolfram-terms-of-use/
- RhymeNet README and method: https://github.com/stevenwinnick/RhymeNet
- CMUdict repository and usage statement: https://github.com/cmusphinx/cmudict
- pysyllables source and count method: https://github.com/voberoi/pysyllables
- NLTK Legality Principle and Onset Maximization documentation: https://www.nltk.org/api/nltk.tokenize.legality_principle.html
- Boku's existing coverage audit: `docs/BOKU_SYLLABLE_COVERAGE_AUDIT.md`

## Decision summary

| Resource | Research value | Reuse decision |
|---|---|---|
| CMUdict 0.7b | Pronunciations and pronunciation variants; no explicit syllable boundaries | Retain with its notice and pinned source provenance |
| pysyllables | Reproducible counts derived from CMUdict; no boundaries | Retain as count-only evidence |
| Wolfram Syllabified English Words | Paired written and phonetic divisions, >74k words | No bulk reuse without separate permission/licence |
| RhymeNet | Large phonetic and written boundary comparison set | No redistribution without author permission and upstream rights review |
| Boku-generated candidates | Potentially tailored to Boku's chosen educational convention | Research-only until independently reviewed |


## 6. Syllabificator: algorithm benchmark, not a ready-to-import source

**Repository:** https://github.com/guslatho/syllabificator  
**Licence displayed by GitHub:** GPL-3.0.

The project implements multiple English/Dutch syllabification approaches, including:
- a Conditional Random Field (CRF) replication of Trogkanis and Elkan (2010);
- a neural-network approach;
- older rule/lookup algorithms, some of which are not available for English.

Its README explicitly says the tool divides words according to phonetic pronunciation, which differs from spelling-convention division. For English, the README reports word error rates of 3.64% for CRF and 1.21% for its neural model on the stated 99.5/0.5% split. It separately quotes the 2010 paper's 96.33% English word accuracy for the CRF. These are project-reported benchmark figures, not independent validation on Boku vocabulary or on Boku's desired learner-facing orthographic convention.

### Reuse and provenance cautions

- The repository's code is GPL-3.0. Do not copy or embed its implementation into Boku unless the project owner has explicitly chosen a compatible licensing strategy.
- The repository contains model weight files as well as code. The README does not provide a clearly separate licence and complete training-data provenance for every model asset. Do not assume the repository's code licence alone resolves model-weight or training-data rights.
- The repository includes a CELEX-named data file and lists CELEX among Dutch evaluation datasets. This does **not** establish that the English model was trained on CELEX; the exact training/evaluation lineage of each model remains to be checked.
- The README says English word inputs longer than 22 characters are not supported by the neural model. It also notes limitations for special characters.
- The task is phonetic syllabification, not orthographic syllable division or Boku's visual spelling chunks.

**Decision:** Keep Syllabificator as an algorithmic benchmark and literature lead only. Do not import its code, model weights, or data. If Boku later needs a syllabifier, independently implement a selected method or obtain an appropriately licensed implementation, then evaluate it against a separately licensed gold-standard sample that matches the intended output type.

## 7. Open algorithm and orthographic-pattern leads

Two additional sources are useful for research but should not be conflated:

- **NLTK's Legality Principle documentation** describes syllable onset/coda legality and onset maximization. It is a linguistic algorithmic principle, not a word-by-word syllabification gold dataset: https://www.nltk.org/api/nltk.tokenize.legality_principle.html
- **Hunspell's US English hyphenation patterns** are BSD-style licensed with copying, redistribution, and modification permitted while retaining the notices. They are designed for line-breaking/hyphenation, however, not guaranteed to encode phonetic syllabification or a learner's preferred spelling chunks: https://github.com/hunspell/hyphen/blob/master/README_hyph_en_US.txt

Hunspell patterns may be a practical, permissively licensed orthographic-break baseline, but they must be audited for dictionary syllable semantics before Boku treats their output as syllables. They should never be substituted for pronunciation-aware phonetic syllabification.



## 8. IPA-dict: useful pronunciation coverage, not a syllable-boundary source

**Repository:** https://github.com/open-dict-data/ipa-dict  
**Declared repository licence:** MIT, with explicit exceptions for third-party datasets.

The project publishes IPA wordlists for both `en_US` (General American) and `en_UK` (Received Pronunciation), among other language varieties. Its README says the entries combine manual and semi-automatic work, multiple possible pronunciations are retained where available, and inflected forms may have separate entries.

The English data has important lineage distinctions:
- `en_US` is based on a modified CMUdict-to-IPA conversion, with stress markers added using the syllabify project. It is therefore not an independent pronunciation corroboration of CMUdict.
- `en_UK` is derived from `ipacards`, which the IPA-dict README identifies as GPL-3.0. Do not assume the repository-wide MIT statement overrides that upstream licence for this subset.
- The repository explicitly says third-party datasets retain their original licences.

**Decision:** IPA-dict is a possible separately versioned pronunciation reference for comparing US and UK forms, subject to subset-specific licence and provenance handling. It does not supply the written syllable divisions needed by WordCard and must not be treated as a syllabification dataset or as independent corroboration for its CMUdict-derived US entries.

Source: https://github.com/open-dict-data/ipa-dict


## 9. ViC syllabified dictionary / Buckeye Corpus

A dissertation describing the ViC syllabified dictionary reports **10,444 words** with syllabification and pronunciations in CMU-style phonetic encoding. Its procedure is based on Fisher's algorithm and Kahn's syllabification principles: extend the onset as far as a legal onset cluster permits, use only attested onset/coda clusters, and disallow ambisyllabicity. The dissertation notes that some processed entries were manually corrected.

This is a useful small **phonetic benchmark** for North American conversational English, but it is not an orthographic syllable-break dictionary. It also has source-access restrictions:
- The Buckeye Corpus is described by its publisher as free for **noncommercial** uses and requires registration.
- The publisher's FAQ says copies may only be hosted on a password-protected server for the licensed lab/class group, not made available to the general public.
- Stanford's corpus access page lists Buckeye among resources with restricted eligibility.

**Decision:** Do not import the ViC syllabified dictionary or Buckeye-derived records into Boku's public or potentially commercial dataset without a separate permission/licence review. Keep its published syllabification method as a literature reference and potential non-commercial validation lead only.

Sources:
- Kang (2015), *Information in Sub-lexical Speech Units: A Cross-Linguistic Study*, Chapter 2: https://escholarship.org/uc/item/4d53x2dj
- Buckeye Corpus home and access terms: https://buckeyecorpus.osu.edu/home
- Buckeye Corpus FAQ: https://buckeyecorpus.osu.edu/faq
- Stanford corpus access restrictions: https://linguistics.stanford.edu/resources/resources-corpora/accessing-corpora


## 10. Verified Boku syllable coverage results (workflow #1145)

The workflow now includes the syllable audit report in its downloadable artifact. The #1145 audit covered 10,865 vocabulary words and reported:

| Measure | Words |
|---|---:|
| Existing syllable metadata | 9,698 |
| Existing exact source matches | 9,649 |
| Existing alternative-pronunciation values | 2 |
| Existing estimated overrides | 2 |
| Existing estimated values without source | 45 |
| Missing syllable metadata | 1,167 |
| Missing words with a source count | 991 |
| Unambiguous source candidates | 983 |
| Pronunciation-variant reviews | 8 |
| Manual pronunciation reviews | 176 |
| Total review records exported | 1,216 |

The audit found no existing unresolved mismatches, no unverified values without source, no source candidates lacking CMUdict variants, and no source candidates with a variant-count mismatch.

### Existing metadata exceptions

- **45 existing counts** are marked as estimates without source evidence. They remain in place but should not be presented as source-verified.
- **2 estimated overrides disagree with the pinned source count:** `entrepreneurialism` is recorded as 7 while the source count/CMUdict variants give 8; `separatism` is recorded as 4 while the source gives 5. These need manual pronunciation/dialect review, not automatic replacement.
- **2 alternative-pronunciation values** (`our`, `ours`) have both one- and two-syllable CMUdict variants. Retain pronunciation variation rather than forcing one universal count.

### Eight source-variant review words

`conciliatory` (5/6), `dour` (1/2), `forte` (1/2), `maverick` (2/3), `oeuvre` (1/2), `quandary` (2/3), `retiring` (3/4), and `segue` (1/2).

### Decision

The 983 unambiguous values are research candidates only. Do not overwrite current metadata automatically. Resolve dialect and pronunciation policy first, manually review the eight variant words and 176 manual cases, and source the 45 existing estimates plus the two conflicting overrides. The audit is coverage/count evidence only; it does not provide orthographic syllable boundaries and does not generate Boku visual spelling chunks.

**Artifact:** workflow #1145, artifact ID `16526005595`, `build/boku-syllable-coverage-audit.json` and `build/boku-syllable-coverage-audit.md`.


## 11. CMUdict / pysyllables licensing clarification

The syllable-count source used for the audit has two separate licensing layers:

- The **pysyllables package code** is published under the MIT License. Its README says its bundled count table is generated from the CMU Pronouncing Dictionary by counting lexical stress markers: https://github.com/voberoi/pysyllables and https://pypi.org/project/pysyllables/
- The **underlying CMU Pronouncing Dictionary data** is Carnegie Mellon University material. The current CMUdict repository supplies a BSD-2-Clause-style license requiring the copyright notice, conditions, and disclaimer to be retained in source redistributions and reproduced in binary-distribution documentation/materials: https://github.com/cmusphinx/cmudict/blob/master/LICENSE
- CMU's README explicitly says research and commercial use are unrestricted and requests acknowledgement of the dictionary's origin when it is used or redistributed: https://github.com/cmusphinx/cmudict

**Reuse decision:** The MIT license on the pysyllables code should not be treated as replacing the CMUdict terms for the derived syllable-count data. If Boku redistributes CMUdict-derived counts, preserve the CMU copyright/license notice and disclaimer and acknowledge Carnegie Mellon University. Keep the pinned source revision and checksums with the generated data. The current audit only reports coverage and does not import or overwrite Boku metadata.


### Exact pronunciation-source revisions

Workflow #1145 pinned:
- `voberoi/pysyllables` commit `e1950ac306975f5d197bca7ad5ed9b0c680b0fb2`, file blob `bc56e6c7bcdf9d642fe0db789b68e67e257fea07`.
- `Alexir/CMUdict` commit `042e84a2afdae37ab91723dd552dc52aa5616a28`, `cmudict-0.7b` file blob `7efeb18b5bd77083f7b0db67f9133f3fbac453eb`.

The count method is the number of lexical stress markers in each CMUdict pronunciation. The pysyllables table uses the **first pronunciation only**; the Boku audit separately checks all CMUdict pronunciation variants and routes differing syllable counts to manual review. This is why the report distinguishes first-pronunciation counts from variant-count sets.
