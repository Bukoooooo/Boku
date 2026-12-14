# MorphyNet review artifact freshness audit — 2026-12-14

## Finding

The public aggregate-only artifact from workflow run [49264042371](https://github.com/Bukoooooo/Boku/actions/runs/49264042371) is not current for the strict family-review shortlist.

Verified artifact metadata:
- Run: `49264042371`
- Workflow: Build MorphyNet family review queue
- Run head SHA: `ac34e67f911c02fc94543001ab5d7a8c3d20800f`
- Artifact ID: `16738924679`
- Artifact name: `boku-morphynet-family-review-aggregate-summary`
- Artifact size: 6,901 bytes
- Artifact SHA-256: `50dcfc60afe5ab0e45b28c568368544d64ba6975e9575181431acb903075e372`
- Public artifact contents: aggregate JSON summaries and decision schema only; no raw candidate CSV.

The aggregate reports:
- `template_rows: 97`
- `strict_shortlist_eligible: 97`
- `shortlist_rows_enriched: 97`

## Current policy conflict

The current `research/datasets/FAMILY_REVIEW_DECISION_PROCESS_2026-12-14.md` explicitly states that the earlier 97-row count used a permissive any-POS-intersection rule and is superseded by a strict all-POS snapshot of **76 rows across 33 groups** (69 new-to-Boku candidates and 7 existing Boku words).

Therefore, the 97-row artifact does not represent the current strict review policy. Its 97-row summary and associated private review packet must not be used as the current approved review worksheet. The 76-row count is the current documented target, but a fresh run is still required to regenerate and verify the actual packet and its definition enrichment.

## Required refresh

1. Run the canonical MorphyNet family-review queue workflow against the current research-branch head.
2. Confirm that strict selection requires every candidate POS to match the OEWN POS category for the exact candidate/family-base relation, not merely any POS intersection.
3. Confirm the resulting strict packet has 76 rows across 33 groups, subject to the same source and policy snapshot.
4. Confirm candidate and exact matched-anchor definitions are present for the refreshed rows.
5. Confirm the public GitHub artifact remains aggregate-only and the full raw/review packet is published only to the private Hugging Face repository.
6. Record the new run ID, head SHA, artifact digest, and summary metrics. Retire the stale artifact from the active review instructions; do not use it as a source of decisions.

## Execution status and safety

The available GitHub integration in this session supports repository file operations and workflow-run inspection, but does not expose a workflow-dispatch action. I therefore did not claim to have started the refresh. The existing run is completed, not running.

No candidate decision was entered. No vocabulary, family data, website, or `main` branch changes were made.
