# External English morphology dataset reuse audit

**Date:** 2026-12-11  
**Scope:** MorphoLex-EN and the Fixie English Morpheme Segmentation Lexicon. Research-only review; no data is imported into Boku.

## Executive finding

The Fixie lexicon is a potentially useful secondary segmentation and affix-glossary reference. It is not independent evidence for MorphyNet relationships, and it is not a typed derivational-family graph. MorphoLex-EN is much larger, but its repository applies CC BY-NC-SA 4.0, so it is not suitable for commercial Boku reuse.

## 1. Fixie English Morpheme Segmentation Lexicon

Sources:
- Dataset and download page: https://ling.fixie.tools/morphology/data
- Hugging Face mirror: https://huggingface.co/datasets/rodrigolmirco/english-morpheme-segmentation
- MorphyNet source paper: https://aclanthology.org/2021.sigmorphon-1.5/
- CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/

### Contents and method

The publisher describes:
- 8,740 English word segmentations.
- CSV fields: `word`, `segmentation`, `morphemes`, `structure`, and `n_morphemes`.
- An affix table with `morpheme`, `type`, `class`, `meaning`, `part_of_speech_change`, and `n_words`.
- 73 prefixes and 79 suffixes on the download page; the Hugging Face dataset card describes 171 affix senses. Verify the exact row/type counts from a pinned file before using them.
- The publisher says roots are English base words, not Greek/Latin roots. It gives spelling-change examples such as written `believ` with underlying `believe`.
- The publisher says segmentations come from MorphyNet, retaining high- and medium-confidence analyses, removing likely proper nouns, abbreviations, and a hand blocklist, and excluding analyses sourced only from MorphoLex-EN.
- Affix meanings and part-of-speech changes were written by Fixie Tools for classroom use.
- The publisher reports about 90% expected-affix matching on a held-out curated set. The public dataset description does not specify the sample size, annotation protocol, or per-record confidence values; treat this as a publisher-reported result, not independent validation.

### Semantic limitations for Boku

1. **Not an independent source.** The word segmentations derive from MorphyNet, which Boku already audits. Agreement between the two is useful for discovering disagreements or spelling-boundary hypotheses, but it cannot independently corroborate a MorphyNet edge.
2. **Not a derivational graph.** The word rows provide segmentation and morpheme structure, not directed source-lemma/target-lemma edges or per-word POS transitions.
3. **Inflection is included.** The publisher's own example `teachers = teach + -er + -s` contains plural inflection. The word rows do not themselves mark each suffix token as derivational or inflectional; the affix table's class is affix-level metadata, not a typed relationship for every word.
4. **English-base roots only.** It is not a substitute for a Greek/Latin root and combining-form lexicon.
5. **Confidence is not auditable per row from the published schema.** “High/medium confidence” is a dataset selection statement, not a confidence field that Boku can preserve.

### Recommended Boku use

- Keep it as a review-only segmentation cross-check and a candidate glossary for common English prefixes/suffixes.
- Compare it against Boku's own pinned MorphyNet and curated affix evidence; flag disagreements rather than selecting either analysis automatically.
- Do not import its word segmentation as a derivational family edge, and do not infer a family from shared segmented roots.
- If any portion is adapted or redistributed, retain attribution to Fixie Tools and MorphyNet and comply with CC BY-SA 3.0, including share-alike obligations for adapted material. Boku's project-level licensing should be clarified before redistribution.

## 2. MorphoLex-EN

Sources:
- Repository: https://github.com/hugomailhot/MorphoLex-en
- Exact repository licence: https://github.com/hugomailhot/MorphoLex-en/blob/master/LICENSE.md
- Dataset paper: https://doi.org/10.3758/s13428-017-0981-8
- PubMed abstract: https://pubmed.ncbi.nlm.nih.gov/29124719/
- CC BY-NC-SA 4.0 legal code: https://creativecommons.org/licenses/by-nc-sa/4.0/

The paper describes a freely available database with morphological variables for 68,624 English Lexicon Project words. The repository's `LICENSE.md` is explicitly **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)**. The non-commercial condition makes it unsuitable for commercial Boku redistribution or product data. Do not import its rows into production data. It may be consulted for non-commercial research only after the intended use is checked against the licence and the source data's provenance.

The Fixie dataset explicitly says analyses sourced only from MorphoLex-EN were excluded. This is an important separation: Fixie's stated CC BY-SA 3.0 terms do not make MorphoLex itself commercially reusable.

## 3. CatVar 2.1: English categorial-variation clusters

Sources:
- Official CatVar 2.1 page: https://clipdemos.umiacs.umd.edu/catvar/
- GitHub data and source documentation: https://github.com/nizarhabash1/catvar
- Exact data file: https://github.com/nizarhabash1/catvar/blob/master/catvar21.signed
- Open Software License 1.1: https://github.com/nizarhabash1/catvar/blob/master/LICENSE.txt
- UDer 1.1 harmonized resource summary: https://ufal.mff.cuni.cz/universal-derivations

### What it contains

CatVar groups uninflected English lexemes with categorial (POS) variants into clusters. Examples include *hunger* (verb/noun), *hungry* (adjective), and *hungriness* (noun), or *develop*, *developer*, *developed*, *developing*, and *development*. It is a broad cross-POS family resource, not a directed derivation graph.

The pinned GitHub file `catvar21.signed` has blob SHA `7d3c11b6e71425a35a1fba555595931ff334eedc` at repository commit `849925e11458ee59c77175759a21d023698d2255`. Parsing its published cluster format yields:
- 51,972 clusters.
- 82,675 unique word-plus-POS lexemes.
- 13,368 non-singleton clusters.
- 77,532 implied pairwise links when every member of each non-singleton cluster is paired with every other member (a cluster-to-edge expansion, not 77,532 directed derivations).
- 4 POS tags: noun, adjective, adverb, verb.
- Boku vocabulary overlap: 10,458 of 10,865 word spellings.
- 7,577 CatVar clusters contain at least one Boku vocabulary word; 3,853 contain at least two Boku words; 3,281 are fully contained in Boku's vocabulary.

The official CatVar web page advertises different aggregate counts (63,146 clusters and 109,807 words), while the GitHub 2.1 README/file describe 51,972 clusters and 82,676 word/POS entries (82,675 unique). The 2018 resource review reports 77,532 relations and 13,368 non-singleton families, matching the pairwise expansion of the pinned GitHub clusters. UDer 1.1 reports a harmonized CatVar representation with 24,628 relations and 58,047 families. These totals describe different releases or harmonization/counting conventions and must not be mixed. The pinned GitHub file above is the reproducible snapshot used for the overlap calculation.

### Structure and provenance limitations

- The file is cluster-based: each cluster lists word/POS items with source-signature codes. It does not encode a parent/child direction, immediate base, affix, morpheme boundary, or relation type for each pair.
- Source signatures are attached to lexical entries, not necessarily to every pairwise relation in a cluster. A shared cluster must not be treated as proof that every member derives directly from every other member.
- CatVar combines several older sources and methods: WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, the LCS verb/preposition lexicon, LDOCE, and Porter-stemmer clustering. Some inputs have their own provenance and rights conditions. The CatVar README's signature codes help identify entry-level sources but do not resolve every relation's evidence.
- It is useful for finding POS-family candidates and discovering missing Boku lexical links, but its 2003-era data and broad clustering require careful review. Its output may include semantic/categorial relatives that are not direct morphological derivations.

### Licence and distribution risk

CatVar 2.1 is licensed under the Open Software License 1.1 (OSL-1.1), not a permissive dictionary-data licence. OSL-1.1 requires distributed copies and derivative works to use OSL-1.1. Its external-deployment clause treats network deployment of a derivative work as distribution. Therefore embedding CatVar-derived clusters in Boku's public PWA could impose OSL-1.1 licensing on the derivative data/application component. The licence also does not grant third-party rights beyond those the CatVar licensor controls; its source list includes Brown Corpus and LDOCE among other inputs.

**Decision:** research-only candidate discovery. Do not copy CatVar clusters or derived family links into Boku's production data or public PWA unless the project explicitly accepts OSL-1.1 obligations and the underlying third-party source rights are separately cleared. If used for private review, preserve the source signatures and independently verify each proposed Boku relationship.

## 4. E-CELEX: English derivational morphology from CELEX 2.5

Sources:
- CELEX 2.5 product page: https://catalog.ldc.upenn.edu/LDC96L14
- CELEX user agreement: https://catalog.ldc.upenn.edu/license/celex-user-agreement.pdf
- Universal Derivations 1.1 resource inventory: https://ufal.mff.cuni.cz/universal-derivations
- Morphological Resources of Derivational Word-Formation Relations (2018 review): https://lukyjanek.github.io/publications/2018-techrep-dermorpho.pdf

E-CELEX is the English derivational lexicon derived from the English CELEX 2.5 database. A 2018 resource review reports approximately 43,650 lemmas, 56,245 relations, and 10,535 families. CELEX itself contains detailed English orthography, phonology, derivational/compositional morphology, inflectional paradigms, syntax, and frequency information. This makes it a potentially valuable research benchmark for distinguishing derivation, composition, and inflection.

**Distribution restriction:** the LDC CELEX user agreement says the database is for research purposes and may not be copied or redistributed outside the user's research group. Do not treat the UDer inventory's “GPL-3.0 (for scripts)” note as a licence for the underlying CELEX data; the CELEX database remains subject to its own user agreement. It is not suitable for importing into Boku's public PWA or a commercial product.

**Language distinction:** the University of Stuttgart DErivCELEX download page describes the German DErivCELEX resource. Do not confuse that German resource with E-CELEX, the English derivational lexicon based on CELEX 2.5.

Decision: research-only comparison if Boku has authorized CELEX access and the user agreement permits the planned analysis. No CELEX data should be copied into the repository or redistributed.

## 5. Decision

| Dataset | License | Independence from Boku's MorphyNet | Recommended role |
|---|---|---|---|
| Fixie English Morpheme Segmentation Lexicon | CC BY-SA 3.0 | No; derived from MorphyNet | Review-only segmentation and affix glossary cross-check |
| MorphoLex-EN | CC BY-NC-SA 4.0 | Separate research database, but non-commercial | Non-commercial research reference only; exclude from production |
| CatVar 2.1 | OSL-1.1 | Mixed older sources; not independent for every relation | Private candidate discovery only; no public PWA import without accepting OSL and clearing source rights |
| E-CELEX | CELEX/LDC user agreement | Expert-constructed English morphology; access and reuse restricted | Research-only if access agreement permits; no repository copy or public PWA import |

None of these datasets changes Boku's production vocabulary, metadata, family graph, or WordCard. No human approvals or production edges are created by this audit. The current repository root has no `LICENSE` file, so Boku's own project-level licensing and compatibility with reciprocal licences remain unresolved; do not redistribute adapted share-alike or OSL-licensed material until that is deliberately decided.

## 6. WordCard display boundary

Keep three different concepts separate in both the data model and interface:

- **Syllables:** phonological units, backed by pronunciation evidence such as CMUdict. Their count and boundaries must not be inferred from spelling morphology.
- **Morphemes:** meaningful morphological constituents such as prefixes, roots, and suffixes. They can cross syllable boundaries or have spelling alternations.
- **Visual chunks:** Boku's learner-facing spelling groupings. These are a custom teaching aid, not linguistic syllables or morphemes.

If Boku later uses Fixie segmentation as a candidate source, store it in a distinct morphology field with source/version and review status. Never overwrite authentic syllable data or silently relabel morpheme segmentation as syllabification.

