# Communicate / develop / manage lexical and POS spot-check

**Date:** 2026-12-12  
**Scope:** Direct lexical-entry and immediate-base checks for *communicatively*, *telecommunicate*, *telecommunicator*, *developmentally*, and *managerially*.  
**Boku snapshot:** All five target spellings are absent from active `vocabulary.json` and `word-metadata.json` in the named-family lexical coverage snapshot.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-attested formation | Treatment |
|---|---|---|---|
| communicatively | adverb | `communicative + -ly` | Immediate base is *communicative#adjective*, not directly *communicate*. |
| telecommunicate | verb | `tele- + communicate` | A prefixal verb. Keep separate from the borrowed noun *telecommunication*, which is formed through French *télécommunication* / *tele- + communication*. |
| telecommunicator | noun | `tele- + communicator` | Immediate base is *communicator#noun*, not directly *communicate*. Its documented senses include an emergency-call answerer and a science-fiction communication device; preserve the sense split. |
| developmentally | adverb | `developmental + -ly` | Immediate base is *developmental#adjective*, not directly *develop* or *development*. |
| managerially | adverb | `managerial + -ly` | Immediate base is *managerial#adjective*, not directly *manage* or *management*. |

## POS and source notes

1. **Communicatively:** Wiktionary explicitly gives *communicative + -ly* and labels the result an adverb. Etymonline traces *communicative* historically to French *communicatif* and Latin *communicat-*, so the adjective's history is not a simple English suffixation directly from the modern verb *communicate*.  
   Sources: [communicatively](https://en.wiktionary.org/wiki/communicatively), [communicative (Etymonline)](https://www.etymonline.com/word/communicative).

2. **Telecommunicate:** Wiktionary explicitly gives *tele- + communicate* and labels the result a verb. By contrast, *telecommunication* is borrowed from French *télécommunication* and is equivalent to *tele- + communication*. Do not infer that the noun is a straightforward English derivative of the verb.  
   Sources: [telecommunicate](https://en.wiktionary.org/wiki/telecommunicate), [telecommunication](https://en.wiktionary.org/wiki/telecommunication).

3. **Telecommunicator:** Wiktionary gives *tele- + communicator* and labels the result a noun. The listed senses are an emergency-services telephone-call answerer and, in science fiction, a communication device. The immediate base is *communicator*, whose own relation to *communicate* must be represented as a separate step.  
   Sources: [telecommunicator](https://en.wiktionary.org/wiki/telecommunicator), [communicate](https://en.wiktionary.org/wiki/communicate).

4. **Developmentally:** Wiktionary explicitly gives *developmental + -ly* and labels the result an adverb. This establishes a two-step path through the adjective *developmental*.  
   Source: [developmentally](https://en.wiktionary.org/wiki/developmentally).

5. **Managerially:** Wiktionary explicitly gives *managerial + -ly* and labels the result an adverb. This establishes a two-step path through the adjective *managerial*.  
   Source: [managerially](https://en.wiktionary.org/wiki/managerially).

## Boku dataset reconciliation

The machine-readable coverage snapshot `data/research/word_family_lexical_coverage_audit.json` reports:

| Lemma | Active vocabulary | POS metadata | Review state |
|---|---|---|---|
| communicatively | Absent | None | Pending |
| telecommunicate | Absent | None | Pending |
| telecommunicator | Absent | None | Pending |
| developmentally | Absent | None | Pending |
| managerially | Absent | None | Pending |

The forms are source-attested lexical candidates, not current Boku dictionary entries. The source evidence does not itself justify importing them or adding WordCard family links. Learner usefulness, exact sense coverage, and inclusion remain separate decisions.

## Decision boundary

- Preserve the adjective-mediated chains for *communicatively*, *developmentally*, and *managerially*.
- Keep *telecommunicate* as a prefixal verb and *telecommunication* as a separate borrowed/compositional noun history.
- Keep *telecommunicator* attached to *communicator#noun* as its immediate base and retain its distinct senses.
- No human decisions or production edges are approved by this note.
