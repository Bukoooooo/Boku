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
| Definitions | Open English WordNet 2025-edition sense-linked synset definitions | Linguabase definitions.core with unique full-tier fallback | WordNet definitions retain sense and synset IDs, POS and source file. Linguabase core is the default; full is used only for target words absent from core. Repeated word keys are preserved as separate assertions with duplicate-group hashes: exact repeated definition payloads are `unreviewed`, while multiple distinct definitions are `insufficient_evidence` until sense identity and learner-facing selection are reviewed. No row is selected or merged. |
| Sense labels | Linguabase `senses.core` | Open English WordNet 2025-edition senses | New `sense_label` assertion kind keeps short descriptors separate from full dictionary definitions. Duplicate word keys are review-only. |
| Semantic relations | Open English WordNet synset relations | Linguabase antonyms, ranked associations, sense associations | Preserve relation type, direction, rank, axis/strength and sense/synset identity. Duplicate source keys, duplicate sense inventories, missing inventories and mismatched sense labels are emitted as `insufficient_evidence` assertions with valid endpoints and full source provenance, rather than discarded. Empty, self and repeated list members are excluded from edge creation but remain in the row-level review queue. Do not mix semantic edges into morphology graphs; topics remain separate group resources. |
| Broad word-family candidates | CatVar clusters; Linguabase word_families.core (default) | Linguabase word_families.full (explicit exploratory option) | CatVar cluster membership and Linguabase relatives remain broad family candidates, not assumed derivations. The Linguabase README says core is additionally cleaned and higher-quality; full is a merged superset with possible unreviewed look-alikes. |
| Historical etymology | Etymology-DB upstream Parquet release | None of the current morphology sources is a substitute | Dedicated adapter reads the verified upstream file directly; uses either-endpoint Boku English scope, preserves multilingual source orientation and structural group nodes, and retains unresolved IDs in review. |

## Normalized assertion contract

The draft JSON Schema is `schemas/dataset-assertion.schema.json` (version 1.1.0). Assertion kinds include:
- `derivation`
- `inflection`
- `segmentation`
- `morpheme_entry`
- `morpheme_definition`
- `lexical_definition`
- `etymology`
- `semantic_relation`
- `sense_label`
- `pos_assertion`
- `family_candidate`

Every assertion retains:
- source dataset and pinned upstream release; private snapshot revision is retained in source fields where it differs;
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
- Lexical definitions are keyed by lexeme plus sense/synset identity when available. Word-only definitions remain explicitly less sense-specific. Repeated Linguabase definition rows preserve every source locator; exact duplicate payloads remain unreviewed and distinct payloads remain insufficient-evidence assertions rather than being discarded or arbitrarily selected.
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
- `.github/workflows/linguabase-group-resource-preview.yml`: local-only topic/category/category-antonym/opposite-topic normalization; aggregate-only artifact.
- `.github/workflows/linguabase-clue-bundle-preview.yml`: local-only core/full clue bundle normalization; aggregate-only artifact.
- `.github/workflows/linguabase-group-resource-tests.yml` and `.github/workflows/linguabase-clue-bundle-tests.yml`: fixture and schema tests.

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


## Provisional Linguabase semantic adapter design (2026-12-13)

The README and target-scoped data audit establish that Linguabase semantic tables must not be collapsed into one generic related-word graph. Proposed handling:

| Source table | Proposed representation | Preserve | Do not do |
|---|---|---|---|
| `antonyms` | Typed `semantic_relation` candidate: `linguabase_antonym` | Axis, 1–7 source rating, source row/hash, direction and duplicate-key status | Treat rating as objective confidence; discard axis; assume reciprocal rows are identical |
| `associations` | Typed `semantic_relation` candidate: `linguabase_association` | Original rank, source row/hash and ranked-list ordering | Mix with derivation/family links or treat as symmetric without evidence |
| `senses` | New `sense_inventory` assertion or separate sense sidecar | Word and source sense label, source row/hash | Pretend labels are WordNet sense IDs or definitions |
| `sense_associations` | Typed `semantic_relation` candidate: `linguabase_sense_association` | Source sense label, rank, source row/hash, exact join result to `senses` | Convert unmatched sense labels into verified senses |
| `scores_labels` | Separate per-word metadata assertion/sidecar | All source dimensions, score polarity, content rating, nulls and row provenance | Treat missing scores as safe or estimates as verified truth |
| `topics`, `categories`, `category_antonyms`, `opposite_pairs` | Separate topic/group and topic-pair model | Topic key, sense label, member list, ratings, content/audience metadata | Turn topic-member or topic-opposition pools into direct word-family/antonym edges |

The current assertion schema can carry axis/rating/rank in `evidence.source_fields`, but sense inventory and lexical metadata remain separate resources. Linguabase clue rows now use the research-only `schemas/clue-bundle.schema.json` model; topic/category/category-antonym/opposite-topic rows now use `schemas/group-resource.schema.json`. These are not graph edges and do not enter the flat WordCard family-group model. Every clue bundle and group resource remains audience-pending and is not exposed to learners.

The core-tier Boku subset is highly covered but not complete: 10,894 of 10,993 target words have core associations, senses and safety labels; 10,793 have antonym rows. The full tables may cover the remaining targets, but full-tier extraction and duplicate behavior must be measured before choosing a final scope.

Duplicate headwords are a critical source-data issue. The same 1,307 target words recur in the vocabulary, associations, senses and scores_labels tables; the duplicated rows have differing payloads. 756 target words also have duplicate `(word, axis)` antonym keys. Preserve each row and its locator; do not use a first-row/last-row rule. The duplicate audit emits a locator-only review queue and no lexical forms.

All Linguabase semantic estimates, ratings, ranks, sense labels and topic-quality fields remain unreviewed source annotations. Audience screening must use the documented polarity of `scores_labels`; null values remain unknown. Topic content rating `E10+` was observed once although it is not listed in the table README, so retain it as an unrecognized source value pending clarification.


## Provisional Etymology-DB adapter contract (2026-12-13)

The recovered Parquet source can be represented with the existing `etymology` assertion kind; no raw source file is required in the repository. Proposed contract:

- Pin the source to upstream commit `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`, generated date `2023-12-05`, and verified file SHA-256 `8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1`. Download only via the documented `download=1` route and verify the hash before parsing.
- Preserve exact source surface forms and IDs. Case-normalized Boku forms can correspond to multiple distinct exact source forms/IDs; do not collapse them.
- Emit the source `reltype` verbatim in `relation.relation_type`; preserve `term_id`, `related_term_id`, `lang`, `related_lang`, `position`, `group_tag`, `parent_tag` and `parent_position` in `evidence.source_fields`.
- Use `subject_to_object` for directional source relations; use `symmetric` only for `cognate_of`, `doublet_with` and `etymologically_related_to`; use `none` for `group_affix_root`, `group_derived_root` and `group_related_root` structural nodes. Group nodes have no object term and must not become ordinary WordCard family edges.
- Preserve `has_prefix_with_root` exactly as supplied. Upstream code maps both prefix-root and suffix-root parsing to this one value, so its exact prefix/suffix meaning is unavailable.
- Keep all assertions unreviewed by default. Mark the 51 inconsistent related-term IDs as conflicts and the 61 endpoints with no English subject record as insufficient evidence. The 112-item locator-only queue is the review mechanism; do not auto-repair IDs.
- Keep the upstream CC BY-SA 3.0 attribution and parser-unvalidated warning attached to every assertion. No production import or WordCard changes are authorized by this research step.

The target scope should include rows where either endpoint is a Boku English target. The first aggregate scan counted 330,467 rows in this union: 92,374 subject-target rows plus 238,093 related-endpoint-only rows. The related-endpoint-only rows include 202,780 English subjects and 35,313 subjects in other languages. Preserve source direction and relation type. Unique-word union coverage and the expanded related_term_id audit remain pending.


## Etymology-DB either-endpoint scope decision

The verified release audit counted 92,374 rows with a Boku English target as subject and 244,568 rows with a Boku English target as related endpoint. The overlap is 6,475, giving 330,467 unique source rows that touch the Boku English vocabulary/curated-family scope. The adapter retains rows in their original source orientation. This means non-English source terms can be represented as the subject when their English related endpoint is a Boku word; the source language label is preserved verbatim and must not be mistaken for English.

The adapter uses the existing `etymology` assertion kind, but runs in a separate workflow so its 140 MB external Parquet download and multilingual graph checks do not depend on the private Hugging Face normalization job. It verifies exact file size and SHA-256 before reading, then validates each assertion against the shared JSON Schema. Aggregate-only artifacts contain no lexical forms. Optional JSONL output is disabled in CI.


### Linguabase family tier choice

The private README for `word_families` states that `full` is the merged superset of candidate families, while `core` comes from an additionally cleaned source filtered by string similarity and is genuinely higher-quality. It explicitly recommends `core` when family precision matters; the full tier can retain look-alikes that the audit did not reach. The Boku normalizer now uses `core` by default and keeps `full` as an explicit exploratory option. Its default family mode emits relatives from Boku target anchors only, which is the useful direction for discovering new candidate words; inbound rows from external anchors are available only in the explicit `either_endpoint` mode. This prevents millions of inbound links to already-known Boku words from overwhelming the expansion candidate set.


## Linguabase semantic assertion policy

A dedicated aggregate-only semantic adapter is being validated separately from morphology. It introduces a `sense_label` assertion kind because a short source sense descriptor is not a full dictionary definition. It also emits `semantic_relation` candidates for ranked associations (directional, rank preserved), axis-specific antonyms (symmetric, axis and 1–7 strength preserved), and sense-specific associations (directional, emitted only when the sense label matches the unique word-sense inventory).

Duplicate-key safeguards are strict: all rows for duplicated word keys in senses/associations, duplicated (word, axis) keys in antonyms, and duplicated (word, sense) keys in sense_associations are sent to review and skipped. Conflicting lists are never unioned. Empty/self/duplicate list items are review-only. Linguabase annotations remain model-derived candidates, not independent corroboration.

The broad topics table is deferred to a separate topical-vocabulary workflow. Its repeated headword-sense pairs may represent distinct source-topic variants and must be preserved as separate candidates, not merged. Audience/safety score labels are not used as automatic approval gates because duplicate word keys conflict in multiple scalar fields.


### Linguabase definition tier policy

The default is `core_with_full_fallback`. For Boku-scoped processing, unique core rows are emitted; duplicate core headwords are quarantined. The full tier is consulted only for headwords absent from core, and only when that full-tier key has one row. Full-tier alternatives for words already present in core are not mixed into the default learner definition. Explicit `core` and `full` workflow options are available for research comparison.


## Linguabase definition semantics and rendering contract (2026-12-13)

The upstream Linguabase definitions documentation describes each value as one readable paragraph of approximately 45–65 words covering a word's major senses. These are explanatory prose written for display, not formal dictionary lookup entries. The project README says roughly 5,000 common/polysemous entries were handcrafted and the remainder were drafted by a language model in a format developed by a lexicographer; the definitions are independently authored and not copied from third-party dictionaries. The source cautions that the layer can contain occasional inaccuracies and uneven coverage of minor senses.

Formatting is meaningful: text inside `{curly braces}` is intended to be italicized. The definitions README also notes that some programming-term definitions quote literal braces or tags (for example `{ }` or `<nav>`). Therefore, preserve the raw source string and its provenance. Do not globally delete braces or blindly italicize every brace pair without a tested parser/exception strategy. A later WordCard renderer may present these as a compact **meaning overview**, while keeping source sense labels and formal dictionary senses separate.

The source also warns that Linguabase covers sensitive terms across English and expects audience-facing consumers to filter before shipping. Its CC0 status permits reuse, but it does not establish lexical correctness or audience suitability. Keep these definitions as unreviewed candidate content until Boku's editorial and audience policy is applied.

Upstream references:
- https://www.linguabase.org/sample-data.html
- https://huggingface.co/datasets/linguabase/linguabase
- https://huggingface.co/datasets/linguabase/linguabase/commit/5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e (definitions formatting/provenance README)


## Linguabase clue data: provisional audit contract

Linguabase's `clues` table is a potentially useful source for WordCard practice hints, distinct from dictionary definitions and semantic associations. It is keyed by `(word, meaning)`; the v1.1 source adds `meaning`, `senses` and `sense_words` so additional rows can represent alternate meanings. The source says to use `meaning=main` when one row per word is required, but alternate-meaning rows should be retained separately when sense-aware practice is desired.

The source documents 26 clue fields: `clue_W1`–`clue_W5` (short one-to-five-word hints), 15 angle-specific fields (synonym, definition, category, function, association, property, context, figurative, example, action, negative, situation, location, sound and obvious), and learner/expert tiers `clue_L1`–`clue_L3` and `clue_E1`–`clue_E3`. A cell may be `n/a`; trailing `*`, `**` and `***` indicate increasing author recommendation strength. A renderer may remove those trailing markers from displayed clue text only after preserving their rating as metadata.

A privacy-safe core/full audit is now implemented in `research/datasets/audit_linguabase_clues.py` and `.github/workflows/linguabase-clue-audit.yml`. It measures Boku target coverage, main/alternate meaning rows, duplicate `(word, meaning)` keys, per-field empty/n/a rates, star ratings, clue lengths, and unusually long cells. The artifact exports aggregate metrics and locator/hash-only duplicate rows, never clue text or lexical forms. No clue adapter or WordCard change is authorized until the audit is inspected and content/audience policy is settled.

Upstream references: https://www.linguabase.org/sample-data.html ; https://huggingface.co/datasets/linguabase/linguabase ; https://huggingface.co/datasets/linguabase/linguabase/commit/528fb4231ae2cf0b2306933eedb2156b9f1cce1b


### Post-audit clue handling recommendation

The Boku-targeted audit found 1,528 duplicate `(word, meaning)` keys in core and 5,952 in full; every duplicate key has differing clue payloads. Keep all rows in those groups review-only. For a first practice-hint prototype, the least ambiguous scope would be unique `meaning=main` rows only, with alternate-meaning rows kept in a separate sense-aware store. The audit found one Boku target absent from both tiers and 13 target words without any usable clue cells.

Use `clue_W1`–`clue_W5` for progressive short hints or `clue_L1`–`clue_L3` for learner-level prompts; keep `clue_E1`–`clue_E3` separate for expert mode. `clue_DEF` is a clue field, not the dictionary definition. Treat `n/a` as absent and preserve trailing star ratings as metadata when removing them from displayed text. Exclude the 44 outlier rows (including the 758-word `clue_E3` and 709-word `clue_EX` cells) pending private inspection. Because the source warns that sensitive language is included, no clue should become user-facing until Boku's audience filter and content policy are applied. A dedicated clue-bundle schema/adapter remains future work; no WordCard or production import has occurred.


## Linguabase topic groups: collection candidate, not lexical edge

The target-scoped core-table audit found 49,266 topic rows with a Boku-target headword and 42,187 unique `(headword, sense)` keys; 7,079 headword-sense keys recur across multiple topic rows. Those repeated keys must not be collapsed solely by headword and sense, because a headword/sense can participate in multiple topic groups. Across all relevant topic rows, the audit counted 370,387 rows relevant to Boku targets, 1,660,714 member items under target headwords, 636,566 member occurrences within Boku scope, and 4,242,960 target-member occurrences overall. The source verdict distribution was 301,357 `good` and 69,030 `maybe`.

The topic content-rating distribution includes G 254,800, PG 75,206, PG-13 37,463, R 2,909, X 8, and one `E10+` value not listed in the README. This table may support a future themed vocabulary-collection feature, but it is not a word-family or antonym graph. A future adapter should preserve topic identity, headword sense, member list, verdict, quality score, rating and row provenance; apply audience filtering; and keep `maybe`/undocumented ratings review-only. Topics remain deferred from the current semantic normalizer.


## Research-only Linguabase resource schemas (2026-12-13)

The previously deferred group and clue resource models now have JSON Schema contracts:

- `schemas/group-resource.schema.json` covers topic groups, category groups, category-antonym groups and opposite-topic pairs. It keeps member pools and topic sides distinct, preserves per-member category-antonym ratings and source order, and attaches verdict, quality, content-rating and audience metadata. These resources are not lexical derivation or antonym edges.
- `schemas/clue-bundle.schema.json` models one `(word, meaning)` row with senses, sense words and all 26 clue columns. It preserves raw source clue values and recommendation-star counts as separate fields, and requires explicit audience review. `clue_DEF` remains a practice clue, not a dictionary definition.

Both schemas are validated by fixture tests in `research/datasets/test_resource_schemas.py` and CI workflow `.github/workflows/resource-schema-tests.yml`. These schemas do not authorize extraction, display, or WordCard integration. A future adapter must retain source row identity, preserve duplicate `(word, meaning)` rows rather than selecting one, keep topic group identity, exclude unresolved outliers from display, and apply a separately approved audience policy before any content is exposed.


## Deterministic candidate graph packaging contract (2026-12-13)

A local-only builder is implemented in `research/datasets/build_candidate_graph.py`. It groups only exact matches on assertion kind, source surface and normalized endpoint forms, endpoint language, Boku POS, available sense IDs, full relation payload, direction and validation status. Directional edges preserve orientation; symmetric edges canonicalize endpoint metadata together. Derivation, inflection, broad family, semantic and etymological edges remain distinct. Topic/category/category-antonym/opposite-topic group resources are not lexical edges and are excluded from the candidate graph entirely. Candidate and review statuses remain separate.

Each graph edge retains all contributing source assertion IDs, source row locators/hashes, dataset versions, source POS labels, complete source evidence/source_fields, Etymology-DB context where present, licenses, attribution IDs and lineage groups. Distinct lineage groups are counted separately from dataset IDs and row counts; sources with shared upstream dependencies may still be dependent. The builder rejects conflicting payloads sharing an assertion ID and never approves edges.

Because graph output contains lexical forms and provenance, the CLI refuses to run unless `--allow-lexical-output` is explicitly supplied. The script is tested on synthetic fixtures only; no real lexical JSONL or candidate graph has been exported, committed or imported into Boku. Any real run must occur in a controlled private review workspace after the release and audience gates are resolved.


## Streaming aggregate candidate graph audit

The integrated reconciliation workflow now writes normalized assertion JSONL only to the ephemeral GitHub runner workspace, then streams those private files into `audit_candidate_graph_aggregate.py`, which uses temporary SQLite tables to deduplicate exact typed edges and count source datasets, license IDs, unique source records and distinct lineage groups. The output report contains aggregate counts only. Both raw JSONL files are explicitly deleted before artifact upload, and the workflow checks that the paths no longer exist.

The graph audit excludes CatVar assertions from JSONL while retaining CatVar in the aggregate normalizer metrics and hash-only relation comparisons. This preserves the OSL-1.1 release gate without discarding the source from internal research counts. The integrated workflow uploads only the aggregate graph report, endpoint-form overlap report and relation-pair reconciliation report. No lexical graph, raw JSONL, forms or definitions are uploaded.


Lineage-count interpretation: graph metrics now use `distinct_lineage_group_count`, not an `independent_lineage_count`. A distinct lineage group is a provenance partition only. It does not establish statistical or historical independence when two datasets share an upstream corpus such as Wiktionary.


Source-POS identity refinement: exact graph edge identity now includes each endpoint's source POS tags as well as Boku POS. Assertions with different source POS analyses are not silently merged; symmetric relations canonicalize the endpoint and its source POS metadata together.


The integrated graph audit also includes validated Linguabase antonym, ranked association and sense-association assertions. `normalize_linguabase_semantics.py --jsonl` writes only `semantic_relation` assertions to a local runner file; sense-label assertions remain outside the edge graph. Duplicate-key and unmatched-sense rows remain review-only and are not emitted. The semantic JSONL is consumed by the aggregate SQLite audit and deleted before artifact upload. Only aggregate graph counts are published.


The aggregate graph report now also includes exact cross-source edge-overlap matrices for all statuses and for candidate edges only. These overlaps use the same strict graph identity and include source POS, so they are narrower than endpoint-only overlaps and do not imply semantic equivalence when relation labels differ. Dataset and licence support counts are non-exclusive because one edge may have provenance from multiple sources/licence identifiers.

Source provenance counting distinguishes unique source-row locators from unique source-payload hashes. Multiple assertions generated from one row are counted as repeated source-record assertions; separate row locators with identical payload hashes are counted as duplicate payload records. Conflicting hashes assigned to the same dataset-version/file/row locator stop the graph build.


For Linguabase semantic edges, source rank and antonym strength ratings remain attached to each assertion's evidence/source_fields provenance. They are not used as intrinsic relation identity fields; identical typed relations can therefore share one edge while preserving each source row's rank/rating separately. This does not average, select or validate those model-estimated scores.


To keep the ephemeral graph input small and typed, the general normalizer's optional JSONL writes only graph-eligible assertion kinds: derivation, inflection, family_candidate and semantic_relation. Linguabase semantic normalization writes semantic_relation only. Etymology-DB writes etymology assertions, with structural nodes and incomplete endpoints skipped by the graph identity function. Lexical definitions, segmentations, morpheme entries and standalone sense-label assertions remain in their own audited resource pipelines and are explicitly listed as excluded graph assertion kinds.


### Linguabase definition duplicate handling

The normalizer computes a hash-only duplicate profile per normalized target word key. Exact repeated payloads are emitted as separate `unreviewed` assertions with source provenance intact; their eventual presentation-layer deduplication is deferred. Multiple distinct payloads are emitted as separate `insufficient_evidence` assertions because the source definition table does not provide a sense ID that can disambiguate them. Every duplicate assertion carries the duplicate group hash, class, row count and distinct payload count in source fields. The separate review queue retains only locators and hashes. This preserves all source rows while preventing ambiguous definitions from being treated as learner-ready candidates.


## Linguabase semantic duplicate handling

The semantic normalizer now preserves duplicate word, word/axis and word/sense rows as separate `insufficient_evidence` assertions. Missing or mismatched sense joins with a non-empty source label are also retained as review-only assertions. Empty labels, malformed items, self-relations and duplicate list items within a single source row remain review queue items without fabricated edges. The aggregate graph keeps review-only assertions separate from candidate edges. See `docs/LINGUABASE_SEMANTIC_DUPLICATE_PRESERVATION_2026-12-13.md`.
