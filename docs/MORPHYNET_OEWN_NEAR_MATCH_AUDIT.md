# MorphyNet / OEWN near-match audit

## Purpose

The exact-overlap audit identifies directed lemma-and-POS pairs shared by MorphyNet and Open English WordNet (OEWN). The complete MorphyNet queue labels all other resolved pairs T2, but that label does not explain whether OEWN contains a related pair with a different POS or the reverse direction.

This diagnostic audit examines T2 records only and reports those alternatives without converting them into exact corroboration.

## Match categories

- `same_direction_lemma_pair_different_pos`: OEWN contains the same ordered lemma pair, but one or both POS labels differ from the MorphyNet edge.
- `reverse_direction_exact_swapped_pos`: OEWN contains the reversed lemma pair with POS labels exactly swapped relative to the MorphyNet edge.
- `reverse_direction_lemma_pair_different_pos`: OEWN contains the reversed lemma pair, but the POS labels do not exactly match the swapped pair.
- `no_directed_or_reverse_lemma_pair`: no OEWN derivation pair was found for either lemma order.

An edge can have more than one alternative category. Every OEWN relation row is retained with its recorded direction and POS. The audit does not flip or rewrite relations.

## Interpretation safeguards

- Near-match evidence is not exact directed lemma-and-POS corroboration.
- POS differences are not normalized away.
- Reverse-direction evidence is not silently reversed.
- No fuzzy matching or spelling-similarity matching is used.
- No near-match result approves or rejects a MorphyNet edge.
- All records remain pending and production approval remains false.
- T2 remains a lack of exact match, not negative evidence.

## Inputs and outputs

The workflow consumes the complete MorphyNet/OEWN review queue and the pinned OEWN 2025 sense-relation table. It produces:

- `build/morphynet-oewn-near-match-audit.jsonl.gz`: one diagnostic record per T2 edge.
- `build/morphynet-oewn-near-match-audit.json`: aggregate counts and policy metadata.
- `build/morphynet-oewn-near-match-audit.md`: human-readable summary.

The OEWN source release, revision, asset checksum, and license notice are recorded in the source audit and the source relation records. Preserve the Open English WordNet CC BY 4.0 attribution and underlying Princeton WordNet 3.1 notice when redistributing derived research artifacts.
