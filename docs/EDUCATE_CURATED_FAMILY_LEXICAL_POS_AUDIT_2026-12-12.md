# Educate curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Thirteen seed spellings, exact Boku vocabulary/POS reconciliation, and source-backed historical/immediate-base review.  
**Status:** Research-only. No production vocabulary, POS metadata, graph edges, approvals, or `main` changes.

## Exact Boku reconciliation

| Lemma | Active vocabulary | POS metadata |
|---|---:|---|
| `educate` | Yes | verb |
| `education` | Yes | noun |
| `educational` | Yes | adjective |
| `educationally` | No | None |
| `educator` | Yes | noun |
| `educative` | No | None |
| `educability` | No | None |
| `educable` | No | None |
| `uneducated` | No | None |
| `miseducation` | No | None |
| `miseducate` | No | None |
| `reeducate` | No | None |
| `reeducation` | No | None |

Four of thirteen seed spellings are active, and all four have POS metadata. The remaining nine have no active vocabulary row or POS metadata.

## Historical and morphological findings

1. **`educate`** entered English in the mid-15th century from Latin `educatus`, the past participle of `educare` ("bring up, rear, educate"). The Latin verb is related to, and often analyzed alongside, `educere` ("lead out"), from `ex-` + `ducere`. Avoid presenting the popular "draw out the mind" explanation as settled etymology.
2. **`education`** entered through French and directly from Latin `educationem`, a noun of action from the past-participial stem of `educare`. It is historically a borrowing, not a routine modern English `educate + -ion` coinage.
3. **`educational`** is formed from `education + -al`. Its immediate base is the noun `education`, not the verb `educate`.
4. **`educationally`** is the regular adverb `educational + -ly`.
5. **`educator`** is historically from Latin `educator`, an agent noun based on `educare`; it is a borrowing rather than an automatically approved English `educate + -or` edge.
6. **`educative`** is recorded as formed from the Latin participial stem `educat-` + `-ive`. Treat its historical formation separately from a simple modern English `educate + -ive` analysis.
7. **`educable`** entered English from French `éducable`, related to `educate + -able`. **`educability`** is based on `educable + -ity`, not directly on `educate`.
8. **`uneducated`** is `un- + educated`, with `educated` the past-participial adjective of `educate`. Preserve the adjective/participle distinction.
9. **`miseducate`** is a negative/mis- prefixed verb formation from `educate`; **`miseducation`** is its associated noun. These are English formations, distinct from the historical borrowing `education`.
10. **`reeducate`** (also written `re-educate`) is `re- + educate`, "educate anew or again". **`reeducation`** is the corresponding noun formation. Preserve the hyphenated and closed spellings as orthographic variants, not separate family roots.

## Provisional relation map

- Historical borrowing: Latin `educare/educatio/educator` → English `educate`, `education`, `educator` (keep each entry's transmission history distinct).
- English derivation: `education → educational → educationally`.
- Learned/Latin-stem formation: `educat- + -ive → educative` (do not assume an ordinary modern English suffix edge).
- French-related formation: `educate → educable → educability` (retain French transmission for `educable`).
- Participial adjective: `educate → educated`; negative adjective: `un- + educated → uneducated`.
- English prefixation: `mis- + educate → miseducate`; related noun `miseducation).
- English prefixation: `re- + educate → reeducate`; related noun `reeducation).

These are research conclusions, not approved graph edges. Inflected forms such as `educates`, `educated`, and `educating` must remain separate from lexical derivation. The noun `education` is historically borrowed, while `miseducation` is an English prefixed formation; do not flatten both into one suffixal pathway.

## Sources

- Etymonline, [educate](https://www.etymonline.com/word/educate): Latin `educare` origin and relation to `educere`.
- Etymonline, [education](https://www.etymonline.com/word/education): French/Latin borrowing and noun-of-action history.
- Etymonline, [educational](https://www.etymonline.com/word/educational): `education + -al`.
- Etymonline, [educator](https://www.etymonline.com/word/educator): Latin agent noun and historical meanings.
- Etymonline, [educative](https://www.etymonline.com/word/educative): Latin participial stem + `-ive`.
- Etymonline, [educable](https://www.etymonline.com/word/educable) and [educability](https://www.etymonline.com/word/educability): French-related adjective and `-ity` noun.
- Etymonline, [uneducated](https://www.etymonline.com/word/uneducated): `un- +` past-participial adjective.
- Etymonline, [re-educate](https://www.etymonline.com/word/re-educate): `re- + educate` formation and related re-education.

## Decision boundary

No words were imported, no POS metadata was changed, and no graph edge or family membership was approved. The report distinguishes borrowed `education` and `educator` from later English derivations and keeps participial forms separate.
