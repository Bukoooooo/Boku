# Additional morphology-source screening, part 4 (2026-12-17)

## CommonMorph English (UK): promising inflectional-form comparison source

**Source:** https://www.common-morph.com/dataset/22  
**Platform paper:** Mahmudi et al. (2026), *CommonMorph: Participatory Morphological Documentation Platform*, LREC 2026, DOI: https://doi.org/10.63317/5gqigwzjjv4b  
**Current publisher page snapshot inspected:** 2026-12-17.

The CommonMorph English (UK) dataset page reports **5,091 verified forms** and declares **CC BY 4.0**. It offers three exports:
- UniMorph-compatible standard TSV: lemma, form, UniMorph tag bundle.
- Extended TSV: stems, formulas, realizations and ratings.
- Lexicon/stems TSV: dictionary base entries and inflection classes.

The platform describes a three-stage workflow: expert linguistic initialization, contributor elicitation, and community validation. This makes CommonMorph a potentially useful source for checking inflection paradigms and form-to-lemma mappings, especially where Boku currently lacks inflectional coverage. It is not a derivational-family dataset and its forms must not be converted into WordCard headwords or derivational links automatically.

**Important limits / open checks**
1. The public English page reports the count and licence but does not, in the page content inspected, expose a pinned release identifier, file hashes, complete schema, or row-level contributor/reviewer provenance.
2. The platform paper describes expert setup, speaker submissions and peer validation, but does not report a final quality/error-rate audit for the English (UK) dataset specifically. Do not interpret the word “verified” as independently measured accuracy.
3. English (UK) is a variety-specific resource. Preserve dialect/orthography distinctions and do not silently merge forms with US English or other English varieties.
4. Inflectional forms and UniMorph tag bundles must remain typed separately from derivation, compounds, synonyms, and semantic relations.
5. Before reuse, pin all three export files, record hashes and exact download date, inspect the tag inventory and stem conventions, and determine whether the licence declaration applies to each export and any imported third-party material.

**Assessment:** candidate_for_inflectional_cross_check; not a word-family source and not yet approved for ingestion. No payload downloaded, row-level audit performed, or Boku records imported. No changes to main or the live site.

## Source references
- CommonMorph English (UK) dataset page: https://www.common-morph.com/dataset/22
- CommonMorph platform overview and three-stage workflow: https://www.common-morph.com/
- Mahmudi et al. (2026), LREC proceedings record: https://lrec.elra.info/lrec2026-main-919
