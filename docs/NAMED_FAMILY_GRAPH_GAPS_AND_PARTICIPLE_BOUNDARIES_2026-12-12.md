# Named-family graph gaps: missing forms and participle boundaries

**Date:** 2026-12-12  
**Workflow evidence:** Word-family generator and validator, run #1291, commit `db01cd78a7f00fcfcfe45a889eb4d5cbe014e919`  
**Status:** Research-only interpretation of generated audit output and dictionary evidence. No vocabulary, POS metadata, family membership, graph edges, approvals, or `main` changes.

## 1. Generated named-family coverage

The completed run audited all 31 named-family seeds:

- 332 expected lemma memberships across 31 families.
- 328 expected lemmas found in the exported exploratory graph.
- Four expected spellings absent from that graph.
- Three families span multiple exploratory clusters: `necessary`, `form`, and `develop`.
- All 31 named families have external evidence notes.

The four graph-absent spellings are:

| Family | Expected spelling absent from graph | Active Boku vocabulary | Boku POS metadata |
|---|---|---:|---|
| organize | disorganized | No | No |
| develop | underdeveloped | No | No |
| develop | redeveloped | No | No |
| manage | mismanaged | No | No |

These are not four confirmed missing derivational edges. The exact-form review below shows why the seed's expected-lemma list and the derivational graph's lemma inventory must remain distinct.

## 2. Dictionary evidence and morphological status

### disorganized

Oxford lists **disorganized** as an adjective meaning badly planned or unable to plan or organize well. Oxford's `organize` word-family listing includes `organized` and contrasts it with `disorganized`. This supports the lexical adjective and its relation to the organize branch, but it does not make the spelling a simple base lemma equivalent to `organize`. A likely layered analysis is `organize → disorganize → disorganized`, with the final `-ed` participial/adjectival layer kept distinct from the `dis-` derivation.

### underdeveloped

Oxford lists **underdeveloped** as an adjective and gives the sensitive-use warning for applying it to countries or societies. Its lexical adjective status means it should not be dismissed as merely a transient inflection. However, the form is morphologically related to the verb `underdevelop` and the participial adjective `developed`. Keep its dictionary-entry candidacy separate from any proposed derivational edge or automatic vocabulary import.

### redeveloped

Oxford gives **redeveloped** as both the past simple and past participle of the verb `redevelop`; Cambridge independently labels it the past simple and past participle. Therefore, the seed spelling is an inflected verb form, not a separate derivational lemma by default. The derivational candidate is `develop → redevelop`; `redeveloped` belongs in the inflection/participle layer unless a distinct lexicalized adjective sense is separately evidenced.

### mismanaged

Oxford gives **mismanaged** as both the past simple and past participle of `mismanage`. The seed spelling is therefore an inflected form of the prefixed verb, not a separate derivational lemma by default. The relevant derivational candidate is `manage → mismanage`; the `-ed` form should be represented in the inflection/participle layer.

## 3. Interpretation for Boku's data model

1. Keep derivational lemmas, inflected forms, and lexicalized participial adjectives as separate categories.
2. Do not force `redeveloped` or `mismanaged` into the derivational graph as independent lemma nodes solely because the seed list includes them.
3. Retain `disorganized` as a dictionary-attested adjective candidate, while representing its layered morphology explicitly and checking whether Boku should include it as a headword.
4. Retain `underdeveloped` as a dictionary-attested adjective candidate, with a usage/sensitivity note if it is ever considered for learner-facing inclusion.
5. Do not add any of these spellings to active vocabulary, metadata, or family memberships through this audit. Their absence is a review finding, not an import instruction.

## 4. Cluster-boundary follow-up

The same generated audit reports that the `necessary`, `form`, and `develop` named families span multiple exploratory clusters. This is a graph-boundary signal, not proof that the clusters should be merged:

- **necessary:** the expected forms are split between the `necessary / unnecessary / necessarily` area and the separate `necessity / necessitate / necessitous` area. The earlier research notes already warn that shared Latin ancestry does not establish a direct modern English `necessity → necessitate` edge.
- **form:** the expected forms are distributed across five exploratory clusters, including the `conform`, broad `form / inform / transform`, `formal`, `formative`, and `reform` branches. Preserve sense and POS boundaries; do not merge the clusters simply because they share a historical root or spelling.
- **develop:** the expected forms are split between the main `develop / development / redevelop` cluster and a separate `developed / undeveloped` participial-adjective cluster. This is consistent with the need to model participles and lexicalized adjectives separately.

All generated graph edges and human-decision fields remain pending. The workflow's automated lexical-support labels are prioritization evidence only, not approval.

## 5. Sources

- Oxford Learner's Dictionaries, [disorganized](https://www.oxfordlearnersdictionaries.com/definition/english/disorganized), [organize](https://www.oxfordlearnersdictionaries.com/us/definition/english/organize), [underdeveloped](https://www.oxfordlearnersdictionaries.com/definition/english/underdeveloped), [redevelop](https://www.oxfordlearnersdictionaries.com/definition/english/redevelop), and [mismanage](https://www.oxfordlearnersdictionaries.com/definition/english/mismanage).
- Cambridge Dictionary, [redeveloped](https://dictionary.cambridge.org/dictionary/english/redeveloped).
- GitHub Actions artifact from run #1291: `word-family-named-family-audit.json`, `word-family-anchor-edge-cuts.json`, and `word-family-validation.json`. The artifact is generated from the stated research-branch commit and retained as a run artifact.

## Decision boundary

No word was imported, no metadata was changed, no seed was edited, and no graph edge was approved or rejected. Human decisions remain pending.
