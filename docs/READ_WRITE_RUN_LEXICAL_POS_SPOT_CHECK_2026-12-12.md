# Read / write / run lexical and POS spot-check

**Date:** 2026-12-12  
**Scope:** Direct lexical-entry, POS, and immediate-base checks for *readably*, *unread*, *underwriting*, *runny*, and *underrun*.  
**Boku snapshot:** All five target spellings are absent from active `vocabulary.json` and `word-metadata.json` in the named-family lexical coverage snapshot.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-attested formation / status | Treatment |
|---|---|---|---|
| readably | adverb | `readable + -ly` | Immediate base is *readable#adjective*, not directly *read#verb*. |
| unread | adjective, verb, and noun | `un- + read` | Preserve separate POS and senses: adjective “not read / not educated,” verb “undo reading / mark as unread,” and computing noun for an unread message. The adjective/noun and verb pronunciations differ. |
| underwriting | verb form and noun | Present participle/gerund of *underwrite*; noun “the act of something being underwritten financially.” | Keep the inflectional verb form separate from the lexicalized financial noun. *Underwrite* is historically Old English *underwritan*, a loan-translation of Latin *subscribere*; do not treat this as a fresh direct derivation from *write*. |
| runny | adjective | `run + -y` | Direct adjective formation from *run#verb*; preserve its two related senses (fluid; liable to run or drip). |
| underrun | noun and verb | `under- + run` | Preserve distinct noun senses (production shortfall; computing buffer underrun) and verb senses (pass beneath; nautical operations). The past tense is *underran*, past participle *underrun*. |

## POS and source notes

1. **Readably:** Wiktionary explicitly gives *readable + -ly* and labels the result an adverb. This is a two-step path from *read* through *readable*.  
   Sources: [readably](https://en.wiktionary.org/wiki/readably), [readable (Etymonline)](https://www.etymonline.com/word/readable).

2. **Unread:** Wiktionary records three English POS sections: adjective, verb, and noun. The adjective includes “not having been read” and “not having read / uneducated”; the verb includes undoing reading or marking a message as unread; the noun is a computing term for an unread message. Etymonline traces the adjective to *un-* + the past participle of *read*. Keep the separate verb and noun uses rather than flattening all records into a single adjective edge.  
   Sources: [unread](https://en.wiktionary.org/wiki/unread), [unread (Etymonline)](https://www.etymonline.com/word/unread).

3. **Underwriting:** Wiktionary identifies *underwriting* as the present participle and gerund of *underwrite*, and also as a noun for the act of financial underwriting. Etymonline traces *underwrite* to Old English *underwritan* and notes its early sense “write at the foot of; subscribe.” Its modern insurance/financial senses developed later from signing a policy and assuming responsibility. This is an inherited verb with a surface *under- + write* analysis, not a new word built directly from the modern *write* lemma.  
   Sources: [underwriting](https://en.wiktionary.org/wiki/underwriting), [underwrite (Etymonline)](https://www.etymonline.com/word/underwrite), [underwrite](https://en.wiktionary.org/wiki/underwrite).

4. **Runny:** Wiktionary explicitly gives *run + -y* and labels the result an adjective. It records both “fluid/readily flowing” and “liable to run or drip.”  
   Source: [runny](https://en.wiktionary.org/wiki/runny).

5. **Underrun:** Wiktionary explicitly gives *under- + run* and records both noun and verb sections. The noun has accounting and computing senses; the verb includes ordinary “pass under” and nautical senses. Collins independently records noun and verb uses and the same prefixal origin.  
   Sources: [underrun](https://en.wiktionary.org/wiki/underrun), [underrun (Collins)](https://www.collinsdictionary.com/dictionary/english/underrun).

## Boku dataset reconciliation

The machine-readable coverage snapshot `data/research/word_family_lexical_coverage_audit.json` reports:

| Lemma | Active vocabulary | POS metadata | Review state |
|---|---|---|---|
| readably | Absent | None | Pending |
| unread | Absent | None | Pending |
| underwriting | Absent | None | Pending |
| runny | Absent | None | Pending |
| underrun | Absent | None | Pending |

All five are source-attested lexical forms, but none is currently an active Boku dictionary entry. Their external POS and sense structures do not themselves justify importing them or creating WordCard links.

## Decision boundary

- Preserve *readably → readable#adjective*.
- Preserve all three POS uses and the sense/pronunciation split for *unread*.
- Keep *underwriting*'s inflectional verb form separate from its financial noun sense, and retain the historical status of *underwrite*.
- Preserve *runny → run#verb* and its two adjective senses.
- Preserve *underrun* as a noun/verb with sense-specific definitions and irregular verb forms.
- No human decisions or production edges are approved by this note.
