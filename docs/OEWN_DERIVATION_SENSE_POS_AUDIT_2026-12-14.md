# OEWN derivation sense-POS audit — 2026-12-14

## Purpose

The MorphyNet family-review shortlist previously used an OEWN derivation edge matched by normalized lemma pair, then compared the candidate's MorphyNet POS inventory with OEWN headword POS buckets. That is useful as a broad cross-check, but it does not prove that the exact OEWN derivation sense attached to the edge has the candidate's expected POS.

This audit adds a stricter, aggregate-only measurement. It reads the private MorphyNet relation queue and pinned OEWN entry JSON, resolves each exact directed OEWN derivation edge, and compares the candidate endpoint's OEWN sense POS with the MorphyNet candidate POS.

## Resolution rules

- For an OEWN derivation source that is the MorphyNet candidate, use the source entry's POS bucket and retain the source sense identifier only inside the in-memory review calculation.
- For an OEWN derivation target that is the MorphyNet candidate, parse the target WordNet sense key. Its lexical POS code maps as: 1 noun, 2 verb, 3 adjective, 4 adverb, 5 adjective satellite.
- Map MorphyNet candidate POS N/V/J/R to OEWN n/v/a-or-s/r respectively.
- Check both directed orientations of the same normalized lemma pair, while keeping the candidate endpoint explicit.
- If a target is structured but has no interpretable POS, count it as an edge without usable candidate-side sense POS rather than guessing.
- Report aggregate counts only. Do not export words, sense identifiers, raw rows, or source-bearing evidence publicly.

## Interpretation limits

A POS-concordant row means at least one exact OEWN derivation edge for the same normalized lemma pair has a candidate-side sense POS compatible with the MorphyNet candidate POS. It does not prove that the MorphyNet and OEWN senses are semantically equivalent, that the derivational direction is appropriate for a learner-facing family, or that the relation is suitable for import. OEWN and MorphyNet also have their own source-lineage and licensing constraints.

The audit is a prioritization and diagnostic signal only. It does not alter the existing 97-row shortlist, make reviewer decisions, approve any source licence, or modify production data.

## Implementation

- Script: `research/datasets/audit_oewn_derivation_sense_pos.py`
- Tests: `research/datasets/test_audit_oewn_derivation_sense_pos.py`
- Workflow: `.github/workflows/morphynet-family-queue-build.yml`
- Output: `oewn-derivation-sense-pos-summary.json` (aggregate-only)

The test fixture covers noun/verb sense-key decoding, candidate-at-source and candidate-at-target orientation, a concordant case, and a POS-conflict case. The audit is not considered a completed data milestone until the private-source workflow executes successfully and its aggregate summary is inspected.

## Safety boundary

- No source lexical forms or sense identifiers are committed in audit outputs.
- The private MorphyNet review packet remains private.
- No candidate decision or automatic import is made.
- `vocabulary.json`, `word-families.json`, website files, and `main` remain untouched.
