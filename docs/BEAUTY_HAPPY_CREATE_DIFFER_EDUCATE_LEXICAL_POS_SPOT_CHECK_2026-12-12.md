# Beauty / happy / create / differ / educate lexical and POS spot-check

**Date:** 2026-12-12  
**Scope:** Direct lexical-entry, POS, sense, and immediate-base checks for *beautification*, *unhappily*, *recreate*, *recreation*, *procreate*, *differently*, *differentiated*, *educationally*, and *reeducation*.  
**Boku snapshot:** Exact lookups against `vocabulary.json` and `word-metadata.json` on the research branch.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-attested formation / history | Boku status |
|---|---|---|---|
| beautification | noun | Competing immediate-base analyses: `beauty + -fication` (Etymonline) vs. `beautify + -ication` (Wiktionary). | Absent |
| unhappily | adverb | Competing analyses: `un- + happily` or `unhappy + -ly`. | Absent |
| recreate | verb | Two histories/senses: inherited/borrowed from Latin *recreare* “refresh, restore” and a separate English `re- + create` “create anew.” | Absent |
| recreation | noun | Two histories/senses: French/Latin borrowing for refreshment/amusement; separate `re- + creation` meaning creating again. | Absent |
| procreate | verb | Borrowed from Latin *prōcreātus/prōcreō*; surface analysis `pro- + create` is noted, but historical borrowing must remain visible. | Absent |
| differently | adverb | `different + -ly`. | Present, adverb |
| differentiated | adjective and verb form | Past tense/past participle of *differentiate*; also lexicalized adjective senses. | Present, adjective |
| educationally | adverb | `educational + -ly`. | Absent |
| reeducation | noun | `re- + education`; *re-education* is an alternative spelling. | Absent |

## Source and POS notes

1. **Beautification:** Wiktionary derives the noun from *beautify + -ication*, while Etymonline gives *beauty + -fication*. Both place it in the wider beauty family, but they disagree on the immediate segmentation. Keep the parent unresolved unless the project adopts an explicit source-precedence policy.  
   Sources: [beautification (Wiktionary)](https://en.wiktionary.org/wiki/beautification), [beautification (Etymonline)](https://www.etymonline.com/word/beautification), [beautify](https://en.wiktionary.org/wiki/beautify).

2. **Unhappily:** Wiktionary explicitly preserves *un- + happily* or *unhappy + -ly*. It is an adverb with distinct senses including “unfortunately” and “without happiness.” Keep both analyses as alternatives, not two simultaneously certain parent edges.  
   Source: [unhappily](https://en.wiktionary.org/wiki/unhappily).

3. **Recreate / recreation:** The unhyphenated spelling is a heteronym. *Recreate* with the first pronunciation means refresh/restore and has the Latin *recreare* history; the second pronunciation means create anew and is explicitly *re- + create*. *Recreation* likewise has a relaxation/amusement noun sense from French/Latin *recreatio* and a separate “creating again” sense equivalent to *re- + creation*. Etymonline independently describes the two verb histories and the two noun senses. Preserve pronunciation, sense, and historical pathway rather than treating these as one uncomplicated English prefix family.  
   Sources: [recreate](https://en.wiktionary.org/wiki/recreate), [recreation](https://en.wiktionary.org/wiki/recreation), [re-create](https://en.wiktionary.org/wiki/re-create), [recreate (Etymonline)](https://www.etymonline.com/word/recreate).

4. **Procreate:** Wiktionary describes the English form as inherited from Middle English *procreat(e)*, borrowed from Latin *prōcreātus*, the perfect passive participle of *prōcreō*. It notes a surface *pro- + create* analysis, but that should not erase the historical borrowing route. Its POS is verb in modern English; the earlier participial adjective history is separate.  
   Source: [procreate](https://en.wiktionary.org/wiki/procreate).

5. **Differently / differentiated:** *Differently* is an adverb built from *different + -ly*. *Differentiated* is both the past tense/past participle of *differentiate* and an adjective with lexicalized senses (including specialized biological form/function and figurative fine distinction). Do not collapse the inflectional verb form and adjective node.  
   Sources: [differently](https://en.wiktionary.org/wiki/differently), [differentiated](https://en.wiktionary.org/wiki/differentiated), [different](https://en.wiktionary.org/wiki/differentiate).

6. **Educationally / reeducation:** *Educationally* is explicitly *educational + -ly*, adverb. *Reeducation* is explicitly *re- + education*, noun; *re-education* is an alternative spelling. This is not automatically the same edge as *reeducate → reeducation*: keep the documented noun analysis and the separate verb *reeducate = re- + educate*.  
   Sources: [educationally](https://en.wiktionary.org/wiki/educationally), [reeducation](https://en.wiktionary.org/wiki/reeducation), [reeducate](https://en.wiktionary.org/wiki/reeducate), [re-educate (Etymonline)](https://www.etymonline.com/word/re-educate).

## Boku dataset reconciliation

Exact case-sensitive lookups against the branch's active vocabulary and metadata produced:

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| beautification | Absent | None |
| unhappily | Absent | None |
| recreate | Absent | None |
| recreation | Absent | None |
| procreate | Absent | None |
| differently | Present | adverb |
| differentiated | Present | adjective |
| educationally | Absent | None |
| reeducation | Absent | None |
| re-education | Absent | None |

All active entries in this check have POS metadata. The absent forms are not current searchable Boku dictionary entries. Their external lexical validity does not itself authorize importing them or creating family links.

## Decision boundary

- Keep *beautification*'s immediate base unresolved between the two documented analyses.
- Keep *unhappily*'s two analyses as alternatives.
- Split the two *recreate* pronunciations/senses and the two *recreation* noun senses into separate sense-aware records.
- Keep *procreate*'s Latin borrowing history visible alongside its surface morphological analysis.
- Preserve *differentiated* as both a verb form and an adjective, while Boku currently stores the adjective POS.
- Keep *educationally* based on *educational* and *reeducation* based on *education*; do not silently substitute *educate* or *reeducate* as immediate bases.
- No human decisions or production edges are approved by this note.
