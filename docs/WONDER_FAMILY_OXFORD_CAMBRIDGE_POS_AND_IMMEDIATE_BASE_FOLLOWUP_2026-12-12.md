# Wonder-family Oxford/Cambridge POS and immediate-base follow-up

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research-only corroboration. No words, POS metadata, curated memberships, graph edges, approvals, or production data changed.

## Dictionary corroboration

| Form | Dictionary evidence | POS and interpretation |
|---|---|---|
| wonder | Oxford and Cambridge | Noun and verb, with distinct senses. Keep separate POS nodes. |
| wonderful | Oxford and Cambridge | Adjective; Oxford traces it to Old English *wunderfull*, from *wonder* + *-ful*. |
| wonderfully | Oxford and Cambridge | Adverb, based on the adjective *wonderful*. |
| wonderment | Oxford and Cambridge | Uncountable noun. Existing etymological evidence identifies the verb *wonder* as its immediate base. |

## Immediate-base structure

- `wonder#noun → wonderful#adjective → wonderfully#adverb`.
- `wonder#verb → wonderment#noun`.
- Do not attach *wonderment* only to the noun sense of *wonder*.
- Preserve the noun/verb split for *wonder* even though Boku's current metadata also records an adjective POS for the same spelling. The adjective record requires its own sense-level validation; the cited entries here confirm noun and verb uses, not the application's adjective sense.

## Exact Boku coverage retained

The current coverage snapshot records *wonder* as active with noun, verb, and adjective POS metadata. *Wonderful* has an adjective metadata record but is absent from active vocabulary, so it is metadata-only, not a searchable Boku entry. *Wonderfully* and *wonderment* are absent from both active vocabulary and POS metadata.

The current active dataset therefore has the anchor but not the adjective intermediate needed for a complete searchable *wonder → wonderful → wonderfully* chain. Do not silently import the missing forms or render a complete chain as if all cards exist.

## Sources

- Oxford Learner's Dictionaries: [wonder (noun)](https://www.oxfordlearnersdictionaries.com/us/definition/english/wonder_2), [wonderful](https://www.oxfordlearnersdictionaries.co.uk/definition/english/wonderful), [wonderfully](https://www.oxfordlearnersdictionaries.com/definition/english/wonderfully), [wonderment](https://www.oxfordlearnersdictionaries.com/definition/english/wonderment).
- Cambridge Dictionary: [wonder](https://dictionary.cambridge.org/dictionary/english/wonder), [wonderful](https://dictionary.cambridge.org/dictionary/english/wonderful), [wonderment](https://dictionary.cambridge.org/us/dictionary/english/wonderment).

All relations remain pending human review. No vocabulary or metadata changed.
