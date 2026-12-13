# Relation-pair reconciliation: implementation contract

**Status:** pair-level audit tool prepared; production pair-level comparison pending JSONL-enabled preview runs.  
**Branch:** `research/dataset-integration-2026-12-12`

The existing preview artifacts contain endpoint-form hashes, not subject/object relation-pair hashes. Therefore they cannot establish whether two sources support the same directed or symmetric lexical relationship. The next audit must not infer pair equivalence from endpoint-form overlap.

## Fingerprint contract

`research/datasets/audit_relation_pair_hashes.py` consumes normalized assertion JSONL and emits only hashes and aggregate counts.

- Endpoint forms are normalized by the existing normalizer and immediately SHA-256 hashed.
- Directional relations retain subject/object orientation.
- Symmetric relations canonicalize the two endpoint hashes in sorted order.
- Structural `direction=none` assertions and assertions without two lexical endpoints are excluded from pair comparison.
- The typed-pair fingerprint includes relation label, direction, source POS tags, and available sense identifiers.
- A second endpoint-pair fingerprint ignores relation label but preserves direction. This finds candidate pairs requiring semantic mapping review, not automatic equivalence.
- Source ID and lineage group remain separate dimensions. Distinct datasets in the same lineage group are not independent corroboration.

## Required interpretation

A matching endpoint pair with different relation labels is a reconciliation candidate only. For example, an OEWN semantic relation, a broad Linguabase family relation, and a historical Etymology-DB relation must not be merged merely because they connect the same two forms. Relation direction, POS, sense, source semantics, licensing, and lineage all remain relevant.

The first actual run should use the same pinned source revisions as the audited previews. It should keep raw assertion JSONL transient inside the CI job, run this hash-only reducer, upload only the reducer's JSON report, and delete the transient JSONL before job completion. No raw lexical assertion file should be committed or uploaded as an artifact.

## Gate before production

- Pair-level report has zero schema/parser failures.
- Directional and symmetric fixture tests pass.
- Shared-lineage pairs are counted once for independent corroboration.
- Conflicting relation labels and POS/sense mismatches remain separate review categories.
- No pair is automatically approved or imported into Boku.
