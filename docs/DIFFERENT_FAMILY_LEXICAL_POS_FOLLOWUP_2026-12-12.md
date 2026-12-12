# Different-family lexical/POS follow-up

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research-only lexical verification. No vocabulary entry, POS annotation, family edge, approval, or production data is changed.

## 1. Scope

This note checks the queue items `differently` and participial/adjectival forms in the `different / differentiate` family, especially `differentiated` and `undifferentiated`.

## 2. Findings

| Form | POS evidence | Formation / treatment |
|---|---|---|
| `different` | Collins labels it adjective; its entry traces it to Middle English via Anglo-French from Latin `different-`, the present participle stem of `differre`. | An English adjective with a historical Latin/French borrowing path. Do not treat it as transparently formed from the modern English verb `differ` merely because of spelling. |
| `differently` | Dictionary.com, Oxford Learner's Dictionaries, Cambridge, Collins, and Historic Dictionary all label it adverb. Dictionary.com explicitly gives `different + -ly`; Historic Dictionary records historical dictionaries describing it as “from different.” | Strong direct English adjective-to-adverb relation: `different → differently`. |
| `differentiate` | Collins and Cambridge label it verb. Collins gives forms `differentiates`, `differentiating`, `differentiated`. | Keep its verb lexeme distinct from the adjective `different`; etymological relationship is historically through Latin `differentia/differentiare`, not automatically a simple modern English suffix edge from `different`. |
| `differentiated` | Cambridge independently labels it adjective and gives ordinary, biological, and educational senses. Collins also labels the spelling as the past tense and past participle of `differentiate`. Wiktionary lists both verb form and adjective. | Must be represented as at least a verb-form record and a lexical/adjectival use. Adjective senses include “clearly different” and biologically specialized. Do not collapse all uses into one POS. |
| `undifferentiated` | Oxford Learner's Dictionaries explicitly labels it adjective and defines it as lacking distinguishable parts or not being divided into different parts. | Lexicalized adjective candidate formed with negative `un-` plus the participial/adjectival form `differentiated`. Keep the adjective sense distinct from a compositional verbal passive if context demands it. |

## 3. Interpretation

### Differently

The evidence is straightforward: the word is an adverb, and the immediate base is the adjective `different` plus `-ly`. Its old attestation and dictionary treatment support a lexicalized adverb, not an ad hoc surface form. Recommended directed candidate:

`different#adj → differently#adv`

### Differentiated

This spelling is genuinely category-ambiguous in dictionaries:
- verb: past tense / past participle of `differentiate`;
- adjective: having specialized structures/functions, or clearly distinguished from others.

A single spelling node with one POS label would lose information. Boku should use POS- and sense-aware lexical records or, at minimum, separate verb-form metadata from adjective lexical entries. The adjective should not be added as an unrelated new derivational family merely because a dictionary lists it separately; it is a participial adjective related to the verb.

### Undifferentiated

Oxford's explicit adjective label confirms that this is not only an automatically generated participle string. Its normal adjective meaning (“not split into distinguishable parts”) supports a lexicalized adjectival entry. The morphological interpretation `un- + differentiated` is plausible and preserves the intermediate adjective/participle, but the graph should keep the relation type visible: prefixal formation over an adjectival participle, not a direct relation from `different`.

## 4. Sources

- Dictionary.com, [differently](https://www.dictionary.com/browse/differently): adverb POS, definitions, and explicit `different + -ly` origin.
- Oxford Learner's Dictionaries, [differently](https://www.oxfordlearnersdictionaries.com/definition/english/differently): adverb POS and usage.
- Cambridge Dictionary, [differently](https://dictionary.cambridge.org/dictionary/english/differently): adverb POS and senses.
- Historic Dictionary, [differently](https://historicdictionary.com/word/differently): modern and historical adverb entries; early dictionary descriptions “from different.”
- Collins English Dictionary, [different](https://www.collinsdictionary.com/us/dictionary/english/different): adjective POS and Latin/Anglo-French origin; lists `differently` as a derived form.
- Collins English Dictionary, [differentiate](https://www.collinsdictionary.com/dictionary/english/differentiate): verb POS and inflectional forms.
- Cambridge Dictionary, [differentiated](https://dictionary.cambridge.org/dictionary/english/differentiated): independent adjective entry and lexicalized senses.
- Collins English Dictionary, [differentiated](https://www.collinsdictionary.com/dictionary/english/differentiated): past tense and past participle classification.
- English Wiktionary, [differentiated](https://en.wiktionary.org/wiki/differentiated): separate verb-form and adjective sections.
- Oxford Learner's Dictionaries, [undifferentiated](https://www.oxfordlearnersdictionaries.com/definition/english/undifferentiated): explicit adjective POS and definition.

## 5. Boku implications and limits

1. Keep `differently` as an adverb directly based on `different`.
2. Preserve both verb and adjective records/usages for `differentiated`.
3. Keep `undifferentiated` as an adjective candidate with its negative-prefix relationship to the participial/adjectival base.
4. Do not create an untyped `different → undifferentiated` edge.
5. This pass verifies public dictionary POS evidence, not the exact current Boku raw vocabulary/POS rows. Before any data changes, compare the pinned Boku vocabulary records for all five spellings and retain the source metadata.
6. All relationships remain pending human review. No production data, graph, approvals, or `main` changes.
