# Take-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Core take forms, irregular inflections, historical and modern compounds, and selected phrase-derived nouns.  
**Status:** Research-only. No production vocabulary, metadata, family memberships, graph edges, human decisions, approvals, or `main` changes.

## Exact Boku reconciliation

Snapshot: 10,865 vocabulary entries and 11,423 metadata records.

| Spelling | Active vocabulary | POS metadata |
|---|---:|---|
| take | yes | noun, verb |
| took | no | absent |
| taken | yes | adjective, verb |
| taking | no | absent |
| taker | no | absent |
| takeable | no | absent |
| retake | no | absent |
| retook | no | absent |
| retaken | no | absent |
| retaking | no | absent |
| mistake | yes | noun, verb |
| mistaken | no | absent |
| mistaking | no | absent |
| mistakable | no | absent |
| mistakably | no | absent |
| mistakeable | no | absent |
| mistakenly | no | absent |
| undertake | yes | verb |
| undertook | no | absent |
| undertaken | no | absent |
| undertaking | yes | noun |
| overtake | no | absent |
| overtook | no | absent |
| overtaken | no | absent |
| overtaking | no | absent |
| intake | yes | noun |
| outtake | no | absent |
| takeaway | no | absent |
| takeover | no | absent |
| takeoff | no | absent |
| takeout | no | absent |
| partake | no | absent |
| partook | no | absent |
| partaken | no | absent |
| partaking | no | absent |
| caretaker | no | absent |
| undertaker | no | absent |
| betake | no | absent |
| betook | no | absent |
| betaken | no | absent |
| forsake | no | verb metadata only |

**Result:** 41 unique spellings checked; 6 active vocabulary entries, all with POS metadata; 1 further spelling (`forsake`) has POS metadata but no active vocabulary row; 34 are absent from both vocabulary and metadata. The metadata-only record must not be treated as a searchable WordCard.

## Historical and morphological findings

### Core verb and irregular inflection

- **take** entered English through Old Norse `taka`, with the irregular past **took** and past participle **taken**. It displaced the older native verb `niman` in many uses. It has noun and verb uses.
- **took** is the irregular past tense, not a derivational form. **Taken** is the past participle and is also lexicalized as an adjective. Boku has `taken` with adjective and verb POS but no active `took` row.
- **taking** is the present participle/gerund and can function as a noun. It should be represented as inflection plus any lexicalized noun sense, not as an unrelated derivative.
- **taker** is an agent noun from `take + -er`; its absence is a coverage observation.
- **takeable** and **takable** are spelling variants for the adjective “capable of being taken”; do not create duplicate lexical entries without a normalization policy.

### Historical compounds and prefixed verbs

- **mistake** is historically `mis- + take`, originally “take wrongly / misunderstand.” It is now a lexicalized verb and noun. Its forms **mistook** and **mistaken** are irregular inflections. The adjective **mistaken** is lexicalized from the past participle. **Mistakenly** is an adverb from the adjective; **mistakable** is a separate adjective candidate.
- **undertake** is historically `under- + take`, originally with a sense related to taking upon oneself. **Undertook** and **undertaken** are irregular forms; **undertaking** is a lexicalized noun as well as the verb's participle/gerund. Boku has the verb and noun.
- **overtake** is `over- + take`, attested from the early 13th century. **Overtook** and **overtaken** are irregular forms; **overtaking** is participial/gerundial and may be lexicalized in specialized contexts.
- **retake** is `re- + take`; its past and participle are **retook** and **retaken**. The noun `retake` also exists, especially in photography/film contexts.
- **betake** is an older `be- + take` verb, often reflexive (“betake oneself”). Its forms are **betook** and **betaken**. Do not infer current frequency or inclusion from historical attestation alone.
- **partake** is historically a back-formation from **partaking** and **partaker**, which were modeled on Latin `participes`; it should not be naively parsed as a transparent modern `part + take` coinage. Its forms are **partook** and **partaken**.
- **forsake** is not a modern `for- + sake` formation. It is an inherited/older Germanic verb with the irregular forms **forsook** and **forsaken**. It should not be grouped as a transparent derivative of `take` solely because of the rhyme/inflection pattern.

### Noun compounds and phrase-derived forms

- **intake** is a compound from `in + take`, with noun senses including the act or amount taken in.
- **outtake** is a noun formed from the phrase `take out`; it can refer to an omitted segment or selection. Treat as phrase-derived.
- **takeaway** is formed from the phrase `take away`; it has adjective and noun uses, including food prepared to be eaten elsewhere. **Takeout** is a related North American form from `take out`; keep spelling and regional usage distinct.
- **takeover** is a noun from the phrasal verb `take over`, not a direct suffixal derivative.
- **takeoff** is a noun from `take off`, with meanings including launch/departure and imitation/parody.
- **take-up / takeup** are noun forms from the phrasal verb `take up`; spelling and sense need dictionary confirmation before inclusion.
- **caretaker** and **undertaker** are compounds with agent nouns or verbal bases, but their lexicalized senses should be represented directly rather than inferred by a generic suffix rule.
- **undertaking** is a useful example of a lexicalized noun whose immediate relationship to `undertake` is transparent but whose senses have specialized.

## Candidate relationship outline

| Form | Relationship | Relation class / handling |
|---|---|---|
| took | irregular past of take | Inflection |
| taken | past participle/adjective of take | Inflection / lexicalized adjective |
| taking | -ing form of take | Inflection / gerund noun |
| taker | take + -er | Agentive derivation |
| mistake | historical mis- + take | Prefixal compound/derivation |
| mistook | irregular past of mistake | Inflection |
| mistaken | past participle/adjective of mistake | Inflection / lexicalized adjective |
| mistakenly | mistaken + -ly | Adverbial derivation |
| undertake | under- + take | Historical prefixal formation |
| undertook | irregular past of undertake | Inflection |
| undertaken | past participle of undertake | Inflection |
| undertaking | participle/gerund and lexicalized noun | Inflection / lexicalized noun |
| overtake | over- + take | Prefixal derivation |
| overtook / overtaken | irregular forms of overtake | Inflection |
| retake | re- + take | Prefixal derivation |
| retook / retaken | irregular forms of retake | Inflection |
| betake | historical be- + take | Historical prefixal formation |
| partake | back-formation from partaking / partaker | Back-formation |
| intake | in + take | Compound |
| outtake | take out verbal phrase | Phrase-derived noun |
| takeaway | take away verbal phrase | Phrase-derived noun/adjective |
| takeover | take over verbal phrase | Phrase-derived noun |
| takeoff | take off verbal phrase | Phrase-derived noun |
| takeout | take out verbal phrase | Phrase-derived adjective/noun |
| caretaker / undertaker | compound/agent formations | Lexicalized compounds; verify immediate bases |
| forsake | separate inherited verb | Exclude from take derivation |

## Data-quality observations

1. All six active rows (`take`, `taken`, `mistake`, `undertake`, `undertaking`, `intake`) have POS metadata.
2. `forsake` has verb metadata but no active vocabulary row. Treat this as a separate metadata/vocabulary reconciliation item, not an instruction to create a WordCard.
3. Boku lacks the irregular past form `took` and the present participle `taking` in the active vocabulary, despite having the lemma. This should be reviewed against the app's policy for inflected forms and WordCard search.
4. Several transparent and useful lexical forms (`retake`, `overtake`, `partake`, `takeaway`, `takeover`) are absent from the active dataset. This is a coverage candidate list only.
5. Do not infer direct derivation from the spelling pattern `-take`: `forsake` is a separate historical verb, while `partake` has a back-formation history.
6. Strong-verb forms require explicit inflection mapping. Suffix-only morphology cannot produce `took`, `retook`, `undertook`, or `overtook`.

## Sources consulted

- Etymonline, **take**: https://www.etymonline.com/word/take
- Etymonline, **took**: https://www.etymonline.com/word/took
- Etymonline, **overtake**: https://www.etymonline.com/word/overtake
- Etymonline, **takeover**: https://www.etymonline.com/word/takeover
- Etymonline search results for **takeaway**, **takeout**, **betake**, and **takedown**: https://www.etymonline.com/search?q=take
- *Origins: An Etymological Dictionary of Modern English*, entry “take”: https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf
- Historical grammar table of irregular `-ake / -ook / -aken` verbs: https://upload.wikimedia.org/wikipedia/commons/5/58/A_modern_grammar_of_the_English_language_%28microform%29_-_intended_to_supply_deficiencies_in_Murray%27s_grammar%2C_containing_copious_exercises_and_many_new_arrangements%2C_for_the_use_of_schools_%28IA_cihm_64805%29.pdf

## Review boundary

This report is an evidence note, not an approval. Keep all candidate forms and graph edges pending human adjudication. Preserve irregular inflection, back-formation, historical prefixal formations, compounds, and phrase-derived nouns as distinct relation classes. No absent word is approved for production import.
