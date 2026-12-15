# Dataset research branch integration safety note

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Base comparison: `main...research/dataset-integration-2026-12-12`

## Current comparison observation

A GitHub compare check on 2026-12-15 returned:

- status: `diverged`;
- research branch ahead of `main`: 3,405 commits;
- research branch behind `main`: 64 commits;
- compare endpoint reported 300 changed-file entries (the endpoint response is capped; this is not a complete inventory);
- the returned changed-file sample includes numerous research-specific workflows under `.github/workflows/`.

This is a warning about integration complexity, not a claim that all 2,873 commits are dataset work or that every changed workflow is safe to merge. The compare response is capped and should not be used as a complete file audit.

## Required handling

1. Keep all ongoing dataset research and documentation changes on this branch.
2. Do not merge, rebase, reset, force-push, deploy or write to `main` without explicit owner authorization.
3. Do not use a blanket merge solely because the automated research gates passed.
4. Before any future integration, obtain a fresh full commit/file inventory and identify the exact dataset-specific commits and paths intended for transfer.
5. Prefer a separately reviewed integration branch created from the current `main` tip, then selectively port only explicitly approved, necessary changes. Do not cherry-pick blindly: inspect each commit's dependencies, workflow triggers, scripts, schemas and generated artifacts.
6. Run the relevant tests on that clean integration branch and verify that no raw private dataset material, locators, hashes or review payloads are exposed.
7. Treat workflow changes as code changes requiring review. A passing research-branch workflow does not establish that the workflow should be enabled on the production branch.
8. Require a separate explicit approval for merge and another for deployment/production import.

## What this means for the current milestone

The approval checklist, LEX-14 review registration and handoff documentation remain research-only. The branch divergence does not block private human review or further isolated research documentation, but it does block treating the current branch as a ready-to-merge release branch.

No branch history was rewritten and no integration was attempted while preparing this note.


## Refreshed comparison after continued research (2026-12-15)

A later compare check still returns **diverged**: 3,283 commits ahead and 64 behind. The compare endpoint still reports only 300 changed-file entries, so a complete changed-file inventory remains outstanding. The research branch now has a passing consolidated dataset-control suite of 320 tests and a successful private review queue preflight, but those results do not make the branch merge-ready. The current source review inventory contains 12 upstream dependencies and 43 source-register conditions, all awaiting human review. No merge, rebase, reset, force-push, production import or deployment was attempted. The clean integration branch strategy remains unchanged.


## Latest compare refresh (2026-12-15)

The branch remains **diverged** from `main`: **3,327 commits ahead and 64 behind**. The compare endpoint still returns only 300 changed-file entries, so it is not a complete inventory. The dataset-control suite now passes 323 tests and transformation-scoped private review preflight passes, but the research branch is still not suitable for direct merge. No history rewrite or integration action was performed. Any future port must be a separate clean branch from the current `main` tip, with a complete file inventory and explicit path/commit selection.


## Comparison refresh after notice and licence-register hardening (2026-12-15)

The branch remains **diverged** from `main`: **3,405 commits ahead and 64 behind**. The compare endpoint still truncates changed-file output at 300 entries. The consolidated dataset-control suite now passes 341 tests, and the source licence register, source notices and public export draft have stricter schemas. This does not make the research branch merge-ready. No merge, rebase, reset, force-push, production import or deployment was attempted.


## Latest refreshed comparison and CI status (2026-12-15)

The latest GitHub compare reports the research branch **3,451 commits ahead and 64 behind** `main`, with status `diverged`. It returns exactly **300 changed-file entries**, consisting of 299 additions and one modification; this is the compare endpoint's capped sample, not a complete inventory. The base SHA is `3603799ea09ee2fbfeb7f9893a9637586e3761c4`, and the merge-base SHA is `0f0f96d01d38cfa806ff9b3550865b77b8f26e63`. The research branch is therefore still not a merge candidate.

The consolidated dataset integration control workflow passed at [run 49539917388](https://github.com/Bukoooooo/Boku/actions/runs/49539917388). Its 26 listed unittest modules contain **351 test methods** by static inspection, and the generated lineage requirement inventory freshness check passed. The latest successful full reconciliation run is [49539827184](https://github.com/Bukoooooo/Boku/actions/runs/49539827184), which completed every step and uploaded aggregate-only artifact [16885575591](https://github.com/Bukoooooo/Boku/actions/runs/49539827184/artifacts/16885575591). A later reconciliation run [49539917228](https://github.com/Bukoooooo/Boku/actions/runs/49539917228) was cancelled during Linguabase semantic normalization; the always-run cleanup step succeeded, and the prior successful run remains intact. The cancellation reason is not established by the available run metadata, so it is not attributed to concurrency or a specific actor.

No merge, rebase, reset, force-push, production import or deployment was attempted. Any future integration still requires a full inventory beyond the 300-entry compare cap, selective dependency-aware porting to a clean branch from current `main`, and separate owner authorization.


## Branch comparison after private decision intake work (2026-12-15)

The latest comparison reports **3,466 commits ahead and 64 behind** `main`, status `diverged`. The API still returns only 300 file entries (299 additions and one modification), so the complete change inventory remains unknown. The consolidated control suite now passes **357 tests across 27 modules** at [run 49559999998](https://github.com/Bukoooooo/Boku/actions/runs/49559999998). A new manual-only private decision intake workflow is available but has not been run. No merge, rebase, reset, force-push, production import or deployment was performed. The research branch remains unsuitable for direct integration.


## Latest status after intake workflow hardening (2026-12-15)

The compare endpoint reports **3,471 commits ahead and 64 behind** `main`, still `diverged`; the response remains capped at 300 changed-file entries. The consolidated suite passed **358 tests across 27 modules** at [run 49560341666](https://github.com/Bukoooooo/Boku/actions/runs/49560341666). No integration, history rewrite, production import or deployment was attempted. The branch remains research-only and must not be merged wholesale.


## Current comparison after latest intake checks (2026-12-15)

The research branch is still **diverged** from `main`: **3,476 commits ahead and 64 behind**. The compare endpoint continues to return only 300 changed-file entries. The full dataset integration control suite passed **358 tests across 27 modules** at [run 49560618224](https://github.com/Bukoooooo/Boku/actions/runs/49560618224). No merge, rebase, reset, force-push, production import or deployment was attempted.


## Final compare refresh for this checkpoint (2026-12-15)

At this checkpoint, `main...research/dataset-integration-2026-12-12` remains `diverged`: **3,479 commits ahead and 64 behind**. GitHub still returns only 300 changed-file entries, so the full path inventory is unavailable from this comparison. The research branch is not suitable for direct merge. No history rewrite or production action was taken.

## Comparison refresh after 2026-12-16 research updates

A fresh GitHub compare on 2026-12-16 reports the branch remains **diverged** from `main`: **3,506 commits ahead and 64 behind**. The compare endpoint again returns a capped sample of 300 changed-file entries, not a complete path inventory. The base SHA is `3603799ea09ee2fbfeb7f9893a9637586e3761c4`; the merge base remains `0f0f96d01d38cfa806ff9b3550865b77b8f26e63`. The research branch is not a merge candidate and no blanket merge or rebase is appropriate.

The latest successful full reconciliation remains run `49650778759`. A redundant run `49651403215` has completed private Linguabase semantic normalization but remains in its aggregate candidate-graph audit step; downstream repeated-payload publication, cleanup, comparisons and aggregate upload are still pending. Its completion is not needed to rely on the successful run. The latest source-register update is commit `f1c4101409f0ef6cc0d8e293fa823e70706ca9a5`; it records a possible MorphyNet extractor-recovery route without contacting the maintainer or changing the source's review-required status.

No merge, rebase, reset, force-push, production import or deployment was attempted. Future integration still requires a full path inventory beyond the compare endpoint cap, dependency-aware selective porting to a clean branch from current `main`, relevant CI, and separate explicit owner authorization.
