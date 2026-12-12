# Decide-family: decisional, decisively, decisiveness

**Date:** 2026-12-12  
**Scope:** Exact POS and immediate-base review for *decisional*, *decisively*, and *decisiveness*, with *decision* and *decisive* as intermediate forms.  
**Boku snapshot:** Exact case-sensitive lookup against `vocabulary.json` and `word-metadata.json`.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-supported formation/history | Boku status |
|---|---|---|---|
| decisional | adjective | `decision + -al` | Absent |
| decisively | adverb | `decisive + -ly` | Present, adverb |
| decisiveness | noun | `decisive + -ness` | Absent |
| decisive | adjective | Historically from Medieval Latin *decisivus*, from the Latin participial stem of *decidere* | Present, adjective |
| decision | noun | Borrowed through Old French from Latin *decisio* | Present, noun |
| decide | verb | Borrowed through Old French from Latin *decidere* | Present, verb |

## Source and POS notes

1. **Decisional:** Wiktionary explicitly gives *decision + -al* and labels the result an adjective. Collins lists *decisional* as a derived adjective under *decision*. The immediate base is the noun *decision*, not directly the verb *decide*.  
   Sources: [decisional (Wiktionary)](https://en.wiktionary.org/wiki/decisional), [decision (Collins)](https://www.collinsdictionary.com/us/dictionary/english/decision).

2. **Decisive:** Etymonline traces *decisive* to Medieval Latin *decisivus*, from the Latin past-participle stem of *decidere*. This historical connection to *decide* should be retained as borrowing/learned formation evidence, rather than being presented as an uncomplicated modern English `decide + -ive` derivation.  
   Source: [decisive (Etymonline)](https://www.etymonline.com/word/decisive).

3. **Decisively:** Cambridge labels *decisively* an adverb and supplies two meaning groups: acting confidently/effectively and having a strong effect on an outcome. Collins explicitly says it is derived from *decisive*. The immediate base is the adjective *decisive*.  
   Sources: [decisively (Cambridge)](https://dictionary.cambridge.org/dictionary/english/decisively), [decisively (Collins)](https://www.collinsdictionary.com/dictionary/english/decisively).

4. **Decisiveness:** Cambridge labels it an uncountable noun meaning the ability to make decisions quickly and confidently. Collins lists it as a derived form of *decisive*. The immediate base is the adjective *decisive*, not directly *decide*.  
   Sources: [decisiveness (Cambridge)](https://dictionary.cambridge.org/dictionary/english/decisiveness), [decisive (Collins)](https://www.collinsdictionary.com/dictionary/english/decisive).

5. **Decision:** Etymonline traces the noun to Old French *décision* from Latin *decisionem*, a noun of action from the past-participle stem of *decidere*. Thus *decision* is a historical borrowing, not necessarily a native English `decide + -ion` formation.  
   Source: [decision (Etymonline)](https://www.etymonline.com/word/decision).

## Exact Boku dataset reconciliation

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| decisional | Absent | None |
| decisively | Present | adverb |
| decisiveness | Absent | None |
| decisive | Present | adjective |
| decision | Present | noun |
| decide | Present | verb |
| decidedly | Present | adverb |
| indecision | Absent | None |

The three core entries *decide#verb*, *decision#noun*, and *decisive#adjective* are active. *Decisively#adverb* and *decidedly#adverb* are also active. *Decisional* and *decisiveness* are source-attested but absent from the active dictionary and metadata.

## Decision boundary

- Preserve *decision → decisional* as a noun-to-adjective derivation.
- Preserve *decisive → decisively* and *decisive → decisiveness* as separate adjective-to-adverb and adjective-to-noun derivations.
- Keep the historical borrowing path of *decisive* and *decision* distinct from modern English derivational edges.
- Do not create direct *decide → decisively* or *decide → decisiveness* edges when the immediate base is *decisive*.
- No human decisions, production edges, or vocabulary additions are approved by this note.
