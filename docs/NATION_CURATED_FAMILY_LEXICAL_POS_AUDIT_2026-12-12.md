# Nation curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Fifteen seed spellings, exact Boku vocabulary/POS reconciliation, and source-backed historical/immediate-base review.  
**Status:** Research-only. No production vocabulary, POS metadata, graph edges, approvals, or `main` changes.

## Exact Boku reconciliation

| Lemma | Active vocabulary | POS |
|---|---:|---|
| `nation` | Yes | noun |
| `national` | Yes | adjective, noun |
| `nationally` | No | None |
| `nationality` | Yes | noun |
| `nationalism` | Yes | noun |
| `nationalist` | Yes | adjective, noun |
| `international` | Yes | adjective, noun |
| `internationally` | No | None |
| `internationalism` | No | None |
| `internationalist` | No | None |
| `nationalize` | No | None |
| `nationalization` | No | None |
| `denationalize` | No | None |
| `denationalization` | No | None |
| `nationhood` | No | None |

Six of fifteen seed spellings are active, and all six have POS metadata. Nine are absent from both active vocabulary and POS metadata. Preserve both POS values for `national`, `nationalist`, and `international`.

## Historical and morphological findings

1. **`nation`** entered Middle English around 1300 through Old French `nacion` and directly from Latin `nationem/natio`, "birth, origin, race, people". Its political sense as a sovereign or organized political community became prominent later. This is a historical borrowing, not an English derivative.
2. **`national`** is recorded from the 1590s through French `national`, and also transparently analyzed as `nation + -al`. It later developed a noun use meaning a citizen/member of a nation. Retain adjective and noun senses separately.
3. **`nationally`** is the regular adverb `national + -ly`.
4. **`nationality`** is historically connected to French `nationalité` and English `national + -ity`; its senses include national character, identity/citizenship, and a people or ethnic group. Keep its history and sense development rather than assuming a single narrow "citizenship" meaning.
5. **`nationalist`** is formed from `national + -ist`, first recorded in the early 18th century. It has both noun and adjective uses in modern English.
6. **`nationalism`** is formed from `nationalist + -ism` (also influenced by French `nationalisme`), and developed in modern political discourse. Do not derive it directly from `nation` if the immediate-base graph is intended to record attested word formation.
7. **`international`** was coined by Jeremy Bentham in 1780 from `inter- + national`. Its original use was in legal discussion of relations between nations. Its noun use is a later lexicalization and must remain distinct from the adjective.
8. **`internationally`** is the regular adverb `international + -ly`.
9. **`internationalism`** is formed from `international + -ism`, denoting a principle or movement emphasizing cooperation/relations across nations. It is absent from Boku.
10. **`internationalist`** is formed from `international + -ist`, for a person or position associated with internationalism; absent from Boku.
11. **`nationalize`** is recorded from 1794 as `national + -ize`, probably modeled on French `nationaliser`. The later sense "bring under state control" is not its original sense.
12. **`nationalization`** is the noun of action from `nationalize` (with spelling variant `nationalisation`).
13. **`denationalize`** is from French `dénationaliser`, analyzable as `de- + nationalize`; its later economic sense "transfer from public to private ownership" is distinct from the earlier loss/removal of nationality.
14. **`denationalization`** is the noun of action from `denationalize`.
15. **`nationhood`** is the transparent English abstract noun `nation + -hood`, "the state or condition of being a nation".

## Provisional relation map

- Historical borrowing: Old French/Latin `nacion/natio → nation`.
- English derivation: `nation → national → nationally`.
- French-influenced / English derivation: `national → nationality`.
- English derivation: `national → nationalist → nationalism`.
- English compounding/prefixation: `inter- + national → international → internationally / internationalism / internationalist`.
- English derivation: `national → nationalize → nationalization`.
- French-influenced English prefixation: `de- + nationalize → denationalize → denationalization`.
- English derivation: `nation → nationhood`.

These are research conclusions, not approved graph edges. The `nationality` and `nationalize` histories include French influence; `international` has a documented coinage attribution to Bentham. Preserve the source's nuance rather than representing all forms as purely native English coinages.

## Dataset coverage observations

- Boku includes `international` but not its likely adverb `internationally` or related `internationalism` / `internationalist`.
- Boku includes `national`, `nationality`, `nationalism`, and `nationalist`, but not `nationally`, `nationalize`, or `nationalization`.
- These are coverage gaps only. No absent form is automatically approved for import.
- The noun/adjective ambiguity in `national`, `nationalist`, and `international` should be represented at the sense/POS layer, not duplicated as unrelated spellings.

## Sources

- Etymonline, [nation](https://www.etymonline.com/word/nation): Old French/Latin origin and semantic development.
- Etymonline, [national](https://www.etymonline.com/word/national): French source, `nation + -al`, noun use, and `international` coinage by Bentham.
- Etymonline, [nationalist](https://www.etymonline.com/word/nationalist): `national + -ist` formation and history.
- Etymonline, [nationalism](https://www.etymonline.com/word/nationalism): `nationalist + -ism` formation and French influence.
- Etymonline, [nationalize](https://www.etymonline.com/word/nationalize): `national + -ize`, French model, and semantic history.
- Etymonline, [nationality](https://www.etymonline.com/word/nationality): French-influenced history and sense development.
- Etymonline, [nationhood](https://www.etymonline.com/word/nationhood): `nation + -hood`.
- Etymological Dictionary of Modern English, [nation-family entry](https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf): historical relationships among national, nationalism, nationality, nationalize, denationalize, and international.

## Decision boundary

No words were imported, no POS metadata was changed, and no graph edge or family membership was approved. The report distinguishes borrowing, French-influenced formations, and modern English derivation while preserving POS and sense differences.
