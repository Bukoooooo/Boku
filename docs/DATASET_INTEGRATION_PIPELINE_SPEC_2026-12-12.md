# Boku Dataset Integration Pipeline Specification

Date: 2026-12-12  
Working branch: `research/dataset-integration-2026-12-12`  
Private source snapshot: `Gwizdo/Boku-Datasets@7251b0194967b607fb8126efce2d09b7c068e7ca`

## Pipeline architecture

1. **Inventory and schema discovery**: enumerate the private Hugging Face repository at a pinned revision; inspect file counts, formats, schemas, row counts, nested JSON shapes, documentation and licence indicators.
2. **Source-specific extraction**: each adapter reads only its relevant private source files and emits normalized assertions with source row locators, source-record hashes, source POS/tags, attribution and licence metadata. By default, assertions are limited to Boku vocabulary and curated-family endpoints; full-corpus extraction is an explicit opt-in.
3. **Schema validation**: validate each assertion against `schemas/dataset-assertion.schema.json`. Invalid records go to a locator-only review queue.
4. **Lineage-aware reconciliation**: compare canonical relation keys across datasets, preserve source assertions, and weight corroboration by upstream lineage rather than number of files.
5. **Conflict review**: emit review items with dataset revision, source file, row locator, source-record hash and reason. Do not export raw source records or lexical forms in the default audit artifacts.
6. **Integration gate**: produce an approved candidate package only after source validation, attribution/licence review and explicit user approval. No automatic production import.

## Source-to-feature adapters

| Boku feature | Primary adapter/source | Secondary evidence | Current handling |
|---|---|---|---|
| Derivational families | MorphyNet derivation TSV | UniMorph derivations, Fixie, CatVar | Directed subject-to-derived assertions with POS, affix, relation type and lineage. UniMorph/Fixie are not independent MorphyNet confirmations. |
| Inflections | UniMorph `eng` | Linguabase broad family relations only as candidates | Lemma-to-form assertions preserve the complete feature bundle. Never merge with derivation edges. |
| Segmentation | Fixie and MorphoSeg | UniMorph segmentations | Preserve surface segments separately from underlying/original segments, source role labels and segmentation convention. |
| Roots | Fixie underlying segments labelled root; MorphoSeg Base/Root roles | UniMorph segmentations where role can be verified | Root candidates remain source-labelled English base forms. Do not treat them as a full classical-language etymological-root dictionary. |
| Prefixes and suffixes | Fixie affix table; MorphyNet affix inventory | MorphoSeg segment roles | Preserve role, surface/canonical form, gloss/class/POS-change when supplied, and source-specific notation. |
| Definitions | Open English WordNet sense-linked synset definitions | Linguabase word-keyed definitions | WordNet definitions retain sense and synset IDs, POS and source file. Linguabase definitions remain word-keyed unless a sense link exists. |
| Semantic relations | Open English WordNet synset relations | Linguabase antonyms, associations, topics | Preserve typed relations and sense/synset identity. Do not mix semantic edges into morphology graphs. |
| Broad word-family candidates | CatVar clusters; Linguabase word_families | MorphyNet/UniMorph only after relation-type validation | CatVar cluster membership and Linguabase relatives remain broad family candidates, not assumed derivations. |
| Historical etymology | Etymology-DB relationship export | None of the current morphology sources is a substitute | Blocked: actual relationship export is absent from the private HF repository. |

## Normalized assertion contract

The draft JSON Schema is `schemas/dataset-assertion.schema.json` (version 1.0.0). Assertion kinds include:
- `derivation`
- `inflection`
- `segmentation`
- `morpheme_entry`
- `morpheme_definition`
- `lexical_definition`
- `etymology`
- `semantic_relation`
- `pos_assertion`
- `family_candidate`

Every assertion retains:
- source dataset and pinned revision;
- source file and source-record locator;
- source-record SHA-256;
- licence and attribution identifiers;
- lineage group;
- original source POS and morphology tags;
- relation direction, affix and feature bundle where relevant;
- segmentation surface/underlying parts and role labels where relevant;
- sense/synset IDs for sense-aware lexical assertions;
- validation status, checks, warnings and review reason.

## Deduplication rules

- Canonical deduplication never deletes or overwrites source assertions.
- Derivation keys include normalized base, derived form, direction, relation type, POS transition and affix analysis. Different analyses remain attached to one canonical pair as separate source assertions.
- Inflection keys include lemma, form and the complete feature bundle. Inflections are never deduplicated against derivations merely because the word pair matches.
- Segmentation keys include word, source, segment sequence, underlying sequence and role sequence. Different segmentations remain alternatives.
- Morpheme entries are keyed by normalized form plus role. A root and an affix with the same spelling remain distinct roles.
- Lexical definitions are keyed by lexeme plus sense/synset identity when available. Word-only definitions remain explicitly less sense-specific.
- Semantic relations retain relation type, direction and sense/synset identity.
- Historical etymology is a separate graph and cannot be inferred from modern segmentation.

## Lineage and evidence weighting

- MorphyNet, UniMorph English derivations and Fixie derivational segmentations share a MorphyNet-derived lineage group.
- MorphyNet and UniMorph derivations share 222,638 exact directed pairs in the audited snapshot; normalized POS/affix analyses match for every shared pair. They are not independent evidence votes.
- Fixie segmentation derives from MorphyNet; its affix glosses and POS-change notes are additional Fixie-authored annotations, not independent confirmation of the underlying derivation edge.
- MorphoSeg is Wiktionary-derived but is maintained as a separate annotation lineage until a more detailed record-level lineage audit justifies grouping it.
- Linguabase, CatVar and Open English WordNet retain their own source lineages and licences.

## Validation and review triggers

- malformed field count, empty endpoints or empty segmentation;
- self-edge;
- multiple analyses for one directed pair;
- POS/affix disagreement across source assertions;
- relation target missing from the source's synset inventory;
- segmentation/underlying-role count mismatch;
- unknown or conflicting morpheme role;
- untyped broad-family edge;
- uncertain or missing source attribution/licence;
- missing source export, as with Etymology-DB.

Review queue entries should contain hashes and stable source locators, not raw dataset files. Reviewers resolve locators against the private HF repository at the recorded revision.

## Workflow files

- `.github/workflows/dataset-inventory.yml`: private inventory, structural inspection and Boku coverage/overlap.
- `.github/workflows/dataset-relation-audit.yml`: lightweight MorphyNet/UniMorph/Fixie relation reconciliation and locator-only queue.
- `.github/workflows/dataset-normalization-preview.yml`: schema tests and source-specific normalization in aggregate-only mode.
- `.github/workflows/dataset-json-schema-inspection.yml`: privacy-safe nested JSON schema inspection.

All workflows use `secrets.HF_TOKEN` to read the private dataset repository. The default artifacts contain aggregate reports and locator-only review queues. Raw dataset payloads are not committed to public Boku.

## Release and production gate

No normalized candidate is production-approved by default. Before any import:
1. Validate every assertion and resolve high-priority conflicts.
2. Confirm dataset release versions and attribution notices.
3. Review CC BY-SA and OSL obligations for the intended distribution.
4. Review all user-facing definitions, root/affix glosses and semantic relations.
5. Generate a proposed change set with provenance.
6. Obtain explicit approval before any production vocabulary change, merge, publication or live-site update.


## Current source-specific conflict rules

- Fixie two-part segmentations are classified using the affix table's class, not merely the affix spelling. An affix with both derivational and inflectional class entries stays ambiguous, even when a MorphyNet pair exists.
- A Fixie inflectional-only analysis that exactly matches a MorphyNet derivation is flagged as a possible source classification/POS conflict, not silently relabelled.
- MorphyNet/UniMorph derivation overlap is normalized for POS and affix boundary notation before evidence comparison.
- WordNet relations retain source and target synset/sense IDs. A relation between synsets is emitted as a lexical-sense pair only when both senses can be resolved.
- Linguabase word-family relations remain untyped and are filtered to Boku vocabulary/curated-family endpoints in the default candidate pass. Full-corpus extraction remains an explicit opt-in.
- The source/attribution register is maintained in `data/research/dataset_source_manifest_2026-12-12.json`.
