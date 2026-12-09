# Clean combining-form edge sense review

**Status:** automated review queue, not an approval pass.

The script scripts/review_combining_form_edges.py reads the evidence-preserving directed graph and selects edges that satisfy all of these conditions:

1. The edge has a reviewed combining-form sense overlay.
2. Its edge-level validation has no review reasons.
3. The edge is not marked as approved.

For each selected edge, the output preserves the source and target lemmas and parts of speech, the original MorphyNet source rows, the original relation and morpheme annotations, partition status, and lexical evidence for both endpoints. Lexical evidence includes Boku membership, SCOWL attestation, WordNet POS evidence, and available WordNet glosses.

## First snapshot

The artifact generated from workflow run 48275939787 (artifact 16269401926) contained 135 matching edges:

| Form | Edges |
|---|---:|
| auto- | 16 |
| bio- | 38 |
| micro- | 26 |
| neuro- | 32 |
| photo- | 23 |
| **Total** | **135** |

This is a prioritization snapshot, not a statement that all 135 are valid. The underlying graph and edge-review report remain authoritative for their own snapshot.

## Review policy

- No edge is approved or rejected by this script.
- No source relationship is deleted or rewritten.
- A missing WordNet gloss or SCOWL match is missing evidence, not proof of invalidity.
- WordNet glosses help compare senses but do not independently prove derivation.
- SCOWL and WordNet have partially overlapping provenance, so two positive matches are not fully independent corroboration.
- A clean edge-level validation result does not prove that the listed source is the immediate morphological base.
- Combining-form compounds must not all be merged into one family merely because they share a combining form.
- Inflection, derivation, compounding, spelling variants, and broader etymological relationships must remain distinguishable.

## Outputs

The CI workflow adds:

- build/word-family-clean-combining-form-edge-review.json
- build/word-family-clean-combining-form-edge-review.md

The JSON output is machine-readable and retains evidence fields. The Markdown report is grouped by combining form and displays source and target lexical evidence side by side.

## Next review stage

Review the selected records by form and sense, starting with clear, established examples, then record individual decisions in a separate reviewed-edge layer. Do not infer approval from inclusion in this queue. The wider 3,759-edge inventory remains pending, as do the 202 quarantined cross-cluster links and the graph's exploratory family boundaries.
