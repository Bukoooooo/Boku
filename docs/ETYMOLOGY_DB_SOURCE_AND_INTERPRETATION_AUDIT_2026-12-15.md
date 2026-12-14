# Etymology-DB source, licence-scope and interpretation audit

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Scope: public upstream evidence for the exact Etymology-DB snapshot used by the research audit. This is a provenance and data-interpretation note, not legal advice or approval to distribute data.

## Verified source identity

The Boku research adapter pins the official `droher/etymology-db` repository at commit `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`, release tag `2023-12`, generated 2023-12-05. The source archive is `etymology.csv.gz`, 143,436,769 bytes, SHA-256 `e36eba331b73075fd74c8281b96eb3b31bebc510dad091ddeb815453a49d594d`. The archive is not committed to this repository; it was acquired separately for ephemeral research audit. The pinned private mirror supplies only `wiktionary_codes.csv`.

Primary upstream references:
- Repository: https://github.com/droher/etymology-db
- Pinned README: https://raw.githubusercontent.com/droher/etymology-db/35bf42b83b5911e7778e3ed0d0837dc9d12537f9/README.md
- Pinned code licence file: https://raw.githubusercontent.com/droher/etymology-db/35bf42b83b5911e7778e3ed0d0837dc9d12537f9/LICENSE
- Release: https://github.com/droher/etymology-db/releases/tag/2023-12

## Data and code licence are distinct

The pinned README explicitly declares:
- dataset: Creative Commons Attribution-ShareAlike 3.0;
- code: Apache License 2.0.

The repository's `LICENSE` file is the Apache 2.0 text. It does not replace or override the README's separate CC BY-SA 3.0 declaration for the data. Keep both fields distinct in the manifest and attribution records. This audit does not determine whether a particular Boku output is a collection, adaptation, database extraction, or otherwise subject to additional obligations; the existing qualified rights-review gate remains open.

## What the source actually represents

The upstream README says the rows are extracted from Wiktionary etymology sections through semi-structured parsing. Relation labels are derived from Wiktionary etymology template names; the publisher states that it has not systematically validated individual results. The publisher says group relations are the exception to direct template-name classification: those are generated from recurring/formulaic patterns in natural-language sections.

The table is not a word-family dictionary. Its `term` may be a word, affix, or multi-word expression. Its relation inventory mixes:
- historical relationships: inheritance, borrowing, cognacy, calques, semantic loans, named-after and broad etymological relatedness;
- morphological/word-formation descriptions: prefix/suffix/confix/affix components, compounds, blends, clipping, abbreviations, initialisms and back-formation;
- ambiguous `derived_from` records;
- lexical properties such as onomatopoeia;
- structural/group nodes and reconstructed roots.

Therefore:
1. Do not flatten all relation types into a morphological family.
2. Do not infer a synchronic prefix/suffix rule from historical etymology alone.
3. Keep source relation labels, direction, language, term shape, and group/position metadata intact during review.
4. Treat `derived_from` as ambiguous unless the underlying source evidence resolves it.
5. Keep structural nodes separate from lexical edges.
6. Treat parsed rows as candidates, not verified facts.

## Boku adapter safeguards confirmed

Inspection of `research/datasets/audit_etymology_db.py` confirms the adapter:
- pins the source name, data licence, source URL, release asset, commit, version and attribution;
- requires the complete 11-column source schema;
- filters to English-to-English relations for the Boku candidate queue;
- preserves the original relation label and structural locators;
- keeps historical/semantic relations, structural nodes and lexical properties in distinct categories;
- leaves `derived_from` explicitly ambiguous;
- records the Wiktionary lineage warning and states that Etymology-DB and MorphyNet are not independent validation sources;
- emits review-only candidates and explicitly sets `automatic_import=false` and `production_files_modified=false`.

The existing audit's 9,319-row endpoint/ID review queue and the unresolved interpretation of 84,491 `has_prefix_with_root` rows remain open. This source audit does not resolve any row or relation label. In particular, the upstream prose description of relation labels is not a substitute for reviewing the original Wiktionary entry and template context for a particular row.

## Decisions unchanged

- No lexical rows or relationships were approved.
- No raw source payload was added to the public repository.
- No source licence was upgraded or treated as compatible by inference.
- No production vocabulary, `src`, `public`, or live-site file was changed.
- No write to `main`, merge, rebase, or deployment was performed.
- Human linguistic review and qualified rights/distribution review remain mandatory.

## Next evidence needed

For any proposed learner-facing etymology relation, a reviewer must inspect the exact source row and corresponding Wiktionary entry/revision, confirm the language and sense context, interpret the source template and nested group structure, and record a reasoned disposition. A relation should enter a morphological family only if separate evidence establishes that it is a present-day morphological relationship suitable for that feature. Rights review must separately determine the applicable data/database obligations for the chosen Boku distribution model.
