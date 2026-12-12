# Find-family lexical and POS audit (2026-12-12)

## Scope and method

This research-only audit checks 68 unique spellings and expressions against the exact `vocabulary.json` and `word-metadata.json` snapshots on `research/word-family-expansion-2026-12-09`. Active status requires an exact vocabulary row. The candidate set includes inflections, derivatives, compounds, phrase formations, and spelling controls.

## Dataset reconciliation

- Unique candidates checked: **68**.
- Active vocabulary entries: **5**.
- Active entries with POS metadata: **5 of 5**.
- Absent from active vocabulary: **63**.
- Metadata-only candidates: **0**.

### Active entries and POS

| Word | POS metadata |
|---|---|
| `find` | noun, verb |
| `found` | adjective, noun, verb |
| `finding` | noun, verb |
| `findings` | noun |
| `founder` | noun, verb |

### Absent candidates

`finds`, `finder`, `finders`, `findable`, `findability`, `findless`, `findling`, `foundling`, `foundlings`, `findspot`, `findspots`, `find-out`, `findout`, `finds-out`, `finds out`, `find out`, `finding-out`, `find-outable`, `finders-keepers`, `finders keepers`, `finder's fee`, `finders fee`, `fact-finding`, `factfinder`, `fact-finder`, `fault-finding`, `faultfinder`, `fault-finder`, `faultfind`, `fault-find`, `faultfinds`, `faultfinding`, `pathfinder`, `pathfinders`, `pathfinding`, `rangefinder`, `range-finder`, `viewfinder`, `view-finder`, `viewfinders`, `outfind`, `outfinder`, `outfinding`, `unfindable`, `unfind`, `befind`, `findy`, `findish`, `findful`, `finder's`, `finders'`, `founding`, `foundry`, `foundational`, `newfound`, `new-found`, `hard-to-find`, `easy-to-find`, `find-in`, `find-on`, `find-through`, `find oneself`, `find one's way`.

## Morphological and historical findings

1. **`find` is an inherited strong verb.** Old English `findan` continues Proto-Germanic `*finþaną`; the proposed deeper PIE connection with `*pent-` (“tread/go”) is not universally accepted. Its noun use is later and refers to a discovered person/thing or discovery.
2. **`found` is the irregular past tense and past participle of `find`.** Keep it as an inflection, not a suffixal derivative. Its adjective and noun uses may be lexicalized, but the form must not be confused with unrelated homographs.
3. **`finding` and `findings` have verbal and lexical noun uses.** The noun `finding` is recorded from around 1300 for the act/result of discovering; plural `findings` often means results or conclusions. Preserve noun senses separately from the participle/gerund.
4. **`finder` is the transparent agent noun** from `find + -er`, recorded from around 1300. Its compounds include `fact-finder`, `fault-finder`, `pathfinder`, `rangefinder`, and `viewfinder`. These are compounds built with `finder`, not all direct derivatives of the verb.
5. **`foundling` is historically based on the past participle.** It is formed from Middle English `founden` (“found”) plus diminutive `-ling`, originally referring to an abandoned infant. Model its base as the participial form, not a direct `find + -ling` suffixation.
6. **`findable` and `findability` are plausible transparent derivatives**, with `findability` formed from `find + -ability`; the latter is attested in information science. Confirm headword and learner-value policy before adding either to Boku.
7. **`find out` is a phrasal verb**, not a single-word prefix derivative. The phrase is attested historically; keep the open form and particle structure. Do not normalize it to `findout` without separate lexical evidence.
8. **`fault-finding` and `fact-finding` are compound/phrase formations.** `fault-finding` comes from the phrase `find fault`; `fact-finding` combines `fact` with the present participle. Related agent nouns `fault-finder` and `fact-finder` retain the `finder` base.
9. **`pathfinder`, `rangefinder`, and `viewfinder` are compounds** whose second element is `finder`. Preserve compound relations and component roles rather than making each a direct `find + suffix` edge.
10. **`founder` is a dangerous false friend in this candidate set.** Its common noun/verb senses (“one who establishes”; “sink”) are not the agent noun from `find`, despite sharing the spelling of `found`. Keep it out of the `find` family unless a distinct, sense-specific historical relationship is demonstrated.
11. **Do not infer productive-looking forms without evidence.** `findless`, `findful`, `findish`, `findy`, `unfind`, and `outfind` require direct lexical evidence. Morphological possibility is not sufficient for a learner dictionary entry.
12. **Keep `foundry`, `founding`, and `foundational` out of this family by default.** Their forms are associated with `found` (“establish/cast”), not the irregular past of `find`. The spelling overlap is not a derivational link.

## Data and modeling recommendations

- Preserve active POS for `find`, `found`, `finding`, `findings`, and `founder`, but flag `founder` as a homographic control rather than a member of the `find` family.
- Model `found` as an irregular inflection of `find`; distinguish lexicalized noun/adjective uses where supported.
- Model `finder` as the agent noun; compound descendants should retain their compound structure.
- Keep `foundling` attached to the participial base `found`, and `findability` attached to `findable` only when the intermediate lexeme is independently supported.
- Keep phrasal verbs, phrase-derived nouns, and compounds distinct from simple affixation.
- Do not create graph edges or vocabulary entries based on spelling alone.

## Sources

- Etymonline, find: https://www.etymonline.com/word/find
- Etymonline, finding: https://www.etymonline.com/word/finding
- Etymonline, finder: https://www.etymonline.com/word/finder
- Etymonline, foundling: https://www.etymonline.com/word/foundling
- Wiktionary, findability: https://en.wiktionary.org/wiki/findability
- TextProject, E4 “Find” morphological family: https://textproject.org/wp-content/uploads/e4/download/TextProject-E4-31-Find.pdf
- Oxford, *Origins: An Etymological Dictionary of Modern English*, entry “find”: https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf

## Review boundary

This is a targeted lexical/POS and morphology audit, not an exhaustive dictionary survey. Candidate absence does not prove invalidity; external attestation does not approve a word for Boku. No vocabulary, metadata, family membership, graph edge, approval, production data, or `main` changes were made.
