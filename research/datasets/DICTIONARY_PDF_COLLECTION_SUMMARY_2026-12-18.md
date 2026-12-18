# Uploaded Dictionary PDF Collection Summary — 2026-12-18

## Collection inventory

The private Hugging Face repository contains **6 PDF paths representing 5 unique files**. The Easy Read PDF is present twice under two paths with an identical SHA-256 hash.

| Source file | Identified title / edition | Pages | Meaningful text-layer pages | SHA-256 prefix | Reuse status |
|---|---|---:|---:|---|---|
| `Dictionary-PDFs/Easy-Read-Definitions-Dictionary-1/Easy-Read-Definitions-Dictionary-1.pdf` | *Easy Read Definition Dictionary*, Laura Griffiths / Learning Disability Wales, July 2019 | 94 | 2/94 | `4c4e3c184d69` | Restricted; permission required |
| `Dictionary-PDFs/largedictionary/largedictionary.pdf` | *Oxford Collocations Dictionary for Students of English*, first edition, 2002 | 926 | 0/926 | `74ecce7e285b` | Copyright Oxford University Press; no open licence found |
| `Dictionary-PDFs/websterscomplete00webs/websterscomplete00webs.pdf` | *Webster's Complete Dictionary of the English Language*, 1886 | 1,938 | 1,919/1,938 | `1d5ce7700de6` | Public-domain evidence in US/source country; jurisdiction review still needed |
| `Dictionary-PDFs/webstersinternat01webs/webstersinternat01webs.pdf` | *Webster's International Dictionary*, 1907 | 1,070 | 1,063/1,070 | `29e9c4d660fb` | Public-domain evidence in US/source country; jurisdiction review still needed |
| `Dictionary-PDFs/webstersreliable00webs/webstersreliable00webs.pdf` | *Webster's Reliable Dictionary for Home, School and Office*, 1911 | 760 | 722/760 | `710b44346254` | Library of Congress identifies it as public domain and free to use/reuse |
| `Easy-Read-Definitions-Dictionary-1.pdf` | Duplicate of the Easy Read PDF above | 94 | 2/94 | `4c4e3c184d69` | Same restricted source; duplicate |

Full hashes and aggregate OCR/text metrics are in the extraction probe artifact from:
https://github.com/Bukoooooo/Boku/actions/runs/50280714743

The initial inventory and extraction probe used different PDF libraries and text thresholds. The table uses the stricter PyMuPDF meaningful-text counts from the extraction probe.

## What each source can contribute

### 1. Webster dictionaries: strongest definition-enrichment sources

These are the three most promising sources for Boku meaning research.

- Complete 1886: about 29.8 million extracted characters and 4.13 million words; 57,180 POS-abbreviation hits and 798 etymology-label hits.
- International 1907: about 19.8 million extracted characters and 2.70 million words; 40,452 POS-abbreviation hits and 942 etymology-label hits.
- Reliable 1911: about 3.4 million extracted characters and 468,575 words; 20,715 POS-abbreviation hits and 88 etymology-label hits.

None of the three produced IPA-symbol matches in the extraction probe. Do not assume they can supply reliable pronunciation data.

The 500-headword sample found many entry-line, POS, and numbered-sense signals, but those are candidate indicators rather than confirmed extraction precision. The PDFs expose no useful bold-font flags. A column-aware parser and manual validation are required before large-scale extraction.

### 2. Oxford Collocations Dictionary: collocation reference, not an open definition source

The file named `largedictionary.pdf` is actually the first-edition *Oxford Collocations Dictionary for Students of English* (2002), not a generic public-domain dictionary.

It may inform a future collocation feature:
- typical word combinations;
- grammar patterns;
- usage/register labels;
- contextual examples;
- distinctions between uses of polysemous headwords.

It is not a general definition database. The PDF contains an Oxford University Press copyright notice, and no open reuse licence was found. Do not import its definitions, collocations, examples, or study-page text without written permission.

### 3. Easy Read Definition Dictionary: accessible-writing reference only

The 2019 Learning Disability Wales glossary is not a general English dictionary. Its L section has no `light` headword. It may inform broad plain-language writing principles, but its website terms restrict reproduction and modification without permission. Do not import or closely paraphrase its definitions.

## Light prototype findings

The Light research now has three complementary source layers:

1. **OEWN 2025/2026:** 47 exact source senses, unchanged between the two releases:
   - 14 noun
   - 7 verb
   - 25 adjective/satellite
   - 1 adverb

2. **Webster evidence:** additional candidate clusters include day/dawn, the faculty of vision, window openings/panes, life/existence, prosperity/joy, and a low-cost adverb use. Webster Reliable 1911 explicitly supports the prototype's intransitive verb candidate meaning "become light or bright", even though OEWN has no matching Light verb sense.

3. **Modern learner dictionaries:** confirm the common everyday noun, adjective, verb, and travel-light adverb uses. They help distinguish common learner senses from historical, specialist, or rare Webster senses.

Research documents:
- `research/datasets/LIGHT_OEWN_2025_SENSE_CROSSWALK.md`
- `research/datasets/LIGHT_OEWN_2025_2026_DELTA.md`
- `research/datasets/LIGHT_WEBSTER_CANDIDATE_SENSES_2026-12-18.md`
- `research/datasets/LIGHT_MODERN_USAGE_CROSSCHECK_2026-12-18.md`
- `research/datasets/LIGHT_CROSS_SOURCE_ALIGNMENT_2026-12-18.md`
- `research/datasets/LIGHT_WEBSTER_DETAILED_ENTRY_MAP_2026-12-18.md`
- `research/datasets/LIGHT_26_MISSING_SENSES_PRIORITY_REVIEW_2026-12-18.md`
- `research/datasets/WEBSTER_LIGHT_COLUMN_LAYOUT_FINDINGS_2026-12-18.md`

## Rights position

- The three Webster books have public-domain evidence in the United States and/or source country. A preliminary review of Saudi Copyright Law Article 19's 50-year terms and Article 20's transitional provision indicates that these exact 1886, 1907, and 1911 editions are likely outside the ordinary term in Saudi Arabia too. Edition-specific additions and other deployment territories still need legal sign-off. See `research/datasets/WEBSTER_SAUDI_RIGHTS_PRELIMINARY_REVIEW_2026-12-18.md`.
- The Easy Read and Oxford Collocations PDFs are copyrighted/restricted. Uploading them to the private repository does not grant republication rights.
- No definitions, collocations, or examples from the restricted PDFs have been imported into Boku.

## Current research status

**Research only.**

- PDF inventory and duplicate detection: complete.
- Text-layer and OCR feasibility probe: complete.
- Webster Light entry locations and candidate senses: complete at candidate-inventory level.
- OEWN Light 2025/2026 delta: complete; unchanged.
- Modern learner-source cross-check: complete at sense-cluster level.
- 500-headword structural sample: complete; precision not yet validated.
- 20-word context precision validation: in progress.
- Full Webster entry parser and broader vocabulary coverage comparison: pending.
- Individual licensing/jurisdiction review: partially complete.
- Production import or website changes: none.

## Recommended direction

Use the three Webster dictionaries as the main candidates for source-aware meaning enrichment, subject to legal review and successful parser validation. Treat the Oxford Collocations Dictionary as a restricted reference for future collocation research, and the Easy Read glossary as a restricted style reference only. Keep all candidates on the research branch and in a human-review queue until their sense boundaries, provenance, and rights are validated.
