# Named word-family audit: shared roots, derivation, and inflection

## Audit results

The current named-family audit covers **31 families** and **332 expected forms**. It finds 328 in the exploratory MorphyNet graph and flags four as missing. Three named families span more than one exploratory connected component:

- `necessary`: two clusters.
- `form`: five clusters.
- `develop`: two clusters.

These results confirm that a connected component is not the same thing as a learner-facing word family, and a meaningful family may have several English derivational branches.

## Important cases

### Necessary

The expected forms split into two clusters:

- `necessary`, `necessarily`, `unnecessary`, `unnecessariness`.
- `necessity`, `necessitate`, `necessitous`, `necessitously`.

The existing etymology dossier traces `necessary` and `necessity` to the shared Latin base `necesse`, through distinct Latin forms. `necessitate` descends through `necessitas` / `necessitare`. The right representation is a shared historical-root family with separate English derivational branches. **Do not invent a direct `necessary → necessity` edge.**

### Form

The 20 expected forms occupy five exploratory clusters. They share historical links to Latin `forma`, but entered English through different borrowing and derivational histories. Keep branches such as `formal`, `conform`, `transform`, `reform`, and `inform` distinct. Do not turn the historical root into an all-to-all derivation graph.

### Develop

The `develop` family spans two clusters. The graph contains transparent English branches including `develop → development`, `develop → developer`, `develop → redevelop`, `redevelop → redevelopment`, and `develop → underdevelop`. `underdeveloped` is an OEWN adjective entry but has no OEWN derivation relation in the current source. `redeveloped` is not an OEWN lemma entry and is likely an inflected form of `redevelop`, rather than a separate derivational lemma.

### Organize and manage

- `disorganized` is one of the missing expected forms, but OEWN does contain it as an adjective. No OEWN derivation relation links it to another lemma in the current data. A path through a possible intermediate `disorganize` would need independent evidence.
- `mismanaged` is another missing expected form. It is likely an inflected surface form of the existing lemma `mismanage`, not a separate derivational lemma.

The four missing expected forms are therefore not four equivalent vocabulary gaps:
- `disorganized` and `underdeveloped` are OEWN-attested adjective entries but lack a validated relationship path in this graph.
- `redeveloped` and `mismanaged` are likely inflectional surface forms of existing lemmas and should be checked in an inflection layer before being counted as missing family lemmas.

## Recommended Boku data model

Keep these concepts separate:

1. **Direct English derivation:** directed, evidence-backed lemma-to-lemma edges such as prefixation and suffixation. Preserve source and target direction.
2. **Shared etymological root:** a family-level grouping that may connect several English branches without claiming that every member derives directly from every other member. This membership is not a directed derivation edge.
3. **Borrowing history:** retain as sourced etymological context, not as an invented modern English derivation.
4. **Inflectional form:** store under the lemma's forms/paradigm data, not as a separate derivational family member unless there is evidence that it is independently lexicalized.
5. **Lexicalized participle/adjective:** it may deserve its own WordCard when dictionary-attested, but its relationship type must be explicit and reviewed.

For WordCard, show direct derivational relatives as direct links. If the interface also shows shared-root relatives, distinguish that relationship so learners are not led to believe every word is a direct derivative of the current headword.

This is a research recommendation only. No named-family membership or relationship is approved by this audit.
