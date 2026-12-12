# Form-family lexical and POS spot-check

**Date:** 2026-12-12  
**Scope:** Direct lexical-entry and immediate-base checks for *formality*, *formalization*, and *transformative*.  
**Boku snapshot:** *formality#noun*, *formal#adjective/noun*, and *transform#verb* are present. *Formalization* and *transformative* are absent from active vocabulary and POS metadata.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-attested formation | Treatment |
|---|---|---|---|
| formality | noun | Competing history: *formal + -ity* as a native/morphological analysis, or borrowing from Middle French *formalité* (with Latin history). | Preserve both the historical borrowing and the transparent English analysis. Do not imply that all senses were newly formed from the modern adjective. |
| formalization | noun | `formal + -ization` | Immediate base is *formal#adjective*. Its corresponding verb *formalize* is separately formed from *formal + -ize*; the noun's suffix sequence should not be collapsed into a direct *formalize + -ation* edge without evidence. |
| transformative | adjective | Historically from Medieval Latin *transformātīvus*, from Latin *trānsfōrmātus* + *-īvus*; synchronically analysable as `transform + -ative`. | Preserve the historical learned borrowing and the transparent English morphological analysis as distinct evidence layers. |

## POS and source notes

1. **Formality:** Wiktionary gives Middle French *formalité* and says it is equivalent to *formal + -ity*. Etymonline likewise allows either *formal + -ity* or borrowing from French / Latin. The English POS is noun. This is a genuine competing-history case, not a clean single-path derivation.  
   Sources: [formality (Wiktionary)](https://en.wiktionary.org/wiki/formality), [formality (Etymonline)](https://www.etymonline.com/word/formality).

2. **Formalization:** Wiktionary explicitly gives *formal + -ization* and labels the result a noun. The verb *formalize* is separately analyzed as *formal + -ize*. Keep the adjective as the source-attested immediate base unless stronger historical evidence supports an alternate noun-of-action path through *formalize*.  
   Sources: [formalization](https://en.wiktionary.org/wiki/formalization), [formalize](https://en.wiktionary.org/wiki/formalize).

3. **Transformative:** Wiktionary traces the English word to Medieval Latin *transformātīvus*, from Latin *trānsfōrmātus* + *-īvus*, and says it is analysable as *transform + -ative*. Etymonline independently gives the Latin participial stem plus *-ive* history. Keep the learned borrowing/history visible instead of treating the English suffix analysis as the only origin. The English POS is adjective.  
   Sources: [transformative](https://en.wiktionary.org/wiki/transformative), [transformative (Etymonline)](https://www.etymonline.com/word/transformative), [transform](https://en.wiktionary.org/wiki/transform).

## Boku dataset reconciliation

The machine-readable coverage snapshot `data/research/word_family_lexical_coverage_audit.json` reports:

| Lemma | Active vocabulary | Boku POS metadata | Review state |
|---|---|---|---|
| formality | Present | noun | Pending |
| formalization | Absent | None | Pending |
| transformative | Absent | None | Pending |
| formal | Present | adjective, noun | Pending |
| transform | Present | verb | Pending |

*Formality* is already a searchable Boku dictionary entry and should retain its noun POS. *Formalization* and *transformative* are source-attested candidates but are not active Boku entries. Presence of *formal* and *transform* does not automatically approve importing the missing forms or creating their edges.

## Decision boundary

- Keep *formality*'s French-borrowing and English *formal + -ity* analyses side by side.
- Keep *formalization* as a noun with the documented *formal + -ization* analysis; preserve *formalize* as a separate verb node.
- Keep *transformative*'s Latin/Medieval Latin borrowing history and its transparent *transform + -ative* analysis as separate evidence layers.
- No human decisions or production edges are approved by this note.
