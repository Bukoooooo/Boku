# Linguabase CC0 and upstream-source scope review

Date: 2026-12-14  
Branch: research/dataset-integration-2026-12-12  
Status: provenance and licence-scope research for qualified review; not a legal opinion or clearance.

## Executive finding

Linguabase declares CC0 1.0 Universal and says it is free for commercial use with no attribution required. Its public provenance describes 70+ structured linguistic sources and specifically names WordNet, Roget's Thesaurus, the NASA Thesaurus and Library of Congress classifications among its foundations. The project also describes Wikipedia extraction, LDA/Word2Vec, 2.3 million supercomputer hours, professional lexicography, hand-curated lists and 130 million LLM inferences.

The Boku-used `word_families` table is a merged set of morphological and etymological relatives. Its table README exposes only `word` and `relatives` columns; it does not provide row-level source, relation type, or source-version provenance. It says the `full` tier is a merged superset of candidate families and the `core` tier is additionally cleaned to remove false cognates and string-similarity look-alikes. The main README excludes third-party dictionary entries that the project says it does not own, but does not identify which of the 70+ sources contribute to each table or which source licences/versions apply.

CC0 can waive rights held by the declarant; it cannot waive third-party rights that IDEA.org does not own or control. The CC0 declaration may be fully valid for the project's own compilation and generated material, but the exact source-to-table mapping and rights chain need confirmation before Boku treats all Linguabase family assertions as unconditionally cleared for commercial redistribution.

## Public licence and provenance statements

### CC0 declaration

The Linguabase README and LICENSE identify CC0 1.0 Universal and describe the release as public domain, no rights reserved, no attribution required and commercial use welcome. The release includes 13 tables and more than 250 million word-to-word relationships.

### 70+ source claim

The Linguabase About and How It Was Built pages describe 70+ structured linguistic sources. They name WordNet, Roget's Thesaurus, NASA Thesaurus and Library of Congress classifications among the foundations. The How It Was Built page also describes Wikipedia extraction, topic modeling using 2.3 million supercomputer hours under an NSF grant, professional lexicography, hand-curated word lists and 130 million LLM inferences during 2024–2026.

The public pages do not provide a complete 70+ source inventory, exact editions/revisions, a source-to-table mapping, or per-source licence/permission schedule.

### Excluded third-party dictionary material

The README says two internal layers are withheld because they are not the project's to give away: literary usage quotes from copyrighted books and dictionary entries compiled from third-party dictionaries such as Oxford and Merriam-Webster. It says the published definitions table is independently authored and not copied from dictionaries.

This is evidence that the project recognizes source-rights limits and excludes at least some third-party material. It does not establish which of the remaining 70+ sources are included, which are excluded, or whether any third-party source contributes to the word_families table.

## Word-families table evidence

The current README describes `word_families` as morphological and etymological kin, including inflections, derivations and etymological relatives. The table-specific README describes:

- `word` as the headword and `relatives` as a list of family members.
- `full` as the merged superset of candidate families.
- `core` as an additionally cleaned source, with false cognates and string-similarity look-alikes removed.
- Family membership as a model/heuristic judgment, not definitive etymology.

The published table schema contains only `word` and `relatives`; it does not include source IDs, licence IDs, relationship types, confidence/evidence labels, or per-row source references. Consequently Boku cannot map a particular relative to WordNet, Roget's, another structured resource, human lexicography, LLM inference, or another source using the public table schema alone.

## Boku's current use and limits

The Boku manifest records Linguabase as CC0 1.0 and identifies `broad_family_candidates` among its features. The default family adapter uses the cleaned `core` tier and Boku target anchors only. The independent core target-anchor audit records 169,704 raw edges, skips 524 self-relations, and emits 169,180 normalized Linguabase family-candidate assertions. It does not import inbound edges from external anchors or the lower-precision `full` tier by default.

This is a conservative technical scope relative to the full 1.45-million-row table, but it does not resolve source rights for the core family relations. The core tier is a cleaned subset of the same composite source family table; cleaning does not itself prove that all source rights are cleared.

## Questions for qualified review and upstream confirmation

1. Can IDEA.org provide the full list of 70+ structured linguistic sources, including exact title, publisher, version/revision, source URL and licence/permission for each? The project already confirms Wiktionary as one of these sources; what exact dump/revision and tables use it?
2. Which of those sources contribute to `word_families`, specifically, and which contribute only to associations, senses, definitions, topics or other tables?
3. Does WordNet, Roget's Thesaurus, or any other third-party lexical resource contribute copied or adapted material to the `word_families` relatives list? If WordNet is used, which release and how are Princeton's copyright notice and disclaimer preserved?
4. Are the family relations generated entirely by IDEA.org's own algorithms/LLMs, or are some source relations copied, normalized, merged or inferred from third-party datasets?
5. What rights basis allows IDEA.org to dedicate the entire published `word_families` table under CC0 1.0, including any third-party source material?
6. Does the statement that third-party dictionary entries are excluded also cover all non-dictionary source materials with licence restrictions, and can the excluded-source list be provided?
7. Can a source manifest or per-row source lineage be provided for `word_families`, even if the public export omits that metadata?
8. Which Linguabase release/version and exact `word_families.core` files were used in Boku's pinned snapshot revision? Does the core table contain Wiktionary-derived text, relations, or database extracts?

## Disposition

- Retain CC0 1.0 as the upstream-declared licence; do not infer that the declaration is invalid.
- Do not treat CC0 as proof that third-party rights are extinguished.
- Keep Boku's use limited to the cleaned `core` tier and target anchors by default.
- Keep all Linguabase-derived assertions at candidate status; no relation is accepted solely because Linguabase labels the dataset CC0.
- Do not assign specific relation types to Linguabase relatives without linguistic validation; the table combines inflections, derivations and etymological kin.
- Obtain source inventory, table-level mapping and rights confirmation from IDEA.org before public/commercial redistribution.
- No rights state, distribution model or production approval changes by this report.

## Sources

- Linguabase dataset README: https://huggingface.co/datasets/linguabase/linguabase
- Linguabase word_families table documentation: https://www.linguabase.org/sample-data.html
- Linguabase About: https://www.linguabase.org/about.html
- Linguabase How It Was Built: https://www.linguabase.org/how-it-was-built.html
- Creative Commons CC0 1.0 Universal: https://creativecommons.org/publicdomain/zero/1.0/

## Conclusion

Linguabase's CC0 declaration is clear, but its 70+ source provenance is not. Its How It Was Built page calls WordNet a public-domain lexicon, while Princeton's official WordNet 3.0 licence retains Princeton copyright and requires preservation of copyright/disclaimer notices. The exact WordNet release and table-level use remain unknown. The word_families table has no row-level source lineage and is described only as a merged set of morphological and etymological families. Keep the existing CC0 status and conservative core/target-anchor use, while obtaining source-to-table and rights confirmation for the third-party inputs.

## WordNet is licensed, not public-domain-dedicated (2026-12-14)

Linguabase's How It Was Built page describes WordNet as a "public domain lexicon" among its 70+ reference sources. Princeton's official WordNet licensing page instead describes WordNet as unencumbered and commercially usable under a specific licence agreement. The official WordNet 3.0 licence states "WordNet 3.0 Copyright 2006 by Princeton University. All rights reserved," requires the copyright notice, disclaimer and statements to appear on all copies and modifications, and says copyright title remains with Princeton University. This is a permissive commercial-use licence, but it is not a CC0/public-domain dedication.

This does not prove that WordNet 3.0 is the exact version used by Linguabase, or that WordNet contributes to the word_families table rather than another table. Linguabase does not identify the WordNet release or map its 70+ sources to tables. It does, however, make the public-domain characterization too broad if it refers to Princeton's WordNet database under the 3.0 licence. If WordNet material is included in any Linguabase table, the source licence notice and disclaimer may need to be preserved independently of the project's CC0 dedication. The exact release, table usage and notice treatment must be confirmed with IDEA.org.


## Wiktionary is an explicitly named Linguabase source (2026-12-14)

Linguabase's own "What other sources of semantic data are out there?" page explicitly states: "We use Wiktionary as one of our 70+ sources." It describes Wiktionary as a CC-licensed resource. Wiktionary's official copyright/licensing policy says its original text is dual-licensed under CC BY-SA 4.0 and the GNU Free Documentation License; the Wikimedia Foundation Terms of Use likewise identify CC BY-SA 4.0 for contributed text. CC BY-SA 4.0 includes attribution, share-alike and sui generis database-right provisions where applicable.

This is a confirmed upstream dependency of Linguabase as a whole, but its contribution to the Boku-used word_families table is not mapped. That table is described as assembled from etymological and morphological sources, which makes Wiktionary a plausible contributor, but the table's public schema has no source field or row-level provenance. The exact Wiktionary dump/revision and any source-specific exclusions are not disclosed. If Wiktionary-derived material is incorporated into the family table in a manner covered by CC BY-SA 4.0, the CC0 declaration cannot extinguish the rights or conditions held by Wikimedia contributors. The reviewer must determine whether the table contains copied/adapted material, factual extraction protected by database rights, or only independently generated inferences from source evidence.


## Private-mirror file-level release reconciliation (2026-12-14)

The pinned private mirror was compared file-by-file against the public Linguabase v1.0 and v1.1 commits in workflow [49257969714](https://github.com/Bukoooooo/Boku/actions/runs/49257969714), artifact `16736872062`. The audit compared 60 files against each upstream release: 8 matched both releases, 12 matched v1.1 only, and 40 matched neither release or were modified.

The Boku-relevant files are not all clean release copies:
- `vocabulary/vocabulary.core.parquet` and `vocabulary/vocabulary.core.tsv.gz`: neither release / modified.
- `vocabulary/vocabulary.full.parquet` and `vocabulary/vocabulary.full.tsv.gz`: neither release / modified.
- `word_families/word_families.core.parquet` and `word_families/word_families.core.tsv.gz`: neither release / modified.
- `word_families/word_families.full.parquet` and `word_families/word_families.full.tsv.gz`: v1.1 only.
- `vocabulary/README.md`: neither release / modified; `word_families/README.md`: v1.1 only.

This means the private `vocabulary.core` used for familiarity prioritization and the cleaned `word_families.core` tier used by Boku's conservative adapter cannot be described as byte-identical v1.0 or v1.1 files. The full family table is v1.1-only, but the core family file is not. This does not prove that the CC0 declaration is invalid or that modified files contain third-party material; it means the private mirror's exact transformation and source lineage are not established by the upstream release hashes.

The source register now records these per-file classifications and a regression test preserves them. Until the changes are explained and tied to the upstream source, keep the current CC0 status as publisher-declared but do not treat the private mirror's modified vocabulary/core-family files as a clean, verified release snapshot or as cleared for product import. Continue using Linguabase only as a weak research discovery signal, not as correctness or family approval evidence.


The file-level status assertions were added to `research/datasets/test_source_license_register.py` and passed in workflow [49292362407](https://github.com/Bukoooooo/Boku/actions/runs/49292362407). The register preserves the exact classification of the Boku-used `vocabulary.core` and `word_families.core` files as neither byte-identical v1.0 nor v1.1.


## Public aggregate-fingerprint gate tightened (2026-12-15)

A review of `research/datasets/source_export_policy.py` found that the public aggregate-fingerprint policy blocked CogNet-tainted MorphyNet/UniMorph derivations and unreviewed source/kind combinations, but still allowed Linguabase `family_candidate` fingerprints. This was inconsistent with the unresolved table-level provenance recorded above: the `word_families` table has no row-level source/licence lineage, and the CC0 declaration does not independently resolve its named third-party inputs.

The policy now withholds Linguabase family-candidate relation hashes and normalized-form hashes from public aggregate fingerprint artifacts under the stable reason `linguabase_family_upstream_rights_unresolved`. This is stricter than merely withholding raw JSONL: SHA-256 hashes of common or guessable words/relations are not treated as anonymization. The local research assertion JSONL gate remains separate and unchanged. Regression tests now require Linguabase family fingerprints to be blocked while preserving the existing allowlist for other reviewed dataset/kind pairs.

This is a technical distribution safeguard, not a conclusion that Linguabase's CC0 declaration is invalid. LIC-10/11/12 remain open; no source rows, rights status, or production approvals changed. The dedicated JSONL export-policy workflow [49402383233](https://github.com/Bukoooooo/Boku/actions/runs/49402383233) completed successfully on 2026-12-15; its policy test step passed. This validates the guard and regression fixture, not legal rights or production eligibility.
