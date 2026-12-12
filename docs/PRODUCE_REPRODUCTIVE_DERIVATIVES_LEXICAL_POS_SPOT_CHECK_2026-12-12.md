# Produce family: reproductive derivatives lexical/POS spot-check

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** *reproductive*, *reproductively*, *reproduction*, *reproductible*, and *reproducibility*.  
**Boku snapshot:** Exact case-insensitive string search in the research-branch `vocabulary.json` and `word-metadata.json`, with active spelling and POS checked against the existing named-family coverage record where available.  
**Status:** Research-only. No vocabulary rows, metadata, family memberships, graph edges, approvals, or `main` changes.

## Findings

| Form | POS evidence | Immediate formation/base | Research treatment |
|---|---|---|---|
| reproductive | Adjective; also a specialized noun in an entomological sense in Dictionary.com/Collins-derived material | Usually `reproduce + -ive` in Etymonline; Dictionary.com gives the competing analysis `re- + productive` | Keep both source analyses visible. The common adjective is clear; the specialized noun should be separately sense-tagged and source-checked before any Boku inclusion. |
| reproductively | Adverb | `reproductive + -ly` | Directly supported by Wiktionary and Cambridge. |
| reproduction | Noun | Noun of action from `reproduce`; the English `re-` verb pathway is separate from historical `production` | Preserve `reproduce#verb → reproduction#noun` as a documented relation, not `production → reproduction` as the immediate base. |
| reproductible | Adjective, rare/historical | `reproduction + -able` per Etymonline; compare the separately spelled `reproduceable` | Preserve the unusual spelling and its distinct immediate base. Do not normalize it to `reproducible`. |
| reproducibility | Noun | `reproducible + -ity` | The immediate base is the adjective `reproducible`, not `reproduce` directly. |

## Source evidence

1. **Reproductive:** Etymonline dates the adjective to 1753 and explicitly points to `reproduce + -ive`; it also records *reproductively* and *reproductiveness* as related forms. Dictionary.com gives an alternative analysis, `re- + productive`, and records a specialized entomological noun use. This is a real source-analysis conflict, not something to silently collapse. Oxford Learner's Dictionaries independently confirms the adjective and its biological sense.  
   Sources: [Etymonline: reproductive](https://www.etymonline.com/word/reproductive), [Dictionary.com: reproductive](https://www.dictionary.com/browse/reproductive), [Oxford Learner's Dictionaries: reproductive](https://www.oxfordlearnersdictionaries.com/definition/english/reproductive).

2. **Reproductively:** Wiktionary explicitly gives `reproductive + -ly` and an adverb entry. Cambridge independently classifies the spelling as an adverb and documents its use in biological contexts.  
   Sources: [Wiktionary: reproductively](https://en.wiktionary.org/wiki/reproductively), [Cambridge: reproductively](https://dictionary.cambridge.org/dictionary/english/reproductively).

3. **Reproduction:** Etymonline identifies it as a noun of action from *reproduce*. Its entry for *reproduce* traces the verb to `re- + produce`, probably modeled on French *reproduire*. This supports *reproduce* as the immediate English base for the modern action noun. It does not justify treating *reproduction* as a simple native `re- + production` formation.  
   Source: [Etymonline: reproduction](https://www.etymonline.com/word/reproduction).

4. **Reproductible:** Etymonline dates the adjective to 1834 and analyzes it as `reproduction + -able`; it separately notes *reproduceable* (1825), formed from `reproduce + -able`, as an alternative spelling. The distinction in spelling and immediate base must remain explicit. Historical French lexicography independently records *reproductible* as an adjective, including the Académie française's 1935 and 2024 editions, although those French entries are corroboration of the form's history rather than standalone proof of modern English frequency.  
   Sources: [Etymonline: reproductible](https://www.etymonline.com/word/reproductible), [Etymonline: reproduceable](https://www.etymonline.com/word/reproduceable), [Académie française: reproductible](https://www.dictionnaire-academie.fr/article/A9R1959).

5. **Reproducibility:** Wiktionary gives `reproducible + -ity` and classifies the result as a noun meaning the quality of being reproducible. Dictionary.com lists *reproducibility* as a related noun form of *reproducible*.  
   Sources: [Wiktionary: reproducibility](https://en.wiktionary.org/wiki/reproducibility), [Dictionary.com: reproducible](https://www.dictionary.com/browse/reproducible).

## Boku active-dataset reconciliation

Exact spelling search in the current research-branch files found:

| Lemma | Active vocabulary | POS metadata |
|---|---|---|
| reproductive | Absent | Absent |
| reproductively | Absent | Absent |
| reproduction | Present | noun |
| reproductible | Absent | Absent |
| reproducibility | Absent | Absent |
| reproduce | Present | verb |
| reproducible | Absent | Absent |

The current coverage audit independently records *reproduction#noun* and *reproduce#verb* as active, and *reproducible#adjective/noun* as absent. The broader exact-file scan found no entries for the five target spellings other than *reproduction*. Absence is not an inclusion recommendation. These source-attested forms remain research candidates and must not become searchable WordCard targets without a separate human inclusion decision.

## Relation and review safeguards

- Keep `reproduce#verb → reproduction#noun` distinct from historical borrowing/formation paths involving `production#noun`.
- If *reproductive* is modeled, retain the competing `reproduce + -ive` and `re- + productive` source analyses, with provenance and review state.
- Model `reproductive#adj → reproductively#adv` as the immediate suffixal chain.
- Model `reproduction#noun → reproductible#adj` only as the source-attributed historical analysis; flag its rarity and lexicographic status.
- Model `reproducible#adj → reproducibility#noun`; do not skip the adjective intermediary.
- Keep *reproduceable*, *reproductible*, and *reproducible* as distinct spellings and analyses.
- Do not infer that *reproductive* and *reproductible* share the same immediate base merely because their spellings overlap.
- All human decisions remain pending. No graph edge or Boku inclusion is approved by this report.
