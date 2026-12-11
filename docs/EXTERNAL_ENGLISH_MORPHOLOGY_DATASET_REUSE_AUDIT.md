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

## 3. Decision

| Dataset | License | Independence from Boku's MorphyNet | Recommended role |
|---|---|---|---|
| Fixie English Morpheme Segmentation Lexicon | CC BY-SA 3.0 | No; derived from MorphyNet | Review-only segmentation and affix glossary cross-check |
| MorphoLex-EN | CC BY-NC-SA 4.0 | Separate research database, but non-commercial | Non-commercial research reference only; exclude from production |

Neither dataset changes Boku's production vocabulary, metadata, family graph, or WordCard. No human approvals or production edges are created by this audit.

## 4. WordCard display boundary

Keep three different concepts separate in both the data model and interface:

- **Syllables:** phonological units, backed by pronunciation evidence such as CMUdict. Their count and boundaries must not be inferred from spelling morphology.
- **Morphemes:** meaningful morphological constituents such as prefixes, roots, and suffixes. They can cross syllable boundaries or have spelling alternations.
- **Visual chunks:** Boku's learner-facing spelling groupings. These are a custom teaching aid, not linguistic syllables or morphemes.

If Boku later uses Fixie segmentation as a candidate source, store it in a distinct morphology field with source/version and review status. Never overwrite authentic syllable data or silently relabel morpheme segmentation as syllabification.
