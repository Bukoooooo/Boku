# Boku dataset human-review execution plan

Date: 2026-12-13  
Research branch: `research/dataset-integration-2026-12-12`  
Companion records:
- `docs/DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md`
- `docs/DATASET_HUMAN_DECISION_REGISTER_2026-12-13.md`
- `docs/PRIVATE_SOURCE_HUMAN_REVIEW_PROTOCOL_2026-12-13.md`
- `docs/DATASET_REVIEW_QUEUE_INDEX_2026-12-13.md`
- `docs/DATASET_REVIEW_QUEUE_TRIAGE_2026-12-13.md`

## Purpose and controls

The automated research gates have passed. The remaining work requires actual project-owner, qualified rights-reviewer, linguistic/editorial and audience-review decisions. This plan orders that work so that dependent decisions are not made prematurely.

This is a planning document, not an approval. It does not resolve any queue item. All private source inspection must follow the private-source review protocol in a controlled environment. Public repository artifacts may contain only approved aggregate counts and locator/hash-only decision records. Do not publish raw words, definitions, clues, source rows or raw payloads.

Review dispositions are exactly:
- `accepted`
- `rejected`
- `needs_more_evidence`
- `not_applicable`

Every decision needs a reviewer role, source version, file, stable row locator, source-record hash, disposition, reason code, rationale and evidence reference. Use `schemas/human-review-decision.schema.json` and `research/datasets/validate_private_review_decisions.py` to validate private decision records; the protocol documents the private-only input and aggregate-only output rules. An unresolved item remains unresolved. A reviewer must not choose a winner based only on frequency, model score, row order, string similarity or apparent spelling similarity.

## Recommended execution order

### Phase 0: owner and rights prerequisites

| Work item | Owner/reviewer | Required output | Blocks |
|---|---|---|---|
| LIC-01 distribution model | Project owner, then qualified rights reviewer | Explicit choice: bundled offline data, served data, internal-only, or downloadable export | Rights assessment for every source |
| LIC-02 CC BY-SA 3.0 | Qualified rights reviewer | Written assessment of collection/adaptation, attribution and share-alike treatment for each applicable source partition | Redistribution of affected source data |
| LIC-03 CatVar OSL 1.1 | Qualified rights reviewer | Written scope/compatibility decision for extracted clusters | Any CatVar public export |
| LIC-04 Simple English corpus | Project owner/source maintainer and rights reviewer | Evidence for the underlying Dropbox-origin corpus rights | Redistribution of its entries |
| LIC-05 WordNet notice mismatch | Source maintainer or rights reviewer | Confirmed data release and matching notice | Redistribution of affected WordNet records |
| LIC-06 Boku code licence | Project owner | Explicit code licence choice or confirmation of no grant | Third-party reuse of Boku-authored code |

The owner must choose the intended distribution model before a legal reviewer can give a useful compatibility assessment. No source licence can be overridden by a Boku code licence.

### Phase 1: dependency-first linguistic review

| Order | Queue | Current scale | Why this order | Review result |
|---:|---|---:|---|---|
| 1 | LEX-03 Linguabase duplicate headword payloads | 1,307 duplicated target words across vocabulary, associations, senses and scores_labels | Duplicate source rows can affect downstream joins, sense inventories and semantic payloads. | Source-aware duplicate-group policy; retain all rows and provenance. |
| 2 | LEX-04 Linguabase sense reconciliation | 4,214 labels absent from unambiguous inventories; 14,561 sense-association rows blocked by duplicate inventories | Resolve inventory identity before attempting sense-linked semantic decisions. | Explicit sense identity decisions; unmatched labels remain unresolved. |
| 3 | LEX-05 Linguabase semantic duplicates | 32,264 locator/hash-only review items | Apply relation-specific policies only after duplicate key and sense inventory issues are understood. | Antonym/association/self-relation decisions with no score-based truth inference. |
| 4 | LEX-01 Etymology-DB endpoints and IDs | 9,319 review rows | Endpoint and ID resolution is a prerequisite to interpreting the affected relation records. | Exact endpoint/ID disposition; never repair by string similarity. |
| 5 | LEX-02 Etymology relation interpretation | 84,491 ambiguous `has_prefix_with_root` rows; 18,912 structural group nodes | Decide source label meaning only after source endpoint and structural-node semantics are understood. | Preserve upstream labels verbatim unless a reviewer approves a mapping. |
| 6 | LEX-08 MorphyNet/UniMorph/Fixie derivation conflicts | 4,606 review rows | Source roles and shared lineage must be considered together; apparent multi-source agreement is not independent corroboration. | Document valid alternatives and unresolved affix-class conflicts. |
| 7 | LEX-07 Fixie/MorphoSeg segmentation alternatives | 1,786 review rows | Resolve roles and alternative segmentations without forcing a single winner. | Preserve multiple valid analyses; record unresolved role conflicts. |
| 8 | LEX-09 historical MorphoSeg `val` | 28,398 rows; 2,115 exact matches and 26,283 nonmatching rows against current splits | This is an optional evaluation-resource decision, not a canonical split repair. | Keep separate as `historical_upstream_val` unless owner approves another research-only role. |

Counts above describe different units (target words, labels, relation rows, review items and file rows). They must not be added into one total.

### Phase 2: audience and resource review

| Resource | Current scale | Required review |
|---|---:|---|
| Linguabase clue bundles | 60,097 bundles; 17,176 locator/hash-only review items | Copyright/quotation, age suitability, sensitivity, relevance, outliers, duplicate clues and allowed tiers |
| Linguabase group resources | 465,485 resources | Whether categories/topics/opposite-topic pairs are appropriate, understandable and safe for the chosen audience; do not convert group membership into lexical antonym or derivation edges |
| Topic groups | 49,266 groups, with 2,842 duplicate headword/sense groups retained | Decide how duplicate sense membership should be presented, if at all |

The audience policy must be explicit before any clue or group resource appears in learner-facing Boku. Model-estimated ratings do not establish suitability.

### Phase 3: product-owner decisions

| Decision | Evidence to use | Required output |
|---|---|---|
| PROD-01 typed relationship presentation | Proposed typed relationship contract, source map and integrated graph audit | Approved relation types, direction, POS/sense handling, provenance display and review-state treatment |
| PROD-02 learner-facing scope | Feature-to-source map and source-specific audits | Explicit inclusion/exclusion of derivations, inflections, broad families, etymology, semantic relations, definitions, clues and groups |
| PROD-03 candidate package | Reviewed decisions from Phases 0-2 and a new candidate-only change set | Explicit approval/rejection of a precise package, not approval of aggregate counts |
| HD-08 production authorization | Rights and editorial decisions plus tested import package | Separate explicit authorization for import, merge or deployment |

The current Linguabase family-tier comparison supports using core as the initial broad-family candidate source: 1,384,925 directed pairs are shared, 38 are core-only and 4,599,903 are full-only; target-anchor scope contains 159,644 shared, 3 core-only and 91,937 full-only. This is evidence for tier selection only. It does not establish that any family relationship is a true derivation.

## Suggested batch handling

The local-only batch preparation utility is `research/datasets/prepare_private_review_batches.py`; its privacy boundary, allowlist and usage are documented in `docs/PRIVATE_REVIEW_BATCH_PREPARATION_2026-12-13.md`. Its focused CI suite passed in run 49081389773. It partitions an existing private locator/hash queue into deterministic, reason-homogeneous batches of at most 50 and emits no raw source payloads. This is preparation only, not a review decision.

For human review, use small, reason-homogeneous batches rather than one enormous mixed queue:
1. Start with 25-50 records from one reason code and one dataset/source file.
2. Have the reviewer inspect the private source row and its documented context, not a public hash-only artifact alone.
3. Record a disposition and rationale for every item; if evidence is insufficient, use `needs_more_evidence`.
4. Independently spot-check a sample of accepted/rejected decisions before applying a policy to a larger batch.
5. Keep policy changes versioned. Re-run affected normalization and aggregate audits after an approved policy change.
6. Never delete source rows or provenance when a decision rejects a candidate; preserve the decision record.

The batch size is a workflow suggestion, not a claim about how many rows can be safely resolved without specialist judgment.

## Completion tracking

A queue is not complete because it has been exported, counted, schema-validated or assigned. It is complete only when every item has an auditable disposition or is explicitly retained as unresolved with a named owner and blocked action.

Research automation remains complete. Rights-cleared, editorially approved and production-ready remain separate states. No production import, merge, deployment or `main` modification is authorized by this plan.


## Relation review queue readiness milestone (2026-12-14)

The MorphyNet/UniMorph/Fixie derivation relation queue is structurally ready for human review. Actual-artifact workflow [49184143915](https://github.com/Bukoooooo/Boku/actions/runs/49184143915) flattened 4,606 pair-level items into 11,378 unique source-row records, prepared 233 batches (maximum 50), and verified an exact match to the source queue. The temporary batches were deleted after verification, so a qualified reviewer must regenerate and retain them privately when beginning review. No review decisions have been made; all records remain needs_review. The next human step is to select a reviewer and carry out linguistic/content review batch by batch, using the original pair queue to correlate cross-source rows and the source snapshot pinned in the lineage metadata.


## Private relation-review batch handoff preparation completed (2026-12-14)

The relation-audit artifact from run 49040927886 has now been flattened, batched and independently verified locally. The 4,606 pair-level items became 11,378 source-row records across MorphyNet (4,512), UniMorph derivations (4,507) and Fixie (2,359). The private set contains 233 homogeneous batches of at most 50 records, with exact source-queue reconciliation and no lexical payloads in the exported queue or manifest. The private files remain outside the repository.

This completes the preparation/integrity phase for this queue, not the linguistic review itself. The next step is for an appropriately qualified reviewer to inspect the original private source rows and context, record a disposition for each item using the required schema, and keep unresolved items at needs_more_evidence. No row has been accepted or rejected, and the queue remains needs_review. The reviewer must have authorized access to the original source snapshot; the locator/hash-only batch files are not sufficient by themselves.

## Final reconciliation review addition (2026-12-15)

The integrated post-fix reconciliation [49493669629](https://github.com/Bukoooooo/Boku/actions/runs/49493669629) identified a separate repeated-payload diagnostic queue. This is not a replacement for the existing 4,606-item MorphyNet/UniMorph/Fixie derivation-conflict queue, and its counts must not be added to that queue.

- Aggregate diagnostic: 1,482 repeated source-payload records, comprising 1,391 excess records in Etymology-DB and 91 in UniMorph.
- Private sample packet: 86 hash-verified source rows from 40 groups (44 Etymology-DB rows across 20 groups; 42 UniMorph rows across 20 groups), published to private Hugging Face branch `research-repeated-payload-review-2026-12-15`.
- Current status: all sampled rows/groups remain `needs_review`; no acceptance, rejection, merge, deletion or deduplication has occurred.
- Public output: aggregate counts only; no lexical values, source hashes or row locators.

**Review procedure:** a qualified reviewer must inspect the original source rows in the pinned private snapshots, compare the full source context and relation identity, and decide whether multiplicity is expected, reflects duplicate source payloads, represents distinct contexts, or indicates an identity/normalization issue. The reviewer must record the disposition and rationale under the existing private decision protocol. Identical payload hashes alone are not sufficient evidence to merge or delete rows.

This queue is registered as LEX-14 in `DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md`. It is ready for controlled human inspection, not automatically resolvable by another pipeline run.


## Source snapshot descriptor binding update (2026-12-15)

Every human decision record and private review-batch item must now include `source_snapshot_sha256`. This is the SHA-256 of canonical JSON containing the pinned top-level source snapshot descriptor and the exact dataset entry from the source manifest. It is a manifest-descriptor identity, not a raw file or row hash. The decision validator includes it in exact source-row queue matching and duplicate-decision identity. Rights mappings also require the digest to match the rights decision scope. Review queues/batches prepared before this field was introduced are stale and must be regenerated from the current normalized source outputs before reviewers enter decisions. No decisions should be copied forward from old packets without exact snapshot matching.


## Private relation review packet preparation verified (2026-12-15)

The current private relation queue has been preflighted successfully. Aggregate counts: 4,606 pair-review items (2,242 multi-source), 11,378 source-row review records across MorphyNet, UniMorph and Fixie, and 233 batches with a maximum of 50 items. The source queue matched exactly after flattening and batching. No raw lexical fields were exported, no automatic decisions were made, and runner-local temporary files were deleted. This confirms the packet can be prepared for qualified reviewers; it does not count as any reviewer disposition.
