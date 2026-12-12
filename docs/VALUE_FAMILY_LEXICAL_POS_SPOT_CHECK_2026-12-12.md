# Value-family lexical and POS spot-check

**Date:** 2026-12-12  
**Scope:** Direct lexical-entry and immediate-base checks for *valuably*, *evaluator*, and the competing senses of *invaluable*.  
**Boku snapshot:** The named-family lexical coverage audit reports all three target spellings absent from active vocabulary and POS metadata. The base forms *valuable*, *evaluate*, and *valuation* are present with POS metadata.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-attested formation | Treatment |
|---|---|---|---|
| valuably | adverb | `valuable + -ly` | Immediate base is *valuable#adjective*. Do not attach directly to *value*. |
| evaluator | noun | `evaluate + -or` | Agent noun based on *evaluate#verb*, not directly on *value*. Keep *evaluate*'s own historical formation uncertainty separate. |
| invaluable | adjective | Two historically distinct analyses/senses: (1) older “above value / beyond exact valuation” from `in- + value + -able`; (2) later “without value / worthless” from `in- + valuable`. | Preserve sense-specific morphology. Do not assign one untyped edge to cover both histories. |

## POS and source notes

1. **Valuably:** Wiktionary explicitly analyzes the adverb as *valuable + -ly*. The *valuable* entry analyzes the adjective as *value + -able*. This is a two-step chain.  
   Sources: [valuably](https://en.wiktionary.org/wiki/valuably), [valuable](https://en.wiktionary.org/wiki/valuable).

2. **Evaluator:** Wiktionary explicitly analyzes *evaluator* as *evaluate + -or* and defines it as a person who evaluates. Etymonline notes that *evaluate* is a back-formation from *evaluation* or from French *évaluer*, so its history should not be flattened into a simple direct *value → evaluator* derivation.  
   Sources: [evaluator](https://en.wiktionary.org/wiki/evaluator), [evaluate / evaluation history](https://www.etymonline.com/word/evaluation).

3. **Invaluable:** Etymonline distinguishes the original positive sense, “above value / too valuable for exact estimate,” formed with *in-* + *value* + *-able*, from a later negative sense “without value / worthless,” formed with *in-* + *valuable*. Historical examples document the otherwise counterintuitive negative use. The modern dominant “priceless / extremely useful” sense must not be treated as a straightforward *not valuable* composition.  
   Sources: [invaluable (Etymonline)](https://www.etymonline.com/word/invaluable), [invaluable sense record](https://en.wiktionary.org/wiki/invaluable).

## Boku dataset reconciliation

The machine-readable coverage snapshot `data/research/word_family_lexical_coverage_audit.json` reports:

| Lemma | Active vocabulary | Boku POS metadata | Review state |
|---|---|---|---|
| valuably | Absent | None | Pending |
| evaluator | Absent | None | Pending |
| invaluable | Absent | None | Pending |
| valuable | Present | adjective, noun | Pending |
| evaluate | Present | verb | Pending |
| valuation | Present | noun | Pending |

The three target lemmas are source-attested but are not active Boku dictionary entries. The presence of *valuable*, *evaluate*, and *valuation* does not itself authorize adding the absent forms or creating graph edges. Their learner value, dictionary inclusion, sense coverage, and immediate-base adjudication remain separate decisions.

## Decision boundary

- Preserve *valuable → valuably* as the source-supported immediate-base candidate.
- Preserve *evaluate → evaluator* as the source-supported agent-noun relation; separately document the back-formation/borrowing history of *evaluate*.
- Keep both historical/sense analyses of *invaluable*, including the rare obsolete “worthless” sense.
- No human decisions or production edges are approved by this note.
