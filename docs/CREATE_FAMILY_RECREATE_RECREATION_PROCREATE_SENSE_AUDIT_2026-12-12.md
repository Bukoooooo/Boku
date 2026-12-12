# Create-family sense and direction follow-up: recreate / recreation / procreate

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research-only. No word, POS, sense, edge, family membership, human decision, or production approval is created.

## 1. Scope

This note addresses three open queue items:

- distinguish the two verb senses/histories of `recreate`;
- distinguish the leisure noun `recreation` from `re-creation` (“creating anew”);
- preserve the uncertain direction/history of `procreate`.

## 2. Recreate: same spelling, distinct histories and senses

| Lexeme/sense | POS | Meaning | Historical/formation evidence | Treatment |
|---|---|---|---|---|
| `recreate` sense 1 | verb | create anew; make again | Etymonline dates it to the 1580s and analyzes it as English `re- + create`. | Strong candidate for direct English prefixation: `create → recreate` (sense: make again). |
| `recreate` sense 2 | verb | refresh, revive, restore after exertion or weakness | Etymonline traces it to Latin `recreatus`, the past participle of `recreare` (“refresh, restore, make anew”). The verb is attested in English from the 15th/16th centuries. | Preserve as a separate sense/history. Do not automatically treat it as a second direct English `re- + create` formation. |

Etymonline explicitly separates these as `recreate (v.1)` and `recreate (v.2)`. The first is an English prefixal formation; the second comes through the Latin participial form and carries the sense “refresh/restore.” The shared Latin components explain historical relatedness, but do not collapse the two verb senses into one graph node.

## 3. Recreation: leisure vs re-creation

The spelling `recreation` has at least two historically related but semantically distinct noun senses:

1. **Recreation (leisure/refreshment):** the ordinary noun for refreshment, amusement, pastime, or a pleasurable activity. Etymonline traces the English noun from Old French `recreacion`, from Latin `recreationem`, the action noun of `recreare` (“refresh, restore, revive”). The leisure sense “refresh oneself by some amusement” is recorded around 1400.
2. **Re-creation (creating anew):** a separate hyphenated/explicitly disambiguated sense meaning a new creation, regeneration, or the act of creating anew. Etymonline records the “new creation, regeneration” sense in the early 15th century and “act of creating anew” in the 1520s.

This is not safely represented as one modern English noun derived from the single English verb `recreate`. The leisure noun was borrowed through Old French/Latin; the re-creation sense is semantically aligned with the English prefixal verb `re-create`.

**Recommended representation:** use sense IDs (or equivalent sense-aware records) for `recreation`:
- `recreation#leisure_noun`: borrowed noun with Latin `recreare` history; do not create a simple English `recreate#make_again → recreation#leisure` edge.
- `re-creation#act_of_creating_anew_noun`: related to `re-create#make_again`, with the hyphen/orthographic distinction retained when the source or sense requires it.

For WordCard display, the standard headword may remain “recreation,” but the card should distinguish the leisure noun from “re-creation” rather than presenting one as the transparent derivative of the other.

## 4. Procreate: direction and immediate base remain unresolved

| Lexeme | POS | Evidence | Interpretation |
|---|---|---|---|
| `procreate` | verb | Collins gives the origin as Latin `prōcreāre`, from `pro-` + `creāre` (“create”). Etymonline says it may be a back-formation from `procreation` or may come from Latin `procreatus`, the past participle of `procreare`. Wiktionary says the verb is inherited from Middle English `procreat(e)`, borrowed from Latin `prōcreātus`, with a surface analysis `pro- + create`. | Do not select a single English immediate base without stronger historical evidence. The Latin source is clear; whether the English verb is best modeled as a back-formation from the English noun or as a borrowing/learned formation from Latin is not settled by these sources. |

The source evidence supports the semantic and historical relation between `create`, `procreate`, and `procreation`, but does not justify an unconditional directed English edge `create → procreate` or `procreation → procreate`. Keep both as competing formation hypotheses and retain the original source wording.

## 5. Evidence and limitations

Sources consulted:

- Online Etymology Dictionary, [recreate](https://www.etymonline.com/word/recreate): separates `recreate (v.1)` “create anew” from `recreate (v.2)` “restore/refresh.”
- Online Etymology Dictionary, [recreation](https://www.etymonline.com/word/recreation): traces the leisure noun through Old French and Latin; distinguishes the “re-creation” noun sense.
- Anglo-Norman Dictionary, [recreaciun](https://www.anglo-norman.net/entry/recreaciun): records 13th-century Anglo-Norman forms and senses including re-creation, refreshment, and amusement.
- Historic Dictionary, [recreation](https://historicdictionary.com/word/recreation): compares historical dictionary etymologies, including Johnson's 1755 “from recreate” and other Latin/Old French derivations.
- Collins English Dictionary, [procreate](https://www.collinsdictionary.com/us/dictionary/english/procreate): verb POS, meanings, derived forms, and Latin `procreare` origin.
- Online Etymology Dictionary, [procreate](https://www.etymonline.com/word/procreate): explicitly preserves the alternatives “back-formation from procreation” or Latin `procreatus`.
- English Wiktionary, [procreate](https://en.wiktionary.org/wiki/procreate): records the Latin participial source and notes the surface `pro- + create` analysis.

Limitations: this source pass establishes the key sense distinctions and preserves the competing histories, but does not inspect Boku's raw lexical rows/POS data or provide a full OED entry with dated citations for every sense. Exact dataset/POS alignment remains a separate validation task.

## 6. Boku graph and WordCard recommendations

1. Separate the two `recreate` verb senses. A spelling-only node risks confusing “make again” with “refresh/restore.”
2. Keep `recreation` as a noun, but distinguish leisure/refreshment from re-creation/regeneration.
3. Do not derive the ordinary leisure noun directly from the English `recreate` (“make again”) verb.
4. Keep `procreate` direction unresolved. Store the Latin source and the back-formation alternative as competing historical analyses.
5. Keep `procreation`, `procreative`, and `procreator` as separately typed lexical items; do not infer their POS or immediate base solely from spelling.
6. All proposed relations remain research-only and pending human review. No vocabulary, POS, source, graph, or production files were changed.
