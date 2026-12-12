# Necessary family: lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The curated *necessary* family and closely related historical, derivational, and inflectional forms.  
**Status:** Research-only. No vocabulary, metadata, family membership, graph edges, approvals, or main-branch records changed.

## 1. Curated family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| necessary | adjective; noun | Borrowed through Old French *necessaire* and directly from Latin *necessarius*, from *necesse* | Preserve the borrowing history. The deeper Latin explanation *ne-* “not” + *cedere* “withdraw/yield” is Latin etymology, not an English prefix parse. The noun use is a lexicalized conversion/borrowing sense. |
| necessarily | adverb | *necessary* + *-ly* | Transparent English adverb from the adjective. |
| unnecessary | adjective; noun | *un-* + *necessary* | English negative prefix formation. The noun use is a conversion/plural use and should not be confused with the adjective lemma. |
| necessity | noun | Borrowed from Old French *necessité* and Latin *necessitas* | Historical noun from the Latin *necesse* family, not a simple modern English *necessary + -ity* formation. |
| necessitate | verb | Borrowed from Medieval Latin *necessitatus*, past participle of *necessitare*, from Latin *necessitas* | Learned borrowing. Do not assume modern English *necessity + -ate* as the historical immediate derivation. |
| necessitous | adjective | Borrowed through French *necessiteux*, from Old French *necessité* | Historically related to *necessity* through French, not a transparent modern English suffix attachment. |
| necessitously | adverb | *necessitous* + *-ly* | English adverb from the adjective. |
| unnecessariness | noun | *unnecessary* + *-ness* | Transparent English noun formation from the negative adjective; not found in the checked Boku active vocabulary or metadata. |

## 2. Related forms and boundary decisions

| Form | POS / status | Treatment |
|---|---|---|
| necessitated | verb past / participle; adjective by context | Inflection of *necessitate*. |
| necessitating | verb form | Present participle of *necessitate*. |
| necessitates | verb inflection | Third-person singular of *necessitate*. |
| necessitation | noun | English noun of action from *necessitate*. |
| necessitarian | noun, adjective | *necessity* + *-arian*, attested in philosophical usage; distinct specialized lexeme. |
| necessitarianism | noun | Related to *necessitarian*; philosophical doctrine, not a general-purpose family extension. |
| necessitude | noun | Historical/rare noun from Latin *necessitudo*, a separate Latin formation. |
| necessary evil | phrase | Phrase, not a separate lexical family member. |

## 3. Exact Boku active-dataset reconciliation

The research-branch `vocabulary.json` and `word-metadata.json` were checked by exact spelling.

| Lemma | Curated | Active vocabulary | Boku POS metadata |
|---|---:|---|---|
| necessary | Yes | Present | adjective, noun |
| necessarily | Yes | Present | adverb |
| unnecessary | Yes | Present | adjective |
| necessity | Yes | Present | noun |
| necessitate | Yes | Absent | None |
| necessitous | Yes | Absent | None |
| necessitously | Yes | Absent | None |
| unnecessariness | Yes | Absent | None |
| necessitated | Related | Absent | None |
| necessitating | Related | Absent | None |
| necessitarian | Related | Absent | None |

Four of the eight curated spellings are active vocabulary rows, and all four have POS metadata. The other four are absent from the active dataset. These are coverage observations only, not import recommendations.

## 4. Source evidence

1. **Necessary / necessarily:** Etymonline traces *necessary* through Old French to Latin *necessarius* from *necesse*, and explicitly gives *necessarily = necessary + -ly*. [Etymonline: necessary](https://www.etymonline.com/word/necessary), [Etymonline: necessarily](https://www.etymonline.com/word/necessarily)
2. **Necessity:** Etymonline traces the noun through Old French *necessité* to Latin *necessitas*, from *necesse*. [Etymonline: necessity](https://www.etymonline.com/word/necessity)
3. **Unnecessary:** The form is English *un-* + *necessary*. [Etymonline: unnecessary](https://www.etymonline.com/word/unnecessary)
4. **Necessitate / necessitation:** Etymonline traces *necessitate* to Medieval Latin *necessitatus* from *necessitare*, and *necessitation* as a noun of action from *necessitate*. [Etymonline: necessitate](https://www.etymonline.com/word/necessitate), [Etymonline: necessitation](https://www.etymonline.com/word/necessitation)
5. **Necessitous:** The historical pathway is through French *necessiteux*, derived from *necessité*. [A comprehensive etymological dictionary entry](https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf?forcedownload=1#page=2137)

## 5. Research decisions

- Preserve the French/Latin borrowing histories of *necessary*, *necessity*, *necessitate*, and *necessitous*.
- Model *necessarily* as *necessary + -ly*, *unnecessary* as *un- + necessary*, and *unnecessariness* as *unnecessary + -ness*.
- Do not create a modern English *necessary + -ity* edge for *necessity*.
- Keep *necessitate* as a learned Latin borrowing and *necessitation* as its English noun of action.
- Keep *necessitated* and *necessitating* as inflectional forms.
- Do not add missing vocabulary, metadata, or family edges as part of this audit.
