# Combining-form edge decision ledger

**Status:** research-only. No production word-family relationship is approved by this layer.

## Purpose

The decision ledger separates three distinct things:

1. A preliminary evidence assessment produced during research.
2. A later human review decision, including reviewer, date, and rationale.
3. Explicit approval of an edge for the research family graph.

Production approval is always false in this pipeline. A reviewed edge cannot enter Boku's production vocabulary or family data through this workflow.

## Current first pass

The ledger records preliminary assessments for the 16 `auto-` edges in the clean 135-edge queue:

- 14 are marked `likely_valid_combining_form_compound` as a research priority.
- 2 are marked `needs_sense_review`: `genetic -> autogenetic` and `semantic -> autosemantic`.
- All 16 still have `human_review_status: pending` and `human_decision: pending`.
- Zero edges are approved.

These preliminary labels are not claims that all 14 relationships have been independently confirmed by a specialist dictionary. They indicate that the target senses and the self-related combining-form sense appear compatible enough to prioritize. The two flagged cases need a more exact account of the semantic path and immediate base.

The two spellings `auto-suggestion` and `autosuggestion` are retained as separate source edge records, not collapsed.

## Human decision values

- `approve_as_direct_combining_form_formation`
- `approve_as_layered_derivation`
- `retain_as_related_not_direct`
- `reject_as_false_analysis`
- `unresolved`
- `pending`

A completed human decision requires a reviewer, date, and explanatory note. An edge approval requires an explicit approve decision. The script rejects stale edge IDs, changed source-row provenance, invalid decisions, and any attempt to mark production data approved.

## CI outputs

The workflow validates `data/research/combining_form_edge_decisions.json` against the current generated review queue and produces:

- `build/word-family-combining-form-decisions.json`
- `build/word-family-combining-form-decisions.md`

Edges without a specific ledger entry default to pending. This means the remaining 119 edges stay visible without requiring placeholder records. If a source edge changes or disappears, a stale ledger ID fails validation instead of being silently discarded.

## Evidence limitations

The generated queue supplies source and target POS, Boku membership, SCOWL attestation, WordNet POS and glosses, and MorphyNet source rows. WordNet glosses support sense comparison but do not establish derivational history. The reviewed `auto-` combining-form classification supplies morpheme-level evidence, not edge-level approval.

This ledger is deliberately separate from the raw MorphyNet graph, the curated combining-form inventory, and all production app data.
