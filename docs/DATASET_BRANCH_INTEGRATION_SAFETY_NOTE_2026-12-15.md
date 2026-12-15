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
