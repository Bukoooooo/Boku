# Form-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Targeted seed and derivative spellings reconciled against exact active Boku vocabulary and POS metadata.  
**Status:** Research-only. No words, POS metadata, memberships, graph edges, human decisions, approvals, production data, or `main` changes.

## Exact Boku reconciliation

Snapshot: `vocabulary.json` (10,865 entries) and `word-metadata.json` (11,423 records), as inspected on this branch after the move-family audit.

| Spelling | Active vocabulary | POS metadata | POS |
|---|---:|---:|---|
| form | yes | yes | noun, verb |
| formal | yes | yes | adjective, noun |
| formally | yes | yes | adverb |
| formality | yes | yes | noun |
| formalize | no | no | — |
| formalization | no | no | — |
| formative | yes | yes | adjective, noun |
| formation | yes | yes | noun |
| reformation | yes | yes | noun |
| transform | yes | yes | verb |
| transformation | yes | yes | noun |
| transformative | no | no | — |
| conform | yes | yes | verb |
| conformable | no | no | — |
| conformist | no | no | — |
| conformism | no | no | — |
| conformation | no | no | — |
| conformity | yes | yes | noun |
| reform | yes | yes | noun, verb |
| reformer | no | no | — |
| reformist | no | no | — |
| re-formation | no | no | — |
| inform | yes | yes | verb |
| information | yes | yes | noun |
| informative | yes | yes | adjective |
| misinformation | no | no | — |
| misinform | no | no | — |
| informed | yes | yes | adjective, verb |
| uninformed | no | no | — |
| informational | no | no | — |

All active spellings in this check have POS metadata. All absent spellings have no metadata-only record in this snapshot. The hyphenated `re-formation` is retained as a separate spelling candidate and must not be conflated with `reformation`.

## Source-led boundary findings

The existing case study `FORM_FORMAL_FORMATION_FAMILY_CASE_STUDY_2026-12-12.md` records the French/Latin borrowing histories and source links. This audit adds exact active-data reconciliation and reiterates these boundaries:

1. *Form*, *formal*, *formation*, *formative*, *reformation*, *transform*, *transformation*, *conform*, *inform*, and *reform* have historical French/Latin borrowing paths. Similar spelling and common Latin ancestry do not establish direct modern English derivational edges.
2. The clearest productive English paths in the reviewed evidence include *formal → formally*, *formal → formalize*, *conform → conformable/conformist/conformism*, *reform → reformer/reformist*, *inform → misinform*, *information → misinformation/informational*. The report's underlying case study distinguishes historical borrowing from later English derivation.
3. *Formalization* should be treated as a candidate based on *formalize*, not as a direct child of *formal*, pending an exact source entry. *Transformative* remains a candidate based on *transform* pending exact lexical/POS verification.
4. *Informative* is a Medieval Latin borrowing, not automatically a modern English *inform + -ative* formation. *Information* is historically a French/Latin noun of action, while *misinformation* is a later English prefixal formation from *information*.
5. *Reformation* and the hyphenated *re-formation* must remain distinct: the former is a French/Latin borrowing; the latter is an English `re- + formation` construction.
6. *Informed* and *uninformed* require participial/adjectival typing. Do not flatten the participle into an ordinary derivational adjective without sense evidence.

## Outcome

This is lexical/POS coverage, not approval of any family membership or directed edge. Missing entries remain research candidates only. The next review should target unresolved direct lexical-source checks for *formalization* and *transformative*, while preserving the historical borrowing boundaries above.
