# Boku Definition Renewal — Source Lineage and Pilot Batch Report

**Project:** BDR-001  
**Date:** 2026-12-19  
**Branch:** `research/dataset-integration-2026-12-12`  
**Status:** Source investigation in progress; first 120 definition drafts created.

## 1. Existing vocabulary source investigation

The current `vocabulary.json` contains 10,927 four-field records. Git history shows:

- The initial 5,000-entry vocabulary was added on 2026-12-09 in commit `d48f123830574f67161e3146422888d4c340c242`.
- Subsequent commits expanded the vocabulary in A–G, H–N, O–U, and V–Z batches, each described as adding "sourced definitions".
- The initial 5,000 records are present in the original import commit with the same definition wording now found in the current file.
- `word-metadata.json` records that its POS metadata comes from Princeton WordNet 3.1 lexical index files. It does not explicitly identify the source of every definition in `vocabulary.json`.

**Important provenance distinction:** several existing glosses have the familiar style and wording of WordNet definitions, but the current Git history does not identify a complete, pinned source file or generation log for all 10,927 definition strings. The separate Simple English Dictionary/Tushar audit proves that source chain is WordNet-derived, but does not prove that the current Boku vocabulary was imported from that exact archive. Do not conflate these two lineages.

## 2. POS metadata coverage

The vocabulary contains 10,927 headwords. The current metadata file contains POS arrays for 10,926 of them.

- POS metadata is available for 10,926 headwords.
- `Samhain` is the one current vocabulary headword without a matching `word-metadata.json` record.
- The POS arrays can include multiple parts of speech for a single spelling.
- The legacy definition record itself still contains only `[word, number, definition, sound_key]`; it does not store a definition-specific POS or stable sense ID.

For renewal, each draft therefore retains the complete existing POS array and separately records a candidate POS for the specific legacy gloss. Candidate POS is not treated as verified until mapped to a pinned source sense.

## 3. Pilot batches created

Four separate research-only JSON batches have been committed:

| Batch | Vocabulary positions | Drafts | Special review flags |
|---|---:|---:|---|
| BDR-001-0001 | 1–20 | 20 | None |
| BDR-001-0002 | 21–40 | 20 | None |
| BDR-001-0003 | 41–60 | 20 | None |
| BDR-001-0004 | 61–80 | 20 | `made`: malformed source tail |
| **Total** | **1–120** | **120** | **1 flagged** |

Each record preserves:
- the exact original headword, number, definition, and sound key;
- the complete current POS list from `word-metadata.json`;
- a newly written Boku definition draft;
- a candidate POS for that specific gloss;
- source-lineage and validation status;
- review notes where the source text is unclear.

No existing vocabulary or metadata record was changed.

## 4. Automated structural validation

The 120 draft records were checked against the current baseline:

| Check | Result |
|---|---:|
| Draft records | 120 |
| Exact original record matches | 120 / 120 |
| Candidate POS exists in the word's existing POS metadata | 120 / 120 |
| Empty rewritten definitions | 0 |
| Duplicate headwords within pilot batches | 0 |
| Structural validation failures | 0 |
| Records requiring source inspection | 1 (`made`) |

This validates record integrity and metadata consistency only. It does **not** prove semantic equivalence, source clearance, or human approval.

## 5. Quality and rights controls

- The drafts are original Boku wording, not verbatim copies of the current glosses.
- No mechanical synonym-substitution process is used.
- The source meaning is retained as a separate field for comparison and recovery.
- The legacy source chain remains under investigation; paraphrasing does not itself resolve licence or database-right questions.
- The existing Simple English Dictionary/Tushar/WordNet chain remains gated until exact corpus version, archive identity, and notice obligations are reconciled.
- Open English WordNet is a promising corroboration and sense-mapping source, but shared WordNet ancestry must not be counted as independent corroboration.
- Copyrighted Oxford and Easy Read PDFs remain excluded from bulk extraction.
- Public-domain Webster PDFs remain candidate reference sources, subject to the column-aware extraction and jurisdiction review already documented.

## 6. Next processing steps

1. Continue drafting the existing vocabulary in 20–50-record batches, preserving every legacy record.
2. Map definition-specific POS and sense IDs against the pinned WordNet/OEWN evidence where available.
3. Run meaning-preservation review and source-text similarity checks on each batch.
4. Investigate malformed or ambiguous original records rather than silently guessing.
5. Build the final sense-aware renewal export only after the one-definition-per-word legacy limitation is understood and no distinct meanings are collapsed.

## 7. Progress snapshot

| Metric | Count |
|---|---:|
| Existing vocabulary records | 10,927 |
| Structurally audited | 10,927 |
| Draft definitions created | 240 |
| Drafts with original-record integrity checks passed | 240 |
| Drafts with candidate POS present in metadata | 240 |
| Drafts flagged for source inspection | 36 |
| Independently source-validated definitions | 0 |
| Human-approved definitions | 0 |
| Remaining definitions without a draft | 10,687 |

**Draft coverage:** 240 / 10,927 = 2.20%.  
**Verified renewal completion:** 0%. The drafts are not yet independently source-validated or approved.

## 8. Branch and production boundary

All files are committed only to `research/dataset-integration-2026-12-12`. The original `vocabulary.json`, `word-metadata.json`, `main`, and the live website remain unchanged. No merge, deployment, or production import has been performed.


## Batch 5–12 continuation

Two additional 20-record batches have been added after the initial source-lineage report:
- `BDR-001-0005`: vocabulary positions 81–100.
- `BDR-001-0006`: vocabulary positions 101–120.
- `BDR-001-0007`: vocabulary positions 121–140. This batch contains 13 entries flagged for sense/source inspection because the original glosses are unusually narrow, vague, or potentially ambiguous.

A fresh six-batch integrity check confirms all 240 original word/number/definition/sound-key tuples match the unchanged legacy file, all 240 candidate POS labels exist in the corresponding metadata arrays, and no batch record has an empty rewrite. Source-inspection flags include the malformed `made` definition, sense-level ambiguities in batch 7, and flagged entries in batches 8–12.


## Batch 8–12 continuation

Five additional 20-record batches were added, covering vocabulary positions 141–240. Automated checks on these 100 entries: original tuple matches 100/100; candidate POS labels present in metadata 100/100; empty rewrites 0. 22 entries are explicitly flagged for source/sense review. These are draft integrity checks only, not independent semantic validation or approval.


## Latest progress (2026-12-19, consolidated workflow)

- Existing vocabulary records: 10,927.
- Structurally audited records: 10,927.
- Draft definitions in the consolidated dataset: 440 (4.03% coverage).
- Original-record integrity checks passed: 440/440.
- Candidate POS labels present in metadata: 440/440.
- Empty rewrites: 0.
- Drafts flagged for source/sense inspection: 85.
- Independently source-validated definitions: 0.
- Human-approved definitions: 0.
- Remaining records without a draft: 10,487.
- Verified renewal completion: 0%.

The active working deliverable is now `research/definition-renewal/BDR-001_CONSOLIDATED_DRAFTS.json`. It contains the 340 previously drafted entries plus 100 new entries covering positions 341–440. No additional batch files are being created. The earlier pilot batch files remain as historical records.

All 440 drafts remain editorial candidates, not approved replacements. Legacy source lineage remains unresolved, and no rights clearance is implied. The original `vocabulary.json`, `word-metadata.json`, `main`, and live website remain unchanged. All work is confined to `research/dataset-integration-2026-12-12`; no production import, merge, or deployment has occurred.
