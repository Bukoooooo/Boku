# Boku Definition Renewal — Initial Inventory Audit

**Project:** BDR-001  
**Date:** 2026-12-19  
**Branch:** `research/dataset-integration-2026-12-12`  
**Scope:** Existing `vocabulary.json` only  
**Status:** Initial inventory complete; definition rewriting not yet started.

## 1. Baseline verified

The branch's current `vocabulary.json` was fetched and parsed directly from GitHub at the audited branch revision.

| Check | Result |
|---|---:|
| Total records | 10,927 |
| Records with exactly four fields | 10,927 |
| Missing headwords | 0 |
| Missing definitions | 0 |
| Duplicate headword groups | 0 |
| Exact duplicate definition groups | 21 |

The current records conform to the legacy four-field shape:

`[word, number, definition, sound_key]`

The audit did not alter any vocabulary records, IDs, numbering, sound keys, syllable data, WordCard behavior, or production files.

## 2. Initial observations

- The existing vocabulary contains 10,927 unique headwords and is structurally complete under the four-field format.
- The definitions include compact glosses and longer explanatory definitions. Some appear to use WordNet-style phrasing and terminology.
- Exact duplicate definition text occurs in 21 groups. This is a review signal only; identical wording does not prove that the corresponding words or senses are interchangeable.
- A one-definition-per-headword structure cannot reliably preserve multiple meanings and multiple parts of speech for polysemous words. The existing sense-level schema proposal should be reviewed before any bulk rewrite that could collapse senses.

## 3. Source and rights findings relevant to renewal

Existing research records identify the Simple English Dictionary / Tushar Dictionary chain as a source used for dictionary definitions. The pinned audits found that the Tushar generator extracts WordNet definitions, examples, POS, lemma names, antonyms, and hypernym-derived context. The exact historical generated archive and generation-time WordNet package are not pinned.

The repository-level MIT notices do not independently establish rights to the embedded WordNet-derived corpus. Existing research therefore keeps this source chain at `data_chain_rights_confirmation_required` and excludes the unverified archive from new ingestion or public redistribution.

Separately, the existing source register identifies WordNet-derived resources and records Princeton WordNet notice requirements. Before a renewed dataset is released, the exact source lineage of the current Boku definitions must be reconciled and all applicable notices retained. A rewritten definition should not be treated as automatically free of source obligations merely because its wording changes.

OpenGloss v1.3 is pinned in existing research as CC BY 4.0, but its lexical content is synthetic and prior audits explicitly state that its definitions require quality review. It is suitable as a candidate corroboration source, not as an unquestioned authority or sole source of truth.

## 4. Recommended processing design

1. Preserve the current `vocabulary.json` unchanged as the baseline and recovery source.
2. Create a separate sense-aware renewal dataset with stable links to the original word and record.
3. Retain the original definition, proposed Boku definition, POS/sense mapping, source evidence, licence/attribution data, and review status separately.
4. Generate genuinely original wording from the underlying lexical meaning. Do not perform mechanical synonym substitution or imitate a particular dictionary's sentence structure.
5. Validate meaning preservation, POS, sense boundaries, completeness, duplication, and source-text similarity.
6. Keep ambiguous or unsupported cases in a review queue.
7. Export a legacy-compatible replacement only after the sense mapping and data-quality checks demonstrate that no meanings have been lost.

## 5. Immediate next steps

- Inspect the complete source and lineage of the existing 10,927 definitions.
- Identify which definitions are already original, which are WordNet-derived, and which have uncertain provenance.
- Compare the current vocabulary against appropriately licensed lexical sources at the sense and POS level.
- Build a batch-oriented renewal and validation pipeline that writes only to separate research artifacts.
- Establish a first measured pilot batch before scaling to the full vocabulary.

## 6. Progress snapshot

| Metric | Count |
|---|---:|
| Existing vocabulary records | 10,927 |
| Records structurally audited | 10,927 |
| Missing definitions | 0 |
| Duplicate headword groups | 0 |
| Exact duplicate definition groups | 21 |
| Definitions rewritten | 0 |
| Definitions validated after rewriting | 0 |
| Records requiring semantic review | Not yet measured |
| Records remaining for renewal | 10,927 |

**Inventory milestone:** 100% of the existing file has been structurally inspected.  
**Overall renewal completion:** 0%. Structural inspection is not counted as definition rewriting.

## 7. Safety and branch boundary

All work remains on `research/dataset-integration-2026-12-12`. No change has been made to `main`, the live website, or the existing vocabulary data. No merge, deployment, or production import is authorized by this audit.
