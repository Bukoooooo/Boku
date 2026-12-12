# Named-family boundary follow-up: etymological families vs English derivation

Date: 2026-12-12

Status: research interpretation only. No family, edge, word, or POS is approved by this note.

## Why this follow-up exists

The latest named-family audit checks 31 seed families and finds 328 of 332 expected forms in the exploratory graph. Three seed families span multiple exploratory clusters, and three have at least one expected form absent from the derivational graph. These are useful diagnostics, but the seed lists mix at least three different notions:

1. direct English derivation (a word formed from another English lexeme);
2. a broader shared etymological root or borrowing history;
3. inflectional or participial forms of a lemma.

Those notions must not be treated as interchangeable. In particular, a family-level display may show a broad related-word group while the directed derivation graph must retain only defensible, typed, directed relationships.

## Case 1: necessary / necessarily / unnecessary / necessity / necessitate

The audit splits the expected forms across two exploratory clusters:

- Cluster `cluster:4562:0`: necessary, necessarily, unnecessary, unnecessariness.
- Cluster `cluster:4563:0`: necessity, necessitate, necessitous, necessitously.

The split is not by itself evidence of an error. The source histories distinguish several borrowing and formation pathways:

- `necessarily` is formed from the English adjective `necessary` plus `-ly`.
- `unnecessary` is formed with the negative prefix `un-` from `necessary`.
- `necessity` entered through Old French `necessité`, from Latin `necessitas`, related to `necesse` and `necessary`.
- `necessitate` entered from Medieval Latin `necessitatus`, from `necessitare`, itself from Latin `necessitas`. This is a Latin/Medieval Latin formation, not proof that English `necessitate` was derived from the English noun `necessity`.
- `necessitous` is historically associated with French `nécessiteux`, from the `necessité` branch.

Sources:
- Online Etymology Dictionary, [necessary / necessity](https://www.etymonline.com/word/necessity): necessary is traced to Latin `necessarius`; necessity to Old French `necessité` and Latin `necessitas`, related to `necesse`.
- Online Etymology Dictionary, [necessitate](https://www.etymonline.com/word/necessitate): necessitate is traced to Medieval Latin `necessitatus`, from `necessitare`, from Latin `necessitas`.
- Online Etymology Dictionary, [necessitation](https://www.etymonline.com/word/necessitation): necessitation is a noun of action from necessitate.

Research interpretation:
- Retain the English derivational edges `necessary → necessarily` and `necessary → unnecessary` as distinct candidate relationships.
- MorphyNet contains a candidate `necessity#noun → necessitate#verb` edge with an `-ate` analysis. Preserve that source record as a candidate, but do not treat it as an accepted English derivation: the etymological account traces `necessitate` through Medieval Latin `necessitatus/necessitare` from Latin `necessitas`, while English `necessity` entered through Old French/Latin. The source edge may reflect the Latin formation pathway rather than a modern English noun-to-verb derivation.
- Do not invent a direct English suffix edge `necessary → necessity`. The historical relationship is a shared Latin root and separate borrowing path, not transparently a productive English derivation.
- A broad family view may group these under a common etymological root, but must label that relation separately from direct derivation.
- Keep the English derivational candidates `necessary → necessarily` and `necessary → unnecessary` pending human review. Keep the MorphyNet `necessity → necessitate` candidate quarantined/pending with its original source annotation; classify it as historical/Latin-pathway ambiguity unless human review establishes a direct English derivation.


## Additional necessary-family forms

| Form | POS | Evidence / immediate base | Treatment |
|---|---|---|---|
| necessitous | adjective | Wiktionary gives necessity + -ous, after Middle French *nécessiteux*. The word is chiefly archaic/rare and has senses “needy,” “lacking,” or “necessary.” | Immediate base is the noun necessity; preserve the French model and low-frequency label. |
| necessitously | adverb | Wiktionary explicitly gives necessitous + -ly. | Clear adjective-to-adverb derivative, but rare. |
| unnecessariness | noun | Wiktionary explicitly gives unnecessary + -ness. | Clear adjective-to-noun derivative; uncommon and uncountable. |

Sources: [necessitous](https://en.wiktionary.org/wiki/necessitous), [necessitously](https://en.wiktionary.org/wiki/necessitously), [unnecessariness](https://en.wiktionary.org/wiki/unnecessariness).

## Case 2: form and its prefixed / derived relatives

The audit places expected forms across five clusters:

- `cluster:2066:0`: form, formation, transform, transformation, transformative, inform, information, informative, misinformation.
- `cluster:3102:0`: formal, formally, formality, formalize, formalization.
- `cluster:3106:0`: formative.
- `cluster:1674:0`: conform, conformity, conformist.
- `cluster:5354:0`: reform, reformation.

The broad historical relationship is supported: the English form group ultimately rests on Latin `forma` / `formare`. However, this does not mean every member is a direct derivative of the English noun `form`, nor that every prefixed verb should be flattened into one undifferentiated set of direct children.

Sources:
- Online Etymology Dictionary, [form](https://www.etymonline.com/word/form): English form derives through Old French and Latin `forma`; the verb also continues Latin `formare`.
- Online Etymology Dictionary, [formation](https://www.etymonline.com/word/formation): formation continues Latin `formatio`, a noun of action from `formare`.
- Online Etymology Dictionary, [formative](https://www.etymonline.com/word/formative): formative continues Latin `format-`, the past-participle stem of `formare`.
- Ernest Weekley, *An Etymological Dictionary of Modern English*, entry “form” (publicly accessible scan): discusses the `forma` root and separate prefixed compounds including conform, deform, inform, reform, and transform.

Research interpretation:
- Keep the five graph clusters separate until edge-level evidence supports particular English derivational paths.
- Record a possible higher-level `forma/formare` etymological root relation separately from direct derivation.
- Review each prefix compound's own historical pathway and English base before proposing a parent edge.
- Do not infer a direct `form → conform / inform / reform / transform` edge merely from the shared Latin root.
- This case demonstrates why connected components and named-family seeds cannot define final learner-facing families by themselves.

## Case 3: expected forms absent from the derivational graph

The current seed audit reports four missing expected forms across three families:

| Seed family | Missing expected form(s) | Initial interpretation |
|---|---|---|
| organize | disorganized | likely participial/adjectival form of disorganize; check whether it belongs as a lemma or inflectional form |
| develop | underdeveloped, redeveloped | participial forms of underdevelop / redevelop; do not count as missing derivational lemmas without a lexicalized-adjective decision |
| manage | mismanaged | participial form of mismanage; do not create a derivational edge from manage solely to represent the inflected form |

These items expose a seed-schema issue: the expected-form list does not consistently distinguish dictionary lemmas from inflected or participial surface forms.

Research interpretation:
- Keep inflectional paradigms in a separate dataset, consistent with the MorphyNet source scope and Boku's derivation/inflection separation.
- If a participle is independently lexicalized as an adjective, represent that as a separate sense/POS review question, not an automatic derivational family edge.
- Update future named-family test seeds to label expected items as `lemma`, `inflected_form`, or `lexicalized_participle_candidate`. Do not silently delete the current test items; preserve them as diagnostics until the seed schema is revised and audited.

## Recommended data-model distinction

Use separate relation layers rather than a single overloaded “family” edge:

- `derivation`: directed English lexeme-to-lexeme word formation, with source evidence and POS.
- `inflection`: lemma-to-form relationship, kept out of the derivational graph.
- `shared_etymological_root`: historical common origin, not necessarily a direct English derivation.
- `lexical_or_semantic_relatedness`: sense-level relationship, not automatically a word-family edge.

A user-facing WordCard may eventually show multiple related-word groupings, but must preserve relation type and direction. A broad etymological group must never imply that every listed word is a direct derivative of the card's headword.

## Decisions and limitations

- No candidate edge was approved or rejected.
- No source rows, POS annotations, or provenance were changed.
- No production family membership was created.
- This note is a research interpretation of the current artifact and cited etymological references, not a replacement for source-specific edge review.
