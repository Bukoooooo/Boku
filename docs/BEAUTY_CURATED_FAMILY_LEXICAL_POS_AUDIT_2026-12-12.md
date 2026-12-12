# Beauty curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Seven seed spellings, exact Boku vocabulary/POS reconciliation, and review of existing morphology annotations.  
**Status:** Research-only. No production vocabulary, POS metadata, graph edges, approvals, or `main` changes.

## Exact Boku reconciliation

| Lemma | Boku status | POS | Morphology metadata |
|---|---|---|---|
| `beauty` | Active | noun | None |
| `beautiful` | Active | adjective | Verified suffix annotation: `-ful` |
| `beautifully` | Active | adverb | Verified suffix annotations: `-ful`, `-ly` |
| `beautify` | Absent | No active POS metadata | None |
| `beautification` | Absent | No active POS metadata | None |
| `beautician` | Absent | No active POS metadata | None |
| `beauteous` | Absent | No active POS metadata | None |

All three active seed words have POS metadata. The two existing morphology records for `beautiful` and `beautifully` are marked verified. Their stored suffix offsets align with the exact spellings: `ful` occupies zero-based half-open offsets [6, 9), and `ly` in `beautifully` occupies [9, 11). These annotations are orthographic/morphological segmentation data, not proof of graph edges or full base-word segmentation.

## Etymology and immediate-base findings

1. **`beauty`** is a historical borrowing through Anglo-French/Old French `beute/biauté`, ultimately from Vulgar Latin `bellitas` and Latin `bellus`. It is not a modern English derivative formed from an English adjective `beau`.
2. **`beautiful`** is an English formation from `beauty + -ful`. The spelling changes the final `y` of `beauty` to `i` before `-ful`; do not mistake the visible string `beauti-` for an independent root.
3. **`beautifully`** is formed from `beautiful + -ly`. The existing morphology annotation marks both suffixes in the complete form. The immediate derivational base for the adverb is `beautiful`, not directly `beauty`.
4. **`beautify`** is an English verb from `beauty + -fy`, meaning to make beautiful. It is absent from Boku's active vocabulary and POS metadata.
5. **`beautification`** is the noun for the act of making beautiful. Sources describe it as `beauty + -fication` and also relate it to the verb `beautify`. Preserve the possible direct formation and verb-based analysis rather than silently selecting a single immediate base.
6. **`beautician`** is a 20th-century English occupational noun formed from `beauty` with an ending modeled on `technician`. Avoid treating `-ician` as a fully productive suffix with no constructional history.
7. **`beauteous`** is an English adjective from `beauty + -ous`, historically older than `beautiful` and now largely poetic or literary.

## Provisional relation map

- Borrowing history: Anglo-French/Old French `beauté` → English `beauty` (historical borrowing, not English suffixal derivation).
- English derivation: `beauty → beautiful` (`-ful`, with spelling alternation).
- English derivation: `beautiful → beautifully` (`-ly`).
- English derivation: `beauty → beautify` (`-fy`).
- Competing analyses for `beautification`: `beauty + -fication` and a noun formation associated with `beautify`.
- English derivation: `beauty → beautician` (occupational formation modeled on `technician`).
- English derivation: `beauty → beauteous` (`-ous`).

These are research conclusions, not approved graph edges. Inflected forms such as `beautified` and `beautifying` must be separated from lexical derivation.

## Decision and validation notes

- The active Boku spelling `beautifully` has verified morphological annotations, but the annotation alone does not establish the graph edge. Its immediate base is `beautiful`.
- The absent forms `beautify`, `beautification`, `beautician`, and `beauteous` are research candidates only. No searchable WordCards or graph edges should be created without a separate inclusion and human-review decision.
- Preserve the two analyses of `beautification` for adjudication.
- Do not merge spelling chunks, morphological segmentation, and derivational family membership into one field.

## Sources

- Etymonline, [beauty](https://www.etymonline.com/word/beauty): Anglo-French/Old French and Latin borrowing history.
- Etymonline, [beautiful](https://www.etymonline.com/word/beautiful): `beauty + -ful` formation and spelling.
- Etymonline, [beautify](https://www.etymonline.com/word/beautify): `beauty + -fy` formation.
- Etymonline, [beautification](https://www.etymonline.com/word/beautification): noun formation from beauty and `-fication`.
- Etymonline, [beautician](https://www.etymonline.com/word/beautician): occupational formation modeled on `technician`.
- Etymonline, [beauteous](https://www.etymonline.com/word/beauteous): `beauty + -ous` formation and usage.
- Cambridge Dictionary, [adjective forms](https://dictionary.cambridge.org/us/grammar/british-grammar/adjectives-forms) and [adverb forms](https://dictionary.cambridge.org/grammar/british-grammar/adverbs-forms): references already recorded in Boku's verified morphology metadata for `beautiful` and `beautifully`.

## Decision boundary

No words were imported, no POS or morphology metadata was changed, and no graph edge or family membership was approved. This report is a research record only.
