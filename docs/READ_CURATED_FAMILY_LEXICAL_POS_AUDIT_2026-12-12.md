# Read family: lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The curated *read* family and closely related inflectional and derivational forms.  
**Status:** Research-only. No vocabulary, metadata, family membership, graph edges, approvals, or main-branch records changed.

## 1. Curated family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| read | verb; noun | Inherited from Old English *rǣdan / gerǣdan* | The verb's historical senses include advise, counsel, interpret, and read. The noun *read* is a later conversion from the verb and should be treated as a separate POS/lemma sense. |
| reader | noun | Old English *rǣdere*, an agent noun from *rǣdan* | Historical agent noun. Keep its Old English formation visible rather than treating the spelling as proof of a modern English suffix event. |
| reading | noun; verb form | Old English verbal noun *rǣding* from *rǣdan* | The noun is lexicalized; the present participle/gerund is inflectional. Keep the noun and verb uses distinct. |
| readable | adjective | *read* + *-able* | Clear English derivative, attested from the early 15th century. |
| unreadable | adjective | *un-* + *readable* | Layered negative adjective. The prefix attaches to the adjective, not directly to the verb. |
| reread | verb; noun | *re-* + *read* | Clear prefix derivative meaning read again; the noun use is later conversion from the verb. |

## 2. Related forms and boundary decisions

| Form | POS / status | Treatment |
|---|---|---|
| reads | verb inflection / plural noun by context | Keep verb inflection separate from the noun plural. |
| rereading | noun; verb form | Inflection of *reread* and a possible lexicalized noun; do not create an additional derivation automatically. |
| rereads | verb inflection / plural noun by context | Inflection of *reread* or plural of the noun. |
| misread | verb; adjective by context | *mis-* + *read*. The past-tense/past-participle spelling is also *misread*, so POS and grammatical function need context. |
| misreading | noun; verb form | Related to *misread*. Its noun use is attested as a verbal noun meaning an erroneous citation or interpretation; verb use is inflectional. |
| readability | noun | *readable* + *-ity*. |
| readably | adverb | *readable* + *-ly*. |
| unread | adjective | *un-* + past participle of *read*, with the historical pronunciation and form distinct from a simple present-tense verb parse. |
| readableness | noun | *readable* + *-ness*. |
| readership | noun | *reader* + *-ship*. |

## 3. Exact Boku active-dataset reconciliation

The research-branch `vocabulary.json` and `word-metadata.json` were checked by exact spelling.

| Lemma | Curated | Active vocabulary | Boku POS metadata |
|---|---:|---|---|
| read | Yes | Present | noun, verb |
| reader | Yes | Present | noun |
| reading | Yes | Present | noun, verb |
| readable | Yes | Absent | None |
| unreadable | Yes | Absent | None |
| reread | Yes | Absent | None |
| unread | Related | Absent | None |
| misread | Related | Absent | None |
| misreading | Related | Absent | None |
| readability | Related | Absent | None |
| readably | Related | Absent | None |
| readableness | Related | Absent | None |
| readership | Related | Absent | None |
| rereading | Related | Absent | None |
| rereads | Related | Absent | None |

Three of the six curated spellings are active vocabulary rows, and all three have POS metadata. The remaining curated forms are absent from the active dataset. These are coverage observations only, not import recommendations. *Read* and *reading* each carry multiple POS labels, so a family graph must distinguish the verb and noun lemmas and the lexicalized noun from inflectional forms.

## 4. Source evidence

1. **Read:** Etymonline traces the verb to Old English *rǣdan / gerǣdan*, with older senses including advise, counsel, interpret, and read. [Etymonline: read](https://www.etymonline.com/word/read)
2. **Reader:** Etymonline identifies Old English *rǣdere* as an agent noun from *rǣdan*. [Etymonline: reader](https://www.etymonline.com/word/reader)
3. **Reading:** Etymonline describes *reading* as an Old English verbal noun from *read*. [Etymonline: reading](https://www.etymonline.com/word/reading)
4. **Readable / unreadable / readability:** Etymonline gives *read + -able*, *un- + readable*, and *readable + -ity* respectively. [Etymonline: readable](https://www.etymonline.com/word/readable), [Etymonline: unreadable](https://www.etymonline.com/word/unreadable)
5. **Reread / misread:** Etymonline explicitly gives *re- + read* and *mis- + read*. [Etymonline: reread](https://www.etymonline.com/word/reread), [Etymonline: misread](https://www.etymonline.com/word/misread)

## 5. Research decisions

- Preserve *read* as separate verb and noun POS records.
- Keep *reader* and the lexicalized noun *reading* distinct from inflectional verb forms.
- Model *unreadable* through *readable*, not as *un- + read*.
- Model *readability* through *readable* and *reread* through *re- + read*.
- Keep *misread* and *misreading* POS-sensitive because their spellings can represent both lexical and inflectional uses.
- Do not add missing vocabulary, metadata, or family edges as part of this audit.
