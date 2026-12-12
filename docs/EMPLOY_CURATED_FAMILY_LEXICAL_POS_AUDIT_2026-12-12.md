# Employ curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Fifteen seed spellings, exact Boku vocabulary/POS reconciliation, and source-backed historical/immediate-base review.  
**Status:** Research-only. No production vocabulary, POS metadata, graph edges, approvals, or `main` changes.

## Exact Boku reconciliation

| Lemma | Active vocabulary | POS metadata |
|---|---:|---|
| `employ` | No | None |
| `employed` | Yes | adjective, verb |
| `employee` | Yes | noun |
| `employer` | Yes | noun |
| `employment` | Yes | noun |
| `employable` | No | None |
| `employability` | No | None |
| `unemployed` | Yes | adjective, noun |
| `unemployment` | Yes | noun |
| `employing` | No | None |
| `employs` | No | None |
| `reemploy` | No | None |
| `reemployment` | No | None |
| `underemployed` | No | None |
| `underemployment` | No | None |

Six of fifteen forms are active with POS metadata. Notably, Boku contains several derived/inflected forms but lacks the verb `employ` itself. This is a coverage gap and graph-base issue, not proof that the active entries are invalid. The verb and its POS metadata must be considered separately from this seed-only check before any dataset repair.

## Historical and morphological findings

1. **`employ`** entered English in the early 15th century from Old French `emploiier`, ultimately Latin `implicare` ("enfold, involve"). Its earliest English sense was to apply or devote something to a purpose; the sense "hire/engage a person" developed later. It is a historical borrowing, not a native English root.
2. **`employment`** is an English `employ + -ment` formation, attested from the mid-15th century. Its early sense included the spending or application of resources; the modern paid-work sense developed later. The immediate base is the verb `employ`.
3. **`employer`** is an agent noun from `employ`, attested from the 1590s. Its modern meaning is the person or organization that hires workers.
4. **`employee`** is formed from `employ + -ee`, modeled on French `employé`. It is a comparatively late English formation, recorded in the 19th century. Do not confuse the French model with a direct borrowing of the spelling as an ordinary French participle.
5. **`employed`** is the past participle of `employ`, also lexicalized as an adjective meaning having a job or being occupied. Keep the verb inflection distinct from the adjective lexeme/sense.
6. **`employing`** and **`employs`** are inflectional verb forms, not separate derivational family nodes.
7. **`employable`** is the adjective from `employ + -able`; **`employability`** is the abstract noun from `employable + -ity`. These are English derivations, both absent from Boku.
8. **`unemployed`** is `un- + employed`, originally "not occupied/at leisure"; the sense "temporarily out of work" developed later. Its noun use for unemployed people collectively is a lexicalized conversion and should be retained as a separate POS.
9. **`unemployment`** is `un- + employment`, not simply an inflected form of `unemployed`. Its history and exact first-attestation dates vary among reference accounts, but its morphological base is transparent.
10. **`reemploy`** is `re- + employ`, "employ again"; **`reemployment`** is the corresponding noun. Both are absent from Boku.
11. **`underemployed`** is `under- + employed`, typically meaning employed below one's skill level or for insufficient hours. **`underemployment`** is the corresponding state noun. Keep this sense distinct from unemployment: the person may still have a job.

## Provisional relation map

- Historical borrowing: Old French `emploiier` / Latin `implicare` → English `employ`.
- English derivation: `employ → employment`.
- English derivation: `employ → employer`.
- English derivation: `employ → employee` (modeled on French `employé`).
- English derivation: `employ → employable → employability`.
- Inflection/lexicalized adjective: `employ → employed`.
- English prefixation: `un- + employed → unemployed`; `un- + employment → unemployment`.
- English prefixation: `re- + employ → reemploy → reemployment`.
- English prefixation: `under- + employed → underemployed → underemployment`.

These are research conclusions, not approved graph edges. The immediate-base structure for `unemployment` is `employment`, while `unemployed` is based on the participial/adjectival form `employed`. Keep the two paths separate.

## Dataset coverage and integrity observations

- The active vocabulary includes `employee`, `employer`, `employment`, `employed`, `unemployed`, and `unemployment`, but not the core verb `employ`. This creates an orphaned-looking derivational cluster for WordCard navigation.
- Before any production repair, verify whether `employ` is intentionally omitted, excluded by a filter, or missing from `vocabulary.json`. Do not create it automatically from external dictionaries.
- Preserve both adjective and noun POS for `unemployed`, and both adjective and verb POS for `employed`.
- Distinguish underemployment from unemployment. It is not simply a longer synonym for joblessness.

## Sources

- Etymonline, [employ](https://www.etymonline.com/word/employ): Old French/Latin origin and semantic development.
- Etymonline, [employment](https://www.etymonline.com/word/employment): `employ + -ment` and chronology.
- Etymonline, [employer](https://www.etymonline.com/word/employer): agent-noun formation.
- Etymonline, [employee](https://www.etymonline.com/word/employee): `employ + -ee` and French model.
- Etymonline, [unemployment](https://www.etymonline.com/word/unemployment): `un- + employment`.
- Etymonline, [employ](https://www.etymonline.com/word/employ) related-word entries: `employable`, `employed`, and `employing`.
- Oxford English Dictionary release-note extract, [employ / employee / employment](https://www.supremecourt.gov/opinions/URLs_Cited/OT2018/17-340/17-340-1.pdf#page=1): historical distinction between the broad earlier senses and later employment relationship.
- Raymond Williams, [Keywords: Unemployment](https://bpb-us-e1.wpmucdn.com/campuspress-test.yale.edu/dist/5/1612/files/2016/08/raymond-williams-keywords-uskte8.pdf#page=163): historical distinctions in employ and unemployment terminology.

## Decision boundary

No words were imported, no POS metadata was changed, and no graph edge or family membership was approved. The report flags the missing active base `employ` for a separate dataset-integrity check and preserves the distinction between unemployment and underemployment.
