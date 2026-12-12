# Say-family lexical and POS audit (2026-12-12)

## Scope and reconciliation

This research-only audit checks 62 unique spellings and expressions associated with **say**, its inflectional paradigm, compounds, and orthographic/etymological false positives. Candidate spellings were normalized to lowercase and matched exactly against the research-branch `vocabulary.json` and `word-metadata.json`.

Snapshot:
- `vocabulary.json`: `24748b12af356bd3e65ab2fd35c411a7eadcfecb`
- `word-metadata.json`: `1ece540d0e49e6449339f90f694cc4792bdd6038`

Results:
- 62 unique candidates checked.
- 6 active entries: `say`, `saying`, `gainsay`, `saw`, `assay`, `essay`.
- All 6 active entries have POS metadata.
- 56 candidates are absent from both active vocabulary and metadata.
- No metadata-only candidates.

The active `saw`, `assay`, and `essay` entries are not automatically members of the modern `say` derivational family. Their distinct histories are documented below.

## Candidate inventory

```text
say, says, said, saying, sayer, sayable, unsay, unsaid, unsaying,
saying-so, gainsay, gainsays, gainsaid, gainsaying, naysayer,
saysay, say-so, say-so's, sayability, sayest, saith, sayeth,
forsay, resay, oversay, undersay, mis-say, missay, sayers,
sayings, sayed, sayeress, sayee, sayably, sayingly, sayword,
saw, saws, sawed, sawn, sawing, sawyer, sawyers, saw-like,
assay, assays, assayed, assaying, assayer, assayers,
essay, essays, ess ayed, essaying, essayer, essayist,
essayistic, essayism, soothsayer, soothsayers, say-nothing,
say-all
```

## Morphological and historical findings

### 1. Core say paradigm

- **say** descends from Old English `secgan`, “to utter, inform, speak, tell,” from Proto-Germanic `*sagjanan`.
- **says** is the third-person singular present form; **said** is the irregular past and past participle; **saying** is the present participle/gerund and also a lexicalized noun meaning an utterance or maxim.
- **sayer** is a legitimate agent noun (“one who says”), also visible in compounds such as **soothsayer** and **naysayer**. It is not present in the active Boku vocabulary snapshot.
- **sayable** and **unsay** are morphologically plausible formations, but should be admitted only with lexical evidence and a defined sense. **unsaid** is a participial/adjectival form of unsay or say, not a separate inflection of say.
- **sayest**, **saith**, and **sayeth** are historical/archaic inflectional forms. They should not be treated as productive modern lemmas.
- **say-so** is a lexicalized phrase-derived noun, not a simple suffixal derivative. **saying-so**, **say-nothing**, and **say-all** should remain phrase/compound review items rather than automatic family members.

### 2. Gainsay and compounds

- **gainsay** is historically transparent: Old English `gegn-` (“against”) + **say**, literally “say against,” meaning contradict or deny. It is a distinct prefixed lexeme, not an inflection of say.
- **gainsays**, **gainsaid**, and **gainsaying** are forms of gainsay. Preserve them in its own inflectional paradigm.
- **naysayer** is a compound built from **nay** + **sayer**. It belongs in a broader sayer/compound relation, not as a direct derivative of the verb say.
- **soothsayer** is historically **sooth** + **say** / **sayer**, originally a person who speaks truth and later a fortune-teller. It is a compound, not a direct suffixal derivative.
- **unsay** is a prefixal verb with its own paradigm; **resay**, **oversay**, **undersay**, **forsay**, **missay**, and **mis-say** should not be added merely by productive-looking prefix substitution. Verify lexical status and sense individually.

### 3. Saw: three distinct lexical histories

The spelling **saw** is highly ambiguous and must be POS- and sense-aware:
- **saw** meaning a proverb or maxim descends from Old English `sagu`, “saying, discourse, speech, tradition,” from the same Germanic “say/speak” word family as **say**. It is a historical lexical relative, but not a modern derivative formed from the present-day verb say.
- **saw** meaning a toothed cutting tool comes from Old English `sagu` and a separate Proto-Germanic source related to cutting, ultimately PIE `*sek-`; it is unrelated to say.
- **saw** as the past tense of **see** is a verb inflection of see and is unrelated to say.
- **saws**, **sawed**, **sawn**, and **sawing** are ambiguous forms of the cutting-tool verb; do not assign them to the say family based on spelling.
- **sawyer** is an agent noun for a person who saws wood, not an agent noun of say.

The current vocabulary's `saw` entry has noun and verb POS labels but does not by itself disambiguate these senses. Any future family link must be sense-specific.

### 4. Assay and essay: spelling resemblance, not say derivation

- **assay** entered English through Anglo-French `assaier/assai`, from Old French `essai`, “trial, attempt.” Its modern technical sense includes testing the quality or composition of a substance.
- **essay** entered English from French `essai`, ultimately from Late Latin `exagium`, “a weighing.” **Assay** and **essay** are historical doublets/variant borrowings, not derivatives of **say**.
- **assayed**, **assaying**, and **assayer** belong to assay; **essayed**, **essaying**, **essayist**, and **essayistic** belong to essay. Keep their own paradigms and derivational branches.
- **essayism** is not assumed to be a standard lemma without lexical verification. **essayer** may be confused with the verb “essay” or an agent noun; validate before inclusion.

## Recommended relationship policy

1. Treat `say` as the base lemma; keep `says/said/saying` in its inflectional and verbal-noun layer.
2. Treat `sayer` as a derived agent noun, subject to a lexical entry and POS check.
3. Keep `gainsay` as a historically prefixed lexeme with its own inflections.
4. Treat `soothsayer` and `naysayer` as compounds involving `sayer`, not simple direct derivatives.
5. Disambiguate the three senses of `saw`; only the proverb/saying sense has a historical relationship to say, and that relationship is cognate/lexical-historical rather than a modern derivational edge.
6. Keep `assay` and `essay` separate from say; connect them to each other only through their shared French etymological source/doublet relationship if the graph supports that relation type.
7. Keep archaic forms, speculative prefix formations, and unverified derivatives in review.

## Sources consulted

- Etymonline, “say”: https://www.etymonline.com/word/say
- Etymonline, “gainsay”: https://www.etymonline.com/word/gainsay
- Etymonline, “assay”: https://www.etymonline.com/word/assay
- Etymonline, “essay”: https://www.etymonline.com/word/essay
- Etymonline, “saw”: https://www.etymonline.com/word/saw
- Etymonline, “soothsayer”: https://www.etymonline.com/word/soothsayer
- *Origins: An Etymological Dictionary of Modern English*, entries “say” and “saw”: https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf

## Change boundary

Documentation only. No changes to `vocabulary.json`, `word-metadata.json`, family memberships, graph edges, human decisions, approvals, production application files, or `main`.
