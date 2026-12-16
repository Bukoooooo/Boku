# Boku dataset research final gate audit

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Scope: verify the ten automated research-completion gates in `DATASET_RESEARCH_COMPLETION_CRITERIA_2026-12-13.md`. This audit does not resolve owner, legal, editorial or production decisions.

## Gate results

| # | Completion gate | Result | Evidence and boundary |
|---:|---|---|---|
| 1 | Eight-source inventory | PASS | Pinned private source snapshot `7251b0194967b607fb8126efce2d09b7c068e7ca`; manifest CI passed in run 49063772977. The inventory and research log record file counts, formats, schemas, source docs, row counts, licences, attribution and lineage. |
| 2 | Source-specific audits | PASS | Every source feature has a completed audit/preview or an explicit exclusion. Evidence includes Etymology-DB normalization, Linguabase semantic/definition/clue/group previews, Morphoseg historical-file provenance, Fixie/MorphoSeg role review, MorphyNet/UniMorph relation analysis, UniMorph malformed-row audit, Open English WordNet exact-release verification, and CatVar's documented OSL-1.1 exclusion. |
| 3 | Typed normalization | PASS | Versioned assertion schema and adapters preserve derivation, inflection, segmentation, morpheme entries, definitions, etymology, semantic relations, sense labels, POS assertions and broad family candidates as distinct types. Direction, POS, sense IDs, source locators/hashes, licence, attribution and lineage are retained. Fixture suites passed. |
| 4 | Deterministic reconciliation | PASS | Exact graph identity, duplicate-payload classification, endpoint-form hashes, ordered/unordered relation-pair comparisons and shared-lineage accounting are implemented and tested. Strict typed overlap and broader endpoint overlap are explicitly distinguished. |
| 5 | Integrated graph verification | PASS | Post-CatVar-correction integrated run 49105409561 completed all normalization, graph, endpoint comparison, relation-pair comparison and artifact upload steps successfully. Current graph: 4,628,037 unique edges; 3,973,513 candidate and 654,524 review-only; zero accepted/rejected. |
| 6 | Quality and uncertainty accounting | PASS | Review index, detailed triage, action register, decision register and private-source review protocol account for unresolved source rows, reason codes, locator/hash evidence, safe dispositions and required reviewer/owner roles. A strict private decision-record schema and aggregate-only validator are implemented and tested, including duplicate-decision rejection, raw-payload field rejection, UTC-only timestamps and an end-to-end CLI privacy test (run 49069923920). CLI tests verify successful execution, malformed-input failure behavior, aggregate-only output, non-disclosure of private values, and refusal to overwrite the private input JSONL or schema through direct paths, symlinks/resolved paths or hard links to both protected files (12 tests passed in run 49070449353). The Linguabase grouping-table rerun (49044959046) was also downloaded and inspected: three grouping tables had zero duplicate full rows, the locator/hash-only member-parse review queue was empty, and the artifact contained no raw category names, words or source rows. Its table-level findings included 5,443,845 valid category-antonym rating tokens and opposite-topic member arrays up to 969/875 entries; these are scale and content-review considerations, not approval. Queues remain open where applicable; this gate requires transparent accounting, not fabricated resolution. |
| 7 | Licence and provenance documentation | PASS | Per-source licence and attribution inventory, lineage map, compatibility review, third-party notice gap audit and per-assertion provenance are documented. CatVar, CC BY-SA and legacy corpus rights questions remain explicit release blockers, not assumed clearances. |
| 8 | Privacy and reproducibility | PASS | Source-manifest validation passed. Current integrated graph artifact and earlier definition/clue/group artifacts were downloaded and inspected. The current graph artifact has exactly three aggregate JSON files, no lexical forms or raw payloads, and its reported SHA-256 digest was independently verified. The Linguabase definition-duplicate artifact from run 49058362825 was independently checked: 1,364 groups contain source locators/hashes and reason codes only, with no raw word or definition text; its artifact digest was also verified. The family-tier artifact from run 49067051738 was downloaded and inspected: exactly two aggregate-only files, no lexical forms or pair hashes, digest `d03eb10bd666732e05d28a2ad85e4527915dcd04cd1f156dbc4d5dc6eb7ba8e8`. Arithmetic checks passed for input, edge status, assertion-kind, dataset, lineage and licence totals. |
| 9 | Consolidated reporting | PASS | Eight-source synthesis, current graph report, relation-pair report, feature-to-source map, queue index, lineage map, licensing review and completion criteria are published and cross-linked. |
| 10 | Branch isolation | PASS | All research changes were committed to `research/dataset-integration-2026-12-12`. No research merge, rebase, deployment, production import or `main` write was performed. The branch remains intentionally divergent from `main`; current divergence is recorded in the progress report. |

## Current integrated graph arithmetic

Use post-CatVar-correction integrated workflow [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) as the current graph checkpoint. Its aggregate-only artifact was downloaded and inspected; it contains exactly three JSON summary reports and no raw lexical forms, source payloads or underlying hash arrays.

- 4,685,550 input assertions = 18,965 skipped structural/non-edge assertions + 4,666,585 edge assertions.
- 4,628,037 unique edges = 3,973,513 candidate + 654,524 review-only.
- Review-only edges: 2,180 conflicts + 652,344 insufficient-evidence.
- Accepted edges: 0. Rejected edges: 0.
- Edge-kind totals: 184,213 derivation; 305,625 etymology; 158,477 family_candidate; 33,454 inflection; 3,946,268 semantic_relation.
- Source-lineage totals: 3,870,718 Linguabase; 305,625 Wiktionary-derived Etymology-DB; 234,027 Open English WordNet; 184,213 shared MorphyNet/UniMorph derivation lineage; 33,454 UniMorph inflection.
- Duplicate source-payload records: 1,482 across 1,413 unique edges.
- Exact cross-source edge overlap: 0. No candidate edge has multiple distinct lineage groups.
- Raw lexical forms exported: false. Raw source payloads exported: false. Automatic approval: false. Production import: false.

The candidate count is unchanged from the pre-preservation baseline. The 654,524 review-only edges remain unapproved and must not be interpreted as accepted relationships. CatVar is absent from the graph source breakdown and remains withheld pending qualified OSL 1.1 review. The earlier 49076355475 figures and its artifact digest are historical and must not be used as the current checkpoint.

## What remains open after the automated research gates pass

These are substantive decisions/reviews, not failed CI gates:

1. **Lexical and linguistic review:** unresolved locator/hash-only queues across definitions, Etymology-DB, Linguabase semantic relations, duplicate payloads, clues, derivation and segmentation.
2. **Audience/content review:** all 60,097 clue bundles and 465,485 group resources remain review-only and must not be learner-facing without approval.
3. **Rights and distribution:** confirm the intended Boku distribution model; obtain qualified review of CC BY-SA 3.0 and CatVar OSL 1.1 treatment; confirm the Dropbox-origin Simple English corpus rights and complete qualified review of WordNet 3.1 attribution/notice treatment under the selected distribution model. The pinned `moos/wordnet-db` package has WordNet 3.1 data files with embedded 3.1/2011 notices and a root LICENSE headed 3.0/2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice but not Boku's historical archive. Keep the release-version reconciliation gate open.
4. **Product-owner decisions:** approve learner-facing relation taxonomy, decide how broad family candidates are presented, choose Boku's own code licence if any, and explicitly authorize any production import, merge or deployment.

No automated result can substitute for these decisions. They remain visible in the human decision and action registers.

## Completion interpretation

All ten automated research-completion gates pass at this snapshot. This means the research pipeline, analysis, reconciliation, privacy controls and reporting are complete enough to hand over for controlled human/legal/product review. It does **not** mean all queued source rows have been linguistically reviewed, that source data is rights-cleared, or that Boku is production-ready.

The overall project progress estimate therefore remains separate from automated research-gate completion. See `docs/DATASET_INTEGRATION_PROGRESS_2026-12-12.md` for the project-level estimate and `docs/DATASET_RESEARCH_COMPLETION_CRITERIA_2026-12-13.md` for the separate approval states.


## Additional local-output safety check (2026-12-13)

The local lexical graph builder and aggregate graph auditor now reject output paths that resolve to any normalized input JSONL, including hard-link aliases. Regression coverage passed in workflow 49070910811: 20 candidate graph tests and 11 aggregate audit tests. This supplements the private-review validator's separate input/schema overwrite protection. These safeguards preserve research inputs and do not imply source-row or product approval.


## Private decision JSON ambiguity safeguard (2026-12-13)

The private decision validator now rejects duplicate JSON object keys rather than silently accepting the last occurrence, which could otherwise make a review disposition ambiguous. The end-to-end test verifies duplicate-key records are counted as invalid without echoing their values into stdout, stderr or the aggregate summary. Workflow 49084563501 passed all 22 validator tests, including a nested-object duplicate-key fixture. This validates the private review-record format; it does not validate the truth of any decision.


## Hash-audit output preservation (2026-12-13)

Relation-pair fingerprinting, candidate-endpoint comparison, and relation-pair artifact comparison now refuse to overwrite their input artifacts through direct paths or hard-link aliases. The dedicated fingerprint and artifact-comparison workflows passed (49071004106 and 49071043708). Candidate-endpoint and candidate-form-overlap CLI regressions are included in the current integrated fixture run. No private hash arrays or lexical payloads are exported by these checks.


## Normalizer JSONL output-path safety (2026-12-13)

Both the general private-dataset normalizer and Etymology-DB normalizer now use a shared resolved-path guard before opening optional JSONL output. It protects Boku vocabulary/family inputs, the assertion schema and fixed aggregate report/hash/queue outputs against direct, symlink and hard-link collisions. The focused safety workflow 49072191777 passed all four tests. The integrated full reconciliation was restarted as run 49072205902 after successive source changes; earlier attempts were cancelled by concurrency, so final integrated results remain pending.


## Superseding integrated and Linguabase preview verification (2026-12-13)

The older integrated run 49076355475 cited in the original gate table has been superseded by successful current run [49076355475](https://github.com/Bukoooooo/Boku/actions/runs/49076355475). The latest clue-bundle preview [49076414445](https://github.com/Bukoooooo/Boku/actions/runs/49076414445), group-resource preview [49076419049](https://github.com/Bukoooooo/Boku/actions/runs/49076419049), clue normalizer tests [49076414500](https://github.com/Bukoooooo/Boku/actions/runs/49076414500), group normalizer tests [49076419047](https://github.com/Bukoooooo/Boku/actions/runs/49076419047), and shared output-path tests [49076355492](https://github.com/Bukoooooo/Boku/actions/runs/49076355492) also passed.

The new artifacts were downloaded and inspected. The integrated graph contains 4,628,037 unique edges, 3,973,513 candidate and 654,524 review-only, with zero accepted/rejected. The clue preview contains 60,097 pending bundles, 17,176 locator/hash-only review items and zero schema failures. The group preview has zero schema failures and zero structural review-queue items, but all group records remain `needs_review` and audience review remains pending. Artifact manifests, contents and digests are recorded in [the detailed checkpoint report](LINGUABASE_PREVIEW_AND_RECONCILIATION_2026-12-13.md).

At the latest compare after the documentation refresh, the research branch is 1,147 commits ahead and 29 behind `main`; branch isolation remains intact. This supersedes the earlier note that run 49072205902 was still pending. The automated checkpoint is successful, but no human review, licensing clearance, product approval or production authorization is implied.


## Review register and queue-index refresh (2026-12-13)

The locator/hash-only queue index, detailed triage, human-review action register, group-resource normalization audit and progress report were refreshed after the latest previews. The queue index now cites clue preview run 49076414445 and group preview run 49076419049; integrated graph evidence cites 49076355475. The latest group resource total is 465,485 distinct resources, with the 125,355 category-group total partitioned into core/full/loose tiers rather than counted three times. All clue bundles and group resources remain pending human/audience review. The detailed artifact contents and ZIP digests remain in `docs/LINGUABASE_PREVIEW_AND_RECONCILIATION_2026-12-13.md`.

The final branch compare after these documentation-only commits is 1,147 ahead and 29 behind `main`. No merge, rebase, deployment, production import or `main` write occurred. This does not change any rights, editorial or product-owner decision status.


## Latest private-review evidence and branch checkpoint (2026-12-13)

The private decision validator's current dedicated CI run [49084563501](https://github.com/Bukoooooo/Boku/actions/runs/49084563501) passed all 22 tests. It verifies strict decision records, duplicate JSON-key rejection, stable row identity independent of a supplied hash, optional exact matching against the original private source queue, pseudonymous reviewer accountability, aggregate-only output, and output-path protection for the decision file, schema and original source queue.

The private batch integrity verifier's latest dedicated run [49084663864](https://github.com/Bukoooooo/Boku/actions/runs/49084663864) passed. It checks exact source-queue reconciliation, batch inventory and record allowlists, hashes, canonical order, group homogeneity, deterministic identifiers, cross-batch row identity, symlink/unexpected-entry rejection, and strict integer count types. These are format and handoff-integrity checks only. No private queue was processed, no reviewer was assigned, and no human disposition was created.

The current compare reports the research branch as **1,614 commits ahead and 46 behind `main`**. It remains intentionally divergent. No merge, rebase, deployment, production import or `main` write occurred. Automated research gates remain 10/10 PASS; the overall project estimate remains 80% because rights, linguistic/content and owner decisions are still open.


## Manifest validator malformed-input hardening (2026-12-13)

The source manifest validators were hardened to report malformed JSON structures as validation errors rather than uncaught runtime exceptions. The eight-source manifest validator now handles non-object top-level input, malformed snapshot objects, non-object source records, malformed UniMorph lineage-group arrays and malformed Etymology-DB taxonomy objects. The legacy third-party manifest validator now handles non-object top-level input and non-object source records. Passing CI: [source manifest workflow 49087774338](https://github.com/Bukoooooo/Boku/actions/runs/49087774338), 16 tests; [legacy manifest workflow 49087790342](https://github.com/Bukoooooo/Boku/actions/runs/49087790342), 5 tests. This is validator robustness only; source evidence, licence declarations and unresolved rights status are unchanged.

Historical branch compare at this checkpoint: **1,230 ahead, 31 behind** `main`; later documentation commits supersede this count. No merge, rebase, deployment, production import or `main` write.


## Duplicate-key provenance manifest protection (2026-12-13)

Both provenance-manifest CLI validators now reject duplicate JSON object keys at any nesting depth using an explicit object-pairs hook. This prevents ambiguous repeated fields (including nested rights/status fields) from being silently resolved by last-key-wins JSON parsing. Regression CI passed: [eight-dataset manifest 49090916451](https://github.com/Bukoooooo/Boku/actions/runs/49090916451), 17 tests; [legacy third-party manifest 49090929175](https://github.com/Bukoooooo/Boku/actions/runs/49090929175), 6 tests. Existing manifest values and licence statuses were not changed. This protects evidence parsing; it does not constitute legal clearance.

Historical branch compare at this checkpoint: **1,237 ahead, 31 behind** `main`; later documentation commits supersede this count. No merge, rebase, deployment, production import or `main` write.


## Additional provenance manifest schema edge cases (2026-12-13)

Both manifest validators now require source IDs to be non-empty strings. The eight-source validator uses safe access for the Etymology-DB licence identifier and validates symmetric/structural taxonomy fields as arrays before comparing them. Latest passing regression CI: [dataset source manifest 49091058439](https://github.com/Bukoooooo/Boku/actions/runs/49091058439), 19 tests; [legacy source manifest 49091035088](https://github.com/Bukoooooo/Boku/actions/runs/49091035088), 7 tests. An intermediate regression run failed due to an outdated expected error message after the malformed taxonomy fixture changed shape; the test expectation was corrected, and the latest run passed. The source manifests and rights statuses themselves were not altered.

Historical branch compare at this checkpoint: **1,244 ahead, 31 behind** `main`; later documentation commits supersede this count. No merge, rebase, deployment, production import or `main` write.

## Cross-register reconciliation checkpoint (2026-12-13)

The current evidence and queue-count consistency review is recorded in [`DATASET_REGISTER_RECONCILIATION_2026-12-13.md`](DATASET_REGISTER_RECONCILIATION_2026-12-13.md). It refreshes the latest manifest, private-review and integrated graph run references; confirms that overlapping queue counts are not additive; and preserves all human, rights, audience and product-owner decisions as unresolved. Branch compare at the start of this documentation reconciliation: 1,248 ahead and 31 behind `main`; the reconciliation itself then added documentation-only commits. No merge, rebase, deployment, production import or `main` write occurred.


## Latest provenance validator checkpoint (2026-12-13)

The eight-source manifest validator [49091058439](https://github.com/Bukoooooo/Boku/actions/runs/49091058439) passed 19 tests, and the legacy third-party manifest validator [49091035088](https://github.com/Bukoooooo/Boku/actions/runs/49091035088) passed 7 tests. Both include duplicate JSON-key rejection and malformed structure/source-ID handling. These checks protect provenance parsing and do not change any source licence or rights decision.

## Current branch comparison after register refresh

The branch comparison is intentionally captured in the latest progress and reconciliation report rather than repeating a commit count that changes with each documentation-only update. The research branch remains separate from `main`; no merge, rebase, deployment, production import or `main` write was performed.


## Superseding integrated reconciliation checkpoint (2026-12-13)

Use post-correction integrated workflow [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) as the current graph, endpoint and relation-pair evidence. It completed every stage successfully, and its aggregate-only artifact was downloaded and inspected. The artifact contains exactly three JSON summary reports and no raw lexical forms, source payloads or underlying hash arrays.

Verified current graph: 4,628,037 unique edges; 3,973,513 candidate; 654,524 review-only (2,180 conflicts; 652,344 insufficient-evidence); zero accepted or rejected. CatVar is absent from the graph source breakdown and remains withheld pending OSL-1.1 review. Endpoint comparison: 143,357 general non-target English forms, 155,998 Etymology-DB forms and 89,101 overlaps. Strict typed relation-pair overlap with each general source is zero; endpoint overlaps are manual-review leads only. See `docs/NORMALIZER_PROVENANCE_AND_EXPORT_GATE_AUDIT_2026-12-13.md` for the complete verified metrics and artifact digest.

This supersedes earlier references in this document to integrated runs 49076355475 and 49061565381 as the latest run. Earlier run references remain historical checkpoints. No candidate was approved, no human queue was processed, and no rights, audience, product-owner or production decision was inferred. Overall project estimate remains 80%; automated research gates remain 10/10 passed.


## Branch isolation refresh (2026-12-13)

After the latest documentation updates, the live compare is **1,366 commits ahead and 36 behind** `main` (diverged). This count supersedes earlier branch-count snapshots in this document. The research branch remains `research/dataset-integration-2026-12-12`; no merge, rebase, deployment, production import or `main` write occurred.


## Latest branch isolation and research evidence refresh (2026-12-13)

Live compare after this documentation pass: **1,384 commits ahead and 36 behind** `main`, status `diverged`. The branch remains `research/dataset-integration-2026-12-12`; no merge, rebase, deployment, production import or `main` write occurred.

The current integrated checkpoint remains successful run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561), with its aggregate-only artifact inspected. The focused CatVar/export-policy workflow [49105409547](https://github.com/Bukoooooo/Boku/actions/runs/49105409547) also passed. CatVar is excluded from graph JSONL and fingerprint arrays; no runtime override exists.

The WordNet evidence review now distinguishes WordNet 3.1 data from the title of Princeton's published WordNet 3.0 license text. Princeton's official license page says that license is supplied as the LICENSE file in any downloaded version. This supports the current upstream pairing, but no formal rights-status change was made.

Overall project estimate remains **80%**. Automated research gates remain **10/10 passed**; controlled human review, rights/distribution decisions and product-owner approvals remain separate outstanding dependencies.

## Private review validator schema hardening (2026-12-13)

The private decision validator now checks the configured JSON Schema before reading or validating decision records. Non-object JSON and invalid JSON Schema definitions are rejected through a clean command-line validation error, without a traceback or summary artifact. Regression workflow [49127750860](https://github.com/Bukoooooo/Boku/actions/runs/49127750860) passed all 23 private decision validator tests. This is input/schema robustness only; it does not validate reviewer decisions or create any human dispositions. The private review batch verifier's malformed-metadata regression workflow [49127560953](https://github.com/Bukoooooo/Boku/actions/runs/49127560953) also passed all 15 tests. No private queue was processed and no raw decision data was published.


## Latest branch isolation and WordNet evidence refresh (2026-12-13)

Live compare after the latest research updates: **1,580 commits ahead and 46 behind** `main`, status `diverged`. The branch remains `research/dataset-integration-2026-12-12`; no merge, rebase, deployment, production import or `main` write occurred. The latest branch commit at this checkpoint is `400e66fd9187f5e1ecd59caaad5d73e74024c143`.

The legacy source manifest update triggered validation workflow [49129957084](https://github.com/Bukoooooo/Boku/actions/runs/49129957084), which completed successfully. The validator reported `valid: true`, seven pinned legacy sources, and `rights_clearance_granted: false`; all 18 unit tests passed. This confirms manifest structure and preservation of unresolved rights gates, not legal clearance.

WordNet evidence now includes NLTK's separate `wordnet31` registry entry with the Princeton 3.1/2011 notice and archive hash, while the upstream `moos/wordnet-db` root LICENSE remains 3.0/2006 despite its 3.1 database files. Keep `release_version_reconciliation_required`; no rights state changed. Overall project estimate remains **80%** and automated research gates remain **10/10 passed**. Human linguistic/content review, rights/distribution clearance and product-owner approvals remain open.


## Superseding WordNet notice-chain correction (2026-12-14)

The earlier statements in this audit that the WordNet 3.0 license-title issue had been narrowed or that Princeton's published 3.0 license text supported an intentional 3.1 pairing are superseded. The pinned `moos/wordnet-db` package identifies its database as WordNet 3.1; eight of nine database/index files embed the Princeton WordNet 3.1 / Copyright 2011 notice, while the package root `LICENSE` is headed WordNet Release 3.0 / Copyright 2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice and archive checksum but does not prove Boku's historical archive. Princeton's official page publishes the 3.0 license text. Preserve both source facts and keep `wordnet_db` at `release_version_reconciliation_required` pending qualified review. Do not treat the wrapper MIT licence as a database licence. No rights status or production gate changes.


## CC BY-SA 3.0 database-rights scope refinement (2026-12-14)

The generic CC BY-SA release blocker has been refined with a separate database-rights analysis. Creative Commons' own FAQ says CC BY-SA 3.0 Unported does not expressly license sui generis database rights, and its conditions do not apply where only database rights, not copyright, are implicated. CC 4.0 expressly includes database rights where applicable. This distinction does not clear the five Boku source partitions: copyright may still attach to database structure/selection and arrangement, source text or annotations; the relevant jurisdiction and actual extraction/transformation must be assessed. The 3.0 legal code distinguishes Collection from Adaptation. The source-specific attribution and share-alike controls remain in place pending qualified review. See `docs/CC_BY-SA_3_0_DATABASE_RIGHTS_SCOPE_REVIEW_2026-12-14.md`. Gate 7 remains an automated documentation PASS only; rights clearance remains open. No source rights state changed.


## MorphyNet CogNet-enrichment rights issue (2026-12-14)

Gate 7 remains an automated documentation PASS only, not a legal clearance. The MorphyNet generation paper documents CogNet as the input to derivation enrichment and reports a 3% increase in English derivations. CogNet v2.0 is a strong historical candidate: its archive entry was committed 2021-03-21, and the README at that commit describes 8.1 million pairs under CC BY-NC-SA 4.0. MorphyNet's English derivation TSV was first committed 2021-08-05 and coverage-upgraded 2021-08-25; both six-field versions lack a row-level enrichment marker, and Boku's pinned private snapshot does not record the upstream MorphyNet commit. The exact CogNet archive used and legal effect on inferred output remain unconfirmed. This adds a material rights review item affecting MorphyNet, UniMorph's derivation reformat and Fixie's dependent segmentation, but does not imply the NC-SA licence necessarily governs every row. See docs/MORPHYNET_COGNET_ENRICHMENT_RIGHTS_AND_LINEAGE_REVIEW_2026-12-14.md. No automated gate or rights status is upgraded by this evidence.


## CogNet upstream UKC/PanLex rights chain (2026-12-14)

Gate 7 remains a documentation-only automated PASS. CogNet v2's 2021 paper identifies UKC and PanLex as its semantic-equivalence inputs; UKC incorporates wordnets and Wiktionaries, and PanLex contributed about 500,000 additional words. PanLex's current official database licence page declares CC BY-NC-SA 4.0 and written permission for commercial use, while PanLex's 2014 paper described CC0 snapshots but warned that underlying source rights may limit use. The exact PanLex snapshot and licence applicable to CogNet v2, the PanLex source records, and the 2021 UKC revision/component licences remain unpinned. This is a transitive rights-chain issue, not proof that every upstream licence attaches to each CogNet pair or MorphyNet inferred row. Keep LIC-08 open and maintain the MorphyNet/CogNet distribution gate. See docs/COGNET_UPSTREAM_COMPONENT_RIGHTS_REVIEW_2026-12-14.md. No rights status or automated gate is upgraded.


## MorphoSeg source metadata reconciliation gate (2026-12-14)

The Boku snapshot's official MorphoSeg split counts match the public dataset viewer, but the public README's counts are stale and its description does not explain the six source classes and five subcategory classes in the viewer schema. A separate source-assets repository exposes morph_candidates and wiki_morph files from morph-parser under MIT metadata; its relationship to the main MorphoSeg dataset and Boku's snapshot is not proven. Keep the existing CC BY-SA 3.0 declaration and Wiktionary lineage, but do not treat the source metadata as fully reconciled. LEX-10 remains open until the exact source/subcategory values are enumerated and the upstream pipeline/source rights are identified. No licence status or final gate is upgraded. See docs/MORPHOSEG_SOURCE_METADATA_AND_PROVENANCE_RECONCILIATION_2026-12-14.md.


## MorphoSeg source metadata gate refinement (2026-12-14)

The metadata-only audit now enumerates all source/subcategory classes from the exact Boku-pinned official splits. Every source label begins with wiki_morph; the other labels are compound overrides and synthetic boundary apostrophe/hyphen variants. Across 364,153 official rows, 341,768 are base wiki_morph and 22,385 (6.15%) carry an override/synthetic subcategory. This resolves the earlier uncertainty about whether the six classes represented six unrelated corpora: they do not. The exact candidate input hash/build revision and the source-assets MIT data-rights scope remain open. LEX-10's category enumeration is complete; LEX-11 and LIC-09 remain open. No rights status or final gate is upgraded.


## Linguabase CC0 upstream-source scope gate (2026-12-14)

Linguabase declares CC0 1.0, but its public provenance describes 70+ structured sources, naming WordNet, Roget's Thesaurus, NASA Thesaurus and Library of Congress classifications. The word_families table is a merged set of morphological/etymological relatives with only word and relatives columns; it has no row-level source or relation-type provenance. The main README excludes third-party dictionary entries but does not map the remaining source licences to tables. CC0 cannot waive rights the declarant does not own. Boku's default adapter uses only the cleaned core tier and target anchors (169,180 normalized candidate assertions), but this does not resolve the source rights. LIC-10 remains open pending the 70+ source inventory and table-level rights confirmation. No rights state is upgraded. See docs/LINGUABASE_CC0_UPSTREAM_SOURCE_SCOPE_REVIEW_2026-12-14.md.


## Linguabase WordNet source notice gate (2026-12-14)

Linguabase's How It Was Built page describes WordNet as a public-domain lexicon, but Princeton's official WordNet 3.0 licence retains Princeton copyright and requires the copyright notice/disclaimer/statements on all copies and modifications, while allowing commercial use. Linguabase's exact WordNet release and table-level use are not identified; its word_families table has no row-level provenance. No infringement or direct WordNet use in word_families is inferred. LIC-11 remains open to determine whether WordNet contributes to the family table or other tables and whether the required notice is preserved. The general Linguabase CC0 source-chain review remains open under LIC-10. No rights status is upgraded.


## Linguabase Wiktionary CC BY-SA 4.0 upstream dependency (2026-12-14)

Linguabase's own source page explicitly says it uses Wiktionary as one of its 70+ sources. Wiktionary's official text licence is CC BY-SA 4.0 and GFDL. The Linguabase word_families table is built from etymological and morphological sources but has no row-level source field, so its Wiktionary contribution to the Boku-used core tier is unknown. CC BY-SA 4.0 includes attribution, share-alike and database-right provisions where applicable; a CC0 dedication cannot waive rights held by third-party contributors. LIC-12 remains open to identify the exact Wiktionary dump/revision and whether it contributes to word_families. No rights status is upgraded.

## OEWN / Taboo Wordnet notice update (2026-12-14)

The root notice now includes the Taboo Wordnet source-level CC BY 4.0 declaration, citation and upstream relationship. The explicit XML licence metadata is recorded; the J-Lex authority/scope and exact subset lineage remain open under LIC-13. This improves notice/provenance coverage only. All ten automated gates remain at their prior audited state; no new CI run is claimed here. Rights clearance, linguistic review and production authorization remain open.


## MorphoSeg candidate-input provenance correction (2026-12-14)

The later public `morph_parser` preparation scripts are dated after the v7 dataset commit and require an external `morph_candidates.json` input. The inspected repository tree contains no generator or build manifest tying that raw candidate file to v7. The prior inference that this later code documents the v7 build is superseded. LIC-09 remains open; no MIT data-rights assumption or source clearance is accepted. This is a provenance correction only and does not change any automated gate result.


## Open English WordNet 2026 upgrade candidate gate (2026-12-14)

The exact Boku-pinned OEWN 2025 core remains unchanged. The upstream 2026 core was released 2026-12-11 and reports 136,018 words, 107,535 synsets and 348,517 relations versus 135,969 words, 107,519 synsets and 355,064 relations for 2025. The 2026 edition adds 49 words and 16 synsets but removes 6,547 relations. It uses updated source layout and WN-LMF 1.5; the OEWN WNDB notice changes to a 2026 copyright line while Princeton WordNet 3.1 notice remains. LEX-13 is open to compare exact archive hashes, schema compatibility and graph impact. Keep the 2025 baseline and its 2023 OEWN notice until the 2026 release is explicitly adopted. No source or production data changed.

## MorphoSeg source-assets chronology correction (2026-12-14)

The source-assets dataset was first committed before the public `morph_parser` repository's initial commit, whose tree contains only `.gitignore` and `LICENSE`. The public candidate-consuming and source-assets publishing code was added three days later. No public generator or build manifest ties `morph_candidates.json` to v7 or identifies its upstream source. LIC-09 remains open. This is a provenance/rights gate, not an automated test failure or pass.

## MorphyNet / CogNet NonCommercial gate (2026-12-14)

A material potential rights dependency is now documented: MorphyNet used CogNet as evidence for derivation enrichment and reports a 3% English increase; CogNet v2 declares CC BY-NC-SA 4.0 while MorphyNet declares CC BY-SA 3.0. The exact CogNet snapshot and legal effect are unresolved, and the English TSV has no row-level source field. LIC-14 remains open. Keep the MorphyNet/UniMorph derivation lineage and dependent Fixie material rights-review pending. This is not a conclusion of infringement or incompatibility, and it does not change the automated gate count.

## MorphyNet extractor provenance gap (2026-12-14)

The MorphyNet paper points to `kbatsuren/WiktConv` for its Wiktionary extractor, but the public GitHub URL currently returns not found and no public repository is found. The MorphyNet data repository contains no extractor code. The exact historical Wiktionary dump and extraction rules are therefore not independently reproducible from the currently accessible public repositories. This prevents a confident Wiktionary-only reconstruction to isolate CogNet-enriched rows. LIC-14 remains open.

## Conditional CC BY-NC-SA compatibility consequence (2026-12-14)

The official CC BY-NC-SA 4.0 code requires adaptations to use BY-NC-SA 4.0 or a designated compatible licence; the CC compatibility list does not list CC BY-SA 3.0 as compatible. Section 4 addresses extraction/reuse of all or a substantial portion of a database for NonCommercial purposes and ShareAlike treatment of a new database. If MorphyNet's CogNet-based derivation enrichment meets the adaptation or database-right threshold, its CC BY-SA 3.0 declaration would not satisfy the BY-NC-SA 4.0 share-alike options. This remains a conditional legal question; the reported 3% English output increase does not measure the portion of CogNet extracted. LIC-14 remains open. No legal clearance or production authorization is granted.

## MorphyNet version-specific enrichment statistic (2026-12-14)

The 3% English CogNet enrichment figure belongs to the paper's evaluated version (Table 3 reports 200,365 English derivation entries). Boku's 225,131-row candidate matches a later 2021-08-25 coverage-upgrade file. The paper's 3% figure cannot be applied to this later snapshot, and the extra rows have no row-level provenance. LIC-14 remains open; the affected subset cannot currently be quantified.

## CogNet v2 upstream source-rights gate (2026-12-14)

CogNet v2 uses UKC and PanLex, including about 500,000 words from PanLex, and uses Etymological WordNet/Wiktionary as direct etymological evidence. PanLex's official database licence is CC BY-NC-SA 4.0 and requires written permission for commercial use; UKC aggregates multiple wordnets and Wiktionary-derived resources. Exact historical snapshots and per-row provenance are not pinned. LIC-15 remains open. No source rights status or automated gate result changes.

## CogNet v2 PanLex count uncertainty (2026-12-14)

The CogNet v2 paper gives two approximate PanLex counts: 500,000 in Section 5 and 800,000 in Section 10. The exact amount and source mapping are unresolved. LIC-15 remains open; neither count is used as a verified quantity.


## Superseding CogNet v2 Wiktionary/EWN provenance and licence-version clarification (2026-12-14)

The CogNet v2 paper's direct-evidence chain is now documented more precisely. It says Etymological WordNet contributed 94,832 cross-lingual etymological relations and was mined from the 2013 English Wiktionary version; separate Wiktionary etymological entries expanded the evidence pool to about 673,000. The output evidence field records direct etymological, direct with transitivity or indirect evidence, but does not identify the contributing EWN/Wiktionary source record, page revision, UKC component or PanLex source ID. The paper's 29.3% direct-only and 50.1% transitive-closure figures are aggregate proportions, not row-level provenance. EWN and additional Wiktionary evidence share a Wiktionary lineage and are not independent corroboration.

The official Wikimedia transition to CC BY-SA 4.0 took effect 2023-06-29 for new edits; older revisions remain CC BY-SA 3.0. The 2013 EWN source and 2021 CogNet paper predate this transition, so the current 4.0 Wiktionary policy must not be applied retroactively. Exact Wiktionary dump/page revisions and per-entry external notices remain unknown. The EWN 2013 archive is commonly identified as CC BY-SA 3.0 by secondary records, but its own archive licence/readme has not yet been directly verified. PanLex/UKC source snapshots and per-record mapping remain open under LIC-15. No rights status or automated gate result changes.


## Supplementary external-candidate and regression checkpoint (2026-12-16)

BAWF V1's five pinned assets have now all passed byte/hash verification, decoding, schema inspection and aggregate counting in run 49746612277. Lira Phonics has a pinned coverage/count/alignment audit in run 49747664469. Both remain external research-only candidates with unresolved human rights/linguistic gates; neither is in the private eight-source manifest and neither has approved/imported rows. The consolidated control suite now includes BAWF, Lira and external-register regression tests: 381 tests passed in run 49760870269. The original automated gates remain passed; no human rights or content decision is implied.