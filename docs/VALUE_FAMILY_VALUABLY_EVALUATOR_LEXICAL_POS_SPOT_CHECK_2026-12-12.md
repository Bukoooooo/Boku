# Value-family: valuably and evaluator lexical/POS spot-check

**Date:** 2026-12-12  
**Scope:** *valuably* and *evaluator*, with immediate-base and historical-path checks for *valuable*, *evaluate*, and *evaluation*.  
**Boku snapshot:** Exact case-sensitive lookup against `vocabulary.json` and `word-metadata.json`.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-supported formation/history | Boku status |
|---|---|---|---|
| valuably | adverb | `valuable + -ly` | Absent |
| valuable | adjective and noun | `value + -able`; noun use is a lexicalized use of the adjective | Present, adjective/noun |
| evaluator | noun | `evaluate + -or` | Absent |
| evaluate | verb | Back-formation from *evaluation*, or alternatively from French *évaluer* | Present, verb |
| evaluation | noun | Borrowed from French *évaluation*, a noun of action from *évaluer* | Present, noun |

## Source and POS notes

1. **Valuably:** Wiktionary explicitly gives *valuable + -ly* and labels the result an adverb. Cambridge independently confirms the adverb POS and supplies current usage. The immediate base is the adjective *valuable*, not *value*.  
   Sources: [valuably (Wiktionary)](https://en.wiktionary.org/wiki/valuably), [valuably (Cambridge Dictionary)](https://dictionary.cambridge.org/dictionary/english/valuably).

2. **Valuable:** Etymonline explicitly gives *value (verb) + -able* and records later noun use for a valuable thing. Keep the adjective and lexicalized noun uses as distinct POS nodes. Its related form *valuably* supports the adjective-to-adverb path.  
   Sources: [valuable (Etymonline)](https://www.etymonline.com/word/valuable), [valuable (Wiktionary)](https://en.wiktionary.org/wiki/valuable).

3. **Evaluate / evaluation:** Etymonline gives *evaluate* as a back-formation from *evaluation*, or alternatively from French *évaluer*. It traces *evaluation* to French *évaluation*, itself a noun of action from *évaluer*. This is an important directionality exception: the transparent modern relationship *evaluate ↔ evaluation* should not be automatically encoded as a simple verb-to-noun suffixation. Preserve the back-formation/borrowing alternatives.  
   Sources: [evaluate (Etymonline)](https://www.etymonline.com/word/evaluate), [evaluation (Etymonline)](https://www.etymonline.com/word/evaluation), [evaluate (Collins)](https://www.collinsdictionary.com/dictionary/english/evaluate).

4. **Evaluator:** Wiktionary explicitly gives *evaluate + -or* and labels the result a noun, specifically an agent noun. Collins also lists *evaluator* as a derived noun under *evaluate*. Its immediate base is the verb *evaluate*, regardless of the historical direction between *evaluate* and *evaluation*.  
   Sources: [evaluator (Wiktionary)](https://en.wiktionary.org/wiki/evaluator), [evaluator (Kaikki/Wiktionary extract)](https://kaikki.org/dictionary/English/meaning/e/ev/evaluator.html), [evaluate (Collins)](https://www.collinsdictionary.com/dictionary/english/evaluate).

## Exact Boku dataset reconciliation

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| valuably | Absent | None |
| valuable | Present | adjective, noun |
| evaluator | Absent | None |
| evaluate | Present | verb |
| evaluation | Present | noun |
| value | Present | noun, verb |
| valued | Present | adjective, verb |
| valuative | Absent | None |

*Valuably* and *evaluator* are source-attested but are not active Boku dictionary entries. Their absence is not a reason to import them automatically. *Valuable*, *evaluate*, and *evaluation* are active and have POS metadata.

## Decision boundary

- Preserve *valuable → valuably* as an adjective-to-adverb derivation.
- Preserve *value → valuable* with the source-supported adjective formation and the noun use as a separate POS/sense.
- Keep the *evaluate/evaluation* historical direction ambiguity visible; do not assume a simple modern `-ation` derivation.
- Preserve *evaluate → evaluator* as a noun-forming agent derivation.
- No human decisions, production edges, or vocabulary additions are approved by this note.
