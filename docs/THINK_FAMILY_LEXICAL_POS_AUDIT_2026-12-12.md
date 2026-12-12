# Think-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Targeted source-led review of the think / thought family, including exact active-vocabulary and POS reconciliation.  
**Status:** Research-only. No vocabulary, metadata, family membership, graph edges, human decisions, approvals, production data, or `main` changes.

## Dataset reconciliation

The research-branch snapshot contains 10,865 vocabulary entries and 11,423 metadata records. Exact spelling lookup produced:

| Spelling | Active vocabulary | POS metadata |
|---|---:|---|
| think | yes | noun, verb |
| thought | yes | noun, verb |
| thinker | no | absent |
| thinking | yes | adjective, noun, verb |
| thinkable | no | absent |
| unthinkable | no | absent |
| unthinkably | no | absent |
| unthinking | no | absent |
| unthinkingly | no | absent |
| thoughtful | yes | adjective |
| thoughtfully | no | absent |
| thoughtfulness | no | absent |
| thoughtless | no | absent |
| thoughtlessly | no | absent |
| thoughtlessness | no | absent |
| rethink | no | absent |
| rethinking | no | absent |
| overthink | no | absent |
| overthinking | no | absent |
| overthought | no | absent |
| outthink | no | absent |
| freethinker | no | absent |
| freethinking | no | absent |
| think tank | no | absent as a spaced multiword expression |
| unthoughtful | no | absent |

**Result:** 25 unique spellings checked; 4 active vocabulary entries, all four with POS metadata; 21 absent from both active vocabulary and metadata. Absence means a research candidate only, not an approved dictionary addition.

## Lexical history and relationship findings

### Core verb and irregular past form

- **think** is inherited from Old English `þencan`, with Middle English forms. Etymonline describes a historical convergence of two Old English verbs, one meaning “seem” and one “exercise the faculty of reason”; the latter supplies the ordinary modern thinking sense.
- **thought** is not a regular `think + suffix` derivative. It is the irregular past-tense/past-participle form of the verb and also an independently lexicalized noun from Old English `þoht / geþoht`, historically associated with the stem of `þencan`. Keep inflection and lexical noun status distinct.
- **thank** shares a deep Germanic/Indo-European historical relationship in some etymological accounts, but it is not a modern English derivative of `think` and must not be linked as a direct family edge merely because of the historical relationship.

### Direct derivatives and layered formations

- **thinker**: agent noun from the verb `think`; direct `think → thinker` relationship.
- **thinkable**: adjective from `think + -able`, but Etymonline notes it may have been back-formed from `unthinkable`. Preserve this historical uncertainty rather than assuming a single certain chronology.
- **unthinkable**: adjective formed with `un- + think + -able` in the historical account. Its segmentation can be represented as a layered formation, but the immediate-base decision should remain explicit rather than flattening it into an unqualified one-step edge.
- **unthinkably**: adverb formed from the adjective `unthinkable + -ly`, not directly from the verb.
- **rethink**: verb formed with `re- + think`; **rethinking** can be an inflection/gerund or lexicalized noun depending on sense. Do not automatically treat every `-ing` form as a derivation.
- **overthink**: verb formed with `over- + think`; **overthinking** is usually the inflection/gerund form, while **overthought** is an irregular past form. Keep those relation types separate.
- **outthink**: transparent prefixal verb formation, but direct dictionary evidence should be attached before approval.
- **unthinking**: historically analyzed as `un- +` the present participle of `think`; it is an adjective/participle formation, not a simple inflection-only form in all uses.

### The thought-based adjective branches

- **thoughtful**: formed from the noun `thought + -ful`; active in Boku as adjective.
- **thoughtfully**: adverb from `thoughtful + -ly`.
- **thoughtfulness**: abstract noun from `thoughtful + -ness`.
- **thoughtless**: adjective from `thought + -less`.
- **thoughtlessly**: adverb from `thoughtless + -ly`.
- **thoughtlessness**: abstract noun from `thoughtless + -ness`.
- **unthoughtful** appears in some pedagogical family lists, but its status and contemporary lexicality need stronger dictionary evidence before treating it as a normal productive family member.

### Compounds

- **freethinker** and **freethinking** are compounds or compound-based formations involving `free + think(er/ing)`. Keep compound relations distinct from prefixation and suffixation.
- **think tank** is a multiword compound expression, not a single-token vocabulary spelling. It should be handled by a phrase/compound policy, not silently normalized into a one-word WordCard.

## Candidate relationship outline

| Candidate | Proposed relationship | Confidence / handling |
|---|---|---|
| thought (noun) | historical noun from the irregular stem of think | Strong historical relation; distinct lexical node and POS |
| thought (verb) | irregular inflection of think | Inflection, not derivation |
| thinker | think + agentive -er | Strong |
| thinkable | think + -able; possible back-formation from unthinkable | Chronology uncertain |
| unthinkable | un- + thinkable / layered un- + think + -able | Preserve uncertainty and layered analysis |
| unthinkably | unthinkable + -ly | Strong layered derivation |
| thoughtful | thought + -ful | Strong |
| thoughtfully | thoughtful + -ly | Strong |
| thoughtfulness | thoughtful + -ness | Strong |
| thoughtless | thought + -less | Strong |
| thoughtlessly | thoughtless + -ly | Strong |
| thoughtlessness | thoughtless + -ness | Strong |
| rethink | re- + think | Strong |
| rethinking | rethink inflection/gerund; noun use may be lexicalized | Sense/POS-aware |
| overthink | over- + think | Strong |
| overthinking | overthink inflection/gerund; noun use may be lexicalized | Sense/POS-aware |
| overthought | irregular past form of overthink | Inflection |
| unthinking | un- + present participle of think | Participial/adjectival distinction |
| outthink | out- + think | Transparent; source confirmation needed |
| freethinker | free + thinker | Compound |
| freethinking | free + thinking | Compound/adjectival use |
| thank | no direct modern English derivation from think | Exclude direct edge |

## Data-quality observations

1. The four active rows (`think`, `thought`, `thinking`, `thoughtful`) all have POS metadata. No missing-POS defect was found in this sample.
2. The active base `think` has noun and verb POS; `thought` has noun and verb POS; `thinking` has adjective, noun, and verb POS. These must remain sense/POS-aware.
3. Boku currently has `thoughtful` but not its transparent adverb and abstract-noun extensions. The absence is a coverage observation, not an instruction to import them.
4. Boku lacks `thinker` despite the well-established agent-noun relationship. This is a possible coverage candidate, not an automatic addition.
5. The irregular `thought` form demonstrates why spelling-based morphology cannot be the sole basis for identifying family links.

## Sources consulted

- Etymonline, **think**: https://www.etymonline.com/word/think
- Etymonline, **thought**: https://www.etymonline.com/word/thought
- Etymonline, **thinker**: https://www.etymonline.com/word/thinker
- Etymonline, **thinkable**: https://www.etymonline.com/word/thinkable
- Etymonline, **unthinkable**: https://www.etymonline.com/word/unthinkable
- Etymonline, **rethink**: https://www.etymonline.com/word/rethink
- Etymonline, **overthink**: https://www.etymonline.com/word/overthink
- Etymonline, **unthinking**: https://www.etymonline.com/word/unthinking
- Etymonline, **thoughtful**: https://www.etymonline.com/word/thoughtful
- Etymonline, **thoughtless**: https://www.etymonline.com/word/thoughtless
- TextProject, **Morphological Family for Think**: https://textproject.org/wp-content/uploads/s4/S4-15-think.pdf
- Oxford-derived historical etymological reference, *Origins: An Etymological Dictionary of Modern English*, entry “think” (search result excerpt): https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf

## Review boundary

This report is an evidence note, not an approval. Keep all candidate edges and any proposed additions pending human adjudication. Do not infer direct derivation from shared remote ancestry, spelling resemblance, or semantic similarity. Keep inflection, derivation, compounds, and historical cognacy in separate relation classes.
