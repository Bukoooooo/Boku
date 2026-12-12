# Hold / behold / withhold / uphold lexical and POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** 49 unique spellings checked against the branch snapshot of `vocabulary.json` (10,865 rows) and `word-metadata.json` (11,423 keys).  
**Boundary:** Research only. No vocabulary, metadata, family graph, approvals, or `main` changes.

## Dataset reconciliation

- **5/49** checked spellings are active vocabulary rows.
- Four active rows belong to the hold/behold family; **threshold** is an unrelated lookalike control.
- All five active rows have POS metadata.
- **44/49** are absent from active vocabulary.
- One absent form, **uphold**, has a metadata-only POS record (`verb`).
- No candidate is approved for import or graph membership.

| Active spelling | POS metadata | Classification |
|---|---|---|
| hold | noun, verb | Core lexeme |
| held | adjective, verb | Irregular past / participle of hold |
| holder | noun | Agent noun from hold |
| behold | verb | Inherited Old English compound |
| threshold | noun | Unrelated historical word; control only |

## Absent spellings

The following 44 checked spellings have no active vocabulary row: `holds`, `holding`, `holden`, `holdable`, `holdability`, `holdout`, `hold-up`, `holdover`, `holdfast`, `holdback`, `holdall`, `holdership`, `beholds`, `beholding`, `beheld`, `beholder`, `beholden`, `beholdable`, `beholdingly`, `withhold`, `withholds`, `withholding`, `withheld`, `withholden`, `withholder`, `withholdable`, `uphold`, `upholds`, `upholding`, `upheld`, `upholden`, `upholder`, `upholdable`, `upholdingly`, `household`, `householder`, `householding`, `foothold`, `stronghold`, `handhold`, `holdsworth`, `upholster`, `upholsterer`, and `upholstery`.

**Metadata-only exception:** `uphold` has `["verb"]` in metadata but no active vocabulary row. It is not a searchable WordCard in this snapshot.

## Morphological and historical findings

### 1. hold, held, holden, holding, holder

The core verb is inherited from Old English `haldan/healdan`, a strong verb with historical past `heold` and participle `healden`. The modern past and participle is **held**. The older participle **holden** survives in archaic/legal contexts and in the lexicalized adjective **beholden**. `holding` is the regular `-ing` participle/verbal noun, while `holder` is an agent noun from the verb. The ship's **hold** is a separate word-history: Etymonline treats it as a 15th-century alteration of `holl` (“hull/compartment”), with its form and meaning influenced by the verb `hold`. Avoid assuming every sense of the noun derives from the verb. [Etymonline: hold](https://www.etymonline.com/word/hold)

### 2. behold and beholden

`behold` continues Old English `bihaldan/behealdan`, formed with `be-` + the old verb `haldan/healdan`. Its early sense included keeping something in view or giving it regard; the specifically visual sense is particularly English. `beheld` is its irregular past/participle, and `beholding` is the participle/verbal noun. `beholder` is an agent noun. `beholden` is now chiefly an adjective meaning obliged or indebted, but it preserves the older participial form `holden`; it should not be treated as a transparent modern productive `-en` derivative. [Etymonline: behold](https://www.etymonline.com/word/behold) [Etymonline: hold](https://www.etymonline.com/word/hold)

### 3. withhold

`withhold` is a historical compound of `with-` in its older “back/away” sense plus `hold`, attested from around 1200. Its modern inflectional forms include `withholds`, `withholding`, and `withheld`; an older participle `withholden` is also recorded. `withholder` is an agent noun. These are not independent derivational children of the unprefixed base unless the graph distinguishes compound formation from ordinary suffixation. [Etymonline: withhold](https://www.etymonline.com/word/withhold)

### 4. uphold

`uphold` is formed from `up` + `hold`, with senses including support, sustain, and maintain. Its inflectional forms are `upholds`, `upholding`, and `upheld`; older `upholden` is recorded. `upholder` is the agent noun. The base `uphold` is metadata-only in this Boku snapshot, while all other checked uphold forms are absent. The related word `upholster` has a more complicated history: it is a back-formation from `upholsterer`, which itself descends from Middle English `upholdester`; it should not be presented as a normal modern derivative of `hold`. [Etymonline: uphold](https://www.etymonline.com/word/uphold) [Etymonline: upholdester / upholsterer](https://www.etymonline.com/word/upholsterer)

### 5. Compounds and false friends

`holdout`, `hold-up`, `holdover`, `holdfast`, `holdback`, `holdall`, `foothold`, `stronghold`, and `handhold` are compound or phrasal formations with differing lexicalization histories. They should be represented as compounds/lexical formations rather than indiscriminately as suffixal derivatives. `household` and `householder` require separate lexical history review before graphing; spelling alone is insufficient.

**Threshold is not thresh + hold.** It comes from Old English forms such as `þrescold` and has a disputed/obscured second element. The apparent modern string `hold` is a folk-etymological resemblance, not evidence of membership in the hold family. This is a high-value false-positive test for any spelling-based family builder. [Oxford Etymologist: threshold](https://blog.oup.com/2015/02/threshold-word-origin-etymology/) [Etymonline: threshold](https://www.etymonline.com/word/threshold)

## Review conclusions

1. Keep inflectional forms distinct from derivation: `held`, `beheld`, `withheld`, `upheld`, and the `-ing` forms are verb forms, not separate suffixal derivations.
2. Preserve historical compounds: `behold`, `withhold`, and `uphold` each have distinct prefix histories and meanings.
3. Treat `holder`, `beholder`, `withholder`, and `upholder` as agent-noun formations based on their respective verbs, not as direct children of `hold` without intermediate-base labels.
4. Keep `beholden`'s lexicalized adjective sense and archaic participial history explicit.
5. Keep `threshold` out of the hold family despite its spelling.
6. Flag metadata-only `uphold` for ordinary data review; do not activate it automatically.
7. All inclusion and graph decisions remain pending human adjudication.

## Sources

- https://www.etymonline.com/word/hold
- https://www.etymonline.com/word/behold
- https://www.etymonline.com/word/withhold
- https://www.etymonline.com/word/uphold
- https://www.etymonline.com/word/upholsterer
- https://blog.oup.com/2015/02/threshold-word-origin-etymology/
- https://www.etymonline.com/word/threshold
