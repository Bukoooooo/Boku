# Boku research closeout and immediate handoff

**Date:** 2026-12-20  
**Branch:** `research/dataset-integration-2026-12-12`  
**Purpose:** Close the current research phase and hand the verified work to Development without extending the investigation.

## Executive decision

The research phase is **closed for the current eight-dataset integration scope**. The existing repository already contains the source inventory, source-specific audits, normalization and reconciliation contracts, aggregate graph results, lineage and licensing reviews, quality queues, automated release controls, and implementation handoff documents. Repeating these investigations or expanding the source list is not required to begin Development.

This is a **research handoff**, not approval to import every candidate or publish third-party data. All source rows remain subject to their documented rights, linguistic, editorial, privacy, and owner decisions. Do not describe automated research-gate completion as legal clearance or production approval.

## What is complete and ready to use

The existing research branch records:

1. **Eight-source inventory and structural inspection.** The pinned private snapshot is `7251b0194967b607fb8126efce2d09b7c068e7ca`. The inventory covered eight collections, 190 files, approximately 5.63 GiB. Source-specific schemas, file types, counts, metadata, licences, attribution and lineage were documented.
2. **Source-specific audits.** Open English WordNet, OpenGloss, MorphyNet/UniMorph, MorphoSeg/Fixie, Linguabase, Etymology-DB and supplemental sources have dedicated audits or explicit exclusions. Shared upstream lineage is recorded so derivative exports are not misrepresented as independent corroboration.
3. **Typed data model and normalization.** Derivation, inflection, segmentation, morpheme entries, definitions, etymology, semantic relations, sense labels, POS assertions and broad family candidates remain separate assertion types with source locators, hashes, direction, POS, licensing, attribution and lineage.
4. **Deterministic reconciliation and graph accounting.** Exact graph identity, duplicate-payload classification, endpoint-form hashes, ordered/unordered relation comparisons and shared-lineage accounting are implemented. Candidate evidence is distinguished from accepted relationships.
5. **Review and release controls.** Review queues, decision registers, aggregate-only validation, source manifests, provenance checks and privacy safeguards are documented and tested. The historical final-gate audit records 10/10 automated research gates passed; that means the process and evidence accounting are in place, not that human approvals are complete.
6. **Historical dictionary investigation.** Webster source extraction was tested and the Light case was investigated as a worked example. The extraction method is not yet validated as a reliable unattended whole-dictionary importer. Light itself is already handled separately by the user and is not a remaining blocker for the general dataset handoff.

## Quantified findings already established

- Private dataset inventory: 8 collections, 190 files, approximately 5.63 GiB.
- Integrated graph snapshot documented in the final-gate audit: 4,628,037 unique edges, comprising 3,973,513 candidate and 654,524 review-only edges; zero accepted and zero rejected.
- Open English WordNet 2025: 135,969 words, 107,519 synsets and 355,064 relations, CC BY 4.0, with required attribution.
- MorphyNet: approximately 225,131 unique normalized derivation pairs, CC BY-SA 3.0. UniMorph derivation overlap is shared-lineage evidence, not independent confirmation.
- OpenGloss v1.3: 205,988 lexical records; synthetic/LLM-generated content. It is a candidate source for corroboration and review, not an unquestioned dictionary authority.
- Existing Boku vocabulary baseline: 10,927 unique headwords. The 2026-12-19 definition-renewal inventory found all records structurally complete in the existing four-field format, but definition rewriting had not started. This is a separate content-renewal project, not a reason to hold the dataset integration handoff.

## Release boundaries and unresolved decisions

The following remain **explicit holds**, not reasons to continue open-ended research:

- **Rights and notices:** retain the source-specific dispositions in the licensing register. In particular, do not release unresolved CatVar, CC BY-SA, Morphoseg candidate assets, Simple English Dictionary/WordNet-derived material, or uncertain legacy corpora without the required source-specific clearance and notices.
- **Human linguistic/editorial decisions:** candidate edges and generated definitions are not accepted facts. Use the existing review queue and decision process; preserve uncertainty and source lineage.
- **Privacy:** only aggregate-only public artifacts are permitted for private-source processing. Do not commit raw private datasets, raw lexical payloads, private row text, or sensitive source extracts.
- **Production:** no production import, merge, deployment, or write to `main` is authorized by this closeout.

## Development handoff: start now

Development can proceed against the existing contracts and approved Boku UI behavior, using a staged, reversible implementation:

1. Implement the sense-aware record model as a separate research/staging data layer. Preserve the existing `vocabulary.json` and all current WordCard behavior.
2. Add adapters for source assertions, preserving source, version, licence, attribution, lineage, POS, sense and confidence/review status.
3. Implement the already specified family/derivation/inflection/segmentation and definition/etymology pipelines as separate feature tracks. Never infer a family solely from spelling similarity or semantic relatedness.
4. Populate a review-only candidate store first. Keep accepted, rejected, unresolved and excluded states distinct.
5. Run schema, regression, privacy, attribution and provenance checks. Produce a small inspectable sample for owner/editor review before any broader activation.
6. Do not activate third-party definitions or relationships in the live WordCards until the relevant rights and editorial approvals are recorded and the product owner explicitly authorizes release.

## Stop condition

The current research scope is closed. Do not add more dictionaries, datasets, or word-by-word case studies merely to make the report longer. Reopen research only when Development identifies a specific blocking question, a source changes, a rights reviewer requests evidence, or a concrete validation failure is found.

## Key repository documents

- `docs/DATASET_RESEARCH_HANDOFF_2026-12-15.md`
- `docs/DATASET_RESEARCH_HANDOFF_ADDENDUM_2026-12-16.md`
- `docs/DATASET_RESEARCH_FINAL_GATE_AUDIT_2026-12-13.md`
- `docs/DATASET_INTEGRATION_PROGRESS_2026-12-12.md`
- `docs/DATASET_LICENSE_COMPATIBILITY_REVIEW_2026-12-13.md`
- `docs/DATASET_FEATURE_SOURCE_MAP_2026-12-13.md`
- `docs/DATASET_REVIEW_QUEUE_INDEX_2026-12-13.md`
- `docs/DATASET_APPROVAL_AND_RELEASE_CHECKLIST_2026-12-15.md`
- `docs/DATASET_CONTROLLED_INTEGRATION_PIPELINE_DESIGN_2026-12-15.md`
- `research/datasets/BOKU_DEFINITION_RENEWAL_INITIAL_AUDIT_2026-12-19.md`

## Final status

**Research package:** consolidated and handed off.  
**Automated research/control gates:** previously recorded as passed.  
**Human rights/editorial/owner approvals:** still pending where flagged.  
**Production data import:** not performed.  
**Main/live site:** untouched.
