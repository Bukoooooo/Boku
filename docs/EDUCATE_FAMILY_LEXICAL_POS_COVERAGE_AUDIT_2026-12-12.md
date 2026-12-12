# Educate-family lexical coverage, POS, and historical-path audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Thirteen named expected forms; exact Boku coverage/POS reconciliation; Latin borrowing, French borrowing, participial formations, and prefixal branches.  
**Status:** Research-only. No vocabulary rows, POS metadata, morphology annotations, family memberships, graph edges, approvals, or production data changed.

## 1. Exact Boku coverage

| Form | POS in Boku | Active | Metadata |
|---|---|---:|---:|
| educate | verb | yes | yes |
| education | noun | yes | yes |
| educational | adjective | yes | yes |
| educationally | — | no | no |
| educator | noun | yes | yes |
| educative | — | no | no |
| educability | — | no | no |
| educable | — | no | no |
| uneducated | — | no | no |
| miseducation | — | no | no |
| miseducate | — | no | no |
| reeducate | — | no | no |
| reeducation | — | no | no |

**Coverage: 4/13 active, 9/13 missing.** All forms remain pending in the lexical snapshot. Missing forms are not imported or approved by this audit.

## 2. Historical base: educate

**Educate** is a verb derived historically from Latin *educare* (“bring up, rear, educate”), related to *educere* (“lead out”). Oxford confirms the late Middle English entry history and Latin origin. This is a borrowed Latin-based lexeme, not a modern English *e-* + *ducate* derivation.

## 3. Borrowed noun and agent branches

### education

**Education** is a noun that entered English through French/Latin as a noun of action from *educare*. Its relation to educate is historically clear, but the noun is not necessarily a simple modern English **educate + -ion** coinage. Preserve the historical Latin formation and the modern lexical relationship separately.

### educator

**Educator** is a noun. Etymonline traces it to Latin *educator*, an agent noun from the past-participial stem of *educare*. It is historically borrowed, even though its modern relation to educate is transparent. Do not force an English **educate + -or** edge as the only history.

## 4. Adjective and adverb branches

### educational

**Educational** is an adjective. The immediate-base analysis is **education + -al**. Oxford confirms adjective POS and its relation to education. It is not a direct **educate + -al** formation.

### educationally

**Educationally** is an adverb, formed from **educational + -ly**. Oxford confirms the adverb POS and current use. This is a layered path, not a direct relation to educate.

### educative

**Educative** is a formal adjective meaning “teaching something.” Etymonline traces it to the Latin past-participial stem *educat-* + **-ive**, rather than a straightforward English **educate + -ive** construction. Keep its historical stem-based formation explicit.

## 5. Educable and educability

**Educable** is an adjective meaning capable/fit to be educated. It entered English from French *éducable* (Etymonline, 1836), so preserve the French borrowing history rather than treating it as an entirely native English suffixal coinage.

**Educability** is a noun based on **educable + -ity**. Etymonline dates it to 1821. This layered base is important: do not connect educability directly to educate with a generic -ability edge.

## 6. Prefixal and participial branches

### uneducated

**Uneducated** is an adjective formed from **un- + educated**, with **educated** functioning as the past participle/adjective of educate. Do not model it as a bare **un- + educate** edge. Preserve the participial/adjectival base and distinguish the verb's inflection from the lexical adjective.

### miseducate and miseducation

**Miseducate** is a verb formed with **mis- + educate**. **Miseducation** is a noun formed with **mis- + education**. The noun is a separate noun-based prefixal branch, not automatically **miseducate + -ion**.

### reeducate and reeducation

**Reeducate** (also written **re-educate**) is a verb formed with **re- + educate**. Oxford confirms the verb POS and meaning “teach again or in a new/different way.”

**Reeducation** (also written **re-education**) is a noun branch corresponding to **re- + education**. Preserve the noun-based prefixal path rather than forcing **reeducate + -ion**. Hyphenated and closed spellings should be handled as orthographic variants, not separate derivational families.

## 7. Candidate relation map (not approved)

| Target | POS | Immediate base / history | Review treatment |
|---|---|---|---|
| education | noun | French/Latin noun of action from educare | Historical borrowing relation |
| educator | noun | Latin agent noun from participial stem of educare | Historical borrowing relation |
| educational | adjective | education#noun + -al | Layered derivation |
| educationally | adverb | educational#adjective + -ly | Layered derivation |
| educative | adjective | Latin educat- participial stem + -ive | Preserve historical stem |
| educable | adjective | French éducable borrowing | Borrowing relation |
| educability | noun | educable#adjective + -ity | Layered derivation |
| uneducated | adjective | un- + educated#participle/adjective | Participial/prefixal relation |
| miseducate | verb | mis- + educate | Prefixal verb |
| miseducation | noun | mis- + education#noun | Noun-based prefixal branch |
| reeducate | verb | re- + educate | Prefixal verb |
| reeducation | noun | re- + education#noun | Noun-based prefixal branch |

## 8. Evidence additions

The external evidence ledger now includes Oxford entries for educate, education, educational, educationally, educative, and re-educate, plus a historical etymological summary for educable, educability, educative, and educator. A secondary transcription of Oxford's derivative list is retained only as corroboration, not as primary evidence. All decisions remain pending.

## 9. Sources

- Oxford: https://www.oxfordlearnersdictionaries.com/us/definition/english/educate
- Oxford: https://www.oxfordlearnersdictionaries.co.uk/definition/english/education
- Oxford: https://www.oxfordlearnersdictionaries.co.uk/definition/english/educational
- Oxford: https://www.oxfordlearnersdictionaries.com/definition/english/educationally
- Oxford: https://www.oxfordlearnersdictionaries.com/definition/english/educative
- Oxford: https://www.oxfordlearnersdictionaries.com/us/definition/english/re-educate
- Etymonline: https://www.etymonline.com/word/educate
- Etymonline: https://www.etymonline.com/word/education
- Etymonline: https://www.etymonline.com/word/educator
- Etymonline: https://www.etymonline.com/search?q=education
- Etymonline: https://www.etymonline.com/word/miseducate
- Wiktionary: https://en.wiktionary.org/wiki/miseducation
- Etymonline: https://www.etymonline.com/word/re-educate
- Wiktionary: https://en.wiktionary.org/wiki/reeducation

## Review boundary

This report is a coverage and evidence audit, not an import list. Do not import the nine missing forms automatically. Keep borrowed Latin/French formations separate from English derivation; preserve participial bases in uneducated; preserve the noun-based miseducation/reeducation paths; and keep every human decision pending.
