# Dictionary PDF 500-Headword Entry-Structure Probe — 2026-12-18

## Purpose

Test whether the two strongest text-based Webster PDFs can expose entry-like structure for words already in Boku. This is a diagnostic sample, not a full parser or a claim that every candidate line is a valid headword.

## Source snapshot and sample

- Private Hugging Face repository: `Gwizdo/Boku-Datasets`
- Revision: `c45d802690ddd62a83dcc2abe3a25fe7432d18cd`
- Boku vocabulary: 10,927 unique headwords.
- Deterministic sample: 501 headwords, consisting of 100 evenly spaced alphabetical words from each of five Boku second-field buckets, plus `light` if not already sampled.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/50305743472
- Artifact: `boku-dictionary-entry-structure`

## Aggregate results

| Metric | Webster Complete (1886) | Webster International (1907) |
|---|---:|---:|
| PDF pages | 1,938 | 1,070 |
| Pages with any text signal (broader probe threshold) | 1,929 (99.5%) | 1,066 (99.6%) |
| Extracted text lines | 611,194 | 365,182 |
| Sample headwords | 501 | 501 |
| Words with at least one line-start candidate | 423 (84.4%) | 393 (78.4%) |
| Words with POS-label signals near candidates | 376 (75.0%) | 356 (71.1%) |
| Words with numbered-sense signals near candidates | 382 (76.2%) | 361 (72.1%) |
| Words with etymology-label signals near candidates | 230 (45.9%) | 204 (40.7%) |
| Bold-font lines detected | 0 | 0 |

## What the numbers mean

- The PDFs have substantial searchable text and repeated dictionary-like signals across the sample. The stricter extraction probe counted 1,919/1,938 meaningful text-layer pages for Complete and 1,063/1,070 for International; the broader 500-word probe also counted pages with weak or sparse text signals.
- POS abbreviations, numbered-sense markers, and etymology labels appear near many candidate entry lines. This supports further extraction work.
- The text-layer probe found no usable bold-font flags in either PDF. A parser cannot depend on PDF bold styling for headword boundaries.
- The line-start candidate counts are **not confirmed headword coverage**. A normal definition sentence can also begin with a sampled word, especially for common words such as `a`, `light`, `come`, or `open`.
- The Light record itself has many candidate pages because the word appears throughout definitions. The exact Light entry pages were separately located with page-level review: Complete PDF pp. 850–852; International PDF pp. 957–958.
- These aggregate figures do not establish that the senses are correctly segmented or that all candidate words are actually present as headwords.

## Interpretation

The two Webster books are promising for sense enrichment because they provide searchable text, POS markers, numbered definitions, and etymological labels for a large share of the sampled vocabulary.

However, simple line-start matching has insufficient precision. The next extraction stage needs dictionary-specific layout handling:
- separate columns before reading order is reconstructed;
- use indentation, line geometry, font size, and entry punctuation rather than bold flags;
- distinguish true headwords from words that merely begin definition lines;
- identify POS transitions, numbered senses, sub-senses, and cross-references;
- validate candidate boundaries against a manually reviewed sample.

## Recommended next validation

Before attempting large-scale extraction, manually validate a stratified set of approximately 50 headwords from the sample. For each, compare the top candidate page/context against the printed entry and record:
- true headword present / absent;
- POS labels correctly attached;
- numbered senses correctly grouped;
- false positives from definition text;
- whether the entry continues across columns or pages;
- extraction confidence.

Only after this validation should a parser be used to generate candidate sense records.

## Status

- 500-headword aggregate probe: complete.
- PDF text-layer and dictionary-marker signals: promising.
- Bold-font headword detection: unavailable in the extracted layout.
- Precision of candidate headword boundaries: not yet validated.
- Full extraction/import: not authorised and not performed.
- No production vocabulary or website files changed.


## Follow-up validation outcome

A 21-headword context packet was generated and manually spot-checked: `research/datasets/DICTIONARY_21_HEADWORD_CONTEXT_VALIDATION_2026-12-18.md`.

The majority of first-ranked contexts were false positives or could not be reliably interpreted because the PDF's multi-column layout was interleaved. The `light` candidate illustrates the problem: the Complete dictionary's top line-start candidate was PDF p. 592, while the actual Light entry is on pp. 850–852.

Decision: the simple line-start method is **not suitable for bulk extraction**. The aggregate counts above remain structural signals only, not confirmed headword coverage. A column-aware parser using PDF block coordinates is required before the next validation.
