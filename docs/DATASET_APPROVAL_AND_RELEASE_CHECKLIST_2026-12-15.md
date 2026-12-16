# Boku dataset approval and release checklist

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Status: operational template only; no source, candidate, feature or release is approved.

## Purpose

This checklist turns the completed automated research handoff into a controlled human approval process. It does not replace the existing human-review execution plan, decision register, private-source protocol or source-specific rights audits. It provides one consistent set of gates and sign-off records so that a positive decision in one area cannot be mistaken for approval in another.

**No production import, merge, deployment, public data export or change to `main` is authorized by this document.**

## Non-negotiable separation of decisions

Track each item through these independent dimensions. Do not collapse them into one status such as "approved":

| Dimension | What the decision means | What it does not mean |
|---|---|---|
| Source integrity | The exact source snapshot, file and record can be traced and validated. | That the record is linguistically correct or redistributable. |
| Linguistic/editorial | A qualified reviewer accepts or rejects a specific analysis for a defined sense/POS and learner use. | That its source may legally be distributed. |
| Rights/distribution | A qualified reviewer has assessed the exact source partition and intended distribution model, and the owner has accepted the resulting conditions. | That every record in that source is linguistically correct or suitable for learners. |
| Audience/content | A resource meets the approved audience, safety, relevance and quotation policy. | That it is a valid derivation, synonym, antonym or etymology. |
| Product ownership | The owner approves the feature's meaning, presentation, scope and user-facing behavior. | Permission to import or deploy. |
| Production authorization | The owner explicitly authorizes one identified, tested package and target. | Permission to expand that authorization to other sources, versions or features. |

A record or feature is eligible for a release package only when every applicable dimension is explicitly resolved. A blank field, missing reviewer, expired evidence, unresolved conflict or ambiguous scope means **blocked**, not approved.

## Gate 0: freeze the proposed scope

Before review begins, create a versioned scope manifest containing:

- proposed feature or data partition;
- source name, exact revision/snapshot and applicable source files;
- pipeline/adapter version and configuration;
- candidate package identifier and content digest, if a package exists;
- intended distribution model: bundled/offline, served online, internal-only or downloadable;
- intended audience and whether the feature is learner-facing;
- explicit exclusions and known dependencies;
- date and owner of the scope proposal.

Do not review an aggregate count as though it were a package. Do not change the source revision or pipeline after review without recording a new scope version and identifying which decisions must be repeated.

## Gate 1: source integrity and provenance

For every proposed record or homogeneous batch, verify:

- exact source revision and file;
- stable row locator and source-record hash in the private review environment;
- adapter and schema version;
- source lineage and known upstream dependencies;
- whether any apparent corroborating source is actually a reformat, mirror, shared upstream source or otherwise non-independent;
- whether the source record is complete enough to interpret.

**Pass condition:** the reviewer can reproduce the record from the pinned private snapshot and follow its provenance.  
**Fail/hold:** missing source row, hash mismatch, unknown revision, incomplete record or unresolved lineage. Keep the item in a private review queue; do not repair it by guessing.

## Gate 2: linguistic and editorial decision

Apply the existing private-source human-review protocol and decision schema. For each item, record one of the permitted dispositions:

- `accepted`
- `rejected`
- `needs_more_evidence`
- `not_applicable`

The rationale must address the relevant evidence, not merely repeat a source label or score. Depending on the relation, check:

- headword identity and spelling variant;
- part of speech and inflectional form;
- sense identity and semantic continuity;
- directionality and derivational mechanism;
- whether the relation is derivation, inflection, segmentation, etymology, semantic association or only broad family membership;
- competing valid analyses and source disagreements;
- whether a relation is appropriate and understandable in the learner-facing context.

Never infer a word family from spelling resemblance alone. Do not turn topic membership, association or etymological proximity into derivation. Preserve valid alternative segmentations and unresolved sense distinctions. MorphyNet and UniMorph derivation exports are not independent corroboration under the documented lineage audit.

**Pass condition:** every selected item has a complete, auditable decision by an appropriately qualified reviewer, with unresolved cases explicitly excluded from the approved subset.  
**Fail/hold:** unresolved sense, POS, endpoint, relation type, direction, competing analysis or insufficient evidence.

## Gate 3: rights and distribution decision

Rights review must be performed for the exact source partition, version, transformation and distribution model. Use the source-specific evidence and open LIC items in the human-review action register. In particular, do not assume:

- a repository's code licence also licenses its data;
- a dataset-level CC0 declaration clears every upstream component;
- a public-domain description removes an upstream notice or database-right question;
- a CC BY-SA source is automatically compatible with every combined database or transformed output;
- a source's commercial-use permission answers attribution, share-alike, database-right or network-distribution questions;
- a missing row-level provenance field can be filled by guessing.

For each source partition, record:

1. exact source and revision reviewed;
2. intended use and distribution model;
3. copyright, database-right and upstream-component questions considered;
4. required notices, attribution, share-alike or other conditions;
5. whether the decision applies to raw records, transformed assertions, a compilation, or only a limited use;
6. reviewer identity/qualification, date and written conclusion;
7. conditions, exclusions and expiry/re-review triggers.

**Pass condition:** a qualified rights reviewer provides a written assessment for the exact scope, and the project owner records acceptance of the conditions.  
**Fail/hold:** any unresolved upstream component, unclear source snapshot, missing permission, uncertain licence scope or unaccepted condition. A legal hold blocks the affected partition even if its linguistic review passes.

This checklist is process guidance, not a legal opinion. It does not clear any currently held source.

## Gate 4: audience and content approval

Apply only to resources intended for learners, including definitions, clues, examples, topic/group resources and semantic relationships. Review for:

- age and audience suitability;
- sensitive, offensive, discriminatory or otherwise inappropriate material;
- quotation length and copyright exposure;
- accuracy, clarity, relevance and reading level;
- duplicates, outliers and misleading group labels;
- whether model-generated or model-estimated ratings are being mistaken for human review;
- whether the content is useful in Boku's learning context.

**Pass condition:** an approved, versioned content policy exists and a qualified editor/audience reviewer has approved the specific resource class and reviewed batch.  
**Fail/hold:** no policy, unreviewed raw clue text, unclear audience suitability or unsupported quality scores. Keep the resource hidden from learners.

## Gate 5: product-owner approval

The owner must approve the exact learner-facing contract before implementation. At minimum, record:

- which relation/resource types are included and excluded;
- labels and definitions shown to learners;
- directionality and POS/sense behavior;
- how uncertainty and provenance are represented;
- whether alternatives are shown or withheld;
- navigation and interaction behavior;
- whether the feature is enabled by default or opt-in;
- accessibility and mobile behavior expectations.

**Pass condition:** a dated owner decision references the versioned feature specification.  
**Fail/hold:** ambiguous terminology, unapproved taxonomy, unclear treatment of uncertainty or no owner decision.

## Gate 6: candidate package and verification

Only after Gates 0-5 pass for the proposed scope:

- build a versioned candidate package from the exact approved records;
- keep source/licence partitions distinct in the manifest;
- include provenance and required notices;
- exclude rejected, unresolved and out-of-scope records;
- validate schema, referential integrity, counts and package digest;
- run regression tests against the current Boku vocabulary and WordCard behavior;
- verify that no raw private source payloads, review locators or sensitive hashes enter public artifacts;
- produce a concise diff and a reproducible build report.

A successful build or green test suite is evidence of technical integrity only. It does not upgrade linguistic, rights, audience or product statuses.

## Gate 7: explicit production authorization

Production authorization must identify all of the following:

- exact candidate package version and digest;
- exact source partitions and feature scope;
- target branch/environment;
- whether authorization covers import, merge, deployment or each separately;
- test results and known limitations;
- required notices and distribution conditions;
- owner identity and dated explicit approval.

No authorization may be inferred from a request to "keep working", a successful CI run, a review packet, or approval of a different package. If the package, source revision, distribution model or target changes materially, obtain renewed authorization.

## Reusable decision record

Copy this block into a private decision record for each decision. Do not place raw source rows, lexical payloads or private locators in public repository documentation.

```yaml
decision_id:
scope_manifest_version:
candidate_package_id:
decision_dimension: source_integrity | linguistic_editorial | rights_distribution | audience_content | product_owner | production_authorization
source_name:
source_revision:
source_files: []
pipeline_version:
distribution_model:
reviewer_role:
reviewer_qualification:
reviewer:
decision: pending | pass | fail | needs_more_evidence | not_applicable
conditions: []
excluded_scope: []
evidence_references: []
rationale:
decision_date_utc:
re_review_trigger:
```

For record-level linguistic decisions, continue to use `schemas/human-review-decision.schema.json` and the private validator. This higher-level record is not a replacement for that schema.

## Current project application

At the 2026-12-15 handoff:

- automated research gates: 10/10 passed;
- integrated reconciliation: completed, with zero accepted or rejected graph edges;
- all candidate and review-only states remain research states;
- source-specific rights and distribution decisions remain open;
- learner-facing content policy and relation taxonomy remain unapproved;
- no production package is approved or built;
- no merge, deployment, production import or `main` change is authorized.

The 71,493 Linguabase core-tier new forms remain candidate forms, not approved dictionary additions. Aggregate edge counts and endpoint hashes are not lexical approval evidence.

## Completion rule

A milestone is complete only when its scope, evidence, reviewer, decision, conditions and downstream effect are recorded. If any required human reviewer or owner decision is unavailable, stop at that gate and report the exact blocker. Continue only with independent, non-blocked preparation work; do not manufacture an approval to keep the pipeline moving.


## Automated production authorization record

The separate `schemas/production-release-authorization.schema.json` and `research/datasets/validate_production_release_authorization.py` enforce an explicit, package-digest-bound production decision. An authorized record requires all nine gate results, matching target/output channel and distribution assumptions, and four distinct approvals: project owner, qualified rights reviewer, independent privacy reviewer and technical release reviewer. Synthetic CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49514739088. This validator does not deploy or publish; no real authorization record exists. All production actions remain blocked until a complete human authorization is supplied.


## Automated assertion decision binding added (2026-12-15)

The implementation now requires every assertion selected for a candidate package to map to: (1) an accepted linguistic/editorial decision by a linguistic or editorial reviewer; (2) a separate accepted audience decision by an audience reviewer; and (3) a cleared exact-scope rights decision by a qualified rights reviewer. Both human decisions must match the exact source dataset/version/file/locator/hash, and the linguistic and audience reviewer references must be distinct. The product owner must then separately allowlist the exact assertion revision for one named package. These automated checks do not replace the human decisions themselves. No real approvals have been entered.


The private human-review validator's duplicate identity now includes reviewer role, so a linguistic decision and an audience decision can coexist for one exact source row without being misclassified as duplicates. Duplicate decisions within the same role and policy scope remain rejected. CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49516538897, alongside the mapping suite at https://github.com/Bukoooooo/Boku/actions/runs/49516537869.


## Manifest-derived dependency coverage added

A generated inventory now captures 12 upstream dependency requirements plus 43 source-register rights/lineage review conditions across the eight source datasets from the pinned source manifest and source licence register. Every cleared rights scope must have a scoped attestation for every requirement. Missing or unresolved requirements block owner allowlisting and private package construction. The inventory and coverage validator are CI-tested. This covers declared register entries only; reviewers must still investigate upstream sources that the registers may omit. The 55 inventory entries (12 upstream dependencies plus 43 source-register conditions) are review aids, not rights clearances.


## Sanitized public export draft builder implemented

The separate public export draft builder now creates an allowlisted, deterministic draft from an inspected private candidate package, preserves attribution/licence conditions/public source references, removes private source locators/hashes and decision identifiers, and runs the automated privacy scanner before retaining the draft. The output is still explicitly non-publishable until source notices are reviewed, independent privacy inspection is complete and a production authorization record is supplied. Synthetic CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49518542139. No real public draft was generated.


The inventory completeness audit corrected a keyword-filter omission and two source-register key mismatches. The generator now includes every one of the 43 source-register conditions; MorphoSeg-English and Open-English-WordNet notices now resolve to their correct register entries. Package creation and independent inspection compare against a freshly generated inventory and reject missing, forged or misassigned condition IDs. This strengthens completeness against the pinned registers only; reviewers must still investigate undisclosed upstream inputs.


## Source inventory fail-closed verification

Notice generation now verifies the full source-register condition inventory before creating notices. The generator fails closed on unknown/duplicate source IDs and missing licence-register mappings or entries. All eight source dataset mappings are tested. The consolidated synthetic suite passed 149 tests: https://github.com/Bukoooooo/Boku/actions/runs/49523573273. The inventory remains 12 upstream dependencies plus 43 review conditions; none are clearances.


## Exact source-snapshot binding

The rights decision's `source_snapshot_sha256` must equal the assertion's manifest-descriptor digest. That digest covers the pinned top-level snapshot descriptor and exact source entry in the manifest; it is not a raw file/row hash. Human decisions and private review batches use the same identity. Any pre-existing queue without the field must be regenerated. The public export sanitizer omits this private digest. The 257-test consolidated suite passed at https://github.com/Bukoooooo/Boku/actions/runs/49526131041.


## Snapshot-bound notices and review queues

Private source notices are now bound to the same manifest snapshot descriptor digest as the assertion and rights decision. The inspector verifies notice-to-assertion agreement; the public export builder strips the digest from public notices. Private review queues and decisions must match the pinned manifest digest. Full CI: 265 tests passed at https://github.com/Bukoooooo/Boku/actions/runs/49528381787.


## External-candidate guardrail update (2026-12-16)

BAWF V1 and Lira Phonics are tracked in a separate, schema-validated external-candidate register, not the private eight-source manifest. Their pinned aggregate audits passed (BAWF run 49746612277; Lira run 49747664469), and the consolidated 381-test control suite passed in run 49760870269. Neither candidate is approved for package construction, public export or production import. BAWF still requires qualified review of MorphoLex and other component rights plus linguistic validation of AI-generated feature classes; Lira still requires rights-notice and syllable-quality review. Any later adoption requires explicit owner selection, row-level review batches, rights decisions and the existing release authorization process.