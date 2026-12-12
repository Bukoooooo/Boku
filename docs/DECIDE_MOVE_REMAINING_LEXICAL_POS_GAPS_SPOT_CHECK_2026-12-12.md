# Decide / move lexical follow-up: decisional, indecisively, and remover

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Resolve three immediate-base/POS gaps left open in the earlier decide/move spot-check.  
**Status:** Research-only. No vocabulary, POS metadata, graph edges, approvals, or `main` changes.

## Findings

| Lemma | POS | Immediate base / formation | Evidence outcome |
|---|---|---|---|
| decisional | adjective | `decision + -al` | Directly stated in the English Wiktionary entry. Specialized/formal register; not a synonym for *decisive*. |
| indecisively | adverb | `indecisive + -ly` | Directly stated in Wiktionary-derived lexical entry; Oxford confirms adverb POS and two senses. |
| remover | noun | `remove + -er` | Directly stated by Dictionary.com and Collins; agent noun/person or thing, with specialized product and legal senses. |

## Evidence

1. **Decisional:** The English Wiktionary entry explicitly derives the adjective from *decision + -al* and gives senses “of or pertaining to decisions” and “having the power or authority to make decisions.” Priberam's Portuguese entry is not used as primary English evidence; the English entry is the direct source for this English lemma.  
   Source: [Wiktionary: decisional](https://en.wiktionary.org/wiki/decisional).

2. **Indecisively:** The Wiktionary-derived entry explicitly gives *indecisive + -ly*. Oxford Learner's Dictionaries independently identifies *indecisively* as an adverb and records both the “unable to make a decision” and “without a clear result” senses. Etymonline confirms *indecisive* as `in- + decisive` and lists *indecisively* among its related forms.  
   Sources: [WatkinsX/Wiktionary-derived indecisively](https://dictionary.watkinsx.com/word/indecisively), [Oxford Learner's Dictionaries: indecisively](https://www.oxfordlearnersdictionaries.co.uk/definition/english/indecisively), [Etymonline: indecisive](https://www.etymonline.com/word/indecisive).

3. **Remover:** Dictionary.com explicitly gives the noun POS and formation `remove + -er`, dating it to 1585–95. Collins independently gives the same origin and the person/thing-removing sense, including product uses such as paint remover. Oxford confirms the noun and distinguishes the substance sense from the British household-moving person/company sense.  
   Sources: [Dictionary.com: remover](https://www.dictionary.com/browse/remover), [Collins: remover](https://www.collinsdictionary.com/dictionary/english/remover), [Oxford Learner's Dictionaries: remover](https://www.oxfordlearnersdictionaries.com/definition/english/remover).

## Exact Boku active-dataset reconciliation

The current research-branch `vocabulary.json` and `word-metadata.json` were checked for exact spellings:

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| decisional | Absent | Absent |
| indecisively | Absent | Absent |
| remover | Absent | Absent |
| decision | Present | noun |
| indecisive | Absent | Absent |
| remove | Present | verb |

The three target forms are externally attested but are not active Boku dictionary entries. *Remove#verb* is present, but that does not create a searchable *remover* WordCard automatically. *Decisional* should remain distinct from *decisive*, and *indecisively* belongs under *indecisive*, not under *decisive*.

## Review safeguards

- Keep `decision#noun → decisional#adj` as a source-attested candidate.
- Keep `indecisive#adj → indecisively#adv` as a separate negative-prefix branch from `decisive`.
- Keep `remove#verb → remover#noun` as an agent-noun candidate; preserve its person/thing and specialized senses.
- All candidates remain pending human adjudication. No inclusion, edge, or metadata decision is approved.
