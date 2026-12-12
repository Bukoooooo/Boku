# Different curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Thirteen seed spellings, exact Boku vocabulary/POS reconciliation, and source-backed historical/immediate-base review.  
**Status:** Research-only. No production vocabulary, POS metadata, graph edges, approvals, or `main` changes.

## Exact Boku reconciliation

| Lemma | Active vocabulary | POS metadata | Notes |
|---|---:|---|---|
| `differ` | No | verb | Orphan POS metadata exists without a matching active vocabulary row. |
| `different` | Yes | adjective | Active. |
| `differently` | Yes | adverb | Active. |
| `difference` | Yes | noun | Active. |
| `differentiate` | Yes | verb | Active. |
| `differentiation` | Yes | noun | Active. |
| `differentiator` | No | None | Absent. |
| `differential` | Yes | adjective, noun | Both POS values recorded. |
| `differentially` | No | None | Absent. |
| `differentiable` | No | None | Absent. |
| `indifferent` | Yes | adjective | Active. |
| `indifference` | Yes | noun | Active. |
| `indifferently` | No | None | Absent. |

Twelve of thirteen spellings are represented in POS metadata, but only eight have matching active vocabulary rows. The `differ#verb` metadata entry is orphaned relative to the active vocabulary file. This is a data-integrity discrepancy to investigate separately, not permission to add a vocabulary row or remove metadata.

## Historical and morphological findings

1. **`differ`** is an English verb borrowed through Old French and directly from Latin `differre`, from assimilated `dis-` ("apart") + `ferre` ("carry"). It is historically related to `defer`, whose spelling and pronunciation diverged in English. The verb is not a modern English base created from `different`.
2. **`different`** is borrowed from Old French/Latin `differentem`, the present participle of `differre`. Despite its transparent modern appearance, it is not a fresh English `differ + -ent` derivation.
3. **`difference`** is borrowed from Old French `difference` and Latin `differentia`. Its history is tied to the Latin participial stem of `differre`; do not treat it as an automatically approved modern English `different + -ence` edge.
4. **`differently`** is the transparent English adverb `different + -ly`.
5. **`differentiate`** entered English from Medieval/Neo-Latin `differentiare` / `differentiatus`, based on Latin `differentia`. Etymonline dates it to 1816 and notes its early mathematical use. Treat it as a learned borrowing, not a routine modern English `different + -iate` formation.
6. **`differentiation`** is the noun of action from `differentiate`. This is a well-supported immediate-base relationship.
7. **`differentiator`** is the agent/instrument noun from `differentiate + -or`; it is absent from Boku's active vocabulary and POS metadata.
8. **`differential`** is historically from Medieval Latin `differentialis`, based on Latin `differentia`. Its adjective and later mathematical noun senses should remain distinct. Do not infer a modern English `difference + -ial` edge without a relation policy that accommodates its borrowing history.
9. **`differentially`** is the regular adverb `differential + -ly`; absent from Boku.
10. **`differentiable`** is formed from `differentiate + -able`, especially established in mathematical usage; absent from Boku.
11. **`indifferent`** is an Old French/Latin borrowing, from Latin `indifferentem`, formed with negative `in-` + the participial form of `differre`. Its older meanings included impartial, equal, or neither one nor the other; modern "apathetic/unconcerned" is a semantic development.
12. **`indifference`** is historically from Latin `indifferentia`, an abstract noun based on `indifferent`; its English history includes neutrality/impartiality and later apathy. Preserve the borrowing history rather than forcing a new English `indifferent + -ence` edge.
13. **`indifferently`** is the regular English adverb `indifferent + -ly`; absent from Boku.

## Provisional relation map

- Historical borrowing/cognate cluster: `differ`, `different`, `difference`, `differentiate`, `differential`. Keep the Latin/Old French/Medieval Latin pathways and relation types distinct.
- English derivation: `different → differently`.
- English derivation: `differentiate → differentiation`.
- English derivation: `differentiate → differentiator`.
- English derivation: `differential → differentially`.
- English derivation: `differentiate → differentiable`.
- Historical borrowing: `indifferent` from Old French/Latin `indifferentem`; historical abstract noun `indifference` from Latin `indifferentia`.
- English derivation: `indifferent → indifferently`.

These are research conclusions, not approved graph edges. Participial morphology inside the Latin source forms does not mean English `different` is an inflection of `differ`.

## Boku data-integrity follow-up

The active vocabulary contains no `differ` row, while `word-metadata.json` contains `differ: { pos: ["verb"] }`. This may be a stale metadata entry or a vocabulary omission. Leave it unresolved until a dedicated reconciliation identifies the intended source of truth and verifies the word record. Do not silently repair either file during lexical research.

## Sources

- Etymonline, [differ](https://www.etymonline.com/word/differ): Old French/Latin borrowing and `dis- + ferre` origin.
- Etymonline, [different](https://www.etymonline.com/word/different): Latin participle/Old French borrowing history.
- Etymonline, [difference](https://www.etymonline.com/word/difference): Old French/Latin borrowing.
- Etymonline, [differentiate](https://www.etymonline.com/word/differentiate): Medieval Latin formation and early mathematical sense.
- Etymonline, [differentiation](https://www.etymonline.com/word/differentiation): noun of action from `differentiate`.
- Etymonline, [differential](https://www.etymonline.com/word/differential): Medieval Latin borrowing history.
- Etymonline, [indifferent](https://www.etymonline.com/word/indifferent): Old French/Latin `in-` formation and semantic history.
- Etymonline's [differentiation entry](https://www.etymonline.com/word/differentiation) links the verb and action noun; the Etymological Dictionary of Modern English, [differ entry](https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf), documents the shared historical source and borrowing distinctions.

## Decision boundary

No words were imported, no POS metadata was changed, and no graph edge or family membership was approved. The orphan `differ#verb` metadata entry is explicitly flagged for data-integrity review. Historical borrowing, modern derivation, and inflection remain separate.
