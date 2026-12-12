# Create curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Fifteen seed spellings, exact Boku vocabulary/POS reconciliation, and historical/immediate-base review.  
**Status:** Research-only. No production vocabulary, POS metadata, graph edges, approvals, or `main` changes.

## Exact Boku reconciliation

| Lemma | Active vocabulary | POS metadata |
|---|---:|---|
| `create` | Yes | verb |
| `creation` | Yes | noun |
| `creator` | Yes | noun |
| `creative` | Yes | adjective |
| `creatively` | No | None |
| `creativity` | Yes | noun |
| `recreate` | No | None |
| `recreation` | No | None |
| `recreational` | Yes | adjective |
| `recreationally` | No | None |
| `uncreative` | No | None |
| `uncreatively` | No | None |
| `uncreativeness` | No | None |
| `creationism` | No | None |
| `creationist` | No | None |

Six of fifteen seed spellings are active, all with POS metadata. The nine absent forms have no active POS metadata. The presence of `recreational` without the seed noun `recreation` is a coverage observation, not a reason to add the missing noun automatically.

## Historical and morphological findings

1. **`create`** entered English in the early 15th century from Latin `creatus`, the past participle of `creare` ("make, bring forth, produce"). It is a learned borrowing, not a native English derivation from a root `creat-`.
2. **`creation`** entered through Old French `creacion`, from Latin `creatio`, a noun of action based on `creare`. The shared Latin origin is historical; do not assume a simple modern English `create + -ion` edge without a relation policy for borrowed formations.
3. **`creator`** is an early borrowing through Anglo-French/Old French from Latin `creator`, not a newly coined English `create + -or` form. Its general sense "one who creates" broadened later.
4. **`creative`** is a transparent English formation from `create + -ive`. Its earlier meaning was "having the quality or function of creating"; the imaginative/artistic sense developed later.
5. **`creatively`** is the regular adverb `creative + -ly`.
6. **`creativity`** is formed from `creative + -ity`. Preserve the immediate base `creative`, not a direct `create + -ity` relationship.
7. **`recreate`** in the sense "create anew" is `re- + create`, attested from the 1580s. It is distinct in spelling, stress, and meaning from the older verb `recreate` meaning "refresh or restore".
8. **`recreation`** is a historical borrowing from Old French `recreacion`, from Latin `recreatio`, the noun of action of `recreare` ("refresh, restore, revive"). Its familiar amusement/leisure sense developed from "refreshment". A separate hyphenated/semantic form `re-creation` means creating anew. Do not collapse these two lexical histories into one edge.
9. **`recreational`** is formed from `recreation + -al`. Boku currently has this adjective but not the seed noun. The missing immediate base should remain a documented coverage gap.
10. **`recreationally`** is the regular adverb `recreational + -ly`.
11. **`uncreative`** is the negative adjective `un- + creative`; **`uncreatively`** is `uncreative + -ly`; **`uncreativeness`** is the abstract noun `uncreative + -ness`. These forms are absent from Boku.
12. **`creationism`** is `creation + -ism`, a doctrine noun attested in the 19th century. **`creationist`** is `creation + -ist`, a person noun/adjective associated with that doctrine. They form a related branch from `creation`, not from the adjective `creative`.

## Provisional relation map

- Historical borrowing cluster: `create`, `creation`, `creator` (Latin `creare/creatio/creator`, with Old French/Anglo-French transmission for the nouns).
- English derivation: `create → creative → creatively`.
- English derivation: `creative → creativity`.
- English prefixation: `creative → uncreative → uncreatively / uncreativeness`.
- English prefixation: `create → recreate` ("create anew", distinct from "refresh").
- Historical borrowing: `recreatio → recreation` ("refreshment/leisure").
- English derivation: `recreation → recreational → recreationally`.
- English derivation: `creation → creationism / creationist`.

These are research conclusions, not approved graph edges. Do not merge the two senses/histories of `recreate` and `recreation`. The Latin source relation between `create`, `creation`, and `creator` is not equivalent to three modern English suffixation edges.

## Data and sense cautions

- The active `recreational` entry lacks its immediate base `recreation` in the active seed set. Keep the graph candidate pending until the base's inclusion and sense policy are decided.
- `recreation` and `re-creation` need distinct sense-aware handling. One means refreshment/leisure; the other is the act/result of creating again.
- `recreate` likewise has a "refresh" verb and a "create anew" verb. A spelling-only family graph would conflate them.
- `creationism` and `creationist` are conceptually and morphologically based on `creation`; do not attach them to `creative` simply because the spellings overlap.

## Sources

- Etymonline, [create](https://www.etymonline.com/word/create): Latin `creare` and `creatus` history.
- Etymonline, [creation](https://www.etymonline.com/word/creation): Old French/Latin borrowing and noun-of-action history.
- Etymonline, [creator](https://www.etymonline.com/word/creator): Anglo-French/Old French and Latin borrowing.
- Etymonline, [creative](https://www.etymonline.com/word/creative): English `create + -ive` formation.
- Etymonline, [recreation](https://www.etymonline.com/word/recreation): historical `recreatio` borrowing and distinction from "re-creation".
- Etymonline, [creationism](https://www.etymonline.com/word/creationism): `creation + -ism` formation and history.
- Etymonline's [recreation search results](https://www.etymonline.com/search?q=recreation): distinguishes `recreate` "refresh" from `re-create` "create anew", and records `recreational` / `recreationally`.
- *An Etymological Dictionary of Modern English*, [create-family entry](https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf): historical Latin formations and the English creative/creativity branch.

## Decision boundary

No words were imported, no POS metadata was changed, and no graph edge or family membership was approved. This report preserves the two distinct recreate/recreation histories and the current `recreational` base-coverage gap.
