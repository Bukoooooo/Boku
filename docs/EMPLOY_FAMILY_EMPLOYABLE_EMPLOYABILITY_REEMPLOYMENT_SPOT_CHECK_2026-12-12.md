# Employ-family: employable, employability, reemployment

**Date:** 2026-12-12  
**Scope:** Direct lexical/POS and immediate-base review for *employable*, *employability*, and *reemployment*, including the hyphenated variant.  
**Boku snapshot:** Exact case-sensitive lookup against `vocabulary.json` and `word-metadata.json`.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-supported formation | Boku status |
|---|---|---|---|
| employable | adjective; noun use also recorded by Collins | `employ + -able` | Absent |
| employability | noun | `employable + -ity` | Absent |
| reemployment | noun | `re- + employment` | Absent |
| re-employment | noun, hyphenated spelling | Orthographic variant of *reemployment* | Absent |
| employment | noun | `employ + -ment` | Present |
| employer | noun | Agent noun from *employ* | Present |
| employee | noun | Patient/recipient noun from *employ* | Present |

## Source and POS notes

1. **Employable:** Wiktionary explicitly gives *employ + -able* and labels the result an adjective. Cambridge confirms the adjective POS and modern meaning. Collins also records a noun use for a person able to work and available to be hired. Preserve the adjective as the core learner POS and treat the noun use as a separately evidenced lexicalized POS if Boku later adopts it.  
   Sources: [employable (Wiktionary)](https://en.wiktionary.org/wiki/employable), [employable (Cambridge)](https://dictionary.cambridge.org/dictionary/english/employable), [employable (Collins)](https://www.collinsdictionary.com/dictionary/english/employable).

2. **Employability:** Wiktionary explicitly gives *employable + -ity* and labels the result a noun. The immediate base is the adjective *employable*, not directly the verb *employ*.  
   Source: [employability (Wiktionary)](https://en.wiktionary.org/wiki/employability).

3. **Reemployment:** Wiktionary explicitly gives *re- + employment* and labels the result a noun. Collins defines the hyphenated spelling *re-employment* as the act or instance of employing or being employed again. The direct base is the noun *employment*, not directly the verb *employ*.  
   Sources: [reemployment (Wiktionary)](https://en.wiktionary.org/wiki/reemployment), [re-employment (Collins)](https://www.collinsdictionary.com/dictionary/english/re-employment), [re-employ (Cambridge)](https://dictionary.cambridge.org/us/dictionary/english/re-employ).

4. **Employment / employer / employee:** Etymonline gives *employment* as *employ + -ment*. The derivational morphology research literature also lists the verb *employ* as a base for *employer* (-er), *employee* (-ee), *employment* (-ment), and *employable* (-able), with the corresponding agent, patient, result, and potential meanings. This supports distinct sibling derivations from *employ*, not a chain among the sibling nouns.  
   Sources: [employment (Etymonline)](https://www.etymonline.com/word/employment), [Paradigm Completion for Derivational Morphology (EMNLP 2017)](https://aclanthology.org/D17-1074.pdf).

## Exact Boku dataset reconciliation

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| employable | Absent | None |
| employability | Absent | None |
| reemployment | Absent | None |
| re-employment | Absent | None |
| employ | Absent | None |
| employment | Present | noun |
| employer | Present | noun |
| employee | Present | noun |

A key dataset fact: the verb *employ* itself is not an active Boku entry in this snapshot, even though *employment*, *employer*, and *employee* are. Therefore, do not build a clickable WordCard derivational chain that assumes an active *employ* card. The research graph may retain the candidate base node, but the learner-facing product needs an explicit policy for missing intermediate/base entries.

## Decision boundary

- Preserve *employ → employable → employability* as a layered chain, with the immediate base of *employability* being *employable*.
- Preserve *re- + employment* for *reemployment*; do not create a direct *employ → reemployment* edge.
- Keep *reemployment* and *re-employment* as spelling variants, not two independent lexical family members.
- Keep *employer*, *employee*, and *employment* as distinct sibling formations from the verb *employ*.
- Note that *employ* is currently absent from active Boku vocabulary; no missing entry is imported by this report.
- No human decisions, production edges, or vocabulary additions are approved by this note.
