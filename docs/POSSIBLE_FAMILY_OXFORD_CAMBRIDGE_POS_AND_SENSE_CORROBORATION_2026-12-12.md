# Possible-family Oxford/Cambridge POS and sense corroboration

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Independent dictionary corroboration for the possible / possibility / impossible family, with exact Boku active-vocabulary and POS reconciliation.  
**Status:** Research-only. No vocabulary, POS metadata, family membership, graph edge, human decision, approval, or `main` change.

## Why this follow-up was needed

Earlier research established the etymological distinctions and checked the four less common derivatives. This follow-up adds independent Oxford and Cambridge dictionary evidence for the core POS and sense distinctions, especially the noun uses of *possible* and *impossible* and the noun *impossibility*. It does not turn dictionary word-family groupings into direct-parent derivation claims.

## Independent POS and sense evidence

| Lemma / use | External evidence | Interpretation |
|---|---|---|
| *possible* (adjective) | Oxford lists adjective POS and gives the “can be done or achieved” sense. | Core adjective; historical borrowing from Old French / Latin *possibilis*. |
| *possible* (noun) | Oxford has a separate noun entry for a person or thing suitable for selection. | Keep the noun as a distinct POS/sense record; do not mistake it for the ordinary substantivized phrase *the possible*. |
| *possibly* (adverb) | Oxford lists adverb POS and identifies *possible* as its word-family base. | Supports the clear *possible + -ly* branch. |
| *possibility* (noun) | Oxford lists noun POS and associates it with *possible* and *impossible*. | Word-family association is clear, but does not override the documented Old French / Latin borrowing history. |
| *impossible* (adjective) | Oxford and Cambridge both list adjective POS; Oxford records the Old French / Latin *impossibilis* origin with Latin *in-* + *possibilis*. | Preserve borrowing and historical Latin prefix structure separately from any modern English synchronic segmentation. |
| *the impossible* (noun expression) | Oxford and Cambridge list a substantivized noun use meaning something impossible or not achievable. | Record as a phrase/conversion sense if Boku models it; do not conflate it with the standalone abstract noun *impossibility*. |
| *impossibility* (noun) | Oxford lists countable and uncountable noun senses; Cambridge independently lists countable or uncountable noun POS. | Strong independent POS confirmation for the abstract noun and “an impossible thing” sense. |
| *impossibly* (adverb) | Oxford's American entry lists the adverb and illustrates manner/degree use. | Supports adverb POS; immediate base remains *impossible*. |

## Exact Boku reconciliation

The current lexical coverage snapshot records:

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| possible | Present | adjective, noun |
| possibly | Present | adverb |
| possibility | Present | noun |
| impossible | Present | adjective, noun |
| impossibly | Absent | none |
| impossibility | Absent | none |
| possibleness | Absent | none |
| impossibleness | Absent | none |

All four core forms currently present in Boku have POS metadata. The four other seed forms remain absent from both active vocabulary and POS metadata. External dictionary evidence is not an instruction to import them.

## Relation safeguards

1. Keep *possible#adjective → possibly#adverb* as the transparent English derivation.
2. Keep *possibility#noun* historically associated with Old French *possibilité* / Latin *possibilitas*. Oxford's word-family display confirms lexical association, not necessarily modern English suffixal direction.
3. Preserve *impossible#adjective* as a French/Latin borrowing with Latin *in-* + *possibilis* structure. If a synchronic English *un-/in-* analysis is represented, store it as a separate analysis with its own evidence.
4. Keep *impossibility#noun* distinct from the phrase *the impossible#noun*. The former is an abstract/count noun; the latter is a substantivized adjective expression.
5. Keep *impossibleness* and *possibleness* as rare, low-priority candidates. Their lexical attestations do not establish frequency, learner usefulness, or a requirement for inclusion.
6. Do not infer a direct derivation from Oxford's word-family list alone. Immediate base, historical source, sense, and relation type remain separate fields.

## Sources

- Oxford Advanced Learner's Dictionary, [possible (adjective)](https://www.oxfordlearnersdictionaries.com/definition/english/possible_1?q=possible).
- Oxford Advanced Learner's Dictionary, [possible (noun)](https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/possible_2).
- Oxford Advanced Learner's Dictionary, [possibly](https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/possibly).
- Oxford Advanced Learner's Dictionary, [possibility](https://www.oxfordlearnersdictionaries.co.uk/us/definition/english/possibility).
- Oxford Advanced Learner's Dictionary, [impossible](https://www.oxfordlearnersdictionaries.com/us/definition/english/impossible).
- Oxford Advanced Learner's Dictionary, [impossibility](https://www.oxfordlearnersdictionaries.com/definition/english/impossibility).
- Oxford Advanced American Dictionary, [impossible and impossibly](https://www.oxfordlearnersdictionaries.com/definition/american_english/impossible).
- Cambridge Dictionary, [impossible](https://dictionary.cambridge.org/us/dictionary/learner-english/impossible).
- Cambridge Dictionary, [impossibility](https://dictionary.cambridge.org/dictionary/english/impossibility).
- Earlier etymological and rare-form sources are catalogued in `data/research/named_family_external_evidence.json` and in `POSSIBLE_POSSIBILITY_IMPOSSIBLE_FAMILY_CASE_STUDY_2026-12-12.md`.

Accessed 2026-12-12. Dictionary POS and word-family displays corroborate lexical facts; they do not independently approve Boku graph edges or family membership.
