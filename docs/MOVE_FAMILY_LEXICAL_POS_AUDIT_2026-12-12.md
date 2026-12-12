# Move family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Move-family seed forms and closely related lexical derivatives, reconciled against the exact active Boku vocabulary and POS metadata snapshots.  
**Status:** Research-only. No words, POS metadata, family memberships, graph edges, human decisions, approvals, production data, or `main` changes.

## Exact Boku reconciliation

Snapshot files: `vocabulary.json` (10,865 entries; blob `24748b12af356bd3e65ab2fd35c411a7eadcfecb`) and `word-metadata.json` (11,423 records; blob `1ece540d0e49e6449339f90f694cc4792bdd6038`).

| Spelling | Active vocabulary | POS metadata | POS / note |
|---|---:|---:|---|
| move | yes | yes | noun, verb |
| movement | yes | yes | noun |
| moved | yes | yes | adjective, verb |
| moving | yes | yes | adjective, noun, verb |
| movable | no | no | adjective candidate |
| moveable | no | no | spelling variant of movable |
| movability | no | no | noun |
| movably | no | no | adverb |
| immovable | no | no | adjective |
| immovably | no | no | adverb |
| immovability | no | no | noun |
| unmovable | no | no | adjective |
| unmovably | no | no | adverb |
| remove | yes | yes | noun, verb |
| removal | yes | yes | noun |
| removable | no | no | adjective |
| removed | yes | yes | adjective, verb |
| remover | no | no | noun candidate; source/POS confirmation incomplete |
| removalist | no | no | noun |
| unmoved | no | no | adjective / participial form |

All four active forms have POS metadata. The absent forms have no metadata-only records in this snapshot. Absence is a coverage observation, not a recommendation to import.

## Lexical and morphological findings

1. **move / movement / movable:** *move* entered English through Anglo-French/Old French from Latin *movere*. *Movement* is a historical Old French / Medieval Latin borrowing, not a safe automatic modern English `move + -ment` edge. *Movable* (also *moveable*) likewise entered through Old French; a surface English `move + -able` reanalysis is possible, but must not erase the borrowing history. [Etymonline: move and movable](https://www.etymonline.com/word/movable); [Wiktionary: movable](https://en.wiktionary.org/wiki/movable).
2. **movability:** Wiktionary explicitly analyzes the noun as `move + -ability`. This is a useful example where the modern English formation can be retained alongside the older French borrowing history of *movable*. Do not force the only immediate base to be *movable* without recording the source's analysis. [Wiktionary: movability](https://en.wiktionary.org/wiki/movability).
3. **movably:** The adverb is explicitly `movable + -ly`; it is not an inflection. [Wiktionary: movably](https://en.wiktionary.org/wiki/movably).
4. **immovable / immovably / immovability:** *Immovable* is historically assimilated negative `in- + movable`. *Immovably* is based on *immovable*; *immovability* is explicitly *immovable + -ity*. Preserve these as separate adjective, adverb, and noun nodes. [Etymonline: immovable](https://www.etymonline.com/word/immovable); [Etymonline: immovability](https://www.etymonline.com/word/immovability); [Wiktionary: immovably](https://en.wiktionary.org/wiki/immovably).
5. **unmovable / unmovably:** *Unmovable* is a distinct lexical formation with `un- + movable`, and *unmovably* is `unmovable + -ly`. Although *unmovable* is near-synonymous with *immovable*, do not merge the spellings or their immediate-base paths. [Etymonline: unmovable](https://www.etymonline.com/word/unmovable); [Wiktionary: unmovably](https://en.wiktionary.org/wiki/unmovably).
6. **remove / removal / removable:** *Remove* is a borrowing from Old French *removoir*, ultimately Latin *re- + movere*; this is historical Latin morphology, not a modern English `re- + move` derivation. *Removal* is a noun formed from *remove*; *removable* is explicitly *remove + -able*. [Etymonline: remove](https://www.etymonline.com/word/remove); [Etymonline: removable](https://www.etymonline.com/word/removable).
7. **remover:** The noun is attested in historical lexical listings, but this pass did not secure a sufficiently direct contemporary dictionary/POS source for its exact senses and immediate formation. Keep the candidate pending; do not infer an approved edge solely from `remove + -er`. [Historical dictionary scan](https://upload.wikimedia.org/wikipedia/commons/9/98/A_dictionary_of_etymology_of_the_English_language%2C_and_of_English_synonymes_and_paronymes_%28IA_dictionaryofetym00oswarich%29.pdf#page=348).
8. **removalist:** Attested as a noun formed from *removal + -ist*, including regional professional senses. Its regional/sense labels should be retained if it is ever considered for inclusion. [Wiktionary: removalist](https://en.wiktionary.org/wiki/removalist).
9. **moved / moving / removed / unmoved:** *Moved*, *moving*, and *removed* have participial/inflectional uses alongside adjective uses. Keep POS and sense separate rather than treating each surface form as one simple derivative. *Unmoved* is a prefix-plus-participle formation; historical dictionary evidence records literal and figurative senses. [Etymonline: remove](https://www.etymonline.com/word/remove); [Century Dictionary scan](https://upload.wikimedia.org/wikipedia/commons/1/1f/The_Century_dictionary_-_an_encyclopedic_lexicon_of_the_English_language-_prepared_under_the_superintendence_of_William_Dwight_Whitney_%28IA_centurydictipt2300whituoft%29.pdf#page=122).

## Review outcomes

- Keep *movement* and *movable* borrowing histories distinct from transparent-looking English formations.
- Preserve *movability*'s documented `move + -ability` analysis as a candidate path without deleting the historical *movable* layer.
- Record *immovable → immovably* and *immovable → immovability* as immediate-base candidates; keep *unmovable → unmovably* separate.
- Keep *remove*'s Latin prefix history distinct from English derivation. The strongest modern English candidates are *remove → removal* and *remove → removable*; *removal → removalist* is also source-attested.
- Keep *remover* pending direct lexical/POS verification.
- No edge is approved. All findings remain research-only.
