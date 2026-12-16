# Boku dataset implementation-readiness audit

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Status: automated release-control foundations implemented and synthetic CI verified. No real source decisions, candidate package, production data, `main`, or deployment was changed.

## Executive finding

The research branch now contains a substantial fail-closed control chain: canonical rights decisions, assertion-to-rights mapping, upstream dependency closure, explicit project-owner allowlisting, a private deterministic candidate-package builder with source notices, a separate package inspector, a baseline public-package privacy scanner, and a separate production-authorization schema/validator. The new controls have synthetic CI coverage.

This does **not** mean the dataset is cleared or release-ready. No real rights or lineage decisions have been entered, no real owner allowlist has been supplied, no real candidate package has been built, and no independent human privacy/legal review has occurred. The current builder creates private candidate packages only; a sanitized public release builder is not implemented. The research branch remains unsuitable for wholesale integration into `main`.

## Existing components verified

| Requirement | Existing component | Audit result |
|---|---|---|
| Typed, provenance-bearing candidate records | `schemas/dataset-assertion.schema.json`, `research/datasets/normalize_dataset_assertions.py` | Present; schema version 1.1.0 |
| Separate human review records | `schemas/human-review-decision.schema.json`, `validate_private_review_decisions.py` | Present; strict locator/hash matching and aggregate-only summary |
| Candidate schema validation | `validate_dataset_assertions.py` | Present; strengthened in this audit to reject embedded accepted/rejected dispositions in candidate JSONL |
| Source export allowlists | `source_export_policy.py` | Present for selected dataset/assertion-kind pairs; this is not a release rights clearance |
| Source licence register | `source_license_register.json`, related validator/tests | Present; source-specific review states remain binding |
| Source snapshot and manifest validation | `validate_source_manifest.py`, `upstream_file_integrity.py` | Present for audited inventory/manifest controls |
| Private review batch integrity | `prepare_private_review_batches.py`, `verify_private_review_batches.py` | Present; private locator/hash records are handled in runner-local workflows |
| Output path collision protection | `safe_output_path.py` | Present for selected research exports |
| Aggregate-only normalization preview | `.github/workflows/dataset-normalization-preview.yml` | Present; uploads only aggregate JSON/Markdown preview |
| Human decision validation workflow | `.github/workflows/private-review-decision-tests.yml` and related tests | Present as test coverage, not an authorization process |
| Exact-scope rights decisions | `schemas/rights-decision.schema.json`, `validate_rights_decisions.py` | Present; synthetic CI passed |
| Assertion decision binding | `schemas/assertion-rights-mapping.schema.json`, `validate_assertion_rights_mappings.py` | Present; requires accepted linguistic, audience and rights decisions |
| Upstream dependency closure | `schemas/lineage-dependency-attestation.schema.json`, `validate_rights_dependency_closure.py` | Present; attestation completeness still needs manifest-derived enforcement |
| Owner allowlist | `schemas/owner-allowlist-decision.schema.json`, `resolve_owner_allowlist.py` | Present; no real owner decisions supplied |
| Private candidate package | `build_private_candidate_package.py` | Present; private-only, no real package built |
| Source notices | `build_source_partition_notices.py` | Present; generated notices remain unreviewed |
| Candidate inspection | `inspect_private_candidate_package.py` | Present; synthetic structural inspection only |
| Public privacy scan | `scan_public_package_privacy.py` | Present; baseline scanner, not a public export builder |
| Production authorization | `production-release-authorization.schema.json`, `validate_production_release_authorization.py` | Present; no authorization record exists |

## Gap found and correction made

The assertion schema allows the `validation.status` values `accepted` and `rejected`. Those values are useful as a broad legacy schema vocabulary, but allowing them inside a candidate assertion stream blurs the required separation between source assertions and independent human decisions.

Updated `research/datasets/validate_dataset_assertions.py` so candidate JSONL validation fails if an otherwise schema-valid assertion embeds either disposition. The validator self-test now checks both cases. Human decisions must instead be represented by the separate, scoped decision records validated against `schemas/human-review-decision.schema.json`.

This correction does not create or imply any positive decision. It only prevents one invalid route to acceptance.

## Remaining implementation gaps

1. **Unlisted upstream lineage:** a machine-readable inventory now captures dependency declarations from the pinned source manifest and source licence register, and the release gate requires every listed item to have a scoped disposition. It cannot discover dependencies omitted from those public registers. Review the source papers, repositories and licence evidence for undeclared or hidden upstream inputs, and extend the inventory when new evidence appears.
2. **Real rights and lineage decisions:** no qualified reviewer has supplied real, exact-scope decisions for each source partition and distribution model. Unresolved historical inputs, especially mixed or poorly attributed lineage, remain holds.
3. **Linguistic and audience review:** no real candidate assertion or relation has been accepted for Boku. Human review must cover spelling, POS, derivation versus inflection, semantic relation quality, age/audience suitability and editorial fit.
4. **Actual owner allowlist:** the resolver exists, but no real project-owner decisions have been supplied. Only explicit assertion-level approvals for one named package can be included.
5. **Notice review and final release:** source-partition notices and a sanitized public export draft builder now exist. Notices remain unreviewed, and the public export is explicitly a draft. Qualified rights review must approve the exact notices and applicable share-alike conditions before any public release.
6. **Independent privacy inspection:** the automated scanner is a baseline detector, not a guarantee. A qualified independent reviewer must inspect the exact public artifact and its checksum. The private candidate package is expected to fail the public privacy scan.
7. **Clean-branch integration:** the research branch is substantially diverged from `main`. Review the full file/workflow inventory and selectively port only approved changes to a clean branch based on the then-current `main`. Do not merge or rebase this branch wholesale.
8. **Actual production authorization:** the authorization schema and validator exist, but no authorization record exists. The exact package and inspection digests, all gate results, four independent approval roles and rollback plan must be supplied before any production action.

## Workflow and privacy observations

- The new CI workflows exercise synthetic fixtures only. Passing tests establish engineering behavior, not rights clearance, linguistic approval, owner approval or production authorization.
- Private mapping and decision ledgers contain sensitive locators, hashes, reviewer references and evidence references. Keep them in private storage; do not upload them as public repository artifacts.
- The private candidate package is written only under `BOKU_PRIVATE_PACKAGE_ROOT`, which must resolve outside the repository. It is not a public artifact.
- The privacy scanner intentionally rejects private candidate packages. Do not bypass it by weakening forbidden-field rules; implement a distinct, reviewed public export transformation.
- The source notice generator preserves source conditions and upstream cautions but marks every notice as requiring qualified rights review.
- Workflow review must be repeated on the clean integration branch. The present research branch contains specialized workflows and is not safe to integrate wholesale.

## Workflow and privacy observations

- The normalization preview workflow has `contents: read`, obtains the private Hugging Face token from Actions secrets, and uploads only aggregate preview JSON/Markdown. Keep record-level JSONL and source-derived review material out of that artifact.
- The private review preflight downloads locator/hash-only materials to runner-local temporary storage, emits aggregate counts, and removes temporary directories in an `always()` cleanup step. This is a research preflight, not a release approval.
- The existence of a GitHub Actions workflow or passing schema test must never be interpreted as rights clearance, linguistic approval, product approval or deployment authorization.
- Workflow review must be repeated on the clean integration branch. The present research branch contains many specialized workflows and is not safe to integrate wholesale.

## Recommended next implementation sequence

1. Complete qualified lineage decisions for every generated requirement across the eight source datasets. The inventory contains 12 actual upstream dependency requirements; each must be resolved to exact upstream scopes or explicitly held, and unresolved items block the candidate gate. The separate 43 source-register review conditions preserve attribution obligations, licence restrictions and lineage/scope cautions for rights/editorial review.
2. Complete qualified rights and lineage review using private, exact-scope decision ledgers.
3. Complete linguistic/editorial and audience review for candidate assertions and relations.
4. Supply explicit project-owner allowlist decisions for a single named package scope.
5. Review and approve source-partition notices, then regenerate the sanitized public export draft and rerun privacy scanning on the exact artifact.
6. Run the public privacy scanner and obtain independent human privacy inspection against the exact artifact digest.
7. Create a clean integration branch from current `main` and selectively port only reviewed, approved engineering changes.
8. Obtain the four-role production authorization record. Do not deploy or publish until this exists.

## Current safety status

- No normalized assertion is newly accepted.
- No source licence is newly cleared.
- No new word or relation is approved for Boku.
- No production dataset or live website is changed.
- No changes are made to `main`.
- This audit is engineering process guidance, not a legal opinion.


## Rights-decision control added (2026-12-15)

Added `schemas/rights-decision.schema.json`, `research/datasets/validate_rights_decisions.py` and synthetic tests in `research/datasets/test_validate_rights_decisions.py`. The schema binds each decision to nine exact scope dimensions: dataset ID, dataset version, source snapshot SHA-256, source partition, transformation ID, output channel, distribution model, commercial-use assumption and jurisdiction. The validator can compare every record against a private required-scope JSON object, rejects duplicate decision IDs and scope mismatches, requires a qualified rights reviewer for `cleared_for_scope`, refuses clearance when distribution or commercial use is undecided/unknown, and requires explicit conditions for conditional decisions. Summaries omit decision contents and scope values.

This is an initial engineering control, not a legal conclusion or source clearance. It does not yet map rights decisions to normalized assertion IDs, resolve upstream lineage dependencies, or grant owner approval. The initial tests were synthetic; the subsequent CI verification update below records the successful canonical-schema test run. Real decisions still require independent review of the schema, evidence and exact scope.


## Rights-decision CI verification update (2026-12-15)

The initial CI run exposed an over-escaped UTC timestamp pattern in the schema. The schema pattern was corrected to use explicit numeric character classes, and the canonical-schema test suite then passed in GitHub Actions. The test suite now loads `schemas/rights-decision.schema.json` directly, avoiding a duplicated test-only schema. Dedicated workflow: `rights-decision-tests.yml`; successful run: https://github.com/Bukoooooo/Boku/actions/runs/49511167147 (commit `de6459c701fcfb8c830776878ba2e4b32367acda`). This verifies the synthetic validator tests only. It is not legal clearance, source approval, owner approval or production authorization.


## Assertion-to-rights mapping control (2026-12-15)

Added `schemas/assertion-rights-mapping.schema.json`, `research/datasets/validate_assertion_rights_mappings.py`, synthetic tests and a dedicated CI workflow. The private mapping binds one assertion ID to one rights-decision ID, exact source-row identity (including source file, locator and row hash), and the complete nine-field rights scope. It also requires SHA-256 references to two separate accepted human decisions: a linguistic/editorial review and an audience review. Both decisions must match the exact source row, use the appropriate reviewer role, and come from distinct pseudonymous reviewers. The validator checks all three decision types against canonical schemas, requires qualified rights clearance, checks exact scope/source identity, rejects duplicate mappings, and emits aggregate-only output. The expanded tests passed at https://github.com/Bukoooooo/Boku/actions/runs/49516195362 (commit `b261c159fcc6e8d7d4e5bc26aba1cfddeada33b4`). Mapping ledgers contain sensitive locators and decision hashes and must remain private. This is an engineering gate, not evidence that any real assertion has been approved.


## Upstream lineage dependency closure control (2026-12-15)

Added `schemas/lineage-dependency-attestation.schema.json`, `research/datasets/validate_rights_dependency_closure.py`, nine synthetic tests and dedicated CI. A cleared rights scope must have an explicit qualified lineage attestation: either a qualified reviewer confirms no upstream dependencies, or every declared dependency is resolved to its own exact-scope rights decision that is also cleared. Unresolved dependencies, missing decisions, mismatched distribution context, unqualified dependency attestations, duplicate/ambiguous records and dependency cycles fail closed. The tool emits aggregate-only output. CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49512239039 (commit `2e2ff8d749221be4ef76e240addb67000d5f98a8`). This control does not automatically infer or certify the completeness of upstream dependencies; the lineage attestation must be grounded in the pinned source manifest and qualified evidence. No actual source clearance is created by the tests.


## Explicit product-owner allowlist control (2026-12-15)

Added `schemas/owner-allowlist-decision.schema.json`, `research/datasets/resolve_owner_allowlist.py`, eight synthetic tests and a dedicated CI workflow. Each owner decision binds one assertion ID to a canonical content SHA-256, a specific candidate package/version and the output/distribution context, and requires the `project_owner` role. The resolver revalidates assertions, assertion-to-rights mappings and upstream rights dependency closure; any global gate error yields zero eligible approvals. Rejected/deferred decisions are not allowlisted. It emits aggregate-only output and explicitly does not create a package or authorize production. CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49512760996 (commit `b5dbb7ff2f6baa2218daae7c851a53ff6c0d3464`). No real owner decisions or allowlist records were created.


## Private deterministic candidate package builder (2026-12-15)

Added `research/datasets/build_private_candidate_package.py` and eight synthetic tests. The builder reruns all assertion, rights mapping, upstream dependency and owner-allowlist gates, requires at least one eligible owner approval, enforces a single package scope, and writes a deterministic package only beneath `BOKU_PRIVATE_PACKAGE_ROOT`, which must resolve outside the repository. It refuses overwrites and path escapes. The package is explicitly private and candidate-only; source notices and independent privacy inspection are marked incomplete, and production authorization is false. CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49513313218 (commit `5fc60b9f87b0922ae37fbf00d83003190d7d9d74`). No real package was built, no Actions artifact was uploaded, and no production data was changed.


## Source-partition notice assembly (2026-12-15)

Added `research/datasets/build_source_partition_notices.py` and eight synthetic tests. It groups owner-approved assertions by exact dataset/version/source file, verifies licence ID and attribution against the pinned source manifest, retrieves source-specific conditions from the licence register, and carries forward upstream dependency notes and cautions. It omits row locators and source-record hashes and explicitly marks every notice as requiring qualified rights review; notice generation is not clearance. The private candidate package builder now embeds notices for approved records and keeps `source_notices_reviewed=false`, `source_notices_complete=false`, and `production_authorized=false`. Notice CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49513680240; package-builder CI including notice integration passed at https://github.com/Bukoooooo/Boku/actions/runs/49513905192 (commit `20194cc340496618d6edac1d7ca9fd7bc80bd132`). No real package was built.


## Public-package privacy scanner (2026-12-15)

Added `research/datasets/scan_public_package_privacy.py` and nine synthetic tests. It scans supported text formats recursively, rejects unsupported file types and symlinks, detects private review/source-row field names, row locators, the private Hugging Face repository name and 64-character digests, and emits aggregate-only findings without paths or matched values. A private candidate package is expected to fail this public scan because it retains private provenance; it must never be copied to a public location. CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49514200898 (commit `8c2efac3fcb09ad72ff3f5aa593c6d9730d52a68`). This is a baseline scanner, not a guarantee against every form of sensitive-data leakage; independent inspection remains required.


## Independent private candidate inspection (2026-12-15)

Added `research/datasets/inspect_private_candidate_package.py` and seven synthetic tests. The inspector separately checks assertion schemas and content digests, duplicate IDs, deterministic record order, rights-scope/source consistency, package distribution context, source-notice coverage, and all candidate-only/unreviewed/not-authorized flags. It emits aggregate-only findings. CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49514454394 (commit `3e1e0f53b2033823532efefe6c68c7f453a5bb48`). This is automated structural inspection, not independent human review, legal clearance, privacy approval or production authorization.


## Explicit production authorization control (2026-12-15)

Added `schemas/production-release-authorization.schema.json` and `research/datasets/validate_production_release_authorization.py`, with seven synthetic tests and CI. An authorization binds the exact package and inspection-report digests, target environment, output/distribution context and rollback plan. It requires four distinct approval roles: project owner, qualified rights reviewer, independent privacy reviewer and technical release reviewer. All nine gates must be true, distribution assumptions must agree, and the target environment must match the output channel. The validator only validates a decision record; it does not deploy or publish. CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49514739088 (commit `1889a507c5939a9937d69c96cefdfaa0d5ccec1b`). No authorization record was created and production remains unauthorized.


## Manifest-derived dependency coverage implemented (2026-12-15)

Added `data/research/lineage_dependency_requirements_2026-12-15.json`, generated from the pinned source manifest and source licence register. It records **12 upstream dependency requirements and 43 source-register rights/lineage review conditions across all eight source datasets**, including ambiguous or unresolved upstream descriptions. The generator's `--check` mode detects stale inventories. Lineage attestations now bind one or more generated requirement IDs, and `validate_lineage_requirement_coverage.py` requires every listed dependency to have a scoped disposition for each cleared rights scope. The dependency closure CLI, owner allowlist resolver and private candidate builder all enforce this coverage gate. Synthetic inventory/coverage CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49517422545; downstream closure CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49517819557, owner CI at https://github.com/Bukoooooo/Boku/actions/runs/49517751542, package CI at https://github.com/Bukoooooo/Boku/actions/runs/49517758037, and inspection CI at https://github.com/Bukoooooo/Boku/actions/runs/49517765172. This proves coverage of declarations in the pinned registers, not discovery of undeclared upstream sources or actual rights clearance. No real attestations were entered.


## Sanitized public export draft builder (2026-12-15)

Added `research/datasets/build_public_export_draft.py` and nine synthetic tests. It requires a structurally inspected private candidate package, constructs a strict field-allowlisted public draft, replaces private assertion/review identifiers with deterministic sequential IDs, preserves attribution/licence conditions/source references, omits source-row locators and hashes, and runs the public privacy scanner before retaining the output. The draft is written only under `BOKU_PUBLIC_DRAFT_ROOT`, outside the repository. It explicitly remains `release_ready=false`, `source_notices_reviewed=false`, `independent_privacy_review_complete=false`, and `production_authorized=false`. CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49518542139 (commit `af5a55680324a4bc3040c008b2be67da5df1237c`). No real public draft was built or published.


The inventory distinguishes upstream dependency requirements from non-dependency review conditions. Only the 12 upstream dependencies are lineage-attestation requirements; the 43 source-register licence/attribution/lineage/scope conditions are retained for rights/editorial review through the source notices. Attribution and share-alike clauses are not treated as upstream datasets.


## Review-condition inventory completeness audit (2026-12-15)

A deeper audit found the earlier keyword filter silently omitted conditions whose wording did not match the filter, and the notice builder used incorrect source-register keys for MorphoSeg-English and Open-English-WordNet. Both mappings and the generator were corrected. The inventory now includes **all 43 source-register conditions**, with **12 upstream dependency requirements** kept separate. Package construction compares the submitted inventory with a fresh generation from the pinned manifest and licence register. The independent package inspector and public draft builder also recompute and compare the canonical inventory, then require exact per-dataset condition-ID coverage in every notice. Synthetic tests cover omitted, forged, duplicate and wrong-dataset condition references. This is still coverage of the pinned register, not proof that publishers disclosed every upstream source or legal obligation.


## Final corrected inventory verification (2026-12-15)

The inventory now captures all **43** source-register conditions across the eight datasets, in addition to **12** upstream dependency requirements. The generator and source notice builder use the corrected MorphoSeg-English and Open-English-WordNet register keys. The private package builder, independent inspector and public draft builder verify the submitted inventory against a fresh generation from the pinned source manifest and licence register; each notice must carry exactly the correct condition IDs for its dataset. The complete suite passed **143 tests in 1.775 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49522547698 (commit `7412e5a2a61c52609cf88a4a956e285697cacc9a`). The audit remains bounded to the pinned registers; source publishers may have undisclosed upstream inputs. No human decisions or release approvals were created.


## Source inventory and notice generator hardening (2026-12-15)

The standalone source-notice generator now independently recomputes and verifies the full manifest/register inventory before producing notices. The inventory generator rejects missing register mappings/entries, malformed source rows and duplicate dataset IDs instead of silently omitting conditions. Mapping tests ensure the source notice builder and inventory generator use the same correct register key for all eight datasets. The condition classifier was refined for lineage-independence and provenance/scope cautions. The full suite passed **149 tests in 1.744 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49523573273 (commit `f7d39c09854f9023d9a67cb6a2d27fb9db5e545e`).


## Source-snapshot identity bound end to end (2026-12-15)

A new helper computes a SHA-256 digest over canonical JSON containing the pinned top-level snapshot descriptor and the exact source-manifest entry for each dataset. The digest is deliberately documented as a manifest-descriptor identity, not a raw file or row hash. Generic, Etymology-DB and all Linguabase assertion/resource normalizers attach it. Assertion mappings and human-review decisions require it; review-batch preparation validates and retains it; rights-scope mapping and independent package inspection require exact equality. The public export sanitizer strips the private digest.

Existing private review queues/batches lacking this field are stale and must be regenerated before any review. The expanded suite passed 259 tests at https://github.com/Bukoooooo/Boku/actions/runs/49526571511. No real approvals or package builds occurred.


Normalizer version and file-pin checks also confirm the runtime source versions match the pinned manifest. The generic normalizer fails closed if an environment override changes its revision. Consolidated CI: 259 tests passed.


## Snapshot binding now covers private notices and review queues (2026-12-15)

Private source notices are keyed by exact snapshot descriptor digest and partition; the independent inspector verifies notice-to-assertion scope. The public export builder uses the private digest to resolve the notice, then removes it from public output. Private review batch preparation and decision validation also compare the digest to the canonical manifest index. Full CI passed 265 tests at https://github.com/Bukoooooo/Boku/actions/runs/49528381787.


## Dataset-version pinning completed across private review and release gates (2026-12-15)

A canonical dataset-version index is now derived from the pinned source manifest: the six datasets normalized against the private repository snapshot use that exact revision; Etymology-DB uses its pinned upstream commit; Open English WordNet uses its pinned release version. The source-version helper rejects malformed source inventories, missing versions and duplicate dataset IDs. Assertion mappings, owner allowlisting, private candidate construction, source notices, independent package inspection, private review queue preparation/validation and relation-review queue flattening now enforce exact manifest-pinned dataset versions as well as the per-source snapshot descriptor digest.

The stricter controls initially exposed stale synthetic fixtures and private review packets that lacked or used incorrect snapshot/version metadata. Fixtures were corrected; the private relation preflight now succeeds using runner-local temporary storage and aggregate-only summaries. No raw private queue or row locator/hash was committed or exported.

Consolidated CI passed **277 tests** at https://github.com/Bukoooooo/Boku/actions/runs/49529923049 (commit `359293a6c71f1edca8ccf482abff5f6468d74128`). Private relation queue preflight passed at https://github.com/Bukoooooo/Boku/actions/runs/49529923088; review batch integrity passed at https://github.com/Bukoooooo/Boku/actions/runs/49529807517; source notice tests passed at https://github.com/Bukoooooo/Boku/actions/runs/49529910552; private review decision validation passed at https://github.com/Bukoooooo/Boku/actions/runs/49529918627. This is synthetic and structural verification against the pinned source manifest, not linguistic approval, legal clearance, or production authorization. No real human decisions, candidate package or public draft have been created.


## Real private review queue preflight passed (2026-12-15)

The private locator/hash-only relation queue was processed entirely in runner-local storage using the manifest-pinned snapshot and dataset versions. The preflight generated 233 bounded batches for 11,378 source-row review records and 4,606 pair-review items, including 2,242 multi-source pair items. Exact queue equality passed, no raw lexical fields were exported, no automatic decisions were made, and temporary files were deleted. Run: https://github.com/Bukoooooo/Boku/actions/runs/49530058881. This verifies queue integrity only; all candidate decisions remain unentered.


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


## POS-specific candidate coverage and private staging cleanup (2026-12-15)

The aggregate normalizer now reports unique non-target endpoint forms by source, assertion kind and canonical Boku part of speech, plus single-token/multiword splits and overlap with the existing vocabulary/family set. Unknown POS is retained as an explicit bucket. Counts are aggregate-only; candidate hashes and row-level review queues remain local and are not included in artifacts. The integrated reconciliation artifact now includes the general, Etymology-DB and Linguabase-semantic aggregate previews, while a final cleanup removes private queues, fingerprints, normalized row streams, local repeated-payload packets and the entire Hugging Face cache before upload. The manual normalization-preview workflow has the same cleanup protection.

The static safety tests and consolidated suite passed **351 tests in 3.180 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49539483308 (commit `7990431d93dfbbc5fac0bce920a81b6a908c563f`). A fresh full-data reconciliation run is currently processing the private sources; no new candidate counts are claimed until its aggregate artifact is complete.


## Candidate preview approval flags and long-run reliability (2026-12-15)

The normalization preview now explicitly sets `candidate_forms_approved=false`, `rights_clearance_confirmed=false`, `human_linguistic_review_complete=false`, `audience_review_complete=false`, `owner_release_approval_complete=false` and `production_authorized=false`. Its Markdown summary repeats that no candidate is approved or authorized for import. The long-running private reconciliation workflow now queues new runs rather than cancelling an in-flight normalization run when documentation or test-only commits arrive. Consolidated CI passed **351 tests in 3.457 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49539917388 (commit `7623b47826a52184308a2818b797a5e2832fa0d5`).


## Latest regression and external-candidate checkpoint (2026-12-16)

The consolidated suite has expanded from the previously recorded 351-test state to 381 tests, including BAWF decoder/remaining-asset tests, Lira candidate-audit tests and external-candidate register tests. All 381 passed in run 49760870269. The private inventory audit passed in run 49748896661; BAWF all-five-asset aggregate audit passed in run 49746612277; Lira candidate audit passed in run 49747664469. BAWF and Lira remain outside the private eight-source manifest and production allowlist. These are automated integrity/structure results only, not source-rights clearance, linguistic approval or production authorization.

## All dataset test modules included in consolidated CI (2026-12-16)

A workflow-to-repository coverage audit found 83 dataset test modules, of which the consolidated workflow previously invoked 31. All 83 are now included. The expanded run initially revealed a missing `PYTHONPATH=research/datasets` setting and an undeclared `requests` dependency; both were corrected. The generated lineage-requirements check and all **670 tests** passed in run [49773533588](https://github.com/Bukoooooo/Boku/actions/runs/49773533588) on commit `b35c2a1e552b107cfa9bbf718920e591765e8f9e`.

The broader suite improves regression coverage only. It does not imply legal clearance, human review completion, owner approval or production readiness.
