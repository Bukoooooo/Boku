# Boundary preassessment evidence-level calibration

**Date:** 2026-12-11  
**Scope:** Conservative review of the five records previously labelled `E4_INDEPENDENT_CORROBORATION` in `data/research/boundary_proposal_preassessments.json`.  
**Policy:** Evidence levels describe what the cited evidence establishes. They do not approve or reject an edge.

## Calibration rule

The cross-tier framework defines E4 as a directional formation analysis corroborated by an independent reliable source or primary coinage record. A second source that only attests the source word, target word, or historical context does not automatically corroborate the exact source-to-target formation.

## Adjustments

### `atwind#verb → betwynde#verb`: E4 → E3

Word.ws explicitly gives the target origin as `be- + atwind`, but its page states that it is adapted from Wiktionary under CC BY-SA 4.0. The Anglo-Saxon Dictionary independently attests Old English `ætwindan` and its meaning, but does not independently confirm the specific formation of *betwynde*. The exact direction is supported by one formation source, so E3 is the calibrated level.

Sources:
- https://word.ws/betwynde
- https://www.gutenberg.org/files/31543/old/files/dict_ac.html

### `university#noun → multiversity#noun`: E4 → E3

Collins explicitly analyses *multiversity* as `multi- + university`. Cambridge University Press independently documents Clark Kerr's coinage and the term's institutional context, but its available chapter summary does not independently state the `university` base analysis. The formation is well-supported, but the second source corroborates the coinage/context rather than the precise morphological derivation. E3 is therefore more accurate.

Sources:
- https://www.collinsdictionary.com/dictionary/english/multiversity
- https://www.cambridge.org/core/books/abs/city-of-intellect/multiversity/CDBF0AF99370EC240FA6AF5515418BB8

## Records retained at E4

- `aby`: Webster's 1913 and Bosworth-Toller independently preserve the Old English `ābyċġan` analysis as `ā- + bycgan`.
- `borophene`: the Office québécois de la langue française explicitly identifies the blend of *boron* and *graphene*; independent technical literature documents the naming by analogy with graphene.
- `besprenge`: Wiktionary records the `be- + springe` formation, while Murray's New English Dictionary entry in the World English Historical Dictionary independently records Old English `bespręngan` as `be- + spręngan` (“to sprinkle”) and supplies historical attestations.

These retained E4 labels still describe research evidence only. Their human decisions remain pending and production approvals remain false.

## Integrity checks

- No source TSV row, source POS, proposal endpoint, or raw morphology field was changed.
- Only the two evidence-level labels above were downgraded.
- No human decision, approval, rejection, family edge, vocabulary entry, metadata, or learner-facing record was created.
- The source evidence notes remain linked to their exact proposal pairs.
