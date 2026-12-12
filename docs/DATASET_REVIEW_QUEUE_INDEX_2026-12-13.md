# Boku dataset review-queue index

**Snapshot:** 2026-12-13  
**Branch:** `research/dataset-integration-2026-12-12`  
**Policy:** review queues are locator/hash-only. They contain no raw lexical forms, definitions or segmentation payloads. Nothing is auto-approved or imported into production.

| Queue | Items | Latest verified run | What is being reviewed |
|---|---:|---|---|
| General normalization | 2,758 | [49038572284](https://github.com/Bukoooooo/Boku/actions/runs/49038572284) | 2,639 duplicate core-definition rows, 117 duplicate full-fallback rows, and two malformed UniMorph segmentation rows. A repeat run is adding explicit Open English WordNet relation-target metrics; its queue is pending verification. |
| Etymology-DB | 9,319 | [49037932202](https://github.com/Bukoooooo/Boku/actions/runs/49037932202) | 7,077 related target terms without a matching English subject record, 2,189 absent/inconsistent related IDs, and 53 blank non-structural endpoints. |
| Linguabase semantic tables | 27,577* | [49037891303](https://github.com/Bukoooooo/Boku/actions/runs/49037891303) | Duplicate word, word-sense and antonym keys; duplicate list members; self-relations; and sense-label join review. A second run is splitting unmatched sense labels into duplicated-inventory blockers versus true mismatches. |
| Linguabase clue audit | 15,295 | [49038021617](https://github.com/Bukoooooo/Boku/actions/runs/49038021617) | Duplicate/outlier clue records and target-scope quality checks; only locator/hash identifiers are retained. |
| Fixie/MorphoSeg role reconciliation | 1,786 | [49039462224](https://github.com/Bukoooooo/Boku/actions/runs/49039462224) | Different surface segmentations, multiple MorphoSeg analyses, blank role labels, role conflicts and one role-length mismatch. |
| MorphyNet/UniMorph/Fixie derivation audit | 4,606 | [48987974517](https://github.com/Bukoooooo/Boku/actions/runs/48987974517) | 2,242 multi-analysis directed pairs; 2,359 Fixie class/conflict candidates; four MorphyNet self-edges; one MorphyNet-only directed pair. |

\* The Linguabase semantic queue count is from the first successful preview. The second run is in progress to improve the sense-inventory reason breakdown; do not treat 27,577 as a final reason-level classification until that artifact is verified.

## Important interpretation notes

- These queue counts are **not additive**. The same source word or source row may appear in more than one audit because the audits answer different questions.
- A review item is not necessarily an error. It may be a duplicate key, an alternate analysis, an unresolved relation, an untyped family edge, or a missing source label.
- MorphyNet and UniMorph derivations share lineage; Fixie derives from MorphyNet. Their matching rows are not independent corroboration.
- MorphoSeg and MorphyNet both have Wiktionary lineage. Role agreement is useful for reconciliation but not fully independent evidence.
- The extra private MorphoSeg `val` file is excluded rather than queued: it is not a verified official split and has many alternate segmentations.
- All candidate assertions remain separate from the live Boku vocabulary and WordCard. Do not merge, publish or import them without explicit approval and the license release gate being resolved.
