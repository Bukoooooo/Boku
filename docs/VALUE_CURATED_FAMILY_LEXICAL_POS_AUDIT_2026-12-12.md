# Value curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Fifteen seed spellings, exact Boku vocabulary/POS reconciliation, and source-backed historical/immediate-base review.  
**Status:** Research-only. No production vocabulary, POS metadata, graph edges, approvals, or `main` changes.

## Exact Boku reconciliation

| Lemma | Active vocabulary | POS metadata |
|---|---:|---|
| `value` | Yes | noun, verb |
| `valuable` | Yes | adjective, noun |
| `valuably` | No | None |
| `valuation` | Yes | noun |
| `valuate` | No | None |
| `valuator` | No | None |
| `valueless` | No | None |
| `devalue` | No | None |
| `devaluation` | Yes | noun |
| `revalue` | No | None |
| `revaluation` | No | None |
| `invaluable` | No | None |
| `invaluably` | No | None |
| `under-value` | No | None |

Four of fourteen unique spellings are active, all with POS metadata. The seed included `value-less` and `under-value` as hyphenated forms; the standard closed spelling `valueless` is treated as a separate candidate, and `under-value` remains a spelling variant requiring normalization before any inclusion decision. The active `devaluation` entry has no active `devalue` verb base.

## Historical and morphological findings

1. **`value`** as a noun entered English around 1300 from Old French `value`, the feminine past participle of `valoir` ("be worth"), ultimately Latin `valere` ("be strong, be well, be worth"). The verb entered English in the mid-15th century from Anglo-French `valuer` or by conversion from the noun. Keep noun and verb senses distinct.
2. **`valuable`** is formed from the verb `value + -able`, recorded from the 1580s. It later developed a noun use, often plural `valuables`; retain adjective and noun POS separately.
3. **`valuably`** is the regular adverb `valuable + -ly`; absent from Boku.
4. **`valuation`** entered English through French `valuation`, a noun of action from `valuer` and Old French `valoir`. It is historically a borrowing, not a simple newly coined English `value + -ation` edge.
5. **`valuate`** is a verb meaning to estimate value; it is historically associated with the French/Latin-derived valuation family. It should not be assumed as the immediate base of Boku's `valuation`, because the noun predates modern English use of `valuate` and has a French source.
6. **`valuator`** is an agent noun from `valuate` / `value` in specialized usage. It is absent from Boku and needs dictionary/source verification for its intended sense before import.
7. **`valueless`** is `value + -less`, recorded from the 1590s. An older literary sense could mean "priceless/invaluable", while the dominant modern sense is "worthless". Preserve this historical semantic reversal if it is included.
8. **`devaluation`** is recorded from 1898, analyzed as `de- + valuation`; its currency-specific sense is recorded from 1914. A separate formation history describes it through the earlier verb `devaluate` + `-ion`. Keep this competing analysis visible.
9. **`devalue`** is recorded from 1918 and is described by Etymonline as a back-formation from `devaluation`; other reference accounts allow formation from `de- + value` or shortening of earlier `devaluate`. Do not assume the noun is derived from the later verb.
10. **`revalue`** is `re- + value`, "value again or differently". It is a transparent English prefix formation.
11. **`revaluation`** is attested in the 1610s as a second or repeated valuation. Etymonline analyzes it as `re- + valuation`; another account records a competing analysis after `revalue`. Keep the noun's earlier attestation and competing immediate-base analyses.
12. **`invaluable`** has a historically important ambiguity. Its earliest sense, "above value, too valuable for exact estimate", is analyzed as `in- + value + -able`; from the 17th century it was also used in the sense "without value/worthless", by `in- + valuable`. The modern dominant sense is "extremely valuable". Do not assign a single negative meaning from the prefix alone.
13. **`invaluably`** is the adverb from `invaluable + -ly`; absent from Boku.
14. **`undervalue` / `under-value`** is a prefix/particle formation meaning to value too low or insufficiently. Normalize hyphenated and closed spellings against the project's lemma policy; the supplied hyphenated seed form is absent from the active vocabulary.

## Provisional relation map

- Historical borrowing: Old French `value` → English noun `value`; verb `value` develops through Anglo-French `valuer` and/or conversion.
- English derivation: `value` (verb) → `valuable` → `valuably`.
- Historical borrowing: French `valuation` → English `valuation`.
- English derivation: `value + -less → valueless`.
- Competing historical analyses: `de- + valuation → devaluation`, or `devaluate + -ion`; later `devalue` may be a back-formation from the noun.
- English prefixation: `re- + value → revalue`; `re- + valuation → revaluation` (with a competing revalue-based analysis).
- Sense-dependent formation: `in- + value + -able → invaluable` ("beyond estimate"), later also `in- + valuable` ("without value").
- English prefix/particle formation: `under- + value → undervalue`.

These are research conclusions, not approved graph edges. The noun `valuation` is French-derived, and `devalue` may be a back-formation from `devaluation`, so a simple verb-first family tree would be historically misleading.

## Dataset coverage and integrity observations

- Boku contains `devaluation` but not `devalue` or `devaluate`. This is not necessarily an error: the noun is historically earlier than `devalue`.
- The active `valuable` record has both adjective and noun POS. The noun sense is a lexicalized conversion, not a separate spelling.
- Normalize `value-less` and `under-value` according to the dataset's spelling policy before deciding whether they are missing lemmas or merely variant spellings.
- No absent word is automatically approved for import.

## Sources

- Etymonline, [value](https://www.etymonline.com/word/value): Old French noun and Anglo-French verb histories.
- Etymonline, [valuable](https://www.etymonline.com/word/valuable): `value + -able` and noun use.
- Etymonline, [valuation](https://www.etymonline.com/word/valuation): French borrowing and noun-of-action origin.
- Etymonline, [valueless](https://www.etymonline.com/word/valueless): `value + -less` and semantic history.
- Etymonline, [devaluation](https://www.etymonline.com/word/devaluation): `de- + valuation` and currency sense.
- Etymonline, [devalue](https://www.etymonline.com/word/devalue): back-formation account.
- Etymonline, [revaluation](https://www.etymonline.com/word/revaluation): `re- + valuation` and competing revaluate history.
- Etymonline, [invaluable](https://www.etymonline.com/word/invaluable): early "above value" sense and later negative sense.
- Etymological Dictionary of Modern English, [value-family entry](https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf): broader value/devalue/revalue and related forms.

## Decision boundary

No words were imported, no POS metadata was changed, and no graph edge or family membership was approved. The report preserves the historical French borrowing of `valuation`, the back-formation possibility for `devalue`, and the two historically different senses of `invaluable`.
