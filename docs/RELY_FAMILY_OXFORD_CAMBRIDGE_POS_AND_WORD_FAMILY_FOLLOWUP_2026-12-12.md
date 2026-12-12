# Rely-family Oxford/Cambridge POS and word-family follow-up

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research-only corroboration. No words, POS metadata, curated memberships, graph edges, approvals, or production data changed.

## Dictionary corroboration

| Form | Oxford/Cambridge evidence | POS |
|---|---|---|
| rely | Oxford | verb; Middle English borrowing through Old French *relier* from Latin *religare*. |
| reliable | Oxford and Cambridge | adjective |
| reliably | Oxford and Cambridge | adverb |
| reliability | Oxford and Cambridge | uncountable noun |
| unreliable | Oxford and Cambridge | adjective |
| unreliability | Oxford | uncountable noun |

Oxford's *rely* entry explicitly groups *reliable*, *unreliable*, *reliably*, *reliability*, *unreliability*, *reliance*, and *reliant* in one word family. The last two are not in the current six-form curated set; they are expansion candidates only, not approved additions.

## Layered derivation interpretation

- `rely#verb → reliable#adjective` (`-able`).
- `reliable#adjective → reliably#adverb` (`-ly`).
- `reliable#adjective → reliability#noun` (`-ity`).
- `reliable#adjective → unreliable#adjective` (`un-`).
- `unreliable#adjective → unreliability#noun` (`-ity`).
- Do not parse *rely* as English `re- + lie`; Oxford traces the verb through Old French and Latin.

## Exact Boku coverage and metadata-only anomaly

The existing coverage snapshot records *reliable* as the only active vocabulary entry in this curated family. *Rely* has a verb POS metadata record but no active vocabulary row, so it is metadata-only and must not be presented as an active searchable dictionary entry. *Reliably*, *reliability*, *unreliable*, and *unreliability* are absent from both active vocabulary and metadata.

This means the current active dataset has the derived adjective but lacks the family anchor and the remaining chain. Do not automatically import any missing form or render a complete card chain as if all entries exist.

## Sources

- Oxford Learner's Dictionaries: [rely](https://www.oxfordlearnersdictionaries.com/definition/english/rely), [reliable](https://www.oxfordlearnersdictionaries.co.uk/definition/english/reliable), [reliably](https://www.oxfordlearnersdictionaries.com/us/definition/english/reliably), [reliability](https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/reliability), [unreliability](https://www.oxfordlearnersdictionaries.com/definition/english/unreliability).
- Cambridge Dictionary: [reliable](https://dictionary.cambridge.org/us/dictionary/english/reliable), [unreliable](https://dictionary.cambridge.org/dictionary/english/unreliable), [reliability](https://dictionary.cambridge.org/dictionary/english/reliability).

All relations remain pending human review. No vocabulary or metadata changed.
