# Boku dataset implementation-readiness audit

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Status: static repository audit plus one fail-closed validator improvement. No release builder, production data, `main`, or deployment was changed.

## Executive finding

The research branch already contains substantial foundations for a controlled pipeline: a versioned assertion schema, private human-decision schema, source-license register, source-manifest validation, private batch verification, output-path protection, source-specific export policy, and aggregate-only research workflows.

It does **not** yet contain a complete release builder, rights-decision ledger with distribution-scope enforcement, owner allowlist resolver, package inspector, or production authorization/deployment gate. The branch is not ready to produce a release candidate from real source data.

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

## Gap found and correction made

The assertion schema allows the `validation.status` values `accepted` and `rejected`. Those values are useful as a broad legacy schema vocabulary, but allowing them inside a candidate assertion stream blurs the required separation between source assertions and independent human decisions.

Updated `research/datasets/validate_dataset_assertions.py` so candidate JSONL validation fails if an otherwise schema-valid assertion embeds either disposition. The validator self-test now checks both cases. Human decisions must instead be represented by the separate, scoped decision records validated against `schemas/human-review-decision.schema.json`.

This correction does not create or imply any positive decision. It only prevents one invalid route to acceptance.

## Remaining implementation gaps

1. **Canonical decision model:** current human review decisions bind to a source row, but the release design also requires decisions to bind to exact normalized assertion IDs or immutable group membership snapshots. A mapping layer is still needed.
2. **Rights decision records:** the source register and rights audits document source-level conditions, but a machine-enforced decision record is still needed for exact source revision, transformation, output type, distribution model, commercial-use assumption, jurisdiction, conditions and reviewer evidence.
3. **Owner allowlist:** no verified release resolver currently requires every included assertion to have all applicable positive decisions and explicit owner selection.
4. **Deterministic release builder:** current normalizers and graph builders are research tools, not a release package builder. There is no verified byte-for-byte release build contract.
5. **Partition-level notice generation:** source attribution exists in research metadata, but a complete release-specific notice assembler with upstream obligations and fail-closed validation remains to be built.
6. **Public artifact privacy scanner:** existing export policies and workflow discipline are useful but do not replace a package-wide scan for raw payloads, locators, hashes, secrets, reviewer identifiers and prohibited source partitions.
7. **Independent package inspection:** no release-candidate inspection report currently binds a reviewer to exact artifact checksums.
8. **Production authorization:** no release authorization record or protected production workflow should be added until the preceding gates and owner decisions exist.
9. **Branch integration:** the current research branch is substantially diverged from `main`; selectively port approved code to a clean branch based on then-current `main`. Do not merge or rebase the research branch wholesale.

## Workflow and privacy observations

- The normalization preview workflow has `contents: read`, obtains the private Hugging Face token from Actions secrets, and uploads only aggregate preview JSON/Markdown. Keep record-level JSONL and source-derived review material out of that artifact.
- The private review preflight downloads locator/hash-only materials to runner-local temporary storage, emits aggregate counts, and removes temporary directories in an `always()` cleanup step. This is a research preflight, not a release approval.
- The existence of a GitHub Actions workflow or passing schema test must never be interpreted as rights clearance, linguistic approval, product approval or deployment authorization.
- Workflow review must be repeated on the clean integration branch. The present research branch contains many specialized workflows and is not safe to integrate wholesale.

## Recommended next implementation sequence

1. Add a dedicated rights-decision schema and validator with exact scope matching.
2. Add a normalized-assertion decision mapping that requires immutable assertion IDs and exact source snapshot/adapter versions.
3. Build a read-only allowlist resolver that fails closed and has no default approvals.
4. Add synthetic-only deterministic package builder tests.
5. Add source-partition notice generation and package-wide privacy scans.
6. Add negative fixtures for every gate, including scope mismatch, stale decisions, hidden upstream lineage, missing notices and artifact tampering.
7. Run only against synthetic fixtures until the owner/reviewers explicitly clear real records and source partitions.
8. Perform a clean-branch integration review and require separate explicit production approvals.

## Current safety status

- No normalized assertion is newly accepted.
- No source licence is newly cleared.
- No new word or relation is approved for Boku.
- No production dataset or live website is changed.
- No changes are made to `main`.
- This audit is engineering process guidance, not a legal opinion.


## Rights-decision control added (2026-12-15)

Added `schemas/rights-decision.schema.json`, `research/datasets/validate_rights_decisions.py` and synthetic tests in `research/datasets/test_validate_rights_decisions.py`. The schema binds each decision to nine exact scope dimensions: dataset ID, dataset version, source snapshot SHA-256, source partition, transformation ID, output channel, distribution model, commercial-use assumption and jurisdiction. The validator can compare every record against a private required-scope JSON object, rejects duplicate decision IDs and scope mismatches, requires a qualified rights reviewer for `cleared_for_scope`, refuses clearance when distribution or commercial use is undecided/unknown, and requires explicit conditions for conditional decisions. Summaries omit decision contents and scope values.

This is an initial engineering control, not a legal conclusion or source clearance. It does not yet map rights decisions to normalized assertion IDs, resolve upstream lineage dependencies, or grant owner approval. The tests are synthetic and have been committed but not executed in a runtime in this audit. Before use with real decisions, add CI coverage and independent review of the schema and validator.


## Rights-decision CI verification update (2026-12-15)

The initial CI run exposed an over-escaped UTC timestamp pattern in the schema. The schema pattern was corrected to use explicit numeric character classes, and the canonical-schema test suite then passed in GitHub Actions. The test suite now loads `schemas/rights-decision.schema.json` directly, avoiding a duplicated test-only schema. Dedicated workflow: `rights-decision-tests.yml`; successful run: https://github.com/Bukoooooo/Boku/actions/runs/49511167147 (commit `de6459c701fcfb8c830776878ba2e4b32367acda`). This verifies the synthetic validator tests only. It is not legal clearance, source approval, owner approval or production authorization.


## Assertion-to-rights mapping control (2026-12-15)

Added `schemas/assertion-rights-mapping.schema.json`, `research/datasets/validate_assertion_rights_mappings.py`, synthetic tests and a dedicated CI workflow. The private mapping binds one assertion ID to one rights-decision ID, exact source-row identity (including source file, locator and row hash), and the complete nine-field rights scope. The validator independently schema-checks assertions and rights decisions, requires a cleared decision from a qualified rights reviewer, checks exact scope equality and source identity, rejects duplicate/multiple mappings, and prints aggregate-only output. CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49511627309 (commit `274b81862458c00d470973a4a5b2130f445af37b`). Mapping ledgers contain sensitive locators and hashes and must remain private. This is a gate implementation, not evidence that any real assertion has a mapping or that any source is cleared. Upstream-lineage dependency enforcement, owner allowlisting and release packaging remain outstanding.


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
