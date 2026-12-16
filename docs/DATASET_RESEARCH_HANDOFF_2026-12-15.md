# Boku Dataset Research Handoff

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Status: automated research and the 11 planned engineering release-control components are implemented and synthetic-CI verified. Real human decisions, independent privacy/rights review and clean-branch integration remain open.

## Completion state

- **Automated research: 10/10 gates passed (100%).** The ten-gate audit is documented in `DATASET_RESEARCH_FINAL_GATE_AUDIT_2026-12-13.md`.
- **Final integrated reconciliation:** workflow [49493669629](https://github.com/Bukoooooo/Boku/actions/runs/49493669629) completed successfully on commit `d8b7aa6a0ed719023427769c6b59427ddcdf361b`. All 14 workflow steps passed, including private general-dataset, Etymology-DB and Linguabase normalisation; aggregate graph construction; endpoint and relation-pair comparison; private repeated-payload packet publication; temporary assertion cleanup; and aggregate-only artifact upload.
- **Previous overall estimate: 82% (not recalculated).** Since that estimate, 11 release-control components were added and tested. A separate current status is recorded in `DATASET_INTEGRATION_PROGRESS_2026-12-12.md`; do not treat the old 82% as a fresh measurement.
- The final aggregate artifact is [boku-relation-pair-reconciliation-summary](https://github.com/Bukoooooo/Boku/actions/runs/49493669629/artifacts/16859428980) (artifact ID `16859428980`, seven-day retention). It contains five aggregate JSON/Markdown files only.

## Additional engineering controls completed (2026-12-15)

Eleven release-control components now have dedicated synthetic CI coverage: exact-scope rights decisions; assertion-to-rights mapping with separate linguistic and audience decisions; upstream dependency closure; machine-generated lineage requirement inventory and coverage; explicit owner allowlisting; private deterministic candidate package building; source-partition notice generation; independent candidate-package structural inspection; baseline public-package privacy scanning; sanitized public export draft building; and explicit production authorization validation. Each is engineering-only. No real decision ledger was supplied, no real candidate package or public draft was built, and no source or production release was approved.

Successful synthetic CI runs:
- Rights decisions: https://github.com/Bukoooooo/Boku/actions/runs/49511167147
- Assertion-to-rights mapping with linguistic and audience reviews: https://github.com/Bukoooooo/Boku/actions/runs/49516195362
- Upstream dependency closure: https://github.com/Bukoooooo/Boku/actions/runs/49517819557
- Manifest-derived dependency inventory and coverage: https://github.com/Bukoooooo/Boku/actions/runs/49517422545
- Owner allowlist: https://github.com/Bukoooooo/Boku/actions/runs/49517751542
- Private candidate package and notice integration: https://github.com/Bukoooooo/Boku/actions/runs/49517758037
- Source notices: https://github.com/Bukoooooo/Boku/actions/runs/49513680240
- Candidate inspection: https://github.com/Bukoooooo/Boku/actions/runs/49517765172
- Public privacy scanner: https://github.com/Bukoooooo/Boku/actions/runs/49514200898
- Sanitized public export draft: https://github.com/Bukoooooo/Boku/actions/runs/49518542139
- Production authorization: https://github.com/Bukoooooo/Boku/actions/runs/49514739088

The private package builder retains private provenance and writes only outside the repository under a configured private root. The public export draft builder strips private row locators, hashes and decision identifiers, then runs the baseline privacy scanner. Its output is still explicitly not release-ready: source notices are unreviewed, independent privacy review is incomplete, and production authorization is false. No real private candidate package or public draft was generated.


## Final reconciliation results (2026-12-15)

- The graph audit processed 4,685,550 input assertions, skipped 18,965 structural/non-edge assertions, and produced 4,666,585 edge assertions and 4,628,037 unique typed edges.
- Unique edge status: 3,973,513 candidate, 654,524 review-only (2,180 conflict and 652,344 insufficient-evidence), zero accepted and zero rejected. No automatic decisions were made.
- Edge kinds: 184,213 derivation; 33,454 inflection; 305,625 etymology; 158,477 broad family candidates; and 3,946,268 semantic relations.
- No edge had support from multiple distinct lineage groups or multiple source datasets. MorphyNet and UniMorph derivation lineage remains non-independent.
- Duplicate payload diagnostics found 1,482 repeated source-payload records across Etymology-DB (1,391 excess records) and UniMorph (91). This is a review signal only, not proof of erroneous duplicates and not permission to merge/delete records.
- A private review packet was successfully published to `Gwizdo/Boku-Datasets`, branch `research-repeated-payload-review-2026-12-15`. It contains 86 hash-verified source rows: 44 Etymology-DB rows from 20 groups and 42 UniMorph rows from 20 groups. All remain `needs_review`; zero automatic decisions. The public report contains no lexical values, source hashes or row locators.
- The 86-row repeated-payload sample is now registered as LEX-14 in `DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md` and sequenced in `DATASET_HUMAN_REVIEW_EXECUTION_PLAN_2026-12-13.md`. This is a human source-context review task; identical payloads/hashes do not authorize merging or deletion.
- Candidate endpoint comparison: 11,220 general-source non-target endpoint-form hashes and 155,998 Etymology-DB endpoint-form hashes, with 745 overlaps and 166,473 in their union. These are normalized-form hashes, not approved headwords or direct lexical counts.
- Relation-pair comparison found zero exact typed-pair overlap between the general UniMorph set (30,152 typed pairs) and Etymology-DB candidate set (204,796 typed pairs). There were 61 ordered endpoint-pair overlaps and 1,390 unordered endpoint-pair overlaps. These are manual review leads only; they do not establish equivalent relation labels, semantic direction or independent corroboration.
- The workflow removed and verified absence of all temporary normalized assertion files before publishing. The public artifact contains aggregate reports only.

## What the research established

- The pinned private inventory contains eight collections, 190 files and approximately 5.63 GiB. Structural inspection completed with zero inspection errors.
- The coverage baseline is 10,927 vocabulary-only words. The separate Morphoseg/Fixie review target is 10,993 words when the 66 family-only curated forms are included.
- Linguabase's cleaned `core` family tier identifies 71,493 new forms outside the Boku target set as **candidate forms**, not approved dictionary additions.
- Linguabase clue and group-resource pipelines produced 60,097 clue bundles and 465,485 group resources. All remain research-only pending audience/content review.
- Repeated-payload diagnostics identify source-row multiplicity worth investigating. Identical payload hashes do not establish erroneous duplicates and are not permission to delete or merge records.

## Release blockers that require people, not more automation

1. **Distribution model and rights review.** The owner must choose bundled/offline, served, internal-only or downloadable distribution. A qualified reviewer must assess the source-specific terms and the actual use.
2. **CC BY-SA 3.0 partitions.** MorphyNet, UniMorph, Fixie, MorphoSeg and Etymology-DB remain review-required, including copyright/database-right and Collection/Adaptation questions.
3. **MorphyNet/CogNet lineage.** MorphyNet documents CogNet-based derivation enrichment. CogNet declares CC BY-NC-SA 4.0, and the released MorphyNet rows do not identify the enriched subset. The dependent UniMorph derivation reformat and Fixie lineage remain gated pending qualified review.
4. **Linguabase upstream rights.** Linguabase declares CC0, but documents 70+ upstream sources, including WordNet and Wiktionary. The family table has no row-level source mapping. The cleaned core/target-anchor adapter is candidate-only, not blanket clearance.
5. **Other source-specific holds.** CatVar remains excluded pending OSL 1.1 and upstream-component review. OEWN remains review-required under CC BY 4.0 plus underlying Princeton/Taboo Wordnet scope. Simple English Dictionary records remain rights-review-required because the MIT repository notices do not settle the WordNet-derived data chain. WordNet 3.1 notice/version reconciliation remains open.
6. **Linguistic and audience review.** Etymology-DB endpoint/ID gaps, semantic duplicates and sense joins, segmentation alternatives, definitions, clues, group resources and the new repeated-payload sample remain in private review queues. No ambiguous source rows are to be silently repaired, selected or merged.
7. **Product ownership.** The owner must approve the learner-facing relation taxonomy and content policy before any relation, clue or group resource is shown to learners.

Detailed evidence and required reviewer actions are in:
- `DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md`
- `DATASET_HUMAN_DECISION_REGISTER_2026-12-13.md`
- `DATASET_REVIEW_QUEUE_INDEX_2026-12-13.md`
- `DATASET_DISTRIBUTION_MODEL_DECISION_BRIEF_2026-12-13.md`
- `DATASET_APPROVAL_AND_RELEASE_CHECKLIST_2026-12-15.md`
- `DATASET_RIGHTS_REVIEWER_INTAKE_BRIEF_2026-12-15.md`
- `DATASET_CONTROLLED_INTEGRATION_PIPELINE_DESIGN_2026-12-15.md`
- `DATASET_IMPLEMENTATION_READINESS_AUDIT_2026-12-15.md`
- `DATASET_FEATURE_SOURCE_MAP_2026-12-13.md`

## Safety and branch boundary

- Raw private datasets stay in the private Hugging Face repository; no raw source payloads belong in the public Git repository or public Actions artifacts.
- Public research artifacts are aggregate-only. Hashes and row locators are not anonymization and must be treated as sensitive review identifiers.
- The repeated-payload source rows are private-HF only. The new public artifact contains aggregate counts and no raw lexical values, hashes or row locators.
- The research branch is intentionally divergent from `main`. No merge, rebase, production import, deployment or write to `main` has been authorized or performed.

## Exit criteria and handoff

The automated dataset-research phase is now complete and can be handed off. Further automated work should only resume if a defined human decision, new evidence or a reproducible defect opens a specific task. The remaining work is controlled review and release governance, not another broad data-ingestion run.

**No production import is approved by this handoff.**

## Implementation-readiness follow-up (2026-12-15)

A static audit of the research branch verified existing assertion schemas, private decision validation, source export policies, manifest/integrity checks, private batch verification and aggregate-only preview workflows. It identified missing release-critical components: exact assertion-to-decision mapping, scoped rights-decision enforcement, owner allowlist resolver, deterministic release builder, partitioned notice assembly, package-wide privacy scan, independent artifact inspection and explicit production authorization. The candidate assertion validator was strengthened so embedded `accepted`/`rejected` statuses fail candidate JSONL validation; those dispositions must live in the separate human-decision ledger. The audit and remaining implementation sequence are documented in `DATASET_IMPLEMENTATION_READINESS_AUDIT_2026-12-15.md`. This does not approve any records or sources and does not authorize a release.


## Scoped rights-decision validator (2026-12-15)

Added an initial exact-scope rights-decision schema and validator: `schemas/rights-decision.schema.json`, `research/datasets/validate_rights_decisions.py`, with synthetic tests in `research/datasets/test_validate_rights_decisions.py`. Each decision is bound to dataset/version, source snapshot digest, source partition, transformation, output channel, distribution model, commercial-use assumption and jurisdiction. The validator fails closed on scope mismatch, duplicate IDs, unqualified clearance, undecided distribution or unknown commercial use; conditional decisions require conditions. This does not clear any source, map decisions to assertion IDs, or authorize production. Synthetic tests are committed but not runtime-executed yet.


## Rights-decision CI verification update (2026-12-15)

The dedicated `rights-decision-tests.yml` workflow now runs on relevant changes to the research branch. Its first run exposed an over-escaped UTC timestamp pattern in the schema; that pattern was corrected, and the follow-up run passed. Tests load the canonical schema file directly. Successful run: https://github.com/Bukoooooo/Boku/actions/runs/49511167147 (commit `de6459c701fcfb8c830776878ba2e4b32367acda`). This is synthetic engineering verification only. The validator still lacks assertion-level decision mapping and upstream-lineage dependency enforcement. No source is cleared and no production release is authorized.


## Assertion-to-rights mapping milestone (2026-12-15)

An initial private mapping contract is now implemented and CI-verified: `schemas/assertion-rights-mapping.schema.json` plus `research/datasets/validate_assertion_rights_mappings.py`. It requires exact assertion/source-row identity and an exact match to a qualified, cleared rights decision's full nine-field scope. Assertions and rights decisions are checked against their canonical schemas; duplicate IDs, duplicate mappings, stale/mismatched source identity, un-cleared decisions and scope mismatches fail closed. Synthetic tests passed: https://github.com/Bukoooooo/Boku/actions/runs/49511627309 (commit `274b81862458c00d470973a4a5b2130f445af37b`). This validates only synthetic fixtures. No real private mapping ledger was generated, no source or assertion was approved, and upstream lineage dependencies and owner allowlisting remain open.


## Upstream lineage closure milestone (2026-12-15)

Implemented a private upstream dependency attestation schema and fail-closed closure validator. Every cleared rights scope now needs either a qualified lineage review confirming no dependencies, or explicit resolved dependency scopes backed by their own qualified, cleared rights decisions. Unresolved dependencies, missing dependency decisions, context mismatches, duplicate scopes and cycles block closure. Nine synthetic tests passed in CI: https://github.com/Bukoooooo/Boku/actions/runs/49512239039 (commit `2e2ff8d749221be4ef76e240addb67000d5f98a8`). The control does not discover dependencies automatically; reviewers must account for all dependencies documented in the pinned source manifest and source evidence. No real source was cleared and no production release is authorized.


## Product-owner allowlist milestone (2026-12-15)

An explicit owner decision schema and fail-closed allowlist resolver are now implemented. Each approval binds an exact assertion revision by canonical content hash to a named candidate package/version and distribution context. Only `project_owner` decisions with exact source, rights and lineage gates can become eligible; any gate error blocks all approvals. Eight synthetic tests passed: https://github.com/Bukoooooo/Boku/actions/runs/49512760996 (commit `b5dbb7ff2f6baa2218daae7c851a53ff6c0d3464`). The resolver produces aggregate counts only, not a candidate package or production release. No real owner decisions have been supplied and no assertion is approved.


## Private candidate package builder milestone (2026-12-15)

A deterministic private-only package builder is now implemented and CI-verified. It reruns all upstream gates, requires owner-approved assertions for one exact package scope, writes only to a new path under a configured private directory outside the repository, and rejects path traversal/overwrite attempts. Eight synthetic tests passed: https://github.com/Bukoooooo/Boku/actions/runs/49513313218 (commit `5fc60b9f87b0922ae37fbf00d83003190d7d9d74`). This is an internal candidate staging package only. Source notices and independent privacy inspection remain incomplete; production authorization is always false. No real data package has been generated.


## Source notice and package integration milestone (2026-12-15)

Source-partition notice generation is now implemented. It checks each assertion's dataset, version, source file, licence ID and attribution against the pinned manifest and source licence register, then includes licence conditions and upstream dependency cautions without exposing row locators or source-record hashes. Notices remain explicitly unreviewed and do not clear rights. The private candidate builder embeds notices for approved records while retaining incomplete notice-review and privacy-inspection flags. CI passed for notice tests (https://github.com/Bukoooooo/Boku/actions/runs/49513680240) and package integration (https://github.com/Bukoooooo/Boku/actions/runs/49513905192). No real data package was created or uploaded.


## Public package privacy scanning milestone (2026-12-15)

Implemented a public-package privacy scanner with nine synthetic tests. It flags private row locators, hashes, reviewer/evidence references, private repository references, symlinks and unsupported file types, while printing only aggregate counts. The private candidate package is deliberately not public-safe because it retains private provenance. CI passed: https://github.com/Bukoooooo/Boku/actions/runs/49514200898 (commit `8c2efac3fcb09ad72ff3f5aa593c6d9730d52a68`). The scanner is a necessary preflight, not a substitute for an independent privacy review or a proof that all leakage patterns are detectable.


## Independent candidate inspection milestone (2026-12-15)

Added a separate private candidate package inspector and seven synthetic tests. It verifies assertion schema and content digests, duplicate IDs, deterministic ordering, exact source/right scope consistency, package context, source-notice coverage and non-production flags. CI passed: https://github.com/Bukoooooo/Boku/actions/runs/49514454394 (commit `3e1e0f53b2033823532efefe6c68c7f453a5bb48`). Automated inspection does not replace independent human inspection or privacy/legal review. No real package was inspected.


## Production authorization gate (2026-12-15)

A separate production authorization schema and validator are now in place. A valid authorization must bind exact package and inspection digests, target environment, distribution scope and rollback plan; contain project-owner, qualified-rights, independent-privacy and technical-release approvals; and confirm every release gate. The validator does not perform deployment. Seven synthetic tests passed: https://github.com/Bukoooooo/Boku/actions/runs/49514739088 (commit `1889a507c5939a9937d69c96cefdfaa0d5ccec1b`). No real authorization exists. Production import, publication and deployment remain unauthorized.


## Mandatory linguistic and audience decisions added (2026-12-15)

A safety gap was found in the first assertion mapping implementation: it enforced rights clearance and owner approval but did not require the assertion's separate linguistic/editorial and audience decisions. The mapping schema and validator now require both. Each mapping binds SHA-256 digests of accepted human decisions to the same exact source row, requires `linguistic_reviewer` or `editorial_reviewer` for the linguistic decision, requires `audience_reviewer` for the audience decision, and rejects reuse of the same pseudonymous reviewer for both roles. The owner resolver and private candidate builder now consume this human-decision ledger; candidate packages preserve the private decision digests. Expanded CI passed for mapping (https://github.com/Bukoooooo/Boku/actions/runs/49516195362), owner allowlist (https://github.com/Bukoooooo/Boku/actions/runs/49516195679), private package builder (https://github.com/Bukoooooo/Boku/actions/runs/49516195288) and package inspection (https://github.com/Bukoooooo/Boku/actions/runs/49516195419). This still represents synthetic engineering verification only; no real human decisions have been entered.


The existing private human-review decision validator was also corrected so its duplicate-decision identity includes reviewer role. This permits distinct linguistic and audience decisions for the same exact source row while still rejecting duplicate decisions within the same role/policy scope. Its existing test suite now includes a same-row, separate-role case and passed CI at https://github.com/Bukoooooo/Boku/actions/runs/49516538897. The expanded assertion mapping suite passed at https://github.com/Bukoooooo/Boku/actions/runs/49516537869.


## Manifest-derived lineage requirement coverage (2026-12-15)

The previously open dependency-completeness engineering task is now implemented. A generated inventory captures 12 upstream dependency requirements and 43 source-register rights/lineage review conditions across all eight source datasets, drawing on the pinned source manifest and source licence register. The generator has a stale-inventory check. Lineage attestations carry requirement IDs, and the coverage validator requires every declared requirement to have a scoped disposition for each cleared rights scope. Dependency closure, owner allowlisting and private package construction now enforce the inventory. CI: inventory/coverage https://github.com/Bukoooooo/Boku/actions/runs/49517422545; closure https://github.com/Bukoooooo/Boku/actions/runs/49517819557; owner allowlist https://github.com/Bukoooooo/Boku/actions/runs/49517751542; private package https://github.com/Bukoooooo/Boku/actions/runs/49517758037; inspection https://github.com/Bukoooooo/Boku/actions/runs/49517765172. This does not discover upstream sources omitted from the pinned registers and does not constitute actual clearance. No real lineage attestations have been entered.


The assertion mapping validator now also invokes the canonical private human-decision ledger validator. This prevents a mapping from selecting one of multiple conflicting decisions for the same source row and reviewer role/policy scope. Distinct linguistic and audience roles remain valid for the same row. The expanded mapping, owner, package-builder and package-inspection CI runs passed at https://github.com/Bukoooooo/Boku/actions/runs/49519062417, https://github.com/Bukoooooo/Boku/actions/runs/49519062383, https://github.com/Bukoooooo/Boku/actions/runs/49519062321 and https://github.com/Bukoooooo/Boku/actions/runs/49519062322.


Production authorization validation was tightened further: the project owner, qualified rights reviewer, independent privacy reviewer and technical release reviewer must now be four distinct pseudonymous reviewers, not merely four role labels. The validator's updated synthetic test passed at https://github.com/Bukoooooo/Boku/actions/runs/49519383376.


## Consolidated suite verification

A new consolidated CI workflow ran all 13 dataset integration test modules together and passed **133 tests in 1.034 seconds**, including a freshness check for the 12 upstream dependency requirements and 43 source-register review conditions. Run: https://github.com/Bukoooooo/Boku/actions/runs/49519470009. This is the final synthetic engineering verification; it does not replace real human review, rights decisions or production authorization.


The dependency inventory was refined after a semantic audit: it now separates **12 upstream dependencies** from **43 source-register licence/attribution/lineage/scope review conditions**. Only the 12 actual dependencies require exact upstream-scope lineage attestations. The 19 conditions remain attached to source notices for qualified rights/editorial review; attribution and share-alike obligations are not misrepresented as separate upstream datasets. The consolidated suite passed again at https://github.com/Bukoooooo/Boku/actions/runs/49520035200 with 135 tests across 13 modules.


The final notice integration now carries the 43 review-condition IDs into each source notice, private candidate package, and sanitized public draft. The private inspector rejects duplicate or malformed condition references. The consolidated suite passed after these changes: **136 tests in 2.183 seconds**, https://github.com/Bukoooooo/Boku/actions/runs/49520530048.


A source-grouped human review worklist is available at `docs/DATASET_LINEAGE_REVIEW_ASSIGNMENT_MATRIX_2026-12-15.md`. It lists the 12 upstream dependency requirements and 43 separate notice conditions with their exact inventory IDs and leaves all dispositions unreviewed.


## Source-register condition completeness audit

The prior 19-condition inventory was incomplete because a keyword filter omitted conditions with other wording. The audit also found incorrect licence-register keys for MorphoSeg-English and Open-English-WordNet, which could prevent correct notice generation. The generator now preserves every source-register condition, and both mappings are corrected. The inventory now contains **12 upstream dependency requirements and all 43 source-register review conditions**. Candidate packaging verifies the generated inventory against the pinned source manifest and licence register; independent inspection and public-draft construction repeat that verification and check exact per-dataset condition-ID coverage. The regenerated reviewer matrix is `docs/DATASET_LINEAGE_REVIEW_ASSIGNMENT_MATRIX_2026-12-15.md`. No reviewer dispositions have been entered.


## Final source-register coverage verification (2026-12-15)

The corrected inventory now contains **12 upstream dependency requirements and all 43 source-register review conditions** across eight datasets. The earlier filtered inventory omitted conditions and had incorrect MorphoSeg-English/Open-English-WordNet register mappings; these are corrected. Source-notice generation now resolves all eight datasets, and the candidate builder plus independent inspector/public-draft builder verify the inventory against a fresh generation from the pinned manifest and licence register. Notice condition IDs must exactly match the complete per-dataset inventory.

The consolidated suite passed after these corrections: **143 tests in 1.775 seconds**, including the generator freshness check, at https://github.com/Bukoooooo/Boku/actions/runs/49522547698 (commit `7412e5a2a61c52609cf88a4a956e285697cacc9a`). No human decisions were entered and no real package was built. The 43 conditions and 12 dependency requirements remain review work, not clearance.


## Notice-generation and source-register fail-closed controls (2026-12-15)

The standalone source-partition notice generator now recomputes the canonical inventory from the supplied source manifest and licence register before generating notices. The inventory generator fails closed for missing dataset-to-register mappings, missing register entries, malformed source entries and duplicate dataset IDs. The source-notice mapping test cross-checks both independent mappings against the eight pinned datasets. Condition classifications now distinguish attribution/licence obligations, lineage-independence cautions, provenance/scope cautions and other rights holds.

The consolidated suite passed **149 tests in 1.744 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49523573273 (commit `f7d39c09854f9023d9a67cb6a2d27fb9db5e545e`). The generated inventory still contains 12 upstream dependencies and 43 source-register review conditions. No real decisions or candidate package were created.


## Exact source-snapshot descriptor binding (2026-12-15)

Added `research/datasets/source_snapshot_identity.py`. For each dataset it computes SHA-256 over canonical JSON containing the pinned top-level private snapshot descriptor plus that dataset's complete source-manifest entry. This is explicitly a **manifest-descriptor identity**, not a raw file hash or row hash. All assertion normalizers and private review-resource normalizers now attach it. The assertion mapping schema requires the digest; mapping validation compares it to the rights decision scope; private human decisions and review-batch items are also bound to it; independent package inspection repeats the scope-to-assertion comparison. The public export sanitizer does not emit this private digest.

Previously prepared private review queues/batches without the new field are stale and must be regenerated from normalized source outputs before use. No real human decisions or candidate packages were supplied.

The expanded consolidated suite, including snapshot identity, all normalizer metadata, resource schemas, review-batch preparation and the complete release-control tests, passed **259 tests in 1.814 seconds**: https://github.com/Bukoooooo/Boku/actions/runs/49526571511 (commit `208e6869dc594cb602874333ea376af40011cedf`).


The final snapshot-binding CI also verifies that every normalizer's dataset version and source-file pin agree with the pinned manifest, and rejects attempts to override the generic normalizer's pinned revision. It passed 259 tests in 1.814 seconds.


## Snapshot binding extended to notices and all private review queues (2026-12-15)

Source-partition notices now carry the private snapshot descriptor digest and are grouped by dataset, version, partition and digest. The package inspector checks the notice keys against the assertion snapshot identities. The public export builder uses the digest to select the correct private notice, but deliberately omits the digest from the public notice. The public sanitizer tests verify that the field and value are not exported.

The rights-mapping validator, owner resolver, private candidate builder, independent inspector, private review-batch preparer and private human-decision validator now all anchor snapshot digests to the canonical pinned source manifest. Previously generated private review packets without the field must be regenerated.

The full consolidated suite passed **265 tests in 2.108 seconds**: https://github.com/Bukoooooo/Boku/actions/runs/49528381787 (commit `f26f7d5a57d395f9763cba56ce016ffc2640d81a`). No real human decisions or candidate packages were created.


## Dataset-version pinning completed across private review and release gates (2026-12-15)

A canonical dataset-version index is now derived from the pinned source manifest: the six datasets normalized against the private repository snapshot use that exact revision; Etymology-DB uses its pinned upstream commit; Open English WordNet uses its pinned release version. The source-version helper rejects malformed source inventories, missing versions and duplicate dataset IDs. Assertion mappings, owner allowlisting, private candidate construction, source notices, independent package inspection, private review queue preparation/validation and relation-review queue flattening now enforce exact manifest-pinned dataset versions as well as the per-source snapshot descriptor digest.

The stricter controls initially exposed stale synthetic fixtures and private review packets that lacked or used incorrect snapshot/version metadata. Fixtures were corrected; the private relation preflight now succeeds using runner-local temporary storage and aggregate-only summaries. No raw private queue or row locator/hash was committed or exported.

Consolidated CI passed **277 tests** at https://github.com/Bukoooooo/Boku/actions/runs/49529923049 (commit `359293a6c71f1edca8ccf482abff5f6468d74128`). Private relation queue preflight passed at https://github.com/Bukoooooo/Boku/actions/runs/49529923088; review batch integrity passed at https://github.com/Bukoooooo/Boku/actions/runs/49529807517; source notice tests passed at https://github.com/Bukoooooo/Boku/actions/runs/49529910552; private review decision validation passed at https://github.com/Bukoooooo/Boku/actions/runs/49529918627. This is synthetic and structural verification against the pinned source manifest, not linguistic approval, legal clearance, or production authorization. No real human decisions, candidate package or public draft have been created.


## Private relation review queue preflight completed (2026-12-15)

The private locator/hash-only relation review queue was downloaded from the private Hugging Face branch, flattened, batched and independently verified entirely in runner-local storage. The preflight used the pinned source snapshot and dataset-version indexes. Aggregate result: **4,606 pair-review items**, including **2,242 multi-source pair items**, and **11,378 source-row review records** across MorphyNet (**4,512**), UniMorph (**4,507**) and Fixie (**2,359**). It produced **233 batches** with a 50-item limit. The verifier confirmed exact equality with the original private queue, no raw lexical fields exported, and no automatic decisions. Runner-local queue and batch files were deleted after verification. Run: https://github.com/Bukoooooo/Boku/actions/runs/49530058881.

This validates the private review packet preparation path only. It does not accept/reject any candidate, resolve any lineage, grant rights or authorize import.


## Pinned-version integrity and relation-review preflight (2026-12-15)

The canonical source identity helpers now require a valid lowercase 40-character pinned Git SHA for the top-level snapshot and Etymology-DB upstream commit, reject duplicate/malformed source entries, and derive each dataset version using the same rules as its normalizer. The full consolidated suite passed **320 tests in 1.551 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49530505946 (commit `9f99416321d9b951803c9643edef6df24722af1a`).

The private relation-review preflight also completed successfully with exact source-queue reconciliation. Aggregate-only results: **4,606 relation-pair review items**, **11,378 source-row review records** across Fixie (2,359), MorphyNet (4,512) and UniMorph (4,507), **2,242 multi-source pair items**, and **233 batches** (maximum 50 records each). Verification reported exact queue match, no raw lexical fields exported and no automatic decisions. The temporary review queue and batches were deleted from runner-local storage after verification; they were not committed to the public repository or persisted to Hugging Face. This establishes a reproducible private review packet, not human review or approval.


## Explicit transformation identity bound across the review chain (2026-12-15)

Added the canonical `boku-dataset-assertion-normalization-v1` transformation identifier to normalized assertions and Linguabase resources, rights scopes, assertion-to-review mappings, private human-review decisions, source-row review queues and review batches. Validators now reject a rights decision or review row that substitutes a different transformation. The private review batch verifier checks the same identifier in each batch descriptor and row; the public export sanitizer deliberately strips the private transformation identifier. This closes a scope gap where matching source dataset/version/partition alone could have conflated outputs produced by different transformations.

The consolidated suite passed **323 tests in 1.362 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49531987397 (commit `8a6b44efb808e40efdaf176e1fb70be4963e63fa`). The private relation queue preflight passed after transformation binding at https://github.com/Bukoooooo/Boku/actions/runs/49531424614, with the same aggregate 4,606 pair items, 11,378 source-row records and 233 verified batches; exact queue match remained true, no lexical fields were exported, and no automatic decisions were made. Runner-local private queue and batch files were deleted after the run.


## Opt-in private review packet publication path prepared (2026-12-15)

Added manual-only workflow `.github/workflows/private-review-batch-publish.yml` and runbook `docs/PRIVATE_REVIEW_PACKET_PUBLICATION_RUNBOOK_2026-12-15.md`. It re-resolves the private HF queue branch to an exact commit, rebuilds and verifies the locator/hash-only batches, and can optionally upload them to a new private HF branch. The publication input defaults to false; no upload was triggered. If selected, the workflow byte-verifies every uploaded file and removes runner-local staging afterward. The token must have write access to the private dataset repository. The packet excludes the original queue, lineage artifact, lexical forms, definitions and raw payloads. Publication remains a review-packet handoff only, not a human decision or clearance.


## Private review publisher safety checks passed (2026-12-15)

The opt-in publication workflow now has static YAML/safety tests in the consolidated suite. CI verifies it is manual-only, requires an explicit boolean opt-in defaulting to false, verifies that remote files are byte-checked after upload, and requires runner-local cleanup with an `always()` condition. The consolidated suite passed **328 tests in 1.550 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49532921782 (commit `5d5e55e5171625aca9f50d969d7315fd2ccc11fc`). No publication run was triggered and no private Hugging Face write occurred. The private packet can be persisted only through a manual workflow run with `publish_private_batches=true` and an HF token with write access.


## Public export privacy boundary tightened (2026-12-15)

The sanitized public draft now uses a new deterministic public package ID derived only from public content, a public draft version, and an allowlisted package scope. It no longer carries private candidate package IDs/versions or the private Hugging Face dataset snapshot version/digest. Public notices instead use the upstream release label where available and the public upstream repository commit for source provenance. The privacy scanner now rejects private dataset-version, snapshot-digest, transformation, row-review, decision and batch identifiers, and detects private package IDs/versions nested inside `package_scope`.

Synthetic tests verified the public draft does not expose the private package ID/version, private dataset snapshot version, source snapshot digest, transformation ID, row locators/hashes or review/decision identifiers, while preserving public upstream release/revision and attribution information. The consolidated suite passed **331 tests in 1.869 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49534124449 (commit `fef2089faeb5181fdce63c68f5edb44b98db0d3b`). No real public draft was built or published.


## Strict public export draft contract completed (2026-12-15)

Added `schemas/public-export-draft.schema.json` and made the public draft builder validate every generated draft against it before writing. The schema is closed to additional fields, permits only public distribution scopes, and permanently marks drafts as not independently privacy-reviewed, not notice-reviewed, not release-ready and not production-authorized. Public notices use upstream release labels and public upstream commit revisions; private dataset snapshot versions/digests remain excluded. Nested segmentation records are recursively allowlisted, while reviewed semantic labels and etymology fields are preserved. The builder fails closed when a source lacks public upstream version/revision evidence.

The public export test suite now verifies schema conformance, rejection of private/undecided scopes, removal of nested source-role metadata, preservation of permitted semantic/etymology content, and rejection of private identifiers. Consolidated CI passed **335 tests in 2.819 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49535137156 (commit `79b4b7969acb40dbeaebe8be9f096cc9e2ef0283`). No real public draft was built or published.


## Canonical licence links and upstream dependency notices completed (2026-12-15)

The source licence register now records canonical legal-text URLs for all eight source datasets, including OSL 1.1, CC BY-SA 3.0, CC0 1.0 and CC BY 4.0, plus the exact pinned OEWN notice URL and CogNet's CC BY-NC-SA 4.0 licence link. Source-partition notices now carry the primary licence URL, any source-specific notice URL and structured upstream dependency licence references. The public export schema requires the canonical licence URL and preserves upstream dependency references, so the MorphyNet notice can explicitly disclose CogNet's separate non-commercial licence rather than flattening it into a generic note.

Synthetic tests verify all eight source-register entries have canonical data-licence links and the pinned MorphyNet notice includes the CogNet licence and unresolved exact-release status. The consolidated suite passed **336 tests in 2.476 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49535863161 (commit `97f7cd182d617b1c55480206c3ee350e3ae94480`). This improves attribution and review evidence; it does not clear any source or settle compatibility.


## Source licence register schema and validation completed (2026-12-15)

Added `schemas/source-license-register.schema.json` and made source-notice generation validate the versioned register before producing notices. The schema requires explicit licence declarations, absolute HTTPS links, conditions and integration status; every declared upstream dependency must carry its own licence, licence URL, repository URL and role. The pinned register's eight primary source entries all have canonical data-licence URLs, and the MorphyNet notice retains CogNet's separate CC BY-NC-SA 4.0 licence and its unresolved exact-release caveat. Invalid or missing licence URLs now fail closed.

Source-notice, private package, inspection and public export tests passed. The consolidated suite passed **341 tests in 3.519 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49537142763 (commit `05ef5c585735ee1454dc91638cf5bee72bc03fa7`). This is evidence organization and validation, not legal clearance or a compatibility determination.


## Source-specific licence notice coverage expanded (2026-12-15)

Added focused checks that the OEWN notice carries its exact underlying `WNDB_License.txt` link, Etymology-DB notices use the data licence rather than the separate code licence, and CatVar notices preserve the OSL 1.1 legal-text link. The source-notice generator also validates the source licence register's versioned root structure, primary licence URLs and nested dependency references. The consolidated suite passed **344 tests in 2.214 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49537461858 (commit `5178a70455a9f7559ff6408eb6f18e6e92a4d075`). No source has been legally cleared.


## Current gate summary (2026-12-15)

- Research and structural audit: 10/10 gates passed.
- Automated release-control engineering: 11/11 planned components complete; 344 consolidated tests pass.
- Human source rights/lineage decisions: zero approved; 12 dependency requirements and 43 source-register conditions remain for qualified review.
- Linguistic/audience review decisions: zero entered.
- Product-owner release allowlist: zero approvals.
- Independent privacy review: not started because no real public draft exists.
- Production authorization: not issued.
- Integration: research branch remains diverged from `main`; no port or merge attempted.

A manual-only, explicit-opt-in workflow can persist the verified locator/hash-only relation review batches to the private Hugging Face repository. It has not been run. The 344-test consolidated suite passed at https://github.com/Bukoooooo/Boku/actions/runs/49537687829.


## POS-specific candidate coverage and private staging cleanup (2026-12-15)

The aggregate normalizer now reports unique non-target endpoint forms by source, assertion kind and canonical Boku part of speech, plus single-token/multiword splits and overlap with the existing vocabulary/family set. Unknown POS is retained as an explicit bucket. Counts are aggregate-only; candidate hashes and row-level review queues remain local and are not included in artifacts. The integrated reconciliation artifact now includes the general, Etymology-DB and Linguabase-semantic aggregate previews, while a final cleanup removes private queues, fingerprints, normalized row streams, local repeated-payload packets and the entire Hugging Face cache before upload. The manual normalization-preview workflow has the same cleanup protection.

The static safety tests and consolidated suite passed **351 tests in 3.180 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49539483308 (commit `7990431d93dfbbc5fac0bce920a81b6a908c563f`). A fresh full-data reconciliation run is currently processing the private sources; no new candidate counts are claimed until its aggregate artifact is complete.


## Candidate preview approval flags and long-run reliability (2026-12-15)

The normalization preview now explicitly sets `candidate_forms_approved=false`, `rights_clearance_confirmed=false`, `human_linguistic_review_complete=false`, `audience_review_complete=false`, `owner_release_approval_complete=false` and `production_authorized=false`. Its Markdown summary repeats that no candidate is approved or authorized for import. The long-running private reconciliation workflow now queues new runs rather than cancelling an in-flight normalization run when documentation or test-only commits arrive. Consolidated CI passed **351 tests in 3.457 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49539917388 (commit `7623b47826a52184308a2818b797a5e2832fa0d5`).


## Latest CI refresh (2026-12-15)

The consolidated dataset integration control suite passed at [run 49539917388](https://github.com/Bukoooooo/Boku/actions/runs/49539917388), including the generated lineage inventory freshness check. The 26 unittest modules invoked by that workflow contain **351 test methods** by static inspection of the current branch test files. The most recent successful full reconciliation is [run 49539827184](https://github.com/Bukoooooo/Boku/actions/runs/49539827184); it completed all normalization, candidate graph, private review packet, cleanup and aggregate artifact steps. Its aggregate-only artifact is [16885575591](https://github.com/Bukoooooo/Boku/actions/runs/49539827184/artifacts/16885575591). A subsequent run [49539917228](https://github.com/Bukoooooo/Boku/actions/runs/49539917228) was cancelled during Linguabase semantic normalization, but its cleanup step succeeded. The cancellation reason is not established. The earlier successful reconciliation and artifact remain intact.

The latest compare with `main` reports the branch diverged by **3,451 commits ahead and 64 behind**; the compare response is capped at 300 file entries (299 additions, one modification), so no complete diff inventory has been established. The branch remains research-only and is not merge-ready.


## Private human-decision intake workflow added (2026-12-15)

Added a manual-only, read-only GitHub Actions workflow, `.github/workflows/private-review-decision-intake.yml`. It downloads a reviewer decision JSONL ledger and its exact original source queue from separately selected private Hugging Face branches, resolves each branch to a commit SHA before download, checks the requested branch/path formats, and runs the existing strict decision validator with exact source-row queue matching. Only the aggregate summary is eligible for a seven-day GitHub artifact; raw decisions, source queues, locators, hashes and source payloads remain runner-local and are removed by an `always()` cleanup step. The workflow does not write to Hugging Face and has not been manually run. The static safety tests are included in the consolidated suite, which passed **357 tests across 27 modules** at [run 49559503745](https://github.com/Bukoooooo/Boku/actions/runs/49559503745). No human decisions have been received or validated.


The intake workflow was further hardened to restrict branch and file paths with strict patterns, suppress Hugging Face progress output, and replace download exceptions with generic messages so private branch/file identifiers are not echoed into public workflow logs. The corrected consolidated suite passed **357 tests in 2.053 seconds** at [run 49559999998](https://github.com/Bukoooooo/Boku/actions/runs/49559999998). A usage guide is available at `docs/PRIVATE_REVIEW_DECISION_INTAKE_GUIDE_2026-12-15.md`. The intake remains manual-only and has not been run against real reviewer submissions.


The intake workflow's embedded downloader is now parsed as Python by its static CI test, in addition to YAML parsing and path/privacy assertions. The consolidated suite passed **358 tests across 27 modules** at [run 49560341666](https://github.com/Bukoooooo/Boku/actions/runs/49560341666), in 2.543 seconds. The workflow remains manual-only and no real decision ledger has been processed.


The decision-intake downloader now also verifies that the Hugging Face repository is still private and that each resolved revision is a full immutable 40-character commit SHA before fetching any file. The expanded suite passed **358 tests in 2.910 seconds** at [run 49560618224](https://github.com/Bukoooooo/Boku/actions/runs/49560618224). The workflow remains read-only and manual-only; no real decision ledger was processed.


## Final full reconciliation refresh (2026-12-15)

The latest integrated full-data reconciliation, [run 49650778759](https://github.com/Bukoooooo/Boku/actions/runs/49650778759), completed successfully with every step passing. Aggregate-only artifact [16936130593](https://github.com/Bukoooooo/Boku/actions/runs/49650778759/artifacts/16936130593) is available until 2026-12-22. This refresh supersedes the earlier reconciliation counts in this handoff where they differ.

- Candidate graph: 4,685,550 input assertions; 18,965 structural/non-edge assertions skipped; 4,666,585 edge assertions; 4,628,037 unique edges; 3,973,513 candidate status; 654,524 review status (2,180 conflict, 652,344 insufficient evidence); zero accepted and zero rejected.
- Independent corroboration: zero edges supported by multiple distinct lineage groups or multiple source datasets. No cross-source exact candidate-edge overlap.
- Edge kinds: 184,213 derivation; 33,454 inflection; 305,625 etymology; 158,477 broad family candidates; 3,946,268 semantic relations.
- Linguabase semantic pass: 3,713,793 semantic relation assertions and 68,033 sense-label assertions; zero schema failures; 32,264 review-queue issues. Semantic relation review-only counts: 645,302 total (33,872 antonym, 223,807 association, 387,623 sense association). Candidate status is not approval.
- Duplicate payloads: 1,482 excess records (1,391 Etymology-DB, 91 UniMorph). Private sample: 86 checksum-verified rows, marked needs_review, zero decisions.
- Endpoint forms: 745 overlaps between 11,220 general-source and 155,998 Etymology-DB non-target endpoint-form hashes. Relation pairs: zero exact typed-pair overlaps, 61 ordered endpoint-pair overlaps and 1,390 unordered overlaps. These are review leads, not approved lexical forms or equivalent relations.
- Cleanup passed; private row streams, review queues, fingerprints and Hugging Face cache were removed before aggregate-only artifact upload.

A second queued reconciliation, [run 49651403215](https://github.com/Bukoooooo/Boku/actions/runs/49651403215), subsequently began and is still running as of the latest check. It is redundant for establishing the successful run above and will be monitored; no cancellation control is available through the connected GitHub actions. No production words or relations were imported, and `main` and the live website remain untouched.

The technical full-data reconciliation milestone is complete. The project is not release-cleared: source-rights and upstream-lineage review, human linguistic/audience decisions, owner allowlist approvals, independent review of a real public draft and explicit production authorization remain outstanding.


## MorphyNet inference provenance clarification (2026-12-16)

The MorphyNet primary paper explicitly documents CogNet-assisted inference of some derivational relations across languages. This is additional to the README's Wiktionary source list and CC BY-SA 3.0 distribution declaration. The inference rule uses cognate evidence for source words, target words and affixes plus a derivation observed in another language. The paper does not identify which individual English TSV rows were inferred or quantify the inferred subset. Do not describe all 225,131 English derivational records as direct Wiktionary extraction, and do not describe all as CogNet-derived. Preserve unresolved lineage for rows lacking evidence-type provenance. CogNet's upstream source/rights chain remains open; MorphyNet remains research-only pending row-level provenance or author clarification and qualified rights review. No records are approved or imported. See `docs/COGNET_UPSTREAM_COMPONENT_RIGHTS_REVIEW_2026-12-14.md`.


## 2026-12-16 supplementary external-candidate checkpoint

Two external candidates have since been audited separately from the eight-source private mirror:
- **BAWF V1:** all five pinned CSV assets were byte/hash verified and aggregate/schema audited in run 49746612277. It remains research-only because upstream component rights and AI-generated morphology quality need qualified review.
- **Lira Phonics:** pinned coverage, count comparison and conservative written-syllable reconstruction completed in run 49747664469. It remains research-only because its heuristic General American syllabification needs linguistic review.

The consolidated integration control suite now includes the BAWF, Lira and external-register regression tests; all 381 tests passed in run 49760870269. See the 2026-12-16 addendum for detailed findings and the human-review registers for open decisions. No data was imported and no production authorization was granted.