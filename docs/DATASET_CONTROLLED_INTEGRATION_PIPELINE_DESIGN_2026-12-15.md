# Boku controlled dataset integration and release pipeline design

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Status: design specification only. No release builder, production data or deployment was changed by this document.

## 1. Objective and boundary

Define a repeatable path from private research candidates to a versioned, reviewed, distributable Boku data package without allowing research status to be mistaken for approval.

The pipeline must preserve four independent decisions:

1. **Linguistic/editorial:** is this exact word, sense, segmentation or relation correct and suitable for the intended learner audience?
2. **Rights/provenance:** may this exact source-derived output be used and distributed under the selected model, with required notices and conditions?
3. **Product:** does the owner want this exact content and behavior in Boku?
4. **Release authorization:** has the owner explicitly authorized this exact package for production?

Passing one gate never implies another. The pipeline is not allowed to convert candidate, review-only, inferred, or missing evidence into accepted content.

This design does not authorize a release, public export, merge, deployment or production import.

## 2. Recommended architecture

Use a one-way, staged flow with separate storage and permissions:

```text
Private source snapshots
        |
        v
Inventory + checksum verification
        |
        v
Source-specific adapters (research only)
        |
        v
Normalized candidate assertions
        |
        +------> private evidence / review queues
        |
        v
Human linguistic + audience decisions
        |
        v
Rights partition decisions
        |
        v
Owner product-scope approval
        |
        v
Versioned allowlist (exact IDs + source revisions)
        |
        v
Deterministic package builder
        |
        v
Privacy / provenance / licence / content / schema gates
        |
        v
Quarantined release candidate (private)
        |
        v
Independent package inspection + owner authorization
        |
        v
Separate production PR and deployment approval
```

The research branch remains the place for adapters, reports and candidate workflows. Release packaging should eventually run from a **new clean branch based on the then-current `main`**, not by merging the current research branch wholesale. The current research branch is known to have substantial divergence from `main`; follow `DATASET_BRANCH_INTEGRATION_SAFETY_NOTE_2026-12-15.md`.

## 3. Data layers and permitted transitions

| Layer | Contents | Access / distribution | Permitted status |
|---|---|---|---|
| S0: immutable source snapshot | Original files, licences, source metadata, exact revisions and checksums | Private controlled storage only, subject to source terms | Source records only |
| S1: normalized assertions | Parsed words, senses, relations, segmentations, roots and affixes with full provenance | Private research | Candidate, review-only, conflict or insufficient-evidence |
| S2: human decisions | Per-assertion or explicitly scoped group dispositions, evidence and reviewer references | Private review system | Accepted / rejected / needs-more-evidence / not-applicable, each scoped |
| S3: rights partitions | Exact source/transform/output partitions with written rights disposition and conditions | Private until release-specific review | Cleared-for-scope / conditional / held / insufficient-evidence |
| S4: product allowlist | Exact reviewed records and feature scope selected by owner | Private, version-controlled | Owner-approved for package candidate only |
| S5: release candidate | Built data files, notices, manifests, tests and reproducibility metadata | Quarantined private artifact | Candidate package, not production |
| S6: production release | Exact approved package imported through a separate reviewed PR | Public only after explicit authorization | Released version |

No layer may overwrite its predecessor. Corrections create a new version with a traceable supersession record. Keep rejected and superseded assertions in the private audit trail; never silently delete them.

## 4. Canonical assertion envelope

Every normalized assertion must carry a stable identity and provenance envelope, independent of the content type.

Required fields:

- `assertion_id`: stable opaque identifier generated from a documented identity contract; do not use a bare word string as the identifier.
- `assertion_type`: one of the explicitly enumerated types, such as `lexical_entry`, `derivation`, `inflection`, `segmentation`, `etymology`, `semantic_relation`, `family_candidate`, `root`, `prefix`, `suffix`, or `definition`.
- `subject` and, where applicable, `object`: normalized endpoints with language and part-of-speech/sense scope where known.
- `source_id`, `source_revision`, `source_file_id`: exact source lineage.
- `source_record_locator`: private locator only; never copied into public output.
- `source_record_digest`: private integrity digest only; do not publish as a substitute for anonymization.
- `licence_id`, `attribution_id`, `lineage_group`: source obligations and dependency group.
- `adapter_id`, `adapter_version`, `normalizer_version`: transformation provenance.
- `evidence_refs`: references to private evidence/review records, not raw payloads.
- `research_status`: controlled enum; default to `candidate` or `review_only`, never `accepted`.
- `created_from_snapshot`: immutable snapshot ID.

Content-specific fields must be validated by assertion type. Do not force derivations, inflections, etymologies, semantic relations and family candidates into one generic undifferentiated relation label.

## 5. Decision records and scope binding

Human decisions must refer to exact assertion IDs or an explicitly bounded group with a reproducible membership query and snapshot. A reviewer decision must not silently apply to future records that happen to look similar.

Each decision record should include:

- decision ID and schema version;
- exact assertion IDs, or exact source revision plus query and resulting membership digest;
- disposition: `accepted`, `rejected`, `needs_more_evidence`, or `not_applicable`;
- decision domain: linguistic, audience, rights, product, or release;
- reviewer reference (pseudonymous ID, not personal name/email in the dataset);
- date and evidence references;
- rationale and any conditions;
- supersedes / superseded-by links where applicable.

A rights decision must also bind to the exact source revision, transformation version, output type, distribution model, commercial-use assumption and jurisdictional scope. A decision for bundled offline data must not automatically authorize hosted, downloadable or commercial distribution.

## 6. Rights partitioning and attribution

Build outputs by source/licence partition, not by a single project-wide data licence.

The package builder must refuse to combine records into a public partition if:

- a required source rights state is held or unknown;
- the record has an unresolved upstream lineage dependency;
- a required attribution or notice is missing;
- a source-specific share-alike or other condition has not been represented;
- the selected distribution model differs from the model covered by the rights decision.

At minimum, preserve independent partitions for CC0, CC BY 3.0, CC BY 4.0, CC BY-SA 3.0, OSL 1.1 and any MIT-referenced legacy data, while still checking upstream rights inside each partition. A declared dataset licence is not a guarantee that every upstream component is covered.

Special technical holds remain:
- CatVar lexical assertions and fingerprints excluded from public outputs.
- CogNet-influenced MorphyNet / UniMorph derivation lineage and dependent Fixie output held until the possible CC BY-NC-SA 4.0 scope is resolved.
- Linguabase family candidates held from public/commercial release until table-level upstream source scope is established.
- Simple English Dictionary data held pending Dropbox/WordNet chain confirmation.
- Any other source partition with unresolved source or notice conditions remains excluded.

Generate a source-specific attribution bundle containing source name, creator/contributor, exact version/revision, licence name and URI, required notice text, modification statement and upstream dependency notes. Do not infer a licence from a repository's code licence.

## 7. Product allowlist and release manifest

The owner-approved allowlist is the only input that may determine which accepted assertions enter a release candidate. It must be explicit and versioned.

Suggested release manifest fields:

- `release_id`, `schema_version`, `created_at`;
- `target_app_commit` and `target_base_branch`;
- `distribution_model`, `commercial_use`, `jurisdictions`;
- `source_snapshot_ids` and exact source revisions;
- `adapter_versions`, `normalizer_version`, `builder_version`;
- `included_assertion_ids_digest` and count by assertion type/source/licence partition;
- `decision_set_ids` and reviewer-decision snapshot;
- `rights_decision_ids` and exact scopes;
- `product_approval_id`;
- `notice_bundle_files` and checksums;
- `output_files`, byte sizes, checksums and schema versions;
- `excluded_partition_counts` and machine-readable exclusion reasons;
- `reproducibility` metadata and build environment lock;
- `release_authorization` record, which must be absent until explicit authorization.

The public manifest must not contain raw source payloads, private locators, record hashes that could act as identifiers, reviewer identities, private Hugging Face URLs/tokens, or confidential review notes. Public aggregate counts are allowed only after a privacy review confirms they cannot expose source records or sensitive membership.

## 8. Deterministic build requirements

For a fixed set of immutable source snapshots, adapter versions, human decision records, rights decisions and allowlist, the builder must produce byte-identical output.

Requirements:

1. Pin all source revisions, adapter commits, dependencies and schemas.
2. Normalize Unicode and case only under documented field-specific rules; preserve original forms separately where permitted.
3. Sort records deterministically using stable IDs and explicit tie-breakers.
4. Use explicit, versioned serialization and newline conventions.
5. Never use current timestamps, random IDs or environment-dependent paths inside deterministic data files.
6. Record input and output checksums privately; public checksums only for released package files.
7. Fail closed if a referenced source, decision, licence, notice or schema cannot be loaded.
8. Ensure reruns do not change output unless a pinned input or builder version changes.

## 9. Mandatory release-candidate gates

A release candidate cannot be produced unless all gates pass:

| Gate | Required checks | Fail-closed condition |
|---|---|---|
| G0 Snapshot | Source revisions and file checksums match approved inventory | Missing or changed source |
| G1 Provenance | Every assertion has complete source and lineage fields | Missing source, revision, licence or lineage |
| G2 Decision | Every included assertion has applicable positive human decisions | Candidate, review-only, rejected, ambiguous or missing decision |
| G3 Rights | Exact partition has a written rights decision for this distribution scope | Held, conditional-but-unmet, unknown or scope mismatch |
| G4 Audience | Content policy and learner suitability approved | Pending, prohibited or unclear content |
| G5 Product | Owner allowlist and feature scope are explicit | No owner approval |
| G6 Package | Schema, notices, privacy, deterministic-build and count reconciliation pass | Any validation error or unexplained count |
| G7 Inspection | Independent review of exact candidate artifact and manifest | Artifact not inspected or manifest mismatch |
| G8 Authorization | Explicit approval references exact release ID and checksums | No release authorization |

Passing G0-G7 creates only a quarantined candidate. G8 is a separate owner action. Deployment requires its own explicit production approval.

## 10. Validation and adversarial test matrix

Tests must include both positive fixtures and deliberate negative cases.

### Provenance and identity
- Remove a source ID, revision, licence, lineage group or adapter version; build must fail.
- Change a pinned revision or file checksum; build must fail.
- Duplicate assertion IDs with different content; build must fail.
- Same endpoints but different relation types; they must remain distinct.
- Reverse endpoints for a directional relation; it must not be silently treated as equivalent.
- Similar spellings without source-supported derivation; no family relation may be generated.

### Human decisions
- No decision, pending decision, rejected decision, or needs-more-evidence decision; record must be excluded.
- Decision references a different snapshot, query membership or transform version; build must fail.
- Group decision scope changes after review; build must fail until reviewed again.
- Superseded decision is used without its replacement; build must fail.

### Rights
- Unknown licence, missing upstream component or held partition; public build must fail.
- CC BY-SA, OSL or non-commercial restrictions are missing from a partition manifest; build must fail.
- Rights decision covers internal research but package is configured as public/commercial; build must fail.
- Missing source notice, change notice or licence URI; build must fail.
- CatVar fingerprint/record appears in public candidate output; build must fail.
- CogNet-influenced lineage appears in unrestricted output without a scoped clearance; build must fail.

### Privacy and security
- Raw lexical payload, private locator, private source digest, token, secret or reviewer email appears in public artifact; build must fail.
- CI logs print raw private records or credentials; test must fail.
- Artifact is uploaded to a public workflow artifact store; workflow policy must fail.
- Private source files are copied into the public repository; repository scan must fail.

### Reproducibility and package integrity
- Same pinned inputs produce different output; build must fail.
- Output count differs from allowlist count without a documented, tested exclusion; build must fail.
- Tampered package checksum or manifest; inspection must fail.
- Release authorization references a different release ID or checksum; deployment must fail.

## 11. CI and artifact handling

- Research workflows may produce aggregate-only reports on public GitHub Actions only after privacy review.
- Raw datasets, private review packets, row locators and record-level decisions stay in the private controlled environment, subject to source terms.
- A release candidate should be stored in a private, access-controlled artifact location with retention limits. Do not upload it to a public GitHub Actions artifact.
- Public CI should validate only public-safe fixtures, schemas, source notice text and aggregate outputs.
- Secret values must never be echoed, serialized into manifests, or included in error messages.
- Workflow permissions should be least-privilege and read-only by default. Production write/deploy permissions must live in a separate workflow with explicit environment protection and manual approval.
- Do not let a push to the research branch trigger deployment or mutate production data.
- Separate workflow identities and environments for research, candidate packaging and production release.

## 12. Rollback, correction and versioning

Every production package must have a release ID and exact checksums. Maintain a prior known-good package and a documented rollback procedure.

When an issue is found:
1. freeze further distribution of the affected release where possible;
2. identify exact affected source partitions and release IDs;
3. prepare a corrected package with a new release ID;
4. preserve a private audit trail of the prior package and correction rationale;
5. rerun all gates and obtain new explicit authorization;
6. publish a correction notice if required by the applicable source licence or user-facing policy.

Never mutate an already released package in place. A rollback is a new controlled release action, not a history rewrite.

## 13. Current project-specific status

As of 2026-12-15:

- The integrated graph contains 4,628,037 unique exact edges, with 3,973,513 candidate and 654,524 review-only; zero accepted or rejected.
- There is no accepted normalized graph edge ready for production import.
- The current target vocabulary baseline is 10,927 unique words in `vocabulary.json`, 254 unique family words in `word-families.json`, and 10,993 in their union. These are baseline counts, not approved additions.
- Linguabase core-tier 71,493 non-target forms remain candidate endpoints, not safe-to-add words.
- The private review packet for repeated payloads contains 86 rows across 40 groups; all remain `needs_review`.
- The current research branch is substantially diverged from `main`; do not merge/rebase it wholesale. Create a clean integration branch from the then-current main only after the owner and reviewers make the relevant decisions.
- The approval checklist, human review plan, action register, rights-review intake brief and branch safety note remain authoritative companion documents.

## 14. Implementation order after the decision gates

The recommended implementation sequence is:

1. Freeze and validate the canonical assertion envelope and decision schemas.
2. Implement a read-only candidate-to-allowlist resolver; no default approvals.
3. Implement rights partition evaluation using exact scoped decisions.
4. Implement deterministic package generation with no access to production credentials.
5. Implement public artifact privacy scanning and source-notice generation.
6. Add negative tests for every fail-closed rule above.
7. Run the builder only against synthetic fixtures and explicitly cleared test records.
8. Have an independent reviewer inspect the candidate artifact.
9. Create a clean production integration branch from current `main` and selectively port only approved code/docs.
10. Obtain separate owner approvals for merge, production data import and deployment.

Until these prerequisites are satisfied, keep the research branch in its current research-only state.


## Implementation status update (2026-12-15)

The designed control chain has now been implemented as research-branch tooling and synthetic CI: exact-scope rights decisions; assertion mapping to separate accepted linguistic, audience and rights decisions; manifest-derived dependency requirements and scoped lineage coverage; project-owner allowlisting; private candidate packaging with source notices; package structural inspection; public privacy scanning; sanitized public export drafts; and explicit production authorization validation. The public export builder creates only a non-publishable draft. It does not constitute a release process or authorization.

**Automated control implementation: 11/11 planned components complete.** Remaining work is not another generic pipeline step: qualified reviewers must make real source/lineage, linguistic, audience and rights decisions; the project owner must approve exact assertion revisions; source notices must be reviewed; an independent privacy reviewer must inspect the exact sanitized artifact; and a clean integration branch must be prepared from the current `main`. No real decisions or package have been supplied, and no production action is authorized.

The implementation details and successful CI links are maintained in `DATASET_IMPLEMENTATION_READINESS_AUDIT_2026-12-15.md`, `DATASET_RESEARCH_HANDOFF_2026-12-15.md` and `DATASET_INTEGRATION_PROGRESS_2026-12-12.md`.
