# Boku dataset research completion criteria

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Purpose: define what "research complete" means without confusing it with legal clearance, editorial approval or production import.

## A. Automated research completion gates

The research project may be marked **100% research complete** only when all of the following are satisfied:

1. **Eight-source inventory:** each dataset has a pinned source revision, structure/schema and row-count record, upstream documentation, licence ID, attribution and lineage dependencies.
2. **Source-specific audits:** each applicable feature has a completed structural/normalization preview or an explicit documented exclusion with evidence.
3. **Typed normalization:** derivation, inflection, segmentation, broad family, etymology, semantic relation, sense-label and group-resource types remain distinct; direction, POS, sense identity, source row and provenance are preserved.
4. **Deterministic reconciliation:** exact duplicates, conflicting payloads, endpoint overlaps, relation-pair overlaps and shared lineage are measured using documented identity rules. No heuristic merge or inferred equivalence is used.
5. **Integrated graph verification:** the latest normalizers pass together; aggregate graph counts reconcile; candidate and review statuses remain separate; endpoint and relation-pair comparisons complete; aggregate artifacts are inspected.
6. **Quality and uncertainty accounting:** every unresolved structural or linguistic issue has a queue, reason, source locator/hash, safe disposition and owner/reviewer requirement. A zero structural queue is not treated as content approval.
7. **Licence and provenance documentation:** each source's licence and attribution chain is documented; unresolved rights questions and distribution restrictions are explicit; code and data licences remain separate.
8. **Privacy and reproducibility:** CI validates source manifests and fixtures; public artifacts contain only approved aggregate metrics and locator/hash-only queues; no raw private dataset payloads are committed or uploaded.
9. **Consolidated reporting:** final report reconciles the eight datasets, coverage, feature roles, overlaps, candidate graph, review queues, licensing risks and all exclusions.
10. **Branch isolation:** the research branch is internally consistent and tested. No merge, deployment or production import is implied.

## B. Decisions that remain outside automated research completion

These items require the project owner, a qualified rights reviewer, a linguistic/editorial reviewer, or explicit authorization. They must remain visible as blockers, but they do not require the research scripts to invent an answer.

### Rights and distribution
- Choose Boku's distribution model for source-derived data and obtain legal review of CC BY-SA 3.0 and CatVar OSL 1.1 implications.
- Confirm the Dropbox-origin Simple English Dictionary corpus rights.
- Complete qualified-review treatment of WordNet 3.1 data and the upstream `moos/wordnet-db` packaging mismatch. The pinned database files embed the Princeton WordNet 3.1 / Copyright 2011 notice, while the package root `LICENSE` is headed WordNet 3.0 / Copyright 2006. NLTK's separate `wordnet31` registry entry corroborates the 3.1 notice and provides a pinned archive hash, but does not prove that Boku's legacy files came from that archive. Princeton's official page currently presents the 3.0 license text. Keep `release_version_reconciliation_required` until qualified review resolves the notice chain.
- Decide whether Boku's own application code will receive a licence.

### Content and linguistic review
- Review clue and grouping resources for audience suitability, copyright and sensitive content.
- Resolve or retain as unresolved Linguabase duplicate and sense-inventory conflicts.
- Review Etymology-DB endpoint/ID gaps and ambiguous relation labels.
- Review Fixie/MorphoSeg alternatives and MorphyNet/UniMorph/Fixie classification conflicts.
- Decide whether the historical MorphoSeg `val` resource has any permitted role beyond a separate legacy benchmark.

### Product ownership
- Approve learner-facing relation taxonomy and which resource classes belong in Boku.
- Approve any typed relationship presentation contract and migration strategy.
- Explicitly authorize any production package, import, merge or deployment.

## C. Definition of completion

- **100% research complete:** all automated research gates in section A pass; all unresolved decisions in section B are documented with evidence, risk, owner and blocked action.
- **Rights-cleared:** section B rights decisions have been resolved by the appropriate owner/reviewer for the chosen distribution model.
- **Editorially approved:** source-content and linguistic review decisions have been made and recorded.
- **Production-ready:** rights-cleared and editorially approved data have a reviewed import package and the owner explicitly authorizes integration.

These are separate states. A green workflow, schema-valid assertion, candidate graph edge, attribution notice or 100% research completion does not by itself make data production-ready.

Final ten-gate verification is published in `docs/DATASET_RESEARCH_FINAL_GATE_AUDIT_2026-12-13.md`.

## D. Current checkpoint

All ten automated research-completion gates in section A are marked PASS in `docs/DATASET_RESEARCH_FINAL_GATE_AUDIT_2026-12-13.md`. The eight-source inventory and source-specific previews are complete. Superseding post-CatVar-correction integrated run 49105409561 passed the normalization, graph, endpoint and relation-pair stages. Its aggregate-only artifact was downloaded and inspected. The current graph report and consolidated synthesis are published. The final cross-document consistency and completion-gate audit is complete. All ten automated research gates pass. Remaining project work is controlled human linguistic/content review, rights and distribution decisions, and product-owner decisions recorded in the dedicated registers. These are separate from automated research completion.

See:
- `docs/DATASET_INTEGRATION_PROGRESS_2026-12-12.md`
- `docs/DATASET_FEATURE_SOURCE_MAP_2026-12-13.md`
- `docs/DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md`
- `docs/DATASET_HUMAN_DECISION_REGISTER_2026-12-13.md`
- `docs/DATASET_REVIEW_QUEUE_INDEX_2026-12-13.md`
- `docs/PRIVATE_SOURCE_HUMAN_REVIEW_PROTOCOL_2026-12-13.md`


## Post-CatVar-correction integrated checkpoint (2026-12-13)

The latest integrated reconciliation is [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561), completed successfully after the aggregate-fingerprint gate correction. Its inspected aggregate-only artifact contains no raw lexical forms, source payloads or hash arrays. The current graph remains 4,628,037 unique edges: 3,973,513 candidate and 654,524 review (2,180 conflict; 652,344 insufficient-evidence), with zero accepted or rejected. Strict typed relation-pair overlap with each general source is zero. Endpoint-form overlap is 89,101 (143,357 general forms; 155,998 Etymology-DB forms), and must remain a manual-review lead only. CatVar remains withheld pending OSL-1.1 review. The current report and corrected figures are recorded in `docs/NORMALIZER_PROVENANCE_AND_EXPORT_GATE_AUDIT_2026-12-13.md`.

This automation checkpoint does not reduce or resolve any human-review, rights, audience, product-owner or production-authorization dependency. The overall project estimate remains 80%; all ten automated research gates remain passed. The research branch remains isolated from `main`.


## WordNet version-evidence refinement (2026-12-13)

The open WordNet item is now described more precisely. The pinned `moos/wordnet-db` repository contains WordNet 3.1 database files with an embedded Princeton 3.1/2011 notice, but its root `LICENSE` remains 3.0/2006. The NLTK data registry separately lists `wordnet31` version 3.1, Princeton Copyright 2011, with archive SHA-256 `2a9e7da7d0c17ad875e4171a4d28ae17ab6969c7d67f1cf0f59d65c66d0fdd37`. This corroborates the 3.1 notice, not Boku's historical archive provenance. Retain the unresolved status and seek qualified review; no clearance is inferred.


## 2026-12-16 supplementary external-candidate checkpoint

The original ten automated research gates remain PASS. The private eight-source inventory was re-audited after restoring the private source register to exactly eight collections: run 49748896661 passed with 8 collections, 190 files, 5.628 GiB and zero inspection errors. The full dataset integration control suite and source-register validation passed again in runs 49749711013 and 49749710915.

Two additional external candidates were researched separately and are deliberately excluded from the eight-source manifest and production package:
- **BAWF V1:** all five pinned CSV assets were audited in run 49746612277, including schemas, row counts, cross-file word-key consistency and duplicate-payload classification. The project README declares CC BY 4.0, but MorphoLex noncommercial/share-alike training lineage and other component rights remain unresolved. Research/evaluation only.
- **Lira Phonics:** pinned coverage, count reconciliation and conservative written-syllable reconstruction audits passed in run 49747664469. It provides candidate counts for 503 of Boku's 1,153 words missing a count, with 369 words having exact structural reconstruction across all pronunciation groups. The source remains heuristic and requires manual linguistic review. Research-only; no metadata changes.

The external candidates have their own schema-validated register at research/datasets/external_candidate_source_register.json; the original private source_license_register.json remains exactly eight collections. Neither candidate has approved records or a production import.

**Current completion boundary:** automated research and validation are complete. Remaining actions are the human/qualified-review decisions listed in section B: source-rights and distribution decisions, linguistic/content review, product taxonomy/ownership approval, and explicit authorization for any production package or merge. These cannot be completed or inferred by automated audits. Overall project estimate remains 80%; this is distinct from the ten automated research gates being 100% passed.

The external-candidate human gates are now explicitly registered: LIC-16/17 and LING-01/02 in the human review action register, and HD-09/10 in the owner decision register. The review-queue index explains that row-level external-candidate queues will be generated only if the owner chooses to adopt either source; until then, the aggregate-only reports and source locators are the safe research state.


The consolidated integration control suite was expanded to include the pinned BAWF decoder and remaining-assets regression tests, Lira Phonics candidate-audit tests, and external-candidate register tests. All 381 tests passed in run 49760870269. This is an additional regression-strengthening checkpoint; it does not change the human-review completion boundary or authorize any dataset import.


## Expanded repository regression coverage (2026-12-16)

The consolidated dataset CI workflow was audited against all `research/datasets/test_*.py` modules. It previously invoked 31 of 83 modules. The workflow now invokes all 83 modules, with the required research-module import path and `requests` dependency declared explicitly. The expanded run passed **670 tests** and the generated lineage-requirements check in run [49773533588](https://github.com/Bukoooooo/Boku/actions/runs/49773533588), commit `b35c2a1e552b107cfa9bbf718920e591765e8f9e`.

This is a broader regression checkpoint for the checked-in dataset test modules. It does not replace source-specific private-data audits, qualified rights review, linguistic/editorial review or explicit owner authorization. No production import or merge is authorized by this test result.

## Supplemental lexical-source and regression checkpoint (2026-12-16)

The external-candidate register now contains four sources, all outside the private eight-source manifest: BAWF V1, Lira Phonics, ESDB/SCOWL and the Simple English Dictionary mirror.

- ESDB/SCOWL now has a reproducible pinned audit workflow. It verifies the generated output's Git blob and SHA-256 and reports 69,440 novel lowercase surface forms, 8,720 additional apostrophe-bearing forms held separately, 543 novel forms with existing POS and syllable metadata, and 65 curated-family overlaps. No source rows are exported and no headwords are approved. The maintainer permission notice applies only to qualifying plain word lists with required notice preservation.
- The Simple English Dictionary mirror remains excluded pending exact NLTK WordNet corpus-version, generated-output snapshot/checksum and Princeton notice verification. Its MIT generator-code licence does not clear the generated WordNet-derived content or make it independent evidence relative to OEWN.
- Human decisions for these sources are registered as LIC-18/19, LING-03 and HD-13/14. No row-level candidate queues are generated until the owner selects a source for review.

The complete dataset integration control suite passed **732 tests** in [run 49820892053](https://github.com/Bukoooooo/Boku/actions/runs/49820892053), and the source-license register tests passed in [run 49820891521](https://github.com/Bukoooooo/Boku/actions/runs/49820891521). The ESDB pinned aggregate audit passed in [run 49820228517](https://github.com/Bukoooooo/Boku/actions/runs/49820228517).

These additions improve research reproducibility and source triage but do not change the completion boundary: automated research gates can be complete while qualified rights review, human linguistic/editorial review, audience review and owner release decisions remain outstanding. No data was imported and production authorization remains false.


## Final expanded regression checkpoint (2026-12-16)

After adding the ESDB/SCOWL pinned-source record and safeguards to the external-candidate register, the complete dataset integration control suite passed **733 tests** in [run 49836399845](https://github.com/Bukoooooo/Boku/actions/runs/49836399845), and dedicated source-license register tests passed in [run 49836399881](https://github.com/Bukoooooo/Boku/actions/runs/49836399881), on commit `4f03edc9922866df60cd1d35cb4f70b968ac002c`. This supersedes the prior 732-test checkpoint. It does not change any human review, rights, owner approval or production authorization gate. The research branch remains isolated from `main`; no import or deployment occurred.
