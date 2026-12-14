# MorphyNet review artifact and policy reconciliation — 2026-12-14

## Finding

The public aggregate-only artifact from workflow run [49264042371](https://github.com/Bukoooooo/Boku/actions/runs/49264042371) reports **97** strict-shortlist rows. The current review-policy document reports a superseding strict all-POS snapshot of **76** rows across 33 groups (69 new-to-Boku candidates and 7 existing Boku words).

This was a material discrepancy. A fresh pinned-source build (run 49275532208, head SHA `4ed5d0949728e4c4538ed37be2002ce4feed5abd`) regenerated the family index and strict worksheet and again produced **97 rows across 33 family groups**, with candidate and matched-anchor definitions on all 97 rows. The build failed only at the private publication step because the fixed archive path already held different content. The earlier 76-row note is therefore superseded; 97 is the latest regenerated worksheet count, pending successful versioned private publication and aggregate artifact upload.

## Verified artifact metadata

- Run: `49264042371`
- Workflow: Build MorphyNet family review queue
- Run head SHA: `ac34e67f911c02fc94543001ab5d7a8c3d20800f`
- Artifact ID: `16738924679`
- Artifact name: `boku-morphynet-family-review-aggregate-summary`
- Artifact size: 6,901 bytes
- Artifact SHA-256: `50dcfc60afe5ab0e45b28c568368544d64ba6975e9575181431acb903075e372`
- Public artifact contents: aggregate JSON summaries and decision schema only; no raw candidate CSV.
- Artifact summary values: `template_rows: 97`, `strict_shortlist_eligible: 97`, `shortlist_rows_enriched: 97`.

## Current policy and implementation check

The current `research/datasets/FAMILY_REVIEW_DECISION_PROCESS_2026-12-14.md` says the 97-row count is superseded by a strict all-POS snapshot of 76 rows.

The current code has a strict candidate-POS comparator: every candidate POS category must be represented by an OEWN POS bucket (`N→n`, `V→v`, `J→a or s`, `R→r`). The template also requires an exact-family OEWN derivation match and no common inflection-pattern flag.

However, the family-index builder aggregates candidate POS values across the candidate/family group and marks the group as OEWN-confirmed if at least one relation edge in that group matches an OEWN derivation pair. That aggregation may not be identical to the stricter policy wording requiring POS confirmation on the exact matching relation edge. This needs a test and a fresh output comparison; the current code inspection alone does not resolve the 97-versus-76 difference.

## Required reconciliation

1. Add or verify a regression test that rejects a family row when the OEWN derivation-matched edge does not itself carry the candidate POS evidence being used to confirm it.
2. Rebuild the family-scoped index and shortlist from the pinned MorphyNet and OEWN snapshots.
3. Compare the row-level difference between the 97-row artifact and the strict output; record why each removed row fails the strict condition.
4. Confirm the refreshed packet's row count, family-group count, candidate-definition coverage, and matched-anchor-definition coverage.
5. Confirm the public GitHub artifact remains aggregate-only and the full raw/review packet is published only to the private Hugging Face repository.
6. Record the new run ID, head SHA, artifact digest, and summary metrics. Keep both earlier counts labelled historical until reconciliation passes.

## Execution status and safety

The canonical workflow supports both `workflow_dispatch` and push triggers for changes to its source scripts. The GitHub integration available in this session supports repository file operations and workflow-run inspection, but does not expose a workflow-dispatch action. The pipeline now records matched-edge POS evidence explicitly. The versioned-archive rerun completed successfully: run `49275933779`, head SHA `a7db31a28590c35db009a085aa413e4ec623900a`. It regenerated 97 strict rows across 33 groups; all 97 rows have candidate definitions and matched-anchor definitions. The private packet was published successfully to `Gwizdo/Boku-Datasets`, branch `research-morphynet-family-review-2026-12-14`, path `review-queues/morphynet-family-review-queue-2026-12-14-a7db31a28590.zip` (6,312,943 bytes; SHA-256 `049b300df52f109c5e0bfb04cab04d24e96f5d579de6ed823d9cacf8d1ea1cd0`). The public aggregate-only GitHub artifact is artifact `16745431337`, SHA-256 `238ce585244330d9e049bdc8064359aa325ac7a31269c7fb93d43502e2bd7b25`. The raw review CSV remains private; the public artifact contains summaries and schema only. No workflow was manually dispatched.

No candidate decision was entered. No vocabulary, family data, website, or `main` branch changes were made.
