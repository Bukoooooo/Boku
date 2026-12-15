# Boku Dataset Research Handoff

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Status: automated research gates complete; final post-fix reconciliation rerun pending.

## Completion state

- **Automated research: 10/10 gates passed (100%).** The ten-gate audit is documented in `DATASET_RESEARCH_FINAL_GATE_AUDIT_2026-12-13.md`.
- **Overall project estimate: 82%.** The remaining 18% is not unfinished automation. It consists of controlled human linguistic/content review, qualified rights review, distribution choices and product-owner decisions.
- **Current final verification:** workflow [49476587282](https://github.com/Bukoooooo/Boku/actions/runs/49476587282) is rerunning the integrated normalization and reconciliation after a direct-run import-path fix in commit `e609b90a3bcdf9176e31590496b207910e24aaa5`. Fixture validation passed; the private general-dataset normalization stage was still running when this handoff was written. Update this status after the workflow completes.

## What the research established

- The pinned private inventory contains eight collections, 190 files and approximately 5.63 GiB. Structural inspection completed with zero inspection errors.
- The coverage baseline is 10,927 vocabulary-only words. The separate Morphoseg/Fixie review target is 10,993 words when the 66 family-only curated forms are included.
- Linguabase's cleaned `core` family tier identifies 71,493 new forms outside the Boku target set as **candidate forms**, not approved dictionary additions.
- The integrated graph checkpoint contains 4,628,037 unique typed edges: 3,973,513 candidate-status and 654,524 review-only. Accepted edges: 0. Rejected edges: 0. Exact cross-source edge overlap: 0.
- MorphyNet and UniMorph English derivations are one shared lineage, not independent corroboration.
- Linguabase clue and group-resource pipelines produced 60,097 clue bundles and 465,485 group resources. All remain research-only pending audience/content review.
- Repeated-payload diagnostics found source-row multiplicity worth investigating. Identical payload hashes do not establish erroneous duplicates and are not permission to delete or merge records.

## Release blockers that require people, not more automation

1. **Distribution model and rights review.** The owner must choose bundled/offline, served, internal-only or downloadable distribution. A qualified reviewer must assess the source-specific terms and the actual use.
2. **CC BY-SA 3.0 partitions.** MorphyNet, UniMorph, Fixie, MorphoSeg and Etymology-DB remain review-required, including copyright/database-right and Collection/Adaptation questions.
3. **MorphyNet/CogNet lineage.** MorphyNet documents CogNet-based derivation enrichment. CogNet declares CC BY-NC-SA 4.0, and the released MorphyNet rows do not identify the enriched subset. The dependent UniMorph derivation reformat and Fixie lineage remain gated pending qualified review.
4. **Linguabase upstream rights.** Linguabase declares CC0, but documents 70+ upstream sources, including WordNet and Wiktionary. The family table has no row-level source mapping. The cleaned core/target-anchor adapter is candidate-only, not blanket clearance.
5. **Other source-specific holds.** CatVar remains excluded pending OSL 1.1 and upstream-component review. OEWN remains review-required under CC BY 4.0 plus underlying Princeton/Taboo Wordnet scope. Simple English Dictionary records remain rights-review-required because the MIT repository notices do not settle the WordNet-derived data chain. WordNet 3.1 notice/version reconciliation remains open.
6. **Linguistic and audience review.** Etymology-DB endpoint/ID gaps, semantic duplicates and sense joins, segmentation alternatives, definitions, clues and group resources remain in private review queues. No ambiguous source rows are to be silently repaired, selected or merged.
7. **Product ownership.** The owner must approve the learner-facing relation taxonomy and content policy before any relation, clue or group resource is shown to learners.

Detailed evidence and required reviewer actions are in:
- `DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md`
- `DATASET_HUMAN_DECISION_REGISTER_2026-12-13.md`
- `DATASET_REVIEW_QUEUE_INDEX_2026-12-13.md`
- `DATASET_DISTRIBUTION_MODEL_DECISION_BRIEF_2026-12-13.md`
- `DATASET_FEATURE_SOURCE_MAP_2026-12-13.md`

## Safety and branch boundary

- Raw private datasets stay in the private Hugging Face repository; no raw source payloads belong in the public Git repository or public Actions artifacts.
- Public research artifacts are aggregate-only. Hashes and row locators are not anonymization and must be treated as sensitive review identifiers.
- The historical artifact cleanup workflow deleted and verified 1,358 superseded artifacts absent. Current outputs must continue to follow the aggregate-only/private-packet split.
- The research branch is intentionally divergent from `main`. At this handoff commit it is 2,863 commits ahead and 62 behind `main`.
- No merge, rebase, production import, deployment or write to `main` has been authorized or performed.

## Exit criteria

The dataset research phase can be handed off when the current post-fix reconciliation run succeeds and its aggregate-only artifact is inspected. After that, additional automated research should stop unless a specific human decision or new evidence opens a defined task. Rights clearance, editorial approval and production readiness remain separate milestones and cannot be completed by a green workflow.

**No production import is approved by this handoff.**
