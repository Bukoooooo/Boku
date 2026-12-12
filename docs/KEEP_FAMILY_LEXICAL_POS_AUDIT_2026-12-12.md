# Keep-family lexical and POS audit (2026-12-12)

## Scope and method

This research-only audit checks 47 unique spellings/expressions against the exact `vocabulary.json` and `word-metadata.json` snapshots on `research/word-family-expansion-2026-12-09`. Active status requires an exact vocabulary row. Metadata-only records are counted separately. Candidate forms include inflections, suffixal derivatives, compounds, phrasal forms, and spelling controls.

## Dataset reconciliation

- Unique candidates checked: **47**.
- Active vocabulary entries: **4**.
- Active entries with POS metadata: **4 of 4**.
- Absent from active vocabulary: **43**.
- Metadata-only candidates: **0**.

### Active entries and POS

| Word | POS metadata |
|---|---|
| `keep` | noun, verb |
| `keeping` | noun, verb |
| `keeper` | noun |
| `housekeeper` | noun |

### Absent candidates

`keeps`, `kept`, `keepers`, `keepable`, `keepability`, `kept-up`, `keep-up`, `keepup`, `keep-down`, `keepdown`, `keepsake`, `keepsakes`, `housekeep`, `housekeeping`, `housekeepers`, `housekept`, `bookkeeping`, `bookkeeper`, `bookkeepers`, `bookkept`, `well-kept`, `ill-kept`, `unkept`, `overkeep`, `underkeep`, `miskeep`, `keepership`, `keeperless`, `keepworthy`, `keptness`, `keptly`, `kept-on`, `keep-on`, `keep out`, `keep-off`, `keepoff`, `keep-out`, `keep-in`, `keep-away`, `keepaway`, `keep-safe`, `keepsafe`, `keep-sake`.

## Morphological and historical findings

1. **`keep` is inherited, not transparently segmented in modern English.** Middle English `kepen` continues late Old English `cepan`, with senses including seize/hold, seek after, observe, and attend to. Its deeper origin remains uncertain. The word is both a verb and a noun; the noun has developed senses such as care/maintenance, provisions, and a castle's central stronghold.
2. **`kept` is the irregular past tense and past participle** of `keep`. It should be modeled as an inflection, while recognizing adjectival uses such as `well-kept` and `ill-kept` at the phrase/compound level. It is absent from Boku's active vocabulary in this snapshot.
3. **`keeping` has both verbal/gerund and noun uses.** The active Boku POS metadata correctly records noun and verb.
4. **`keeper` is an agent noun** formed from `keep + -er`, attested from around 1300. It also functions as the second element in compounds such as `housekeeper` and `bookkeeper`.
5. **`housekeeper` is a compound** of `house + keeper`, not a direct suffixal derivative of `keep`. Etymonline records `housekeeper` from the mid-15th century; `housekeeping` is recorded from the 1540s and may be a back-formation from `housekeeper`. The verb `housekeep` is later, from 1842, and is described as a back-formation.
6. **`bookkeeper` is `book + keeper`**, formed after the phrase “keep books.” `Bookkeeping` is the activity noun; `bookkeep` is a later back-formation. This is a compound family nested under the broader `keep` history, not a simple direct derivative chain `keep → bookkeeper`.
7. **`keepsake` is an unusual compound** formed from `keep + sake`, on the model of `namesake`, literally an object kept for the sake of its giver. The relation is compound/phrase-like, not suffixal derivation.
8. **`keepable` is a documented adjective** formed from `keep + -able`; `keepability` is a plausible further noun but needs direct headword and usage verification before inclusion. Neither is active in Boku.
9. **Phrasal verbs and phrase-derived nouns** must remain distinct from ordinary derivatives. `keep up`, `keep off`, `keep out`, `keep on`, and `keep away` are verbal phrases with their own senses. `keep-away` is also a noun for the game, derived from the verbal phrase. Orthographic variants such as `keepup` / `keep-off` should not be assumed to be established headwords.
10. **`upkeep` and `unkept`** are established related forms in the wider lexicographic record. `upkeep` is a lexicalized noun with a prefixal/historical formation; `unkept` is a negative participial adjective. Both were outside the checked active dataset. They should be separately researched before family approval rather than inferred from productive-looking morphology.
11. **Do not overgenerate prefixal candidates.** `overkeep`, `underkeep`, and `miskeep` are interpretable but were not established by the sources consulted as ordinary current headwords. Keep them unapproved pending direct lexical evidence.

## Data and modeling recommendations

- Preserve the active POS for `keep`, `keeping`, `keeper`, and `housekeeper`.
- Model `kept` as the irregular inflection of `keep`, with adjectival senses separately represented when supported.
- Model `keeper` as an agent noun from `keep`.
- Model `housekeeper` and `bookkeeper` as compounds whose second element is `keeper`, not as direct suffixal derivations from `keep`.
- Treat `housekeeping` as a lexicalized noun with the documented possible back-formation relationship; treat `bookkeeping` as the activity noun of `bookkeep` / the phrase `keep books`.
- Treat `keepsake` as a compound from `keep + sake`.
- Keep phrasal verbs, phrase-derived nouns, and orthographic variants distinct.
- Do not import absent candidates or create graph edges based on spelling similarity alone.

## Sources

- Etymonline, keep: https://www.etymonline.com/word/keep
- Etymonline, keeper: https://www.etymonline.com/word/keeper
- Etymonline, keepsake: https://www.etymonline.com/word/keepsake
- Etymonline, housekeeping: https://www.etymonline.com/word/housekeeping
- Etymonline, bookkeeper: https://www.etymonline.com/word/bookkeeper
- Etymonline, keepable and keep-away entries: https://www.etymonline.com/word/keep
- H. W. Fowler / C. T. Onions, *The Oxford Dictionary of English Etymology*, entry “keep” (search-indexed extract): https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf

## Review boundary

This is a targeted lexical/POS and morphology audit, not an exhaustive dictionary survey. Candidate absence does not prove invalidity; external attestation does not approve a word for Boku. No vocabulary, metadata, family membership, graph edge, approval, production data, or `main` changes were made.
