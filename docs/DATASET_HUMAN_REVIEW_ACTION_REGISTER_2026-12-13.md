# Human review and owner decision register for dataset integration

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Status: open decisions only. This register does not approve source data or production changes.

## Priority 0: rights and distribution decisions

| ID | Decision / review | Evidence already prepared | Required resolution | Blocks |
|---|---|---|---|---|
| LIC-01 | Define Boku distribution model for source-derived data: bundled offline files, served data, internal-only, or downloadable export. | Per-source licence manifest, source attribution fields, licence compatibility memo. | Owner chooses intended distribution model; rights reviewer assesses the chosen model. | Any public data release. |
| LIC-02 | CC BY-SA 3.0 Unported treatment of MorphyNet, UniMorph, Fixie, MorphoSeg and Etymology-DB data, including database rights. | Per-assertion provenance and exact lineage map; separate data/code licence treatment for Etymology-DB; Creative Commons FAQ confirms 3.0 Unported does not expressly license sui generis database rights, unlike 4.0, while its legal code distinguishes Collections from Adaptations and sets attribution/share-alike conditions. See `docs/CC_BY-SA_3_0_DATABASE_RIGHTS_SCOPE_REVIEW_2026-12-14.md`. | Qualified reviewer assesses relevant jurisdictions, whether each extraction/use implicates copyright, database rights or both, exact source revision and whether Boku's outputs are Collections or Adaptations; confirm upstream attribution and any separate database permission required. | Export or network distribution of these source partitions. |
| LIC-03 | CatVar OSL 1.1 applicability and upstream component rights chain. | CatVar isolated in the source manifest; JSONL/fingerprint export is gated. Its upstream README identifies WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon, LDOCE and author-attributed extensions as source components; project description also names Porter stemmer as a construction method. OSL-1.1 sections 4, 5, 6 and 7 raise licensor-rights, network external-deployment, attribution and upstream-permission questions. See `docs/CATVAR_UPSTREAM_COMPONENT_AND_OSL_REVIEW_2026-12-14.md`. | Rights reviewer traces each embedded source component and determines whether Boku's normalized assertions are a Derivative Work, collection or other use, then assesses the selected distribution model and any source/assent obligations. | Any CatVar public export or network-hosted learner feature. |
| LIC-04 | Simple English Dictionary data-chain rights. | Both repository MIT notices and revisions verified; README traces JSON data to Tushar Dictionary files uploaded to Dropbox. | Confirm rights in the underlying dictionary corpus, not only repository code/distribution. | Redistribution of Simple English Dictionary entries. |
| LIC-05 | Confirm the Princeton WordNet notice's application to Boku's WordNet 3.1 data under the chosen distribution model. | Boku metadata and the pinned `moos/wordnet-db` source identify WordNet 3.1. Eight of nine upstream database/index files embed a Princeton 3.1/2011 notice, while the package root `LICENSE` is headed WordNet Release 3.0/2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice but does not prove Boku's historical archive. The wrapper package's MIT licence is separate from the database notice. | Qualified rights review resolves the upstream notice chain for the actual WordNet 3.1 data and selected distribution model. The pinned `moos/wordnet-db` database files embed a 3.1/2011 notice, while its root `LICENSE` is headed 3.0/2006; NLTK's separate `wordnet31` registry corroborates the 3.1 notice but not Boku's historical archive. | Public release until this packaging/notice discrepancy and the overall source-data rights review are resolved. |
| LIC-06 | Choose a licence for Boku's own application code, if open-source release is intended. | No root `LICENSE` file exists on the audited branch. | Owner explicitly chooses or confirms proprietary/no-grant status. | Reuse rights for Boku-authored code; does not override source data licences. |
| LIC-07 | MorphyNet CogNet-enrichment dependency and possible CC BY-NC-SA 4.0 restriction. | The 2021 MorphyNet paper documents CogNet as the cognate evidence input to derivation enrichment and reports a 3% increase for English. CogNet v2.0 is a strong historical candidate: archive commit 819c3aeb373ec66621a7ea6b74ff082a91d8b03a (2021-03-21), whose README declares CC BY-NC-SA 4.0 and describes 8.1 million pairs. MorphyNet's English TSV was added 2021-08-05 (186,279 rows) and coverage-upgraded 2021-08-25 (225,131 rows); both six-field schemas lack a per-row enrichment marker. Boku's private snapshot does not pin the MorphyNet upstream commit. MorphyNet README declares CC BY-SA 3.0. See docs/MORPHYNET_COGNET_ENRICHMENT_RIGHTS_AND_LINEAGE_REVIEW_2026-12-14.md. | Qualified reviewer determines whether CogNet v2.0 was used, whether CogNet-protected material is incorporated or only used as evidence, whether NC-SA conditions attach to any enriched output, whether affected English rows can be identified, and how the issue flows into UniMorph's derivation reformat and Fixie's dependent segmentation. | Any public or commercial distribution of MorphyNet, its derivation reformat, or dependent Fixie-derived materials. |
| LIC-08 | CogNet v2 upstream UKC/PanLex component rights and snapshot identity. | CogNet's 2021 paper says v2 uses UKC and PanLex; UKC includes wordnets/Wiktionaries, and PanLex contributed about 500,000 words. PanLex's current official database page declares CC BY-NC-SA 4.0 and written permission for commercial use, while its 2014 paper described CC0 snapshots with an explicit warning that source rights could still limit use. The exact 2021 PanLex snapshot/terms, PanLex source records, UKC revision and component licences are not pinned. See docs/COGNET_UPSTREAM_COMPONENT_RIGHTS_REVIEW_2026-12-14.md. | Qualified reviewer establishes exact PanLex/UKC snapshots, applicable historical licences, source-level permissions and whether any conditions affect CogNet v2 or MorphyNet's inferential output. | Any public/commercial distribution relying on CogNet-enriched MorphyNet derivations. |

Completed on research branch:
- CMU Pronouncing Dictionary redistribution notice added to `THIRD_PARTY_NOTICES.md`.
- Top-English word-list CC BY 3.0 attribution added to `THIRD_PARTY_NOTICES.md`.
- Existing MIT and Princeton notices retained. No root project licence was invented.

## Priority 1: source-content and linguistic decisions

| ID | Review | Evidence / scale | Required resolution | Blocks |
|---|---|---|---|---|
| LEX-01 | Etymology-DB endpoint and ID gaps | 9,319 review rows: 7,077 related endpoints without matching English subject records; 2,189 absent/inconsistent related IDs; 53 empty non-structural endpoints. Upstream says parsed relations are not individually validated. | Inspect exact private source rows at pinned commit; accept, reject or leave unresolved with recorded rationale. Never guess IDs or repair by string similarity. | Etymology edges involving affected rows. |
| LEX-02 | Etymology relation interpretation | 29 Boku-scope labels; 84,491 `has_prefix_with_root` rows retain unresolved prefix/suffix ambiguity; 18,912 structural group nodes. | Confirm source semantics and any intended learner-facing mapping. Preserve labels verbatim until then. | Converting etymology to modern morphology. |
| LEX-03 | Linguabase duplicate headword payloads | 1,307 duplicated target words across vocabulary, associations, senses and scores_labels; conflicting score/rank/list payloads. | Review row locators and select a source-aware policy; do not take first row, union lists, average scores or choose max rank. | Joins and import of affected headwords. |
| LEX-04 | Linguabase sense reconciliation | 4,214 labels absent from unambiguous inventories; the updated preview retains 14,561 sense-association rows blocked by duplicate inventories (13,912 labels present in conflicting rows; 649 absent from all rows). | Resolve duplicated inventories first, then review true mismatches. | Sense-linked associations and sense labels. |
| LEX-05 | Linguabase antonym/association duplicates | Duplicate keys, duplicate tokens, self-relations and conflicting lists in 32,264-item semantic queue (updated duplicate-preservation preview, run 49061474221). | Inspect source rows and define relation-specific policy; do not infer truth from model-estimated rankings or ratings. | Learner-facing semantic relations. |
| LEX-06 | Clue content and audience suitability | 17,176 locator/hash-only items in the latest bundle preview; 64 target rows have no usable clues; 44 rows contain outlier/marker flags (48 field occurrences), and 3,705 repeated-clue-text occurrences were flagged. A previously identified full-tier clue is 5,522 characters / 758 words. All 60,097 emitted bundles remain audience-review pending. | Review source text privately for relevance, copyright, age suitability and sensitive content; choose audience policy and allowed tiers. | Any clue-bundle extraction or learner display. |
| LEX-07 | Fixie/MorphoSeg alternatives | 1,786 review rows: differing segmentations, multiple analyses, missing roles, role conflicts and one length mismatch. | Keep multiple analyses where valid; resolve only with source evidence and documented morphology policy. | Selecting a single canonical segmentation. |
| LEX-08 | MorphyNet / UniMorph / Fixie derivation conflicts | 4,606 review rows; includes multi-analysis pairs, Fixie class conflicts, self-edge and source-only pair. Sources share derivation lineage. | Review ambiguous affix classes and preserve lineage. Do not count these exports as independent corroboration. | Canonical derivation graph decisions. |
| LEX-09 | Decide whether to retain the historical MorphoSeg `val` file as an optional legacy benchmark | Exact SHA-256 match to upstream `browndw/morphoseg-en` historical `val` file at commit `91d52022c47ffb61509ff7e1868bb9a05dd1ab4d`; 28,398 rows, 2,115 exact matches to current splits, and 26,283 nonmatching rows. | Clarify whether the historical file should be preserved as a legacy evaluation resource; do not merge it into current train/validation/test. | Any use beyond a separate research-only historical resource. |

## Priority 2: product integration decisions

| ID | Decision | Evidence | Required resolution | Blocks |
|---|---|---|---|---|
| PROD-01 | Define typed relationship presentation in Boku. | Current WordCard and `word-families.json` use flat family groups; they cannot represent relation type, direction, provenance or review state. | Approve a typed edge data contract and UI treatment before deriving flat family links. | Any production family expansion. |
| PROD-02 | Choose the learner-facing scope. | Available sources include derivations, inflections, broad families, etymology, semantic relations, definitions, clues and grouping resources. | Decide which feature categories belong in Boku, separately from which source data are technically available. | Production schema and UX. |
| PROD-03 | Approve exact candidate package and release. | Latest post-CatVar-correction integrated aggregate graph audit (run 49105409561) completed with 4,628,037 unique edges (3,973,513 candidate; 654,524 review-only), source/licence provenance counts and zero exact cross-source edge overlap. The aggregate-only artifact was inspected; no lexical graph was exported or approved. | Review proposed edge-level change set after Priority 0 and Priority 1 gates; explicitly approve or reject. | Any import, merge or deployment. |

## Research tooling status

Automated work is complete for the core eight-dataset inventory, schema validation, normalization, endpoint/relation-pair overlap, lineage-aware candidate graph aggregation, clue-bundle preview, topic member-count audit, group-resource normalization preview, core/full family-tier exact-pair reconciliation, and fixture CI. The group-resource preview completed successfully in workflow 49060001914 with 0 schema failures and 0 structural review-queue items; all emitted resources remain automatic_approval=false and audience_review_status=pending. The independently inspected source-table audit (49044959046) also found zero exact duplicate rows, 5,443,845 valid category-antonym rating tokens, and opposite-topic member lists as large as 969/875 entries. Any eventual learner-facing grouping feature therefore needs explicit content review and UI limits/search rather than unbounded group dumps. See `docs/LINGUABASE_GROUP_RESOURCE_NORMALIZATION_AUDIT_2026-12-13.md`. The graph audit reports exact per-edge licence-set combinations as well as per-source licence counts. These metrics are not legal compatibility decisions.

## Non-negotiable controls

- Do not write to `main`, rebase, merge or deploy from this research branch without explicit authorization.
- Do not expose private lexical forms, definitions, clue text or raw source rows in public artifacts.
- Do not auto-resolve conflicting payloads, missing IDs, ambiguous labels or multiple segmentations.
- Do not treat a source's schema-valid assertion as a linguistically validated fact.
- Do not infer independent evidence from distinct dataset IDs or lineage groups.
- Do not treat a completed attribution notice as a licence compatibility clearance.


## Technical preservation update: Linguabase semantic ambiguity

The semantic normalizer has been extended to retain relation assertions from duplicate association keys, duplicate antonym word/axis keys, duplicate word/sense keys, duplicate sense inventories, missing sense inventories and unmatched sense labels as `insufficient_evidence` assertions. Duplicate sense-label inventory rows are also preserved with review status. These rows are not promoted to candidate status, are not merged, and keep their source row provenance and reason codes. The aggregate graph identity keeps candidate and review statuses separate.

Fixture coverage for the semantic review policy and graph candidate/review separation has passed. The private semantic preview and integrated aggregate graph rerun both completed successfully. Integrated run 49076355475 produced 4,628,037 unique edges, including 654,524 review-only edges; the aggregate artifact was inspected and contains no lexical payloads. The underlying source-row and sense decisions remain human-only.


## Review procedure

The safe handling, evidence requirements, review dispositions and queue-specific procedures for inspecting private source rows are documented in `docs/PRIVATE_SOURCE_HUMAN_REVIEW_PROTOCOL_2026-12-13.md`. The recommended dependency order and execution phases are in `docs/DATASET_HUMAN_REVIEW_EXECUTION_PLAN_2026-12-13.md`. A strict private decision-record schema and aggregate-only validator are available in `schemas/human-review-decision.schema.json` and `research/datasets/validate_private_review_decisions.py`; their CI tests passed in run 49084563501 (22 tests), including UTC-only timestamp validation, malformed-input privacy checks, duplicate JSON-key rejection, aggregate-only CLI output and direct/hard-link overwrite protection. These documents and tools do not approve any queued item or authorize production use.


## Latest automated checkpoint (2026-12-13)

The integrated graph run [49076355475](https://github.com/Bukoooooo/Boku/actions/runs/49076355475), clue preview [49076414445](https://github.com/Bukoooooo/Boku/actions/runs/49076414445), group preview [49076419049](https://github.com/Bukoooooo/Boku/actions/runs/49076419049), dedicated normalizer tests [49076414500](https://github.com/Bukoooooo/Boku/actions/runs/49076414500) and [49076419047](https://github.com/Bukoooooo/Boku/actions/runs/49076419047), and shared output-path tests [49076355492](https://github.com/Bukoooooo/Boku/actions/runs/49076355492) all passed. Artifact inspection confirmed aggregate-only public outputs. The integrated graph remains 4,628,037 unique edges (3,973,513 candidate; 654,524 review-only; zero accepted/rejected). The clue preview remains 60,097 audience-review-pending bundles with 17,176 locator/hash-only review items. The group preview remains 465,485 audience-review-pending resources with zero structural queue items. No human decision, legal clearance, production approval or import is implied. Detailed metrics and artifact digests are in `docs/LINGUABASE_PREVIEW_AND_RECONCILIATION_2026-12-13.md`.

## Cross-register reconciliation checkpoint (2026-12-13)

The current evidence and queue-count consistency review is recorded in [`DATASET_REGISTER_RECONCILIATION_2026-12-13.md`](DATASET_REGISTER_RECONCILIATION_2026-12-13.md). It refreshes the latest manifest, private-review and integrated graph run references; confirms that overlapping queue counts are not additive; and preserves all human, rights, audience and product-owner decisions as unresolved. Branch compare at the start of this documentation reconciliation: 1,248 ahead and 31 behind `main`; the reconciliation itself then added documentation-only commits. No merge, rebase, deployment, production import or `main` write occurred.


## Post-CatVar-correction integrated checkpoint (2026-12-13)

The latest integrated reconciliation is [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561), completed successfully after the aggregate-fingerprint gate correction. Its inspected aggregate-only artifact contains no raw lexical forms, source payloads or hash arrays. The current graph remains 4,628,037 unique edges: 3,973,513 candidate and 654,524 review (2,180 conflict; 652,344 insufficient-evidence), with zero accepted or rejected. Strict typed relation-pair overlap with each general source is zero. Endpoint-form overlap is 89,101 (143,357 general forms; 155,998 Etymology-DB forms), and must remain a manual-review lead only. CatVar remains withheld pending OSL-1.1 review. The current report and corrected figures are recorded in `docs/NORMALIZER_PROVENANCE_AND_EXPORT_GATE_AUDIT_2026-12-13.md`.

This automation checkpoint does not reduce or resolve any human-review, rights, audience, product-owner or production-authorization dependency. The overall project estimate remains 80%; all ten automated research gates remain passed. The research branch remains isolated from `main`.


## Princeton license-scope clarification from official documentation (2026-12-13)

A later, more complete source inspection supersedes the provisional interpretation recorded in this section. The pinned `moos/wordnet-db` README and database files identify WordNet 3.1, with eight of nine data/index files embedding the Princeton WordNet 3.1 / Copyright 2011 notice. However, the package root `LICENSE` is headed WordNet Release 3.0 / Copyright 2006. Princeton's official page publishes the 3.0 license text and says its license is supplied with downloaded versions. NLTK's separate `wordnet31` registry entry corroborates a WordNet 3.1 / 2011 notice and gives archive SHA-256 `2a9e7da7d0c17ad875e4171a4d28ae17ab6969c7d67f1cf0f59d65c66d0fdd37`, but does not establish that Boku's historical files came from that archive.

**Current disposition:** retain the embedded 3.1/2011 data notice in Boku's notices, retain the root 3.0/2006 LICENSE mismatch in the evidence record, and keep `wordnet_db` at `release_version_reconciliation_required` pending qualified review. The MIT declaration is for package code, not the database. This is not a legal opinion or a rights-status upgrade.

Primary evidence:
- [Princeton WordNet license page](https://wordnet.princeton.edu/license-and-commercial-use): says the license is available as the `LICENSE` file in any downloaded WordNet version and publishes the WordNet 3.0 license.
- [wordnet-db README at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/README.md): identifies the core DB files as WordNet 3.1 and points to the Princeton LICENSE.
- [wordnet-db LICENSE at reviewed revision](https://github.com/moos/wordnet-db/blob/9e5cbc56523450c50d6655c8ba47bcb9fabf7935/LICENSE): reproduces the WordNet Release 3.0 text.
- [Boku word metadata](https://github.com/Bukoooooo/Boku/blob/main/word-metadata.json): identifies the POS data source as WordNet 3.1.

This narrows the previous release/notice concern: it is a version-label distinction in the license text, not proof of a mismatched dataset release. The formal rights-review gate is retained conservatively.


### Etymology-DB review-queue parity verification

The aggregate-only release audit and normalization review queue now reconcile exactly: 9,266 related-endpoint ID mismatch items plus 53 empty non-structural related endpoints equals 9,319 review items. The release-audit artifact from workflow [49124835626](https://github.com/Bukoooooo/Boku/actions/runs/49124835626) was downloaded and checked: 9,319 unique source row locators, zero duplicate locators, and the queue's source hash matches the verified Parquet SHA-256. Structural group nodes are explicitly excluded from the missing-endpoint classification. This verifies queue completeness at the locator/count level only; all rows remain unresolved and require source-level review.


## Superseding WordNet evidence correction (2026-12-13)

The provisional interpretation in the earlier WordNet section is superseded. The upstream package's root LICENSE is headed WordNet 3.0/2006 even though its README and eight database files identify WordNet 3.1 and embed a 3.1/2011 notice. NLTK's separate `wordnet31` registry supports the 3.1 notice but does not prove Boku's historical archive provenance. Keep the discrepancy open for qualified review and retain `release_version_reconciliation_required`. No rights clearance is inferred.
