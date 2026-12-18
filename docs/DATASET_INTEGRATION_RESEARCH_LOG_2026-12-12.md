# Boku dataset integration research log

Date: 2026-12-12  
Working branch: research/dataset-integration-2026-12-12  
Private source repository: Gwizdo/Boku-Datasets  
Private source revision inspected: 7251b0194967b607fb8126efce2d09b7c068e7ca

## Safety and scope

- All work in this phase is confined to the research branch.
- The public Boku repository contains scripts and aggregate audit reports only. Raw dataset payloads are downloaded to ephemeral GitHub Actions runners and are not committed or uploaded as artifacts.
- The live website, main branch, production vocabulary, and learner-facing word-family data are not modified.
- No candidate relationship is approved for production import.
- Every future normalized assertion must retain source dataset, source file, source row or stable source identifier, source revision, original POS/tags, relation type, and validation/review status.
- The Etymology-DB relationship export is not present in the private Hugging Face repository; the folder currently contains the source project and a Wiktionary language-code mapping only.

## Inventory and structural audit

The private repository contains 190 indexed files across eight collections, with approximately 5.63 GiB of known source payload size. The structural audit successfully inspected all collections. It parsed Parquet schemas and row counts, JSON structures, and delimited-text samples/counts. Raw source data was not included in the audit artifacts.

| Collection | Files | First-pass findings | Integration role |
|---|---:|---|---|
| CatVar | 7 | Main cluster file: 51,972 clusters; README reports 82,676 word occurrences and 82,675 unique words. Prep-verb file: 242 clusters. Main data sources include WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS and LDOCE. | POS-changing lexical-family candidate clusters; old and source-weighted, not a modern derivation gold standard. |
| English Morpheme Segmentation / Fixie | 4 | 8,740 segmented words; 171 affix/class rows; lexicon JSON contains 3,940 morpheme records, 8,740 analysed words, 18,280 known words without shipped analyses, and 2,195 words whose analysis is withheld. | Learner-facing prefix/root/suffix segmentation and affix explanations. |
| Etymology-DB | 9 | The only tabular file present is wiktionary_codes.csv with 8,651 language-code rows. The actual etymological relationship CSV/Parquet export is absent. | Historical etymology only after the actual relationship export is supplied. |
| Linguabase | 73 | 13 related tables, 22 Parquet files across core/full tiers, plus paired compressed TSV exports. Core/full tiers overlap. | Definitions, familiarity, sense labels, semantic associations, topics, broad family candidates and word coverage. |
| MorphoSeg English | 7 | Train 291,315; validation 36,417; test 36,421; extra val file 28,398. The extra val schema has only word and segments. | Segmentation alternatives, segment roles/POS, underlying segments and source metadata. |
| MorphyNet | 2 | Derivational TSV: 225,131 data rows, six columns, no header. No inflectional file is included in this private copy. | Directed derivational edges with base/derived POS, affix and relation type. |
| Open English WordNet | 73 | 128,009 headword keys, 107,519 synset keys and 39 frame keys in this snapshot. Exact upstream release is not yet confirmed. | Sense-level definitions, POS, synonyms and semantic relations. |
| UniMorph English | 6 | eng: 652,477 rows; eng.args: 115,523; eng.derivations.tsv: 225,130; eng.segmentations: 649,594. These are different tables, not one interchangeable record set. | Inflection paradigms/features, derivation candidates and morphological segmentations. |

### Linguabase Parquet row counts

These are per-file row counts. Do not add core and full tiers as if they were disjoint, and do not add rows across different tables as if they were unique words.

| Table | Core rows | Full rows |
|---|---:|---:|
| antonyms | 1,594,196 | 4,030,320 |
| associations | 399,940 | 2,056,954 |
| categories | — | 72,802 |
| category_antonyms | — | 197,447 |
| clues | 435,622 | 1,694,311 |
| definitions | 398,053 | 2,023,418 |
| opposite_pairs | — | 162,942 |
| scores_labels | 399,984 | 1,521,318 |
| sense_associations | 1,613,541 | 6,123,433 |
| senses | 363,842 | 1,561,710 |
| topics | — | 373,382 |
| vocabulary | 399,996 | 1,983,143 |
| word_families | 357,949 | 1,448,456 |

Linguabase documents state that core/full tiers are vocabulary subsets, and that word_families contains inflections, derivations and etymological relatives. It is therefore a broad, flattened relation source. Its core version has additional cleaning, including false-cognate removal, but neither tier should be mapped wholesale to a single relation type.

## Licensing and attribution register

| Collection | Licence status found | Handling requirement / blocker |
|---|---|---|
| CatVar | Open Software License 1.1, stated in its README and LICENSE. | Do not treat as MIT. Review OSL 1.1 obligations before redistributing integrated data. Cite Habash & Dorr (NAACL 2003) and University of Maryland/CatVar 2.1. |
| Fixie | CC BY-SA 3.0. Segmentations derive from MorphyNet; affix glosses and POS-change notes are authored by Fixie Tools. | Credit Fixie Tools (2026), DOI 10.5281/zenodo.24264741, and MorphyNet/Batsuren et al. (2021). Share-alike obligations apply to adapted material. Not independent evidence from MorphyNet. |
| Etymology-DB | Data: CC BY-SA 3.0. Code: Apache 2.0. | Separate data and code licences. Actual relationship export is missing from the private folder. Upstream README warns that extracted relations have not been systematically validated. |
| Linguabase | CC0 1.0 Universal. | No attribution required by the licence, but retain source/version provenance internally. Do not include private literary quotations; source README says they are withheld. |
| MorphoSeg English | CC BY-SA 3.0, inherited from the Wiktionary-derived Zenodo source. | Attribute both the original Zenodo source (10.5281/zenodo.5172856) and the MorphoSeg release. |
| MorphyNet | Upstream CC BY-SA 3.0; no licence/documentation file is present inside the private HF folder. | Preserve Batsuren, Bella & Giunchiglia (2021), DOI 10.18653/v1/2021.sigmorphon-1.5, and Wiktionary provenance. Private-folder snapshot metadata should record this upstream licence evidence. |
| Open English WordNet | Upstream CC BY 4.0; no licence file is present inside the private HF folder. | Attribute Princeton WordNet and the Open English WordNet team. Confirm the exact source release before redistribution. |
| UniMorph English | English repository README states CC BY-SA 3.0 and Source: Wikipedia. | Preserve UniMorph and source attribution; confirm whether the exact downloaded commit has additional notices before redistribution. |

A false-positive issue was found in the first licence detector: searching for the substring MIT incorrectly matched words such as limitation. The audit script now requires MIT as a whole word and recognizes Open Software License 1.1. Licence indicators are evidence for review, not a substitute for reading the complete licence and upstream notices.

## Preliminary feature-to-source allocation

| Boku feature | Primary candidate sources | Secondary / review sources | Important distinction |
|---|---|---|---|
| Derivational word families | MorphyNet | CatVar; UniMorph derivations; Linguabase word_families | Keep directed derivation separate from broad kinship or inflection. |
| Inflectional forms | UniMorph English | Linguabase word_families; MorphyNet only where a distinct inflection file is obtained | Preserve feature bundles and lemma/form direction. |
| Prefix/root/suffix segmentation | Fixie | MorphoSeg; UniMorph segmentations | Keep surface segments separate from underlying/original segments. |
| Root/base identification | Fixie root labels | MorphoSeg Base roles; UniMorph segmentations | These are English base segments, not a complete Latin/Greek etymological-root dictionary. |
| Prefix and suffix reference | Fixie affix table | MorphoSeg roles; UniMorph segmentation evidence | Preserve allomorphs, sense/class labels and source-specific meanings. |
| Definitions | Open English WordNet synset glosses | Linguabase definitions | WordNet is sense/POS-linked; Linguabase definitions are word-keyed and may be less sense-specific. |
| Etymology and borrowing history | Etymology-DB relationship export, when obtained | WordNet is not a historical etymology substitute | Do not infer historical origin from modern segmentation or family resemblance. |
| POS | WordNet, MorphyNet and UniMorph tags | CatVar cluster labels | Normalize to Boku POS only through an explicit, reversible mapping. |
| Semantic relations | Open English WordNet | Linguabase senses, associations, antonyms and topics | Keep synonymy, hypernymy, antonymy, association and morphology in separate relation namespaces. |

## Known inconsistencies and review flags

1. Fixie is derived from MorphyNet. Agreement between those two sources is lineage agreement, not independent corroboration.
2. UniMorph derivations overlap conceptually and often literally with MorphyNet derivations. Exact pairs must be deduplicated while retaining both source assertions and their original tags.
3. Linguabase word_families includes inflectional, derivational and etymological relatives. It must not be flattened into Boku's derivation graph.
4. MorphoSeg's extra val split has a reduced schema and 28,398 rows. It is not part of the documented train/validation/test total until its provenance is resolved.
5. Open English WordNet version was initially uncertain; subsequent exact archive comparison resolved the private snapshot as the official 2025-edition.
6. Etymology-DB's actual relation export is missing. The 8,651-row language-code CSV is not an etymology relationship dataset.
7. MorphyNet's private copy contains derivations only. Do not claim inflection coverage from it.
8. The source licences differ materially. CatVar OSL 1.1, CC BY-SA datasets, CC BY 4.0 and CC0 must remain separately attributable in any downstream package.

## Pipeline implementation status

- Completed: private Hugging Face inventory using HF_TOKEN.
- Completed: metadata-only structural audit for all eight collections.
- Completed: Parquet schema and row-count extraction, JSON structure inspection, and delimited-text inspection.
- Completed: audit artefacts contain metadata only; raw source payloads remain off the public repository.
- Completed: cross-dataset lexical overlap and Boku vocabulary/family coverage script added; awaiting successful Actions execution and result review.
- In progress: automated source-lineage and relation-pair reconciliation.
- Pending: full normalized assertion schema, deterministic deduplication, validation rules, conflict queue, feature-specific pipeline modules, and final licence/attribution sign-off.

## Progress checkpoint

Overall integration research and pipeline completion: 30%.

The structural audit phase is substantially complete. The next critical milestone is successful execution of the coverage/overlap workflow, followed by relation-level comparison and a review queue. No production import is authorized or performed.


## Second-stage coverage and relation-lineage results

A successful private-HF Actions run at source revision 7251b0194967b607fb8126efce2d09b7c068e7ca generated metadata-only artifacts. The current Boku research-branch baseline in that run was 10,927 vocabulary words, 40 curated family groups and 254 unique curated family forms.

### Boku lexical coverage

| Dataset | Unique words | Boku overlap | Boku coverage | Curated family overlap |
|---|---:|---:|---:|---:|
| CatVar | 74,097 | 10,514 | 96.22% | 233 / 254 |
| Fixie | 8,740 | 2,844 | 26.03% | 134 / 254 |
| Linguabase full vocabulary | 1,927,707 | 10,927 | 100.00% | 254 / 254 |
| Linguabase core vocabulary | 395,225 | 10,829 | 99.10% | 244 / 254 |
| Linguabase full family endpoints | 1,414,313 | 10,927 | 100.00% | 254 / 254 |
| MorphoSeg (all four available splits) | 361,496 | 8,747 | 80.05% | 217 / 254 |
| MorphyNet | 258,466 | 10,342 | 94.65% | 244 / 254 |
| Open English WordNet | 127,311 | 10,204 | 93.38% | 236 / 254 |
| UniMorph derivation endpoints | 258,466 | 10,342 | 94.65% | 244 / 254 |
| UniMorph inflection endpoints | 578,293 | 9,986 | 91.39% | 209 / 254 |
| UniMorph segmentation endpoints | 575,485 | 9,984 | 91.37% | 209 / 254 |

Coverage is a vocabulary intersection only. It does not measure accuracy, relation quality, sense alignment, or suitability for a particular feature. Linguabase full family endpoints covering all Boku words is not evidence that every Linguabase family edge is a derivation. Core/full tables overlap and must not be summed.

### MorphyNet versus UniMorph derivations

The dedicated streaming relation audit completed successfully, after explicitly detecting and skipping the UniMorph derivation header and normalizing the source-specific POS and affix notation.

- MorphyNet: 225,131 rows; 222,639 unique directed word pairs; 2,492 additional duplicate-pair rows; 2,242 pairs with multiple analyses; 4 self-edges.
- UniMorph derivations: 225,130 rows; 222,638 unique directed word pairs; 2,492 additional duplicate-pair rows; 2,242 pairs with multiple analyses.
- 222,638 exact directed pairs are shared.
- 222,606 undirected pairs are shared.
- MorphyNet has one additional directed pair; UniMorph has no unique directed pair.
- After normalizing MorphyNet J/R to UniMorph ADJ/ADV and stripping UniMorph's boundary hyphens from affix labels, all 222,638 shared pairs have matching POS-transition and affix analyses.
- No malformed rows were detected in either derivation file.

**Interpretation:** UniMorph's English derivation file is effectively a reformatted near-copy of the MorphyNet English derivation data in this snapshot. The pair counts, duplicate counts, multi-analysis counts, and normalized POS/affix analyses align almost completely. Treating these as two independent confirmations would inflate evidence confidence. Preserve both source citations and provenance, but assign them to one shared lineage group for evidence weighting. Investigate the single MorphyNet-only pair as a specific reconciliation item; do not silently discard it.

### Normalized assertion schema

Added `schemas/dataset-assertion.schema.json` as draft schema 1.0.0. It distinguishes derivation, inflection, segmentation, morpheme definitions, lexical definitions, etymology, semantic relations, POS assertions and broad family candidates. Every assertion requires source dataset/version/file/record locator/licence, subject, evidence, and validation state. Optional fields preserve original source POS and morphology tags, affix notation, segment roles, definitions, etymological paths, source-record hashes, and source lineage.

The schema is a research draft. It is not yet wired into production data or accepted as the final canonical Boku data contract.

### Workflow architecture improvement

The large structural/coverage audit and the lightweight derivation-lineage audit now have separate workflows. This avoids downloading the multi-gigabyte private dataset just to re-run a two-file relation comparison. The structural audit is path-filtered to its own scripts/workflow, and the relation audit is path-filtered to its script/workflow. Both read the private Hugging Face repository using the existing HF_TOKEN secret and upload aggregate-only reports.

## Updated pipeline design decisions

1. Keep source assertions immutable and source-specific. Canonical relation deduplication must not erase source records or provenance.
2. Use explicit lineage groups. MorphyNet and UniMorph derivations are one lineage family for corroboration scoring, not two independent votes. Fixie derivations also inherit MorphyNet lineage.
3. Separate relation namespaces: derivation, inflection, segmentation, semantic association, broad family membership and historical etymology.
4. Preserve both surface segmentation and underlying/original morphemes. Never assume MorphoSeg's segment_roles is populated; its supplied segment_pos values carry the role-like labels in this release.
5. Keep Linguabase word_families as broad family candidates unless each edge has a separately verified relation type.
6. Treat definitions as sense-aware where WordNet synset identifiers and POS permit; Linguabase word-keyed definitions must not be mistaken for sense-disambiguated definitions.
7. Keep Etymology-DB unavailable until its actual relation export is present. Do not synthesize historical etymology from derivation or segmentation.
8. Candidate acceptance is a validation/review decision, never a side effect of parsing or deduplication.

## Progress checkpoint

Overall integration research and pipeline completion: 38%.

Completed since the 30% checkpoint:
- Successful full coverage/overlap audit.
- Successful MorphyNet-UniMorph relation-level reconciliation.
- Draft normalized assertion schema.
- Separate lightweight relation audit workflow.
- Evidence-lineage rule established for duplicated derivation sources.

Remaining major work:
- Implement and test source-specific adapters for inflection, segmentation, roots/affixes, definitions, broad family candidates and WordNet senses.
- Deepen structural schema inspection for nested Open English WordNet JSON.
- Build deterministic deduplication, validation and uncertainty queues across source types.
- Resolve the missing Etymology-DB relationship export and exact release/licence evidence for every source.
- Validate generated assertions against schema and compare them with Boku's current metadata and family graph without importing anything into production.


## Source-specific normalization preview

The first aggregate-only normalization preview completed successfully at private HF revision 7251b0194967b607fb8126efce2d09b7c068e7ca. The draft schema passed its positive and negative self-tests. The adapter run produced the following candidate counts without writing source records or candidate word lists to the public repository:

| Adapter | Candidate assertions |
|---|---:|
| MorphyNet derivations | 225,131 |
| UniMorph derivations | 225,130 |
| UniMorph inflections | 652,477 |
| UniMorph segmentations | 649,592 |
| Fixie segmentations | 8,740 |
| Fixie affix/morpheme definitions | 171 |
| MorphoSeg segmentations (train/validation/test) | 364,153 |
| Linguabase full lexical definitions | 2,023,418 |
| **Total** | **4,148,812** |

Two UniMorph segmentation rows had a field count other than four and were flagged. The parser did not silently repair them. A locator-only review queue is being added with dataset revision, source file, row number, source-row hash and reason; it does not copy the lexical forms into the report.

The preview validates parsing and provenance attachment, not semantic correctness. Assertions remain candidates. The pipeline supports optional JSONL output for controlled downstream processing, but the default workflow emits aggregate-only reports.

### Current adapter coverage and omissions

Implemented in the draft normalizer:
- Directed derivation assertions from MorphyNet and UniMorph, retaining original POS/affix evidence and shared lineage.
- Inflection assertions from UniMorph with feature bundles preserved.
- Surface segmentation and underlying morpheme assertions from Fixie.
- Surface and original-segment assertions from MorphoSeg, preserving segment role labels and source/subcategory.
- Fixie affix/morpheme definition records.
- Linguabase full word-keyed lexical definitions.

Remaining adapter/validation work:
- Historical etymology, blocked by the missing Etymology-DB relation export.
- Cross-source normalized assertion deduplication and semantic validation.
- Deeper sense-level relation quality checks for WordNet and resolution of missing synset targets.
- Optional Fixie compact-lexicon root metadata extraction; current root candidates are extracted from Fixie segmentation roles and MorphoSeg Base/Root roles.

A separate nested-JSON inspection workflow is now examining Fixie's compact lexicon and Open English WordNet's entry/synset JSON structures without exporting lexical keys or values. This will inform the next adapters.

## Progress checkpoint

Overall integration research and pipeline completion: 43%.

The core candidate parsing paths for derivation, inflection, segmentation and word-keyed definitions now run end-to-end in aggregate-only mode. Remaining work is focused on sense-level WordNet integration, broad family/semantic candidate handling, cross-source validation, review queue enrichment and source licensing sign-off.


## Review queue verification

The relation-lineage workflow now emits a locator-only queue with **2,247 items**:
- 2,242 directed pair groups have multiple source analyses. These are not automatically errors; they may represent multiple affixes, POS paths, or homographic/lexicalized analyses and require review.
- 4 MorphyNet self-edges are flagged.
- 1 MorphyNet-only pair is flagged for reconciliation against UniMorph.
- 0 shared pairs have a normalized POS-transition/affix disagreement.
- 0 malformed relation rows were found.

Each queue item stores a pair hash, source row locators and source-record hashes. It deliberately omits the lexical forms and raw rows; reviewers resolve the locators against the private HF snapshot.

The normalization preview emitted a second queue with **2 malformed UniMorph segmentation rows**:
- one record has two tab-separated fields;
- one record has three tab-separated fields.
Both entries preserve the private source revision, file, row locator and source-row hash. No automatic repair was attempted.

The structural audit's UniMorph header detector was also corrected after noticing that the collection path begins at the repository root. The .args and .segmentations files are headerless, while eng.derivations.tsv has a header. The corrected audit now counts 115,523 eng.args records and 649,594 eng.segmentations records; the derivation data rows remain 225,130 after excluding its header.

## Current processing safeguards

- Structural/coverage, relation-lineage, normalization-preview and nested-JSON schema inspection now run as separate path-filtered workflows.
- Structural audit and coverage scripts use aggregate-only outputs.
- Relation review queue stores hashes and row locators only.
- Normalization preview defaults to aggregate-only output; JSONL assertion writing requires an explicit ASSERTION_JSONL path.
- The assertion schema passes Draft 2020-12 schema validation plus positive and negative self-tests.


## Open English WordNet nested structure

The nested JSON inspection covered all 45 synset category files and 27 entry files in the private snapshot:
- 128,009 lexical-entry keys across entry JSON files.
- 107,519 synset records across category JSON files.
- 39 verb-frame records.
- Entry records contain POS-keyed sense lists; each sense carries an identifier and synset identifier.
- Synset records contain definitions, examples, members, ILI identifiers, POS, and relation fields.

Relation fields present in the private synset snapshot include hypernym, part/substance/member meronymy, entails, causes, similar, also, attribute, domain topic/region, and exemplifies. Their field-presence counts are recorded in the nested schema audit. WordNet is therefore suitable for sense-linked definitions and typed semantic relations, but not as a derivational morphology source.

The normalizer now joins lexical senses to synset definitions and preserves both sense and synset identifiers. It also has a synset-relation adapter that resolves source and target synsets to their lexical senses before emitting semantic-relation candidates. This avoids flattening a synset-level relation into unqualified word-only edges. The adapter retains source POS, sense IDs, synset IDs, relation type and source-file provenance. All outputs remain unreviewed candidates.


## Fixie affix-class reconciliation (refined)

A more careful Fixie comparison now uses both the segmentation file and the affix table's class labels, then requires an exact base/word/affix/type match against MorphyNet. This prevents an affix that has both derivational and inflectional senses from being classified as derivational merely because one of its entries is derivational.

Across 7,353 two-part single-affix segmentations:
- 2,138 use an affix with a derivational-only class; 2,123 exactly match a MorphyNet base/derived/affix/type assertion and 15 do not.
- 3,598 use an inflectional-only affix class; 727 nevertheless have an exact MorphyNet derivation match and are flagged as possible class/POS interpretation conflicts; 2,871 have no exact MorphyNet derivation match.
- 1,617 use affixes that have both derivational and inflectional class entries; 627 match MorphyNet and 990 do not. All remain ambiguous and are queued rather than automatically classified.

The Fixie-specific review queue therefore has 2,359 items. Combined with 2,242 multi-analysis pair groups, four MorphyNet self-edges and one MorphyNet-only pair, the current relation review queue contains 4,606 items. Queue entries contain hashes and private source row locators, not lexical forms.

This refined classification supersedes the earlier broad rule that treated any affix with a derivational class entry as derivational. It preserves the ambiguity of polyfunctional affixes such as those used in both inflection and derivation.


## Full-corpus preview and Boku-scoped default

An exploratory aggregate-only full-corpus pass produced 23,509,169 candidate assertions before the later sense-level semantic relation and per-assertion schema-validation additions. Linguabase's broad word-family table alone expanded to 19,132,165 pair candidates, demonstrating that treating every broad family relative as an immediate Boku candidate would create an impractically large and semantically mixed review surface.

The normalizer therefore defaults to the union of Boku's current vocabulary and curated family words. It still scans the source data needed for coverage/reconciliation, but emits candidate assertions only when at least one endpoint is in that target set. Full-corpus candidate generation remains available through the normalization workflow's explicit `all` scope option. This does not discard or alter any private source data.


## Open English WordNet release cross-check (2026-12-13)

The official Open English WordNet 2026 release was published 2026-12-11 and reports 136,018 words, 107,535 synsets and 348,517 relations. An initial count-only comparison was inconclusive; the later exact file/record comparison established that the private snapshot matches the 2025 release, not 2026.

**Superseded conclusion:** the private snapshot is not the 2026 release. The exact 2025-edition match is recorded in the final release-identity section below.


## Relation review queue triage

The successful derivation audit artifact contains 4,606 review items, with the following exact reason-code breakdown:

| Review category | Items | Interpretation |
|---|---:|---|
| Multiple analyses for one directed pair | 2,242 | Keep each analysis and original source row; determine whether analyses are legitimate alternatives or require a canonical relation grouping. MorphyNet and UniMorph are shared-lineage copies, not two independent conflicts. |
| Fixie ambiguous affix class, no exact MorphyNet match | 990 | Class cannot be inferred from spelling; retain as ambiguous pending source-level review. |
| Fixie inflectional-only class matching a MorphyNet derivation | 727 | Highest-priority classification conflict; do not relabel automatically. |
| Fixie ambiguous class matching MorphyNet | 627 | MorphyNet match does not resolve Fixie's dual-class ambiguity because of shared lineage. |
| Fixie derivational-only analysis absent from MorphyNet | 15 | Review for source-specific coverage or disagreement; absence is not proof of error. |
| MorphyNet self-edges | 4 | Exclude from learner-facing relations unless a specific linguistic justification is established. |
| MorphyNet-only directed pair | 1 | Preserve as a source-specific candidate; investigate why UniMorph lacks it. |

The 2,359 Fixie items sum to 1,617 ambiguous-class rows, 727 inflectional-only/MorphyNet-match conflicts and 15 derivational-only rows without an exact MorphyNet match. Queue records contain source locators and hashes, not lexical forms. No item is approved automatically.


## Boku WordCard family-model compatibility audit (2026-12-13)

Read-only inspection of the current `main` branch's `word-families.json`, `word-card.js` and family-rendering code in `index.html` shows that the current UI model is group-based rather than relation-based:

- `word-families.json` stores each group as a `base` plus a flat `words` list.
- WordCard adapts each word to `relationships.familyGroupIds`; the current renderer uses those group IDs to show every other member of each group as a link.
- The renderer does not retain or display the specific relation between two members, relation direction, source dataset, source row, POS transition, confidence/review status, or whether the connection is inflectional, derivational, semantic, or historical.
- Existing curated groups contain heterogeneous examples such as `act / react / reaction`, so the current group membership must not be interpreted as a verified derivational relation.

**Integration implication:** Do not directly replace or bulk-expand `word-families.json` with the normalized candidate assertions. Keep the research graph as typed, provenance-preserving edges (including direction, POS, source lineage, and review state). A later, separately approved presentation layer can derive WordCard family links from only accepted edges and decide how to display multiple relation types. The existing group JSON and WordCard UI remain untouched during this research phase.


## Linguabase semantic-source adapter gap (2026-12-13)

The private-source inventory artifact at revision `7251b0194967b607fb8126efce2d09b7c068e7ca` confirms that Linguabase contains semantic datasets beyond the two currently normalized tables (definitions and broad word families):

| Dataset | Core rows | Full rows | Observed columns |
|---|---:|---:|---|
| Antonyms | 1,594,196 | 4,030,320 | word, axis, opposites (list) |
| Associations | 399,940 | 2,056,954 | word, associates (list) |
| Sense associations | 1,613,541 | 6,123,433 | word, sense, associates (list) |
| Topics | not supplied | 373,382 | headword, sense, description, members (list), member_count, quality/verdict and other labels |
| Category antonyms | not supplied | 197,447 | category, axis, opposite_names (list), opposite_members (list) |
| Opposite pairs | not supplied | 162,942 | score, topic_a/topic_b, axis, topic member lists, differentiation and member strength |
| Senses | 363,842 | 1,561,710 | word, sense_labels (list) |

The current normalizer does **not** yet adapt these tables. The source manifest lists Linguabase antonyms, associations, topics and sense associations as available features, so implementation coverage currently lags the inventory/manifest. These tables must not be treated as interchangeable: word-level antonyms, broad associations, sense-specific associations, topic membership and category-level opposites are different relation families.

A dedicated documentation-only audit has been added to read the relevant private README sections (columns, multi-value conventions, tier notes, provenance and caveats). It emits documentation text and README hashes only, not lexical records or examples. Adapter design remains pending that documentation review. The normalizer's current output therefore must not be described as complete Linguabase semantic coverage.


## Linguabase semantic documentation findings (2026-12-13)

The documentation-only workflow completed successfully at the pinned private revision. It inspected seven semantic/topic README files plus the senses README; it exported documentation sections and README hashes only, not lexical rows or examples.

### Word-level relations

- **Antonyms:** keyed by `(word, axis)`. Each `opposites` item is `term:rating`; parse at the final colon. Rating is 1–7, with 7 strongest. Axis is free text, and ratings are model estimates with near-ties. Full table has 4,030,320 rows; core has 1,594,196.
- **Associations:** keyed by word; `associates` is a ranked list, strongest first. The README estimates roughly 116 million edges overall. Ordering is model-estimated and near-ties are common. Full table has 2,056,954 rows; core has 399,940.
- **Sense associations:** keyed by `(word, sense)`; associates are ranked per sense. README states 99% of sense labels match the corresponding `senses` table for the same word. Full table has 6,123,433 rows; core has 1,613,541. The sense descriptor is not a WordNet sense ID; preserve it as source-specific text and verify the join rather than assuming all rows match.
- **Senses:** keyed by word, with `sense_labels` lists. Full table has 1,561,710 rows; core has 363,842. Sense granularity is model-judged and varies by word.

### Topic/category resources, not ordinary word-to-word edges

- **Topics:** keyed by `(headword, sense)`, with description, member words, and audience/content signals. There are 373,382 rows and 333,136 distinct topic/member pairs. Built for grouping-puzzle use; short/ambiguous headwords are intentional. `verdict`, quality and audience fields are model estimates; content rating ranges G–X. Keep this as a topic-group resource, not a derivational family relation.
- **Category antonyms:** category-level opposition keyed by `(category, axis)`, with opposing category names and opposing member pools; values carry 1–7 ratings. Full table has 197,447 rows. Do not convert every opposing pool member into a direct lexical antonym.
- **Opposite pairs:** topic-to-topic opposition with member pools, score, axis, differentiation and member strength. Full table has 162,942 rows. Keep as a curated topic-pair resource, not lexical antonym edges.
- **Categories:** inverse topic-to-members index. Member fields are comma-joined raw strings, not typed lists; careful parsing is required. Full table has 72,802 rows.

### Adapter decisions pending data-level validation

1. Antonyms can be represented as a distinct typed lexical relation only after validating token parsing, axis retention, rating ranges and target coverage.
2. Associations and sense associations must remain separate ranked relation types; do not turn them into word-family edges. Preserve list rank, and preserve the sense label plus its match status for sense associations.
3. Topic/category resources need their own group/topic assertion model or a separate resource representation. They must not be flattened into WordCard family groups.
4. Sensitive-term screening is required before any audience-facing use. The README explicitly warns that the full semantic map includes sensitive terms; available content/sensitivity labels should be examined before exposing data to learners.
5. All model-estimated rankings, ratings, quality scores and sense labels must remain source-estimated metadata, not objective confidence or verified truth.

The normalizer currently handles Linguabase definitions and broad family candidates only. The manifest's feature list is an inventory of what the source offers, not a claim that every feature is already normalized.


### Linguabase audience/sensitivity label semantics

The `scores_labels` README clarifies that its per-word labels are model estimates intended for filtering the rest of Linguabase before audience-facing use:

- Thirteen accessibility dimensions are scored 1–5, with 5 generally meaning more accessible/universal. For `sensitivity`, 5 means less sensitive/safer; for `pop_culture`, 5 means less pop-culture-dependent. `register` is the exception to the general polarity: 1 is slang, 3 neutral, 5 formal.
- `content_rating` uses `G`, `PG`, `PG-13`, `R`, `X`, or `NR`.
- The README says 218,682 phrases added after the scoring pass carry only a content rating; the other score fields are empty for those rows.
- All scores are model estimates and require spot-check calibration. The README explicitly says to filter before any audience-facing use.

The vocabulary table is the release spine and other word-keyed tables join on `word`. Core is a curated 400K headword subset, not simply the top 400K familiarity scores. This matters when evaluating target coverage and safety labels: do not assume that a null score means a safe score, and do not treat missing labels as an implicit G rating.


## Linguabase target-scoped semantic data findings and duplicate-key blocker (2026-12-13)

Aggregate-only scans of the core semantic tables were run against the 10,993-word Boku target set. No lexical forms or raw rows were exported.

### Target coverage and relation volume

- Antonyms: 10,793 unique target headwords (98.18% of target set), 62,873 target rows across axes, 803,644 rated items; all 803,644 parsed as valid integer ratings 1–7. There were 338,334 antonym items whose opposite is also in Boku scope.
- Associations: 10,894 unique target headwords (99.10%), 1,420,724 ranked items and 1,386,380 unique target edges. 703,163 listed associates are also in Boku scope. There were 1,397 repeated items within rows and 67 self-association items.
- Senses: 10,894 unique target headwords, 66,171 sense labels; 10,872 of those words have multiple labels.
- Sense associations: 73,168 target rows and 1,490,928 associate items. 68,305 rows match a label in the corresponding word's `senses` inventory (93.35%); 4,863 do not (6.65%). This is materially below the README's 99% overall statement for this Boku-targeted subset. Keep unmatched rows review-only.
- Audience labels: 10,894 unique target words have core safety labels; 99 target words have no core label row. Do not interpret missing labels as safe.
- Topics: 49,266 rows have a Boku target as headword, representing 42,187 unique `(headword, sense)` keys; 7,079 repeated keys. A further large number of topics include Boku words as members, so topic membership must remain distinct from lexical-family membership. One topic row uses `E10+`, which is not listed in that README's stated content-rating values.

### Duplicate-key findings

The duplicate audit found the same **1,307 target headwords** repeated in each of Linguabase's core `vocabulary`, `associations`, `senses` and `scores_labels` tables. Each table has 12,226 target rows but only 10,894 unique target keys; the duplicated keys account for 1,332 extra rows, with at most three rows per key. The duplicated-headword sets are exactly identical across all four tables.

Payload comparison shows these are not safe to collapse automatically:

| Table/key | Duplicate keys | Conflicting payloads | Identical duplicate payloads |
|---|---:|---:|---:|
| vocabulary: word | 1,307 | 1,307 | 0 |
| associations: word | 1,307 | 1,307 | 0 |
| senses: word | 1,307 | 1,305 | 2 |
| scores_labels: word | 1,307 | 1,284 | 23 |
| antonyms: (word, axis) | 1,221 | 1,216 | 5 |

A further 756 target words have duplicated antonym `(word, axis)` keys; all 756 are among the 1,307 words duplicated in the other four tables. The table-level duplicate pattern is strongly correlated, but the cause is not yet established. Preserve source rows and row locators; do not select an arbitrary first/last record or join these tables naively.

The next step is a locator-only duplicate review queue (dataset revision, file, row number, row hash and reason, no lexical forms) so conflicting rows can be reconciled against the private snapshot. The normalizer does not yet adapt these semantic tables, so this finding blocks any claim that Linguabase semantic coverage is ready for import.


## Provisional Linguabase semantic adapter contract

Added a source-by-source design note to the pipeline specification. Antonyms, ranked associations, sense associations, sense inventories, per-word safety labels and topic/category pools each require distinct representations. The current assertion schema can preserve some relation attributes through `source_fields`, but new assertion kinds/sidecars are needed for sense inventories, word metadata and topic groups. No new Linguabase semantic assertions are being emitted until duplicate-key and sense-label issues are reconciled.


### Locator-only duplicate review queue completed

The duplicate audit now emits a 13,009-item review queue covering every row in each duplicated target key group (including the first row), with private source revision, source file, Parquet row locator, source-row SHA-256, reason and `needs_review` status. It contains no lexical forms or raw records. Of the 13,009 queued rows, 12,949 belong to duplicate keys with differing non-key payloads and 60 belong to duplicate keys whose non-key payloads are identical. Queue distribution: 2,639 rows each from vocabulary, associations, senses and scores_labels; 2,453 from antonyms. No row is auto-selected or approved.


## Etymology-DB upstream release discovery (2026-12-13)

The missing private export is available as a separate Parquet download linked from the upstream public repository README: `droher/etymology-db`. The upstream repository commit is `35bf42b83b5911e7778e3ed0d0837dc9d12537f9` (2023-12-05); README says the downloadable data was last generated 2023-12-05. It describes 4.2M+ etymological relationships, 2.0M+ terms, 3,300+ languages/dialects and 31 relation types. The README explicitly warns that Wiktionary-parsed rows have not been individually validated.

The published data licence is CC BY-SA 3.0; the repository code is Apache-2.0. Do not use the repository's GitHub licence badge as the data licence. The documented Parquet schema has 11 columns: `term_id`, `lang`, `term`, `reltype`, `related_term_id`, `related_lang`, `related_term`, `position`, `group_tag`, `parent_tag`, `parent_position`. The group tags encode nested etymological structures and must not be flattened into ordinary pairwise family edges.

Code/README cross-checks identified relation-label discrepancies to validate against the actual file: README lists `root` while the code enum uses `has_root`; README lists `has_suffix_with_root` while the code enum currently assigns the suffix-root parser `has_prefix_with_root`. Preserve observed source labels and queue unexpected values rather than silently remapping. The code's language mapping also mixes source section language names with mapped related-language names; inspect actual Parquet values before applying language filters.

A dedicated workflow now attempts to download the published Parquet link on an ephemeral GitHub runner and inspect its schema, checksum, English target coverage, relation types and nested-group fields. It writes aggregate metadata only; the raw Parquet file is not committed to Boku or uploaded to the private HF repo. Etymology-DB remains blocked from normalization until the download and schema audit succeed.


### Etymology-DB Parquet download recovered and first target scan completed

The published OneDrive link works when requested with `download=1`; the plain share page returns HTML. The verified Parquet download is 140,335,454 bytes with SHA-256 `8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1`. It has 4,222,599 rows, 35 row groups and the documented 11-column schema.

Observed data contains 30 relation labels (not the README's stated 31) and 2,265 distinct subject-language labels (the README says 3,300+ languages/dialects). The file uses `has_root`, not the README's `root`; it contains `has_prefix_with_root` but no `has_suffix_with_root`. Upstream code maps both prefix-root and suffix-root parsers to `has_prefix_with_root`, so this relation label is ambiguous and must not be reinterpreted as prefix-only.

Boku-scoped English scan: 92,374 source rows cover 9,691 of 10,993 target words (88.16%). 13,744 rows point to an English related term; 6,475 point to another Boku target word. 18,912 rows have null `related_term` and a `group_tag`, matching the count of the three `group_*` relation types in the Boku subset; these are structural group-root rows, not missing lexical edges. There are 51,833 target rows with `parent_tag`.

A second integrity pass is being added to verify English `term_id`/ `related_term_id` joins and parent-tag references before any etymology assertions are emitted. The 2023 source remains unreviewed and all rows stay candidate-only.


### Etymology-DB graph integrity results

The follow-up graph scan found:

- All 51,833 target `parent_tag` references resolve to a `group_tag` in the full dataset; none are missing and none have a null `parent_position`.
- The 18,912 target group-root rows all have `group_tag` and null `related_term`, confirming they are structural group nodes rather than ordinary missing endpoints.
- 810 normalized Boku target terms have multiple exact surface forms/IDs. All 810 are explained by distinct surface spellings after case/whitespace normalization; no normalized term has multiple IDs for one identical surface form. Preserve exact source forms and IDs rather than collapsing them.
- Of 6,475 English-to-English edges connecting two Boku target words, 6,363 `related_term_id` values match an exact English subject `term_id`. The remaining 112 do not resolve in the English subject ID index: 61 related target forms have no English subject record, while 51 have a target subject record but the edge's `related_term_id` is absent/inconsistent. None of the 112 IDs resolves to a different English term. These endpoints remain review-only.

A locator-only queue is being generated for the 112 unresolved ID references. No source words are exported in the queue.


### Etymology-DB unresolved-ID review queue completed

The graph-integrity audit now emits a 112-item locator-only review queue (workflow run `49033574664`, artifact `boku-etymology-db-release-audit`). It includes only upstream Parquet row locators, SHA-256 row hashes, reason and `needs_review` status; it contains no lexical forms. The 112 items split into 61 target endpoints with no English subject record and 51 target endpoints whose subject record exists but the edge's `related_term_id` is absent/inconsistent. No IDs are repaired automatically.


## Etymology-DB adapter design notes

Added a provisional adapter contract to the pipeline spec. The source relation labels, exact IDs, source-language labels and nested group tags will be preserved. Symmetric relations and structural group nodes are distinguished; the ambiguous `has_prefix_with_root` label is not reinterpreted. The 112 unresolved ID endpoints stay review-only. Final target scope awaits a count of rows where Boku English words occur as related endpoints.


### Etymology-DB target scope must include either endpoint

The follow-up scan shows that subject-only filtering would omit a large part of the useful graph. In addition to 92,374 rows where a Boku target is the English subject, there are 244,568 rows where a Boku target is the English related endpoint. Of those, 238,093 have a subject that is not a Boku English target; 202,780 of those subjects are English and 35,313 are in other languages. The union of subject-target and related-endpoint-only rows is 330,467 rows, 3.58 times the subject-only count.

The related-endpoint-only rows are concentrated in `has_prefix_with_root` (82,140), `compound_of` (38,638), `has_prefix` (25,720), `has_suffix` (24,559), `etymologically_related_to` (15,576), `borrowed_from` (14,020), and `cognate_of` (11,091), among others. This includes words that use a Boku target as a root or affix, so it may be useful for discovering derived forms. However, preserve the source's direction and relation type; do not reverse or merge these automatically into a WordCard family group. A unique-word union and expanded ID audit are still running.


## Linguabase duplicate payload structure audit (2026-12-13)

A second aggregate-only pass measured which fields differ across the 13,009 queued duplicate rows. It confirms that the duplicate keys are not safely collapsible by selecting an arbitrary row:

- Vocabulary: all 1,307 duplicate word groups differ in `familiarity_score`, `familiarity_rank` and `core_rank`; no other audited vocabulary field differs.
- Associations: all 1,307 duplicate word groups have different ranked associate lists. 1,252 groups have a nonempty intersection; across groups, 31,020 list items are shared and 192,148 occur in the union. The README says list order is a ranked model estimate, so unioning would discard ranking and may conflate conflicting rankings.
- Senses: 1,305 groups have different sense-label lists and two are identical. 787 differing groups have a nonempty intersection; 1,775 labels are shared and 11,778 occur in the union. The README describes a word's distinct sense inventory, but duplicate payload origin is unresolved; keep rows separate until the source issue is explained.
- Safety labels: 1,284 groups conflict across one or more scalar fields; 23 are identical. Iconability differs in 1,102 groups, pop-culture in 516, kid-familiar in 377, concreteness in 350, Americana in 323 and cultural scope in 289, among other fields. These are model-estimated annotations, not safely reducible to one value.
- Antonyms: 1,216 of 1,221 duplicate (word, axis) groups have different opposite lists; 1,109 have a nonempty intersection, with 5,999 shared and 27,729 union items. Preserve axis and per-row ratings/order; no list merge is approved.

The second audit exported only aggregate field-difference counts and a locator/hash-only queue, no words or payloads. It does not identify which row is correct. The 13,009 review rows remain unresolved and all Linguabase semantic adapters remain blocked from production use.


## Etymology-DB adapter validation correction

The first full normalization attempt passed adapter fixture/schema tests and verified the source download hash, then found 53 source rows whose empty-string endpoint values violated the lexeme non-empty constraint. The adapter was corrected to distinguish blank endpoints from structural group nodes: empty non-structural related endpoints and missing subject forms are now locator/hash-only review items, while only known `group_*` rows with a group tag remain structural nodes. The fixture suite now covers the blank-related-endpoint case. The corrected workflow is running; do not count Etymology normalization as passed until its aggregate artifact is inspected.


### Linguabase duplicate keys violate the documented primary-key contract

The upstream `Linguabase/vocabulary/README.md` explicitly calls `word` the primary key for the release and says every word-keyed table joins to vocabulary on that key. The observed 1,307 duplicate target headwords in the core vocabulary therefore violate the documented primary-key contract, not merely an adapter preference. The same exact duplicate-headword set appears in vocabulary, associations, senses and scores_labels. Until upstream explains or corrects the repeated keys, naive joins can multiply rows and produce conflicting rankings, associations, senses and safety labels. Keep the affected keys and every source row quarantined from automatic semantic joins.


## Etymology-DB normalization preview passed (2026-12-13)

The dedicated workflow run `49034824983` completed successfully. It re-downloaded and verified the upstream 140,335,454-byte Parquet file against SHA-256 `8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1`, then generated 330,467 candidate assertions across all 30 observed relation labels for the 10,993-word Boku target set. Every assertion passed the shared JSON Schema; schema failures: 0. The preview wrote aggregate counts only; JSONL was disabled, and no production data was changed.

Endpoint coverage: 85,899 subject-only rows, 238,093 related-endpoint-only rows, and 6,475 rows with both endpoints in Boku scope. It also preserved 18,912 structural `group_*` nodes without converting them into ordinary lexical edges. There are 235,302 exact related-endpoint ID matches and 9,319 review items: 7,077 related Boku terms with no English subject record, 2,189 absent/inconsistent `related_term_id` values, and 53 empty non-structural `related_term` values. The earlier graph audit's 112 unresolved IDs refer specifically to the 6,475 Boku-to-Boku subset (61 missing subject records, 51 inconsistent IDs); the broader adapter queue checks every related-endpoint row and is therefore larger. No IDs are auto-repaired and no candidate is accepted automatically.


## Linguabase family tier and edge-direction audit results

The second aggregate-only tier audit separated Boku target-anchor expansion from inbound evidence where an external anchor lists a Boku word as a relative.

- Core target-anchor mode: 169,704 source edges, 159,647 unique directed pairs, 9,533 repeated pair occurrences, and 79,878 unique relative forms (hashed only). Of those edges, 35,848 connect two Boku target words.
- Full target-anchor mode: 297,887 source edges, 251,581 unique directed pairs, 45,168 repeated pair occurrences, and 124,424 unique relative forms.
- Core inbound external-anchor mode adds 1,231,977 edges from 310,057 external anchor rows, but only 10,807 unique relative forms, which are Boku target words. Full inbound adds 5,829,268 such edges but only 10,987 unique relative forms.

This confirms the default should be core plus Boku target anchors only: it preserves the expansion direction and avoids millions of inbound links that do not introduce new relative forms. Inbound evidence remains available as an explicit `either_endpoint` mode for later graph reconciliation. The audit reports hashes/counts only, no lexical forms.


## Official OEWN 2026 release identity cross-check started

The official 2026 release metadata was pinned and compared, but exact comparison showed the private snapshot is not that release. See the final 2025-edition match section below for the resolved version.


### Unique Linguabase family expansion forms

The refined core target-anchor audit identified 79,878 unique relative forms, of which 8,385 are already in the Boku target set and **71,493 are new candidate forms** not currently in that target set. These are hash-counted only in the audit and are not yet approved dictionary additions. The optional full tier yields 115,632 new candidate forms, but it is lower precision and remains opt-in.


## Open English WordNet release identity resolved

The private snapshot at HF revision `7251b0194967b607fb8126efce2d09b7c068e7ca` is an exact match to the official `2025-edition` JSON release, tag commit `dc343f2683279ecbb13fab4e2fd778d7b162d287`. The official archive is 9,986,555 bytes with SHA-256 `7d749f6e2c39e6970e4997839dcf6e42fd281f3c2fae0171d2192bae8cfa4b51`. All 73 JSON files match by SHA-256, all 128,009 lexical-entry keys and all 107,519 synset keys match, and every shared record payload is identical. There are zero missing, extra or changed records. The earlier 107,526 figure was incorrect; 107,519 is the verified count.

The same private snapshot is not the 2026 edition: its file layout still uses `adv.all.json`, while 2026 splits adverbs into nine categories; global comparison shows 56 official-only and two private-only entry keys, 55 official-only and 39 private-only synset keys, plus thousands of changed payloads. Do not label this snapshot 2026. The normalizer now records `2025-edition` as dataset_version, the upstream release URL/commit/archive digest, and the private HF revision in source_fields.


## Extended Linguabase duplicate audit: sense associations and topics

The expanded field-level audit now covers `sense_associations.core` and `topics.full` as well as the five earlier tables.

- Sense associations: 73,168 Boku-headword rows, 71,025 unique (word, sense) keys, 2,112 duplicated keys represented by 4,255 rows (2,143 extra rows). Every duplicate group has a different associate list; 2,065 groups share some list items. Separately, 4,863 of 73,168 rows (6.65%) have a sense label that does not match the word's sense inventory.
- Topics: 49,266 Boku-headword rows, 42,187 unique (headword, sense) keys, 2,842 repeated keys represented by 9,921 rows (7,079 extra rows), with up to 63 rows for one key. All 2,842 duplicate groups differ in description and member list; 2,841 have at least one shared member. The README explains that a headword-sense pair may recur when the same idea comes from multiple source topics, so preserve these as distinct source-topic candidates rather than selecting or merging one.
- The topics table has 301,357 good and 69,030 maybe verdicts across target-relevant rows; content ratings include 8 X, 2,909 R, 37,463 PG-13, 75,206 PG and 254,800 G, plus one unlisted E10+ value. Do not silently interpret E10+ or expose content-rated topic material without an explicit audience policy.

No lexical forms or payloads were exported. The review queue remains locator/hash-only.


## Expanded Linguabase duplicate payload audit (2026-12-12)

The successful expanded audit (run `49036492837`) covers seven core/full table families and produces a **27,185-row locator/hash-only review queue**, superseding the earlier 13,009-row queue. The queue is the sum of source rows in duplicate-key groups, not a count of unique duplicate keys.

| Table | Duplicate keys | Rows in duplicate groups | Main conflict |
|---|---:|---:|---|
| vocabulary | 1,307 | 2,639 | core rank, familiarity rank and familiarity score |
| associations | 1,307 | 2,639 | ranked associate lists |
| senses | 1,307 | 2,639 | sense-label lists (1,305 conflicting groups, 2 identical) |
| scores_labels | 1,307 | 2,639 | 17 scalar audience/semantic fields (1,284 conflicting groups, 23 identical) |
| antonyms | 1,221 | 2,453 | opposite lists (1,216 conflicting groups, 5 identical) |
| sense_associations | 2,112 | 4,255 | ranked per-sense associate lists |
| topics | 2,842 | 9,921 | descriptions, members and multiple metadata fields |

The audit covers 10,993 target words and reports no raw lexical forms or payloads. Duplicate rows are not collapsed, list values are not unioned, and no row is selected as authoritative. The topics table has especially high multiplicity (up to 63 rows per duplicated headword-sense key), so topic-origin distinctions must be retained. The expanded queue replaces the older 13,009-item summary for future planning; the earlier figure remains historically accurate for the five-table audit only.


### Expanded duplicate queue privacy verification

The downloaded duplicate-audit artifact was inspected after extraction. All 27,185 queue items contain only dataset ID, source file, row locator, source-row hash, duplicate-group hash, a generic review reason and `needs_review` status. No lexical forms, definitions, association lists, topic members or other source payload fields are present. The artifact's aggregate report also explicitly records `raw_lexical_forms_or_payloads_exported: false`.


## Linguabase semantic table coverage and adapter scope

The target-scoped semantic audit at private source revision `7251b0194967b607fb8126efce2d09b7c068e7ca` found:

- Senses: 66,171 sense labels across 10,894 unique Boku-target words; 10,872 words have multiple labels. The 1,307 duplicated word keys (2,639 rows) are skipped wholesale by the adapter.
- Associations: 12,226 target rows and 1,420,724 ranked items; 67 self-items and 1,397 duplicate items within rows. The 1,307 duplicated word keys are skipped; association direction and rank are preserved.
- Antonyms: 62,873 target (word, axis) rows and 803,644 rated items; six duplicate items within rows and two self-items. The 1,221 duplicated word-axis keys are skipped; axis and 1–7 strength are preserved.
- Sense associations: 73,168 target word-sense rows and 1,490,928 associate items; 2,112 duplicated word-sense keys (4,255 rows), and 4,863 sense-label mismatches. Duplicated keys and unmatched senses are skipped to review.
- Topics: 49,266 target-headword rows, 42,187 unique headword-sense keys and 1,660,714 members. There are 2,842 repeated keys with up to 63 source rows per key. The table also includes 69,030 maybe-verdict relevant rows and content ratings R/X, plus one unlisted E10+ value. Topics are deferred to a separate group-level adapter; no audience rating is inferred.

The first semantic adapter emits only sense labels, ranked associations, axis-specific antonyms and sense-specific associations. It does not emit topic groups or audience/safety labels. All outputs remain unapproved candidates and aggregate-only in CI.


## Workflow reliability adjustment (2026-12-13)

The general dataset, Etymology-DB and Linguabase semantic normalization workflows previously used `cancel-in-progress: true`. New research-branch pushes could therefore cancel a long-running normalization even when the active job was healthy. All three concurrency groups now use `cancel-in-progress: false`: an active preview is allowed to finish, and a newer run can wait in the pending slot. This change affects workflow scheduling only; it does not change source parsing or candidate data. Earlier cancelled runs must not be counted as successful previews.


## Etymology-DB normalization re-run verified (2026-12-13)

Run `49036901735` completed successfully and its artifact was downloaded and inspected. It confirms **330,467 candidate assertions**, **zero schema failures**, aggregate-only output, and **9,319 locator/hash-only review items**. The queue breakdown is 7,077 related Boku English endpoints with no matching English subject record, 2,189 absent/inconsistent related-term IDs, and 53 empty non-structural related terms. The queue was checked for privacy: it contains only source file, row locator, row hash, reason and status, with no lexical forms or source payloads.

The upstream release audit counts 30 distinct relation labels in the full 4.22-million-row source. The Boku-scoped normalization artifact emits 29 relation labels across its 330,467 candidate assertions; the difference is scope, not a failed parse. The report preserves all observed in-scope labels, including the structural `group_*` nodes. Only `cognate_of`, `doublet_with` and `etymologically_related_to` are treated as symmetric; other non-structural relations retain source direction. No candidates are approved automatically.


## Linguabase definition tier decision

The target-scoped definition audit shows that core is the safer default. Core has 10,894 target words, but 1,307 duplicate word keys (1,289 conflicting groups; 18 identical groups), leaving 9,587 unique unambiguous core definitions. Full has 10,993 target words but 5,960 duplicate keys (5,943 conflicting groups). Only 99 target words are absent from core; among those full-only words, 42 have one unique definition and 57 have conflicting duplicate rows (60 extra rows). Of the 10,894 shared words, 4,785 have different definition hash sets between core and full, so full is not simply a byte-equivalent extension of core.

The general normalizer now defaults to `core_with_full_fallback`: use a unique core definition where available, quarantine every duplicate core word key, and use full only for target words absent from core when the full table has exactly one row. This yields 9,629 expected unique definitions (9,587 core plus 42 fallback); 1,307 core duplicate keys and 57 full-only duplicate keys remain review-only. Explicit `core` and `full` modes remain available for comparison.


## Linguabase definitions documentation cross-check (2026-12-13)

The official Linguabase table guide and Hugging Face dataset README were reviewed. They describe definitions as one readable paragraph per word, roughly 45–65 words, covering major senses. They are display-oriented explanatory prose, not formal dictionary lookup entries. The project says approximately 5,000 common/polysemous entries were handcrafted and the remainder were model-drafted in a lexicographer-developed format; the definitions are independently authored, not copied from third-party dictionaries. The source expects occasional inaccuracies and uneven minor-sense coverage.

The definitions README specifies that curly-braced spans are intended italics, including usage examples, titles, foreign words and words cited as words. It also warns that a few programming definitions contain literal braces or tags such as `{ }` and `<nav>`. Preserve the original string and avoid naive brace stripping or blind markup conversion. Treat the text as an unreviewed meaning overview, separate from WordNet sense-linked definitions and Linguabase sense labels. Audience filtering remains necessary because the dataset intentionally includes sensitive terms.

References: https://www.linguabase.org/sample-data.html ; https://huggingface.co/datasets/linguabase/linguabase ; https://huggingface.co/datasets/linguabase/linguabase/commit/5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e


## Branch isolation check (2026-12-13)

The research branch remains separate from `main`. During this work, `main` advanced independently by one user commit, `6e2fb7963dc274bce03b452884147092207045a6` (`Add Boku Pulse neon gradient theme (#89)`). Current comparison: research branch is 264 commits ahead and 1 behind; merge base remains `0f0f96d01d38cfa806ff9b3550865b77b8f26e63`. No merge, rebase, cherry-pick, production edit or publication was performed. Leave the new main-branch theme change untouched until explicit authorization to synchronize branches.


### Etymology-DB schema 1.1.0 rerun verified

Workflow run `49037462208` completed successfully after the schema 1.1.0 change. It again produced 330,467 candidate assertions, zero schema failures and 9,319 locator/hash-only review items with the same breakdown: 7,077 missing English subject records, 2,189 absent/inconsistent related IDs and 53 empty non-structural related terms. The dedicated adapter remains aggregate-only; no raw lexical data was exported.


## Linguabase clues research and audit implementation (2026-12-13)

The official Linguabase guide documents 26 clue fields, including short word-count clues, 15 semantic/contextual angles, and learner/expert levels. In v1.1, the table is keyed by `(word, meaning)` and includes `senses` and `sense_words`; `meaning=main` is the single primary row when one row per word is required, while other meanings are additional sense-specific rows. `n/a` means a clue type does not apply. Trailing stars indicate author recommendation strength: one, two or three stars. The source guide describes clues as short hints, but public viewer metadata shows some fields can have long outliers, so length distribution is part of the audit.

Implemented aggregate-only core/full coverage and quality audit: `research/datasets/audit_linguabase_clues.py`; workflow: `.github/workflows/linguabase-clue-audit.yml`. It reports only counts/distributions and locator/hash-only duplicate rows. It does not export clue text or lexical forms, and it does not normalize or import clues. Awaiting workflow artifact verification.

References: https://www.linguabase.org/sample-data.html ; https://huggingface.co/datasets/linguabase/linguabase ; https://huggingface.co/datasets/linguabase/linguabase/commit/528fb4231ae2cf0b2306933eedb2156b9f1cce1b


## Linguabase clue audit verified (2026-12-13)

Run `49038021617` passed and its aggregate artifact was downloaded and inspected. The audit covers 26 clue columns in both tiers and exports no clue text or lexical forms.

| Metric | Core | Full |
|---|---:|---:|
| Source rows | 435,622 | 1,694,311 |
| Boku-target rows | 27,081 | 33,016 |
| Unique Boku target words | 10,893 | 10,992 |
| Rows marked `meaning=main` | 12,225 | 16,696 |
| Rows for other meanings | 14,856 | 16,320 |
| Words with alternate-meaning rows | 6,417 | 6,509 |
| Duplicate `(word, meaning)` keys | 1,528 | 5,952 |
| Rows in duplicate-key groups | 3,083 | 12,168 |
| Rows with no usable clue cells | 23 | 41 |
| Target words with no usable clue cells | 13 | 13 |
| Outlier rows queued | 17 | 27 |

Every duplicate key had differing clue payloads; no identical duplicate keys were found. The full tier adds 99 target words over core; one target word is absent from both tiers. All target words with alternate-meaning rows also have a main row. The review queue contains 15,295 locator/hash-only items: 15,251 duplicate-group rows plus 44 outlier rows.

The audit flags clue cells that exceed the source's documented short-hint convention (more than eight words or more than 200 characters). The most severe outliers include a 758-word `clue_E3` cell present in both tiers and a 709-word `clue_EX` cell in full; these must be inspected privately before any display use. Other fields exceed eight words at smaller scale (notably `clue_OBV`, max 17 words). The source's author-star markers and `n/a` values were preserved as metrics; no clue text was exported. No clue adapter or WordCard import has been approved.


## MorphoSeg extra `val` provenance audit completed (2026-12-13)

Run `49038607268` successfully compared the extra private `val-00000-of-00001.parquet` file against the official train, validation and test splits using common `word` and `segments` fields. The extra file is 555,527 bytes, 28,398 rows, 28,388 unique words, and contains only `word` and `segments` (no `segment_roles`, `segment_pos`, source or subcategory metadata).

- Exact `(word, segments)` row matches against the union of official splits: 2,115 of 28,398.
- 27,391 of the extra file's unique words also appear in official splits; 25,272 of those have no exact segmentation match.
- 2,119 unique words have at least one exact segmentation match; one word has both a matching and an alternate segmentation.
- 997 unique words (1,005 rows) are absent from all official splits.

The file is not a duplicate of an official split and is not demonstrably from the same release. Its many alternate segmentations and lack of role/POS/source metadata make it unsafe to blend with the verified v7 splits. Keep it excluded from normalization; the 997 apparently novel words remain unverified coverage candidates, not accepted vocabulary additions. The audit exported hashes and counts only, no word forms or segmentations.


## MorphoSeg historical upstream val file

The private HF snapshot contains `MorphoSeg-English/MorphoSeg English/val-00000-of-00001.parquet` (555,527 bytes, 28,398 rows, columns `word` and `segments`, SHA-256 `83324245b4bd2ff75a322132a7b2cc0a9b1de7f7ae365528827d0c5f0a71ffdb`). Its SHA-256 exactly matches the historical public upstream file `browndw/morphoseg-en/data/val-00000-of-00001.parquet`, uploaded at commit `91d52022c47ffb61509ff7e1868bb9a05dd1ab4d` on 2025-10-25. Provenance is verified.

The file remains separate from the current configured train/validation/test splits. The upstream repository retains this older `val` artifact, while the current metadata/configuration names `train`, `validation`, `test`; legacy README prose still describes `train`, `val`, `test`. Exact comparison found 2,115 row+segmentation matches to the current official split union and 26,283 rows not found there. Of 28,388 unique words, 997 are absent from current official splits and 25,272 shared words have no exact segmentation match. Keep it excluded from canonical training/validation/test pending clarification of its historical role. See `docs/MORPHOSEG_EXTRA_VAL_PROVENANCE_AUDIT_2026-12-13.md`.

## General normalization preview verified (2026-12-13)

Run `49038572284` completed successfully. The aggregate artifact reports **771,594 candidate assertions** for 10,993 target words. The schema validation step, per-assertion validation and artifact upload all passed. No assertion JSONL was written; no candidate was approved or imported.

| Source / assertion kind | Count |
|---|---:|
| Linguabase family candidates (core target anchors) | 169,180 |
| MorphyNet derivations | 92,107 |
| UniMorph derivations | 92,106 |
| UniMorph inflections | 33,545 |
| UniMorph segmentations | 33,496 |
| Open English WordNet definitions | 39,984 |
| Open English WordNet semantic relations | 254,352 |
| Linguabase definitions (core plus unique full fallback) | 9,629 |
| MorphoSeg segmentations | 9,550 |
| Fixie segmentations | 2,871 |
| CatVar family candidates | 13,249 |

Other emitted assertion groups: Fixie morpheme entries 6,260; MorphoSeg morpheme entries 13,611; MorphyNet morpheme entries 1,654. MorphyNet and UniMorph derivation counts share lineage and must not be treated as independent corroboration. The corrected Linguabase scope filter skipped 345,891 external-anchor rows and emitted only 169,180 target-anchor edges.

Issue counts: 2,639 core definition rows and 117 full-fallback rows withheld due to duplicate word keys; 524 Linguabase self-relations excluded; two malformed UniMorph segmentation rows queued. The review queue contains 2,758 locator/hash-only items (2,639 core definition rows, 117 fallback rows, two malformed UniMorph rows), with no lexical forms or source payloads.


## Fixie/MorphoSeg role reconciliation verified (2026-12-13)

Run `49039462224` passed. The audit compared Fixie's 2,871 Boku-target segmentation rows (2,871 unique words; no malformed rows or surface/underlying token-count mismatches) against the official MorphoSeg splits. MorphoSeg contributes 9,550 target rows for 8,795 unique words; 685 words have multiple analyses (615 with two rows, 70 with three).

- Shared target words: 2,443; Fixie-only: 428; MorphoSeg-only: 6,352.
- Exact surface segmentation: 1,429 shared words / 1,437 row pairs; different surface segmentation: 1,014 shared words.
- On exact pairs: 1,402 role agreements, 20 role conflicts, 15 unresolved role alignments.
- MorphoSeg has 94 blank `segment_pos` labels across 81 target rows and one segment/role length mismatch. The role labels are Base, Prefix, Suffix and Interfix; blank labels are missing data, not an `other` role.
- Review queue: 1,786 word-keyed items with source row locators and hashes only. No lexical forms or segmentation strings are exported, and no role is resolved automatically.

Fixie derives from MorphyNet; MorphoSeg and MorphyNet both have Wiktionary lineage. Agreement is useful for reconciliation but is not fully independent corroboration.


## Linguabase topic groups: collection candidate, not lexical edge

The target-scoped core-table audit found 49,266 topic rows with a Boku-target headword and 42,187 unique `(headword, sense)` keys; 7,079 headword-sense keys recur across multiple topic rows. Those repeated keys must not be collapsed solely by headword and sense, because a headword/sense can participate in multiple topic groups. Across all relevant topic rows, the audit counted 370,387 rows relevant to Boku targets, 1,660,714 member items under target headwords, 636,566 member occurrences within Boku scope, and 4,242,960 target-member occurrences overall. The source verdict distribution was 301,357 `good` and 69,030 `maybe`.

The topic content-rating distribution includes G 254,800, PG 75,206, PG-13 37,463, R 2,909, X 8, and one `E10+` value not listed in the README. This table may support a future themed vocabulary-collection feature, but it is not a word-family or antonym graph. A future adapter should preserve topic identity, headword sense, member list, verdict, quality score, rating and row provenance; apply audience filtering; and keep `maybe`/undocumented ratings review-only. Topics remain deferred from the current semantic normalizer.


## Boku repository and dataset licensing review (2026-12-13)

A preliminary license audit was added at `docs/DATASET_LICENSE_COMPATIBILITY_REVIEW_2026-12-13.md`. The Boku public repository has no `LICENSE` file, so its own code has no declared reuse license. `THIRD_PARTY_NOTICES.md` currently includes pysyllables/syllpos MIT notices and Princeton WordNet 3.0 terms, but does not include the Simple English Dictionary MIT attribution or the top-English word-list CC BY 3.0 attribution described in README. Both `nightblade9/simple-english-dictionary` and `tusharlock10/Dictionary` publish MIT licenses; `david47k/top-english-wordlists` README states CC BY 3.0. Boku's README says WordNet 3.1 data, while the reproduced notice is WordNet Release 3.0; confirm the exact data version.

New research sources include CC0, CC BY 4.0, CC BY-SA 3.0 and OSL 1.1. The OSL 1.1 text contains reciprocal distribution conditions; whether it applies to CatVar as supplied and how it interacts with the other data sources is a legal review question. Keep per-assertion provenance and licenses, do not relicense a combined graph by assumption, and do not publish/import until the release gate is resolved. No license file or production notice was changed.


### CMU Pronouncing Dictionary notice gap

The `pysyllables` package describes its syllable-count dictionary as derived from the CMU Pronouncing Dictionary. The CMU upstream `cmusphinx/cmudict` repository publishes a separate Carnegie Mellon University license with its own copyright notice, two redistribution conditions and disclaimer. Boku's current third-party notice includes the pysyllables MIT license but not this separate CMU data license. Add the CMU notice before a public release; do not treat the package's MIT license as replacing the underlying dictionary's terms. Source: https://github.com/cmusphinx/cmudict/blob/master/LICENSE


## Review queue reason-code inspection (2026-12-13)

Downloaded and inspected the successful aggregate-only artifacts from general normalization run 49038572284 and Fixie/MorphoSeg role audit run 49039462224.

General normalization's 2,758 review rows comprise:
- 2,639 Linguabase core definition source rows quarantined because their Boku-target word key is duplicated.
- 117 Linguabase full-fallback definition source rows quarantined because their full-tier key is duplicated.
- Two malformed UniMorph segmentation rows (row 222127 has two tab fields; row 222128 has three instead of four).

The 1,786 Fixie/MorphoSeg queue items carry these reason-code counts: 1,014 different surface segmentations for a shared target word; 685 multiple MorphoSeg analyses; 81 missing MorphoSeg segment-role labels; 20 role conflicts on exact surface matches; 15 unresolved role alignments on exact surface matches; and one segment/role length mismatch. Multiple reason codes can attach to one item, so these are reason counts, not mutually exclusive item totals. The queue contains hashes and source locators, not lexical forms or segment strings.

The research branch currently compares as 331 commits ahead and one behind main. The main-only commit is the independent Add Boku Pulse neon gradient theme (#89) change. It remains untouched; no rebase, merge or cherry-pick was performed.


## Open English WordNet relation-target coverage verified (2026-12-13)

The final general normalization run `49039902871` completed successfully with 771,594 candidate assertions and the same aggregate counts as the prior preview. It explicitly counted 131,098 OEWN relation-target references: all 131,098 resolved to a synset with lexical sense records, with zero missing targets. Within Boku scope, 256,471 sense-linked relation pairs were examined; 2,119 same-lemma pairs were intentionally skipped, leaving 254,352 semantic-relation assertions. The 104,506 out-of-scope sense pairs were not emitted. No OEWN missing-target review items were generated.


## Pinned-source reproducibility audit and WordNet relation verification (2026-12-13)

Several audit scripts had been reading the current Hugging Face dataset HEAD or the repository default revision, while the integration manifest and normalized assertions were pinned to 7251b0194967b607fb8126efce2d09b7c068e7ca. Updated the coverage comparison, nested JSON schema inspection, MorphyNet/UniMorph relation audit, Linguabase semantic-table audit, duplicate-headword audit, duplicate-payload audit and family-tier audit to use the exact reviewed revision. Inventory scripts intentionally continue to discover and record current HEAD because that is their purpose. A first nested-JSON rerun failed because the script still calls HfApi.list_repo_tree; restored the API client while retaining the pinned revision, and workflow run 49041006221 passed.

General normalization run 49039902871 passed at source revision 7251b0194967b607fb8126efce2d09b7c068e7ca. It emitted 771,594 schema-valid candidate assertions for 10,993 target words. Open English WordNet relation audit metrics: 131,098 targets seen, 131,098 resolved, zero missing; 256,471 in-scope relation sense-pairs; 2,119 same-lemma pairs skipped; 254,352 semantic-relation assertions emitted. The exact WordNet release is 2025-edition, verified by all 73 JSON file hashes and all record payloads.


## Linguabase grouping-table documentation and member serialization audit (2026-12-13)

Pinned-source documentation confirms the Linguabase grouping tables have distinct semantics:

- **categories** (72,802 rows): inverse category-to-member index. The Parquet member fields are raw comma-separated strings, not arrays or JSON. The README warns that member names can contain commas, so the parser must respect CSV quoting and validate parsed member count against n_members. The full members field is the only category field currently used for Boku target coverage; members_core and members_loose are parsed for structural metrics but their target counts are withheld until they can be reconciled with the validated full list. Familiarity and relatedness fields are tiered metadata strings and are not flattened into word relations.
- **category_antonyms** (197,447 rows): category-level opposition keyed by (category, axis), with opposite_names and opposite_members as typed lists. Each item carries a model-estimated 1–7 rating. These are topic/category pools, not direct lexical antonym edges.
- **opposite_pairs** (162,942 rows): game-ready opposing topic pools with topic_a/topic_b, axis, score, differentiation and large member arrays (up to 969/875 items). These are topic-pair/group candidates, not word-to-word opposites.
- **topics** (373,382 rows): grouping/Connections-style source, single-tier. README says the same (headword,sense) pair may recur when the same idea came from more than one source topic; preserve row identity and do not collapse by headword/sense. Keep verdict, quality score, content rating and audience metadata attached. Ratings and quality signals are model estimates.

The grouping schema audit previously attempted JSON parsing for category member strings, which contradicted the README. It has been corrected to use CSV-aware parsing, compare the full member count with n_members, and withhold mismatched rows from target-coverage metrics while adding locator/hash-only review items. The new run will establish whether CSV quoting resolves the internal-comma ambiguity; no raw category labels or member strings are exported.


## Unique candidate endpoint forms and semantic sense reconciliation (2026-12-13)

General normalization run 49040929969 passed with 771,594 schema-valid assertions and added privacy-safe unique endpoint-form metrics. Across derivation, inflection and broad-family assertions it found 144,163 unique normalized non-target forms. Breakdown: MorphyNet derivation 85,977 (22 multiword), UniMorph derivation 85,977 (same lineage, not additional independent forms), UniMorph inflection 11,220 (one multiword), Linguabase core target-anchor family 71,493 (14,594 multiword), and CatVar family candidates 8,030 (three multiword). Unique by assertion kind: 85,977 derivation, 11,220 inflection and 73,145 broad family. Overlap between kinds: 1,206 derivation/inflection; 17,161 derivation/family; 8,852 inflection/family. The broad-family pool includes 58,548 single-token forms and 14,597 multiword forms across Linguabase and CatVar. Counts are hashes only; no candidate forms were exported or approved.

Linguabase semantic normalization run 49039638506 passed with zero schema failures and 3,122,884 assertions: 769,764 axis-specific antonyms, 1,195,453 ranked associations, 1,103,274 sense associations and 54,393 sense labels. The 27,577-item review queue distinguishes:
- 4,214 rows whose sense label does not occur in an unambiguous word-sense inventory (true mismatch candidates).
- 10,314 rows blocked because the word's sense inventory is duplicated: 9,667 labels occur in the union of conflicting duplicate rows but cannot be trusted; 647 occur in none of those rows.
- 4,255 duplicated (word,sense) association keys, 2,639 duplicated sense word keys, 2,639 duplicated association word keys, and 2,453 duplicated (word,axis) antonym keys, plus within-row duplicate/self items.

The earlier 14,528 unmatched-sense count mixed true mismatches with duplicated-inventory blockers. The new run separates those categories; no conflicting payloads are unioned or selected. All semantic annotations remain unapproved, and the review artifact contains only source locators, hashes and reason codes.


### CSV parser validation result

Grouping audit run 49041630784 completed successfully after replacing the incorrect JSON parser with CSV-aware parsing. All 72,802 categories rows parsed; all 3,623,325 member tokens matched the declared n_members counts, producing zero review rows. The full members field contains 679,490 target-word occurrences and 10,745 unique Boku target forms. members_core and members_loose parsed on all rows with 1,329,096 and 1,353,059 items, but their target coverage is deliberately withheld until subset checks against the validated full member set are implemented. A follow-up run now includes topic_a_members/topic_b_members from opposite_pairs in target coverage counts.


### Category-opposition and topic-pair member coverage

Grouping audit run 49042340152 parsed the documented category-antonym term:rating format by splitting on the final colon. All 5,443,845 rating tokens across opposite_names and opposite_members were valid integers from 1 through 7; no malformed tokens or review items were found. The opposite_members pool contains 793,609 Boku-target occurrences across 10,513 unique target words. The opposite_pairs topic_a_members pool contains 835,118 target occurrences across 10,846 unique target words; topic_b_members contains 894,295 occurrences across 10,779 unique target words. These remain topic/category grouping resources, not direct lexical antonym edges. The report exports only aggregate metrics and no raw category or word forms.


## Corrected Linguabase target-anchor normalization and Etymology-DB preview (2026-12-13)

General normalization run 49042582108 passed at private HF revision `7251b0194967b607fb8126efce2d09b7c068e7ca`, with scope `boku`, 10,993 target words, 771,594 schema-validated candidate assertions, and 2,758 locator/hash-only review items. Linguabase is explicitly in `target_anchors` mode: 345,891 external-anchor rows were skipped, and 169,180 family edges from target anchors were retained. This replaced the prior overbroad external-anchor expansion that had produced millions of candidates. Unique non-target endpoint form counts: 144,163 union across derivation, inflection and broad-family kinds; these are unreviewed and not exported as forms. The assertion JSONL was not written; no automatic approval or production import occurred.

The separate Etymology-DB workflow run 49042466253 also passed. It pinned upstream commit `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`, source Parquet SHA-256 `8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1`, 4,222,599 source rows, and CC BY-SA 3.0. It emitted 330,467 schema-valid candidate assertions for the 10,993 target words, with 9,319 endpoint review items and zero schema failures. Scope includes rows where either endpoint is an English Boku target; non-English subject languages are retained where the related endpoint is a Boku English word. Relation labels, language labels and direction are preserved. 18,912 structural group nodes are represented separately; only cognate_of, doublet_with and etymologically_related_to are symmetric. No raw assertions were exported or automatically approved.

Linguabase grouping-table audit run 49042340152 previously passed: all 5,443,845 category-antonym rating tokens were valid 1–7; no malformed rating tokens or review items. Its follow-up rerun exposed a malformed indentation block in the audit script, causing run 49042712149 to fail before artifact upload. The script was repaired in commit `435c6e08370b65e0668358fa4ce7e5ed3e7f4ea3`; rerun 49044959046 completed successfully. Its artifact (ID 16645754903, SHA-256 `e97f1dca8436561b2c3397ba1e264df9762752604dcafd3c10fc4b7a244a3deb`) was downloaded and inspected: it contains aggregate grouping metrics and an empty locator/hash-only review queue (`items: []`), with no raw category names, words or source rows. The rerun is now the controlling grouping-audit evidence.


## Linguabase category member-tier interpretation correction (2026-12-13)

The current public Linguabase table guide describes `members_core` and `members_loose` as tighter/looser cuts; the categories README describes them as members that clearly belong versus members that belong more loosely. It does not state that either field must be a literal subset of `members`. Therefore, comparing each tier to `members` is useful as a diagnostic overlap metric, but non-subset items must not be treated as invalid rows or placed in a review queue solely for that reason. The first subset-enforcement attempt generated 22,137 false-positive review items. The audit has been corrected to report per-tier overlap and Boku target coverage without quarantining non-subset items. The current rerun will verify the corrected metrics. Public documentation references: https://www.linguabase.org/sample-data.html and https://huggingface.co/datasets/linguabase/linguabase/commit/528fb4231ae2cf0b2306933eedb2156b9f1cce1b.


### Linguabase category tier overlap results

The verified category-tier overlap run (49045613707) parsed all 72,802 rows for `members`, `members_core` and `members_loose` and produced zero review items. The Boku target coverage metrics are: full `members` 679,490 occurrences / 10,745 unique forms; `members_core` 462,694 / 10,497; `members_loose` 529,114 / 10,364. The core field had 11,245 parsed entries absent from the full members field (11,067 rows); the loose field had 11,139 such entries (11,070 rows). Only 5,761 rows had core entirely contained in loose, and 5,765 had loose entirely contained in core. These findings support treating all three as separate membership views rather than enforcing a subset relation. Non-overlap is not an error; no tier-comparison review items are emitted. The final rerun (49045613707) passes with the output field named `tier_overlap_metrics`.


## Cross-source candidate endpoint overlap (2026-12-13)

The general normalization preview (run 49042582108) and separate Etymology-DB preview (run 49042466253) were compared using SHA-256 hashes of normalized English endpoint forms. General: 144,163 unique hashes; Etymology-DB: 155,998; overlap: 89,172; union: 210,989; general-only: 54,991; Etymology-only: 66,826. The union contains 192,263 single-token hashes and 18,726 multiword hashes. Etymology-DB overlaps 82,102 of the 85,977 MorphyNet derivation forms, 21,393 of 71,493 Linguabase family forms, 4,385 of 8,030 CatVar family forms, and 745 of 11,220 UniMorph inflection forms. MorphyNet and UniMorph derivation are identical shared-lineage form sets. This is form-level overlap only, not relation-pair equivalence or independent corroboration. No lexical forms were exported; all remain unreviewed candidate endpoints. Reproducible script: `research/datasets/compare_candidate_endpoint_hashes.py`.


## 2026-12-13 semantic preservation correction

The earlier semantic normalization checkpoint described duplicate and ambiguous source rows as review-only queue entries that were not emitted as assertions. The normalizer has since been changed to preserve those rows as separate `insufficient_evidence` assertions. Standalone run `49061474221` passed with zero schema failures, 658,942 review-only assertions and 32,264 locator/hash review items; candidate-status counts remained unchanged. See `docs/LINGUABASE_SEMANTIC_DUPLICATE_PRESERVATION_2026-12-13.md`.


## Latest verified research checkpoints (2026-12-13)

### Linguabase group-resource normalization

Workflow run [49060001914](https://github.com/Bukoooooo/Boku/actions/runs/49060001914) completed successfully against pinned private source revision `7251b0194967b607fb8126efce2d09b7c068e7ca`. It emitted 465,485 schema-valid group resources across topic groups, core/full/loose category groups, category-antonym groups and opposite-topic pairs. Schema failures: 0. Structural review-queue items: 0. All resources remain unapproved and audience-review pending. The artifact was inspected and contains aggregate counts only. Full breakdown: `docs/LINGUABASE_GROUP_RESOURCE_NORMALIZATION_AUDIT_2026-12-13.md`.

### Duplicate-preserving semantic normalization

Workflow run [49061474221](https://github.com/Bukoooooo/Boku/actions/runs/49061474221) completed successfully against the same pinned revision. It emitted 3,781,826 schema-valid assertions with zero schema failures: 3,122,884 candidate-status assertions and 658,942 `insufficient_evidence` assertions. Counts by kind: 803,636 antonyms (33,872 review-only), 1,419,260 ranked associations (223,807 review-only), 1,490,897 sense associations (387,623 review-only), and 68,033 sense labels (13,640 review-only). The locator/hash-only review queue contains 32,264 items. The artifact was downloaded and inspected; it contains no raw lexical forms or semantic payloads, and optional local semantic JSONL was not written. Duplicate source keys and ambiguous/missing sense joins are preserved rather than silently discarded or merged. No assertions are automatically approved.

### Manifest safeguards and source provenance

The source manifest now records completed clue, group-resource and semantic preview metrics separately from production integration. Its validator enforces count reconciliation, zero schema failures, review-only status, audience-review pending, and no raw payload/text export. Manifest CI passed in run [49063623590](https://github.com/Bukoooooo/Boku/actions/runs/49063623590). The MorphoSeg historical `val` file identity is pinned to its exact upstream historical commit and SHA-256, while remaining excluded from canonical current splits.

### Integrated graph rerun completed and artifact verified

Integrated reconciliation run [49061565381](https://github.com/Bukoooooo/Boku/actions/runs/49061565381) passed fixture validation, all three normalization stages, aggregate graph construction, endpoint-form comparison, relation-pair comparison and aggregate-only artifact upload. The artifact was downloaded and inspected. It contains 4,628,037 unique edges: 3,973,513 candidate and 654,524 review-only, with zero accepted/rejected edges. The 645,271-edge increase over the prior graph consists of newly preserved review-only semantic edges; candidate edges remain unchanged. The current aggregate graph, endpoint and relation-pair metrics are documented in `docs/CANDIDATE_GRAPH_AGGREGATE_AUDIT_2026-12-13.md` and `docs/RELATION_PAIR_RECONCILIATION_RESULTS_2026-12-13.md`. No raw lexical payloads were uploaded.

Current planning estimate: 80% research completion. This is not an import/readiness percentage. Remaining work includes final cross-document consistency checks, residual source-specific research gaps, and clearly bounded human/legal/content decisions. Research remains confined to this branch; no main-branch change, merge, production import or deployment is authorized.


### Clue-bundle artifact privacy verification

The clue-bundle artifact from run [49059699482](https://github.com/Bukoooooo/Boku/actions/runs/49059699482) was independently downloaded and inspected. Its 17,176 review-queue records contain only source file, source row locator, SHA-256 source-record hash, review status, tier and reason codes. All hashes are valid 64-character SHA-256 values, all locators are row-based, and every item is `needs_review`. No word, meaning, clue text or raw payload fields are present. The summary confirms 60,097 bundles, zero schema failures, automatic approval disabled and audience review pending. The local clue JSONL may be written on the ephemeral runner, but it is not part of the uploaded artifact.

### Linguabase family-tier exact-overlap audit completed

Workflow [49067051738](https://github.com/Bukoooooo/Boku/actions/runs/49067051738) passed the helper unit tests and full-data comparison against pinned source revision `7251b0194967b607fb8126efce2d09b7c068e7ca`. It found 1,384,925 exact directed pairs shared by core/full, 38 core-only and 4,599,903 full-only. Target-anchor comparison found 159,644 shared, 3 core-only and 91,937 full-only. Core is 99.9973% contained in full but not a strict subset. The artifact was downloaded and inspected: exactly two aggregate-only files, no lexical forms or pair hashes. SHA-256: `d03eb10bd666732e05d28a2ad85e4527915dcd04cd1f156dbc4d5dc6eb7ba8e8`. Full metrics and interpretation: `docs/LINGUABASE_FAMILY_TIER_RECONCILIATION_2026-12-13.md`.


## 2026-12-13 documentation and review-validator checkpoint

- Reconciled the project progress report with the completed integrated graph audit: run 49061565381 is complete, not in progress; the aggregate graph remains 4,628,037 unique edges (3,973,513 candidate and 654,524 review-only), with zero accepted or rejected edges.
- Corrected the Linguabase sense-reconciliation description to distinguish 4,214 labels absent from unambiguous inventories from 14,561 sense-association rows blocked by duplicate inventories (13,912 labels present in conflicting rows and 649 absent from all rows). The blocked rows are not counted as proven mismatches. The detailed source is `docs/DATASET_REVIEW_QUEUE_TRIAGE_2026-12-13.md`.
- Extended private review validator tests for UTC `Z` timestamps and non-object records with explicit checks that private payload text is not echoed in diagnostics. All tests passed in workflow run 49069183093.
- Updated the human-review protocol, final-gate audit and progress report to cite the latest passing validator workflow.
- All changes remain on `research/dataset-integration-2026-12-12`; `main` remains untouched. No private decisions were fabricated and no production import, merge or deployment was performed.


## WordNet 3.1 registry evidence refinement (2026-12-13)

- Queried Princeton's official WordNet license page and the version-specific NLTK data registry entry for `wordnet31`.
- The NLTK registry identifies WordNet 3.1, Princeton Copyright 2011, and a Princeton database licence declaration; its archive SHA-256 is `2a9e7da7d0c17ad875e4171a4d28ae17ab6969c7d67f1cf0f59d65c66d0fdd37`.
- This is corroborating evidence for the 3.1 notice only. It does not establish that Boku's legacy WordNet files came from that NLTK archive.
- The `moos/wordnet-db` upstream README/database files still identify 3.1 while its root LICENSE identifies 3.0. Keep the inconsistency open and keep the WordNet legacy source at `release_version_reconciliation_required` pending qualified review.
- Updated `data/research/legacy_third_party_source_manifest_2026-12-13.json`, `docs/DATASET_LICENSE_REVIEW_2026-12-13.md`, and the project progress record. No source rights state was upgraded.
- No raw source data, lexical payload, production vocabulary, main branch, merge, rebase or deployment changed.


## WordNet register consistency correction (2026-12-13)

A cross-register review found that several older records still described the WordNet 3.1 data / 3.0 notice concern as resolved or narrowed to a licence-title distinction. That wording was superseded after confirming the pinned `moos/wordnet-db` package has WordNet 3.1 data files embedding the Princeton 3.1/2011 notice while its root `LICENSE` is headed WordNet 3.0/2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice and archive checksum, but does not prove Boku's historical archive provenance.

Corrected the progress record, human review action register, human decision register, distribution-model brief and licence compatibility review to preserve the discrepancy as unresolved. The legacy source remains `release_version_reconciliation_required`; no rights state was upgraded. No production data, private lexical payload, `main`, merge, rebase or deployment changed. Documentation-only edits do not trigger the legacy manifest workflow's path filter; the previous manifest workflow [49129957084](https://github.com/Bukoooooo/Boku/actions/runs/49129957084) remains the last verified technical validation and is not claimed as a test of these prose edits.


## Final WordNet consistency checkpoint (2026-12-13)

Removed the remaining stale wording in the licence compatibility review that still implied the WordNet 3.0/3.1 discrepancy was resolved as a licence-title distinction. The action register, decision register, distribution brief, compatibility review and progress record now consistently retain the upstream root-LICENSE versus embedded database-notice discrepancy for qualified review. Rights state remains `release_version_reconciliation_required`; no clearance is inferred. Last verified manifest workflow remains [49129957084](https://github.com/Bukoooooo/Boku/actions/runs/49129957084), with 18 passing tests; documentation-only paths did not trigger it.


## Brown tagged-corpus extraction path verified (2026-12-14)

Inspected the pinned `mewo2/syllpos` generator and README at revision `768ded57432b8f1724fa42f7b851b73bcfbf7456`. The generator calls `brown.tagged_words()`, removes tag suffixes, and groups forms by Brown POS tag and CMU-derived syllable count. The README explicitly attributes the POS tags to the Brown Corpus. The Brown Manual distinguishes tagged Form C and says the tagged corpus is copyrighted in its entirety by W. N. Francis and Henry Kucera, with permission required before any part is reproduced. NLTK's registry labels its Brown package for non-commercial use, while its dataset licence index categorizes Brown packages as non-commercial/educational.

Interpretation remains deliberately narrow: this proves the generator's Brown tagged-data dependency and strengthens the rights question, but does not decide whether the transformed word/tag list is covered by the manual's reproduction restriction or establish a separate permission grant. Keep the source status `data_chain_rights_confirmation_required`; do not apply the syllpos MIT code licence to Brown-derived data. CMU syllable counts remain separate. No rights status or production gate changed.


## Syllpos Brown package registry snapshot pinned (2026-12-14)

The NLTK data registry at revision `550b6625bcef1f2abff2ff770a5a0d272c9c6b2a` identifies package `brown` as the Brown Corpus by W. N. Francis and H. Kucera, gives package SHA-256 `9b275f9b3b95d7bd66ccfb7cd259f445a13bbe5d1f4107aba09fd3e8364bafa6`, and declares non-commercial use. This gives the Brown dependency a concrete registry/package snapshot in the Boku manifest and validator.

Important scope limit: the `syllpos` generator has no dependency lockfile and does not pin NLTK, the Brown package revision, or the `pronouncing` package. The registry snapshot is current corroborating evidence, not proof that this exact archive or runtime generated the historical wordlists. The Brown-derived POS data remains `data_chain_rights_confirmation_required`; this does not grant redistribution rights. The CMU pronunciation lineage remains separate.


## Syllpos historical CMU package route investigated (2026-12-14)

The pinned `mewo2/syllpos` source commit is dated 2015-10-24. Its generator imports `pronouncing`, initializes CMU pronunciations, and consumes `pronouncing.pronunciations`; it does not identify a package version or lock its dependencies. PyPI's version-specific page for `pronouncing` 0.1.2, released 2015-06-23, explicitly says that a full copy of the CMU Pronouncing Dictionary is included in that distribution. The source archive was 912.8 kB and PyPI publishes SHA-256 `9d55afd69f27e2220524af19c6dc0e781c4fccd70b2bdea510dd8551f1fe103c`. The later 0.2.0 release history says that dictionary data was removed from the package in favor of a dependency on David L. Day's `cmudict` package on 2018-07-01.

This establishes a historically available CMU-bearing package candidate that predates the reviewed syllpos commit. It does not establish that the generator installed 0.1.2, that the package archive checksum above was the actual installed distribution, or which exact CMU dictionary file/version was inside the package. The CMU data notice remains distinct from the pronouncing wrapper-code licence. The manifest now records this as `historical_candidate_not_confirmed`; it is not a new clearance or a confirmed dependency. Brown-derived POS data remains a separate dependency and its rights state remains `data_chain_rights_confirmation_required`.

Evidence: [syllpos pinned generator](https://github.com/mewo2/syllpos/blob/768ded57432b8f1724fa42f7b851b73bcfbf7456/generate.py), [syllpos pinned commit metadata](https://api.github.com/repos/mewo2/syllpos/commits/768ded57432b8f1724fa42f7b851b73bcfbf7456), [PyPI pronouncing 0.1.2](https://pypi.org/project/pronouncing/0.1.2/), and [pronouncing release history](https://pronouncing.readthedocs.io/en/latest/history.html).

No rights status changed. No raw corpus payload, private lexical record, production vocabulary, main branch, merge, rebase or deployment changed.


## WordNet cross-document summary consistency correction (2026-12-14)

A final-synthesis check found that the research synthesis executive summary and the register-reconciliation summary still repeated an older interpretation that Princeton's published WordNet 3.0 license text supported an intentional pairing with WordNet 3.1 data. Corrected both current summaries to match the later source-chain finding: the pinned `moos/wordnet-db` package identifies WordNet 3.1 data and embeds the 3.1/2011 notice in eight of nine database/index files, while its root LICENSE is headed WordNet 3.0/2006. The separate NLTK `wordnet31` registry corroborates the 3.1 notice but does not prove Boku's historical archive. Keep `wordnet_db` at `release_version_reconciliation_required` pending qualified review. Older dated passages remain historical evidence of the superseded interpretation, not current disposition. No rights status changed.


## Cross-document rights and notice snapshot refreshed (2026-12-14)

Audited the current legacy source manifest, `THIRD_PARTY_NOTICES.md`, the notice-gap audit, the distribution-model decision brief, and the dataset licence compatibility review. The legacy manifest records notice coverage for all seven sources, but the rights states remain distinct: top-English, pysyllables and CMUdict are `notice_present`; Simple English Dictionary and Tushar Dictionary remain `data_chain_rights_confirmation_required`; syllpos remains `data_chain_rights_confirmation_required`; and WordNet remains `release_version_reconciliation_required`. This is notice coverage, not redistribution clearance.

Added current-state snapshots to the notice-gap audit and distribution-model brief. The snapshots explicitly separate Brown-derived POS data from CMU-derived pronunciation counts, preserve `pronouncing` 0.1.2 as an unconfirmed historical candidate, and state that the wrapper MIT licence does not license WordNet database files. They also restate CatVar's export exclusion pending OSL 1.1 review and preserve the eight research datasets' separate source-specific licence partitions. No rights state changed; no distribution model was selected; no production vocabulary, main branch, merge, rebase or deployment changed.

## Human decision register WordNet consistency correction (2026-12-14)

A cross-document consistency check found that the HD-11 row in `DATASET_HUMAN_DECISION_REGISTER_2026-12-13.md` still summarized the earlier provisional interpretation of Princeton's published WordNet 3.0 license text. Updated that row to state the current evidence precisely: the pinned `moos/wordnet-db` README identifies WordNet 3.1; eight of nine database/index files embed the Princeton 3.1/2011 notice; the package root `LICENSE` is headed WordNet 3.0/2006; NLTK's separate `wordnet31` registry corroborates the 3.1 notice and archive hash but not Boku's historical archive; Princeton's official page publishes the 3.0 license text.

No licence or rights status changed. `wordnet_db` remains `release_version_reconciliation_required`; the wrapper MIT licence is not treated as the database licence. No production import, release, merge, rebase, deployment or `main` write occurred.

This was a documentation consistency correction only. It does not close the WordNet rights review or alter the overall research estimate.

## Syllpos notice-lineage consistency correction (2026-12-14)

Revised the Brown section of `THIRD_PARTY_NOTICES.md` to remove repeated generic caveats and explicitly separate the two syllpos generator inputs: Brown Corpus tagged words for POS forms, and the unpinned `pronouncing` dependency for CMU-derived syllable counts. The `pronouncing` 0.1.2 archive remains an unconfirmed historical candidate. The directly pinned CMUdict 0.7b source used by pysyllables is a different lineage. The notice now records the Brown Manual and NLTK registry restrictions/evidence without treating either as proof of the exact historical archive used.

This is a notice/provenance clarification only. Brown-derived POS rights remain `data_chain_rights_confirmation_required`; no CMU or Brown rights status was upgraded, and no production data, `main`, merge, rebase or deployment was changed.


## CatVar composite-source rights-chain review (2026-12-14)

Reviewed CatVar 2.1's upstream repository README, project description, and SPDX's published OSL-1.1 text. The CatVar README identifies a University of Maryland © 2003 OSL-1.1 release and names distinct input lineages: WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon, LDOCE and author-attributed extensions. The project description additionally identifies the Porter stemmer as a construction method. The exact rights/permissions for the named embedded source extracts have not been established. OSL-1.1 section 4 limits the licence grant to the licensor's rights; section 7 contains a warranty about ownership or valid current licensing; section 5 expressly treats external deployment of a Derivative Work through a network application as distribution. These terms make the Boku web-app scenario material for qualified review, but do not determine whether Boku's normalized candidate assertions are a Derivative Work or whether CatVar's upstream component rights are sufficient. Created `docs/CATVAR_UPSTREAM_COMPONENT_AND_OSL_REVIEW_2026-12-14.md` and appended the finding to the licence compatibility and distribution decision brief. CatVar remains `research_only_licence_review_pending`, excluded from graph JSONL/fingerprint arrays and production. No rights status, distribution model, human decision or production approval changed. Sources: https://github.com/nizarhabash1/catvar ; https://clipdemos.umiacs.umd.edu/catvar/ ; https://spdx.org/licenses/OSL-1.1.html ; https://aclanthology.org/N03-1013/ .


## CC BY-SA 3.0 Unported database-rights scope review (2026-12-14)

Reviewed Creative Commons' CC BY-SA 3.0 Unported legal code and current FAQ on databases, alongside the upstream licence/source statements for MorphyNet, UniMorph English, Fixie, MorphoSeg English and Etymology-DB. CC states that CC 3.0 Unported does not expressly license sui generis database rights and that its conditions do not apply when only those database rights, and not copyright, are implicated; separate permission may be needed, subject to jurisdiction-specific law and possible implied licence. CC 4.0 expressly covers database rights where applicable. This is a material qualification to the earlier generic share-alike summary, not a clearance: copyright may still apply to compilation structure, selection/arrangement, original text or annotations, and each dataset has its own source and processing chain. The 3.0 legal code distinguishes Collections from Adaptations and requires attribution/licence URI/change notices, with share-alike for distributed adaptations. Created `docs/CC_BY-SA_3_0_DATABASE_RIGHTS_SCOPE_REVIEW_2026-12-14.md` and updated the compatibility review and distribution decision brief. No licence or rights state changed; all source partitions remain separated and export/production gates remain closed. Sources: https://creativecommons.org/licenses/by-sa/3.0/legalcode ; https://creativecommons.org/faq/#can-databases-be-released-under-cc-licenses ; https://github.com/kbatsuren/MorphyNet ; https://github.com/unimorph/eng ; https://ling.fixie.tools/morphology/data ; https://huggingface.co/datasets/browndw/morphoseg-en ; https://github.com/droher/etymology-db .


## MorphyNet CogNet enrichment dependency discovery (2026-12-14)

Reviewed the original 2021 MorphyNet paper, the current MorphyNet repository README and the current CogNet repository README. The MorphyNet paper explicitly shows Wiktionary extraction followed by derivation enrichment using CogNet as the cognate evidence database. Its formal rule uses cognate pairs in language A and B plus an observed derivation in B to infer a corresponding derivation in A. The paper reports the derivation enrichment increased English derivations by 3% (lowest among the 15 languages). The current CogNet repository identifies CogNet v2 as an 8.1-million-cognate resource and declares CC BY-NC-SA 4.0; the MorphyNet README declares CC BY-SA 3.0. The exact CogNet snapshot used for the MorphyNet release is not pinned by the paper or Boku's manifest. The published MorphyNet output schema does not document row-level source/enrichment flags, so the affected English rows cannot be isolated from the TSV schema alone. This is a material potential NC-SA rights issue, but not a legal conclusion that CogNet terms necessarily attach to every output row: the paper describes CogNet as evidence used in inference, not as copied output rows. Added CogNet as a secondary upstream dependency to the MorphyNet manifest, added a validator invariant and regression test, updated the feature-source and lineage maps, distribution brief and human decision/action registers, and prepared docs/MORPHYNET_COGNET_ENRICHMENT_RIGHTS_AND_LINEAGE_REVIEW_2026-12-14.md. No source licence field or rights status was upgraded; production and public distribution remain unauthorized. Sources: https://aclanthology.org/2021.sigmorphon-1.5/ ; https://github.com/kbatsuren/MorphyNet ; https://github.com/kbatsuren/CogNet .


## CogNet v2.0 historical candidate traced (2026-12-14)

Used the GitHub repository history for kbatsuren/CogNet and kbatsuren/MorphyNet. CogNet-v2.0.zip was committed on 2021-03-21 at commit 819c3aeb373ec66621a7ea6b74ff082a91d8b03a. The README at that exact commit describes CogNet v2 as 8.1 million cognate pairs and declares CC BY-NC-SA 4.0. This matches the 8.1-million-pair CogNet scale described in the MorphyNet paper. MorphyNet's English derivational TSV was added on 2021-08-05 at commit b4293fb68c540644e3963f03a9f122d00bd00012; a later English coverage upgrade was committed 2021-08-25 at f6cecb96a8bda785542f1c620462f0f4ca45ba86. The MorphyNet README at both commits links CC BY-SA 3.0. CogNet v2.0 is therefore a strong historical candidate, but not a confirmed dependency identity: no exact MorphyNet build manifest, lockfile, archive checksum, or author statement ties that archive to the actual enrichment run. The 45 MB CogNet archive bytes were not retrieved. Added this qualified evidence to the manifest caution and MorphyNet rights report. Do not convert candidate to confirmed release. No licence state changed. Sources: https://github.com/kbatsuren/CogNet/commit/819c3aeb373ec66621a7ea6b74ff082a91d8b03a ; https://github.com/kbatsuren/MorphyNet/commit/b4293fb68c540644e3963f03a9f122d00bd00012 ; https://github.com/kbatsuren/MorphyNet/commit/f6cecb96a8bda785542f1c620462f0f4ca45ba86 .


## CogNet v2.0 archive identity clarification (2026-12-14)

The CogNet v2.0 ZIP repository entry has Git blob SHA-1 b09638b53749e78a643859e8aad63eb7970efe3d at commit 819c3aeb373ec66621a7ea6b74ff082a91d8b03a. Its content was retrieved by the GitHub connector as base64, but was not decoded, unpacked or independently SHA-256 hashed. This is a Git blob identifier, not an archive checksum. The README at that exact commit declares CC BY-NC-SA 4.0 and describes 8.1 million cognate pairs. This strengthens the historical candidate assessment without proving exact use by MorphyNet. Updated the source manifest and rights report to preserve that distinction.


## MorphyNet English file revision audit (2026-12-14)

Inspected the MorphyNet English derivation TSV at its initial public file commit b4293fb68c540644e3963f03a9f122d00bd00012 (2021-08-05) and its English coverage-upgrade commit f6cecb96a8bda785542f1c620462f0f4ca45ba86 (2021-08-25). The initial file has 186,279 non-empty records and Git blob SHA-1 dfb469020f420bc1b13aefd3691605a58f4e4626; the upgraded file has 225,131 records and Git blob SHA-1 fb0955d1a7b02f03e3e289555137d692ad972127. Both are exactly six tab-separated fields per row (source, target, source POS, target POS, morpheme, type), with no row-level source/enrichment marker. The README at both revisions links CC BY-SA 3.0. The Boku private snapshot revision is pinned, but the MorphyNet upstream commit/file hash is not yet recorded in the manifest. Updated the manifest caution and rights report. Exact Boku source-version reconciliation remains open.


## CogNet v2 upstream UKC/PanLex rights-chain review (2026-12-14)

Reviewed the 2021 CogNet paper's construction sections, the CogNet v2.0 README at its 2021-03-21 commit, PanLex's current official Database License page, PanLex's 2014 research paper, PanLex's source-registration/assimilation documentation and UKC's public about page. CogNet v2 uses UKC and PanLex as meaning-pair inputs; UKC is described as built from curated wordnets and Wiktionaries, while PanLex contributes about 500,000 additional words. CogNet also uses Etymological WordNet (built from 2013 Wiktionary), later Wiktionary etymological relations, Wiktionary IPA and WikTra transliteration, plus WALS for geographic evidence. PanLex's current official Database License page declares CC BY-NC-SA 4.0 and says commercial use requires written permission. The 2014 PanLex paper had described CC0 1.0 snapshots, while explicitly warning that source-level rights could limit uses; these statements concern different dates and snapshots and must not be treated as interchangeable. The exact PanLex snapshot and licence applicable to CogNet v2, source IDs for the 500,000 additional words, and the exact UKC revision/component licences are not pinned in CogNet's paper/archive. Created docs/COGNET_UPSTREAM_COMPONENT_RIGHTS_REVIEW_2026-12-14.md and added LIC-08. No rights status changed; no blanket legal conclusion is inferred for all CogNet/MorphyNet rows.


## MorphoSeg current split metadata and source-field reconciliation (2026-12-14)

Reviewed the pinned Boku dataset-integration audit artifact and the current public browndw/morphoseg-en dataset card, viewer and commit history. Boku's private snapshot audit records current split counts train 291,315, validation 36,417 and test 36,421 (364,153 total), plus a separate historical val file with 28,398 rows. The current public Hugging Face viewer shows the same official split counts; the latest public commit shown is b09130939d0e3fa453e50e80617f9383a0e6fd29 and its commit message is "Update best recipe: v7 augmented-all-splits (train/validation/test punctuation variants, seed99 stratified)". However, the public README still states 275,836 total and old train/val/test counts. The viewer schema includes source with 6 classes and subcategory with 5 classes, while the README describes only parsing wiki_morph.json and does not enumerate those source values. The first visible viewer rows show wiki_morph, but this is not sufficient to identify all six classes.

A separate browndw/morphoseg-en-source-assets repository, generated 2026-03-20, says it exports canonical assets from a source repository named morph-parser and lists morph_candidates (347,993 records) and wiki_morph (505,033 records), with source-file checksums. Its dataset metadata declares MIT. The main morphoseg-en README, by contrast, says the processed dataset was extracted from the Zenodo wiki_morph.json corpus and identifies CC BY-SA 3.0. The public GitHub path browndw/morph-parser returned 404 in this review. The source-assets repository may be related research material, but its connection to the Boku-ingested MorphoSeg files is not established; do not assume morph_candidates was ingested or that MIT metadata clears underlying data. Added the discrepancy to the MorphoSeg manifest caution. No rights status changed. Next step is to enumerate source/subcategory values in the exact Boku snapshot and reconcile the public dataset's v7 pipeline/source metadata against the upstream Zenodo and morph-parser assets.


## MorphoSeg candidate-input provenance discovery (2026-12-14)

Located and inspected the public GitHub repository browndw/morph_parser, created 2026-03-20 and inspected at main commit a1924c2da6e54ec4b5df0ab355162411efcf47e4 (2026-03-23). Its README identifies browndw/morphoseg-en as the target Hub dataset and reports the same v7 split sizes. Its build_training_data.py requires --input morph_candidates.json as the primary candidate input and --wiki-morph wiki_morph.json separately for etymology evidence enrichment. CandidateLoader copies source and subcategory fields from morph_candidates, and _candidate_to_hf_row preserves these fields in the published DatasetDict. The source-assets publishing script exports both morph_candidates.json and wiki_morph.json; the source-assets repo lists 347,993 candidate records and 505,033 Wiktionary records. The parser repo is MIT-licensed, but that licence covers code and does not by itself clear the raw data. The source-assets repo also has MIT dataset metadata, whose scope over raw assets is unresolved.

The code repo was created four days after the main v7 dataset commit shown as March 16. Its README calls the pipeline the current v7 recipe and its split counts match the v7 viewer, but no build manifest links this exact code commit/source file hash to the v7 release or Boku's pinned private snapshot. This is strong evidence that morph_candidates is a primary input in the later documented pipeline, not proof that this exact source snapshot generated v7. The main dataset card still claims it was processed only from wiki_morph.json, creating a material documentation/provenance mismatch. Updated the MorphoSeg report and LEX-10; added LEX-11 for candidate-data rights. No licence status changed.


## MorphoSeg source-assets MIT metadata scope audit (2026-12-14)

Inspected morph_parser/prep/publish_source_assets.py. The script hard-codes `license: mit` in the generated source-assets dataset card and exports both morph_candidates.json and wiki_morph.json into Parquet/JSONL. Its manifest records source file paths, byte sizes, record counts and SHA-256 hashes, but no data-specific licence identifiers, copyright holders, attribution terms or permission evidence. The morph_parser repository's LICENSE is MIT for the code, but the publisher does not distinguish code licensing from the rights in raw data assets. This is not proof the MIT metadata is invalid, but it is not sufficient evidence that the raw data are MIT-licensed. Added LIC-09 and expanded LEX-11. No licence status changed; the main MorphoSeg CC BY-SA 3.0 declaration remains the only upstream dataset licence claim pending reconciliation.


## MorphoSeg source-assets raw checksum correction (2026-12-14)

Reopened the public source-assets manifest and distinguished original source_files from formatted_files. Original raw source files: morph_candidates.json, 81,834,070 bytes, SHA-256 4b66abbfaa6efb17b096b751a7e17196b2324a4ddbe0844eb620b6e41ad505c8; wiki_morph.json, 607,179,656 bytes, SHA-256 348d14dd1e4f43c7930cc58e741458c88c91171c7eb36eeed9c9ec5b99c87f77. Formatted JSONL and Parquet outputs have separate hashes. Corrected the MorphoSeg report so JSONL hashes are not mislabeled as raw source checksums. The manifest still contains no data-specific licence or attribution fields.


## MorphoSeg source/subcategory classes enumerated from pinned snapshot (2026-12-14)

The new metadata-only audit succeeded on all three official Parquet splits. It read only source and subcategory columns; no words, segments or original segmentations were published. Across 364,153 official rows, the six source values are: wiki_morph 341,768; wiki_morph|compound_override 970; wiki_morph|compound_override|synthetic_boundary_apostrophe 23; wiki_morph|compound_override|synthetic_boundary_hyphen 43; wiki_morph|synthetic_boundary_apostrophe 6,367; wiki_morph|synthetic_boundary_hyphen 14,982. All six labels begin with wiki_morph, so these are not six independent external datasets. The five subcategory values have 22,385 non-null records total (6.15%): compound_override 970; compound_override|synthetic_boundary_apostrophe 23; compound_override|synthetic_boundary_hyphen 43; synthetic_boundary_apostrophe 6,367; synthetic_boundary_hyphen 14,982. The remaining 341,768 subcategory values are null. The separate historical val file has no source/subcategory fields. This strongly supports a Wiktionary base lineage with compound overrides and synthetic punctuation variants, but does not prove the exact morph_candidates raw input hash/build revision used for v7. Updated the MorphoSeg report and LEX-10/11 accordingly. Workflow run 49179530106 succeeded; 16 dataset audit summary tests passed and the metadata-only audit artifact uploaded. No licence status changed.


## Linguabase CC0 and upstream-source scope review (2026-12-14)

Reviewed Linguabase's current Hugging Face README, word_families table documentation, linguabase.org About page and How It Was Built page. The dataset declares CC0 1.0 Universal and free commercial use. Its provenance describes 70+ structured linguistic sources and names WordNet, Roget's Thesaurus, NASA Thesaurus and Library of Congress classifications among the foundational sources; it also describes Wikipedia extraction, LDA/Word2Vec, 2.3 million supercomputer hours and 130 million LLM inferences. The word_families table contains morphological and etymological relatives, with only word and relatives columns; its README says full is a merged superset of candidate families and core is cleaned for false cognates/string similarity. It does not expose row-level source or relation-type provenance. The main README says third-party dictionary entries (e.g. Oxford, Merriam-Webster) that the project does not own are excluded, but does not identify which of the 70+ sources feed each table or the licences/versions of those sources. CC0 can only waive rights held by the declarant; third-party rights, if any, are not extinguished by a blanket CC0 statement. Boku's default adapter uses only core target anchors, yielding 169,180 candidate assertions, and excludes full-tier/inbound external-anchor edges by default. Added LIC-10 and created docs/LINGUABASE_CC0_UPSTREAM_SOURCE_SCOPE_REVIEW_2026-12-14.md. No rights status changed; the issue remains for qualified review.


## Linguabase WordNet licence characterization check (2026-12-14)

Linguabase's How It Was Built page calls WordNet a "public domain lexicon" among its 70+ reference sources. Princeton's official WordNet licensing page states commercial use is allowed under a specific licence agreement; the WordNet 3.0 licence retains Princeton copyright, requires the copyright notice/disclaimer/statements on all copies and modifications, and says copyright title remains with Princeton. Thus WordNet 3.0 is commercially usable under a permissive licence but is not a CC0/public-domain dedication. Linguabase's exact WordNet version and table-level use are unknown, so no violation is inferred. Added LIC-11 to confirm whether WordNet contributes to word_families or other tables and whether its notice is preserved independently of Linguabase's CC0 statement.


## Linguabase Wiktionary upstream dependency and CC BY-SA 4.0 risk (2026-12-14)

Linguabase's public "What other sources of semantic data are out there?" page explicitly says "We use Wiktionary as one of our 70+ sources." Wiktionary's official copyright/licensing policy says original text is dual-licensed under CC BY-SA 4.0 and GFDL; the Wikimedia Foundation Terms of Use also specify CC BY-SA 4.0 for contributed text. CC BY-SA 4.0 includes attribution, share-alike and sui generis database-right provisions where applicable. The Linguabase word_families table is described as built from etymological and morphological sources, but it has no row-level source metadata, so it is unknown whether or how Wiktionary contributes to the core family table. The exact Wiktionary dump/revision and any exclusions are not identified. Added LIC-12 to determine whether Wiktionary material is copied/adapted, extracted as database content, or only used as evidence for independent inference. No licence status changed.


## Open English WordNet 2025 exact source notice check (2026-12-14)

Inspected `WNDB_License.txt` at the exact OEWN 2025 upstream commit `dc343f2683279ecbb13fab4e2fd778d7b162d287` (blob `cecbc6cf2dcb20ffbcba84319affc1ed0c6dca6f`). It explicitly combines the CC BY 4.0 notice for Open English WordNet 2023 with the Princeton WordNet 3.1 Copyright 2011 notice, disclaimer, restriction on Princeton advertising/name use and copyright-retention clause. Boku's source manifest already identifies CC BY 4.0, attribution to both Princeton and OEWN, and Princeton WordNet as an upstream dependency. Updated `THIRD_PARTY_NOTICES.md` Section 15 to reproduce the full `WNDB_License.txt` notice, rather than only generically referring to upstream Princeton terms. No rights state changed; the separate `wordnet_db` 3.1 root-LICENSE mismatch remains open.


## MorphyNet / UniMorph upstream revision narrowing (2026-12-14)

A new upstream history inspection identified strong candidate revisions for the English derivation and UniMorph feature files. MorphyNet commit `f6cecb96a8bda785542f1c620462f0f4ca45ba86` (2021-08-25) contains 225,131 English derivation rows, matching the Boku private snapshot's recorded MorphyNet row count. The earlier 2021-08-05 commit `b4293fb68c540644e3963f03a9f122d00bd00012` contains 186,279 rows. The later commit is the stronger candidate, but no byte comparison with Boku's private payload was possible.

UniMorph commit `66e0e9e8e2dcd196da081a25a48e5c1fe3d8b49b` (2023-02-16) is a candidate common tree containing `eng.derivations.tsv`, `eng.args` and `eng.segmentations`. The upstream Git blobs and line counts were recorded in `docs/MORPHYNET_UNIMORPH_UPSTREAM_REVISION_RECONCILIATION_2026-12-14.md`. The derivation file has the same 225,132-line size as the MorphyNet later revision; Boku's prior comparison found it to be a near-copy/reformat. This confirms shared derivation lineage, not independent corroboration.

The UniMorph English README at that tree declares Wikipedia as source and CC BY-SA 3.0. The feature-specific provenance map remains: derivation reformat shares MorphyNet lineage; `eng.args` inflection and `eng.segmentations` are separate UniMorph feature lineages.

Neither candidate has been upgraded to a verified upstream revision because the private files were not byte-compared. Do not add guessed commit identities to the source manifest. Keep CC BY-SA 3.0 and CogNet-related rights gates open. No production data or rights status changed.

## OEWN / Taboo Wordnet source notice-chain refinement (2026-12-14)

The Boku-pinned OEWN README cites Taboo Wordnet as incorporated material, and OEWN's 2022 release notes identify new links and terms from it. The Taboo Wordnet first-release repository's XML metadata explicitly declares CC BY 4.0; the generator writes the same licence URL. The absence of a root LICENSE file is therefore not an absence of a resource-level licence declaration. The Taboo Wordnet paper traces its Japanese source material to J-Lex and says researchers offered material they could not release themselves for incorporation. The precise authority/scope of the CC BY 4.0 declaration for all J-Lex inputs and the Taboo-derived material in Boku's English-only OEWN snapshot remain to be confirmed. Added LIC-13 and updated the notice file. No rights state changed. See `docs/OEWN_TABOO_WORDNET_UPSTREAM_NOTICE_REVIEW_2026-12-14.md`.


## MorphoSeg candidate-generator provenance correction (2026-12-14)

The earlier assumption that the later `morph_parser` code documents the v7 build is superseded. The v7 dataset commit is dated 2026-03-16. The preparation and source-assets scripts first appear in the public code repository on 2026-03-23. In the inspected tree, `build_training_data.py` and `publish_source_assets.py` require an externally supplied `morph_candidates.json`; the publisher converts and hashes the supplied inputs but does not generate them. `candidate_inventory.py` is analysis-only, and `audit_wiktionary.py` compares existing candidate data with wiki_morph. No candidate generator or build manifest tying the source-assets raw hash to v7 was found. The README still points to older `src/data_prep.py` scripts absent from the inspected tree.

Therefore the later pipeline is evidence of a later consumer of the candidate asset, not proof of the v7 dataset's exact build lineage. The original candidate generator and its source permissions remain unknown. LIC-09 was strengthened accordingly; no rights status changed. See `docs/MORPHOSEG_SOURCE_METADATA_AND_PROVENANCE_RECONCILIATION_2026-12-14.md`.


## Open English WordNet 2026 release comparison (2026-12-14)

The Boku source manifest pins the exact OEWN 2025 core archive (73/73 files) with 107,519 synsets. The upstream repository README records a 2026 edition released 2026-12-11, one day before the Boku private dataset snapshot date. The upstream 2026 core reports 136,018 words, 107,535 synsets and 348,517 relations; the 2025 core reports 135,969 words, 107,519 synsets and 355,064 relations. This is +49 words, +16 synsets and -6,547 relations in 2026. The 2026+ edition reports 161,925 words, 120,579 synsets and 412,661 relations; 2025+ reports 161,875, 120,564 and 419,226 respectively. Boku currently uses the core edition, not Plus.

GitHub compare between the exact 2025 source commit dc343f2683279ecbb13fab4e2fd778d7b162d287 and current 2026 main commit 31eff7383c1e4e23e795047ee6ffa5299cc21155 shows 319 commits, 146 changed files (81 modified, 61 added, 5 removed). The 2026 release reorganizes source YAML, splits adverb lexicographer files, adds proper-name files for the Plus edition, and updates the export tooling. The release process uses WN-LMF 1.5; core excludes proper names, while Plus includes a selected name set. The 2026 WNDB_License.txt changes the OEWN copyright notice to 2026; the underlying Princeton WordNet 3.1 Copyright 2011 notice remains. The current Boku THIRD_PARTY_NOTICES contains the correct 2025 OEWN 2023 notice; do not replace it unless the 2026 edition is adopted.

The Boku 2025 inventory reports 128,009 entries and 107,519 synsets, whereas the upstream 2025 README reports 135,969 words and 107,519 synsets. Since the exact archive hash and synset count match, this is currently a metric-definition discrepancy, not evidence of missing files. Added LEX-13 to compare the 2026 core archive, schema and graph impact. No source files were replaced and no production changes were made.

## MorphoSeg source-assets publication chronology (2026-12-14)

The Hugging Face source-assets dataset's first commit is 2026-03-20 13:24 UTC, and its manifest says the files were generated at 13:30 UTC. The public `browndw/morph_parser` repository's initial commit is 2026-03-20 14:16 UTC and contains only `.gitignore` and `LICENSE`. The public preparation and source-assets publisher scripts first appear on 2026-03-23. Therefore the public source repository does not show how the source-assets files were generated or where `morph_candidates.json` came from at publication time. A private/local generator may have existed, but no evidence was located. This reinforces the unresolved candidate source and rights chain under LIC-09. No rights status changed.

## MorphyNet / CogNet licence dependency (2026-12-14)

The MorphyNet paper confirms CogNet-based derivation enrichment and reports a 3% increase for English. CogNet v2's 2021 README declares CC BY-NC-SA 4.0; MorphyNet's 2021 README declares CC BY-SA 3.0. The exact CogNet snapshot is not pinned by MorphyNet. The published six-column English TSV has no row-level source field, so enriched derivations cannot be directly isolated. The legal effect of inferential use and database rights is unresolved. This potentially affects UniMorph's near-copy/reformat of MorphyNet derivations and dependent Fixie segmentation material. Added report `docs/MORPHYNET_COGNET_NONCOMMERCIAL_SHAREALIKE_DEPENDENCY_REVIEW_2026-12-14.md` and open action LIC-14. No rights status upgraded.


## CogNet UKC source chain: official 2023 English release evidence (2026-12-14)

The official DataScientia LiveLanguage catalogue lists English UKC Lexicon v1.0 (created/updated 2023-04-17) under CC BY-NC-SA 4.0, with 134,487 words, 110,485 synsets, 142,462 senses, 70,631 sense relations and 88,146 synset relations. Its provenance names Wiktionary 2022.01, CogNet 2.1, KinDiv 1.0, UniMet 1.0, MorphyNet 2.0 and Princeton WordNet 2.1. The UKC About page acknowledges a broad set of wordnets, Wiktionary, CogNet, MorphyNet and Princeton WordNet. This is later 2023 provenance, not the exact 2021 UKC snapshot used by CogNet v2; do not project the later CogNet 2.1/MorphyNet 2.0 inputs backwards. It confirms the later English UKC resource is NC-SA and has a mixed source chain, strengthening the need to obtain the historical 2021 UKC/PanLex snapshots and licences. Updated CogNet upstream rights review and LIC-08. No rights state changed.

## MorphyNet extractor source availability gap (2026-12-14)

The MorphyNet paper's footnote 5 points to `kbatsuren/WiktConv` as the Wiktionary extractor. The public GitHub repository lookup currently returns not found and repository search returns no public result. The MorphyNet data repository at the reviewed English commit contains only its README and language data files, not the extractor code. This is an access/provenance gap, not proof that the source never existed. Recovering the exact WiktConv code and historical Wiktionary dump/revision is necessary to reconstruct a matching Wiktionary-only baseline and isolate CogNet-enriched rows. LIC-14 now explicitly requests this evidence.

## MorphyNet English version-count reconciliation (2026-12-14)

The paper's Table 3 reports 200,365 English derivation entries and its text reports a 3% CogNet-based English enrichment for that evaluated version. The public GitHub file at the 2021-08-05 commit has 186,279 rows; the 2021-08-25 coverage-upgrade commit has 225,131 rows, matching Boku's private snapshot count. The paper's 3% figure cannot be applied directly to the later 225,131-row file. The 38,852-row increase between the two GitHub files has no row-level provenance and cannot be attributed to CogNet. The exact affected subset remains unknown; do not estimate it from the 3% statistic.

## CogNet v2 upstream source-chain review (2026-12-14)

The CogNet v2 paper identifies UKC and PanLex as input lexical databases and states that about 500,000 additional words were retrieved from PanLex. It also uses Etymological WordNet and Wiktionary as direct etymological evidence. PanLex's official database licence is CC BY-NC-SA 4.0 and commercial use requires written permission. UKC is built from human-curated wordnets and Wiktionary-derived wordnets; the current UKC acknowledgement page lists many component resources. CogNet output evidence labels do not identify per-record source resources. Exact historical UKC/PanLex snapshots and source-to-record mapping remain unknown. Added `docs/COGNET_V2_UPSTREAM_SOURCE_RIGHTS_REVIEW_2026-12-14.md` and open action LIC-15.

## UKC 2023 licence/provenance cross-check (2026-12-14)

The LiveLanguage catalogue's English UKC Lexicon record created/updated 2023-04-17 declares CC BY-NC-SA and lists Wiktionary 2022.01, CogNet 2.1, MorphyNet 2.0, Princeton WordNet 2.1, KinDiv and UniMet as provenance. The UKC homepage says fine-grained provenance for words, concepts and relations began in October 2023. This later release is not the historical UKC snapshot used by CogNet v2 and must not be used as a proxy. The 2021 UKC source version, licence and source mapping remain unknown under LIC-15.

## CogNet v2 PanLex count discrepancy (2026-12-14)

The CogNet v2 paper gives about 500,000 additional PanLex words in Section 5 but about 800,000 in Section 10, without explaining the difference. This may reflect different processing stages or an editorial inconsistency; the exact PanLex contribution cannot be stated from the paper alone. Updated LIC-15, the CogNet v2 rights report and the root notices to preserve this discrepancy.

## PanLex licence-layer reconciliation (2026-12-14)

PanLex's current database-level page says CC BY-NC-SA 4.0 and requires written permission for commercial use. The 2014 paper says snapshots were offered under CC0 1.0 but warns source-level rights may limit reuse; current assimilation principles also describe CC0 for assimilated facts; the source registry records per-source permissions. These may be distinct layers. The exact CogNet v2 PanLex snapshot/source IDs are not pinned, so LIC-15 must resolve the applicable terms rather than assuming one licence for all facts.


## CogNet v2 Etymological WordNet/Wiktionary evidence granularity (2026-12-14)

The CogNet paper's Sections 6 and 10 were checked directly. It attributes 94,832 cross-lingual etymological relations to Etymological WordNet, which it says was mined from the 2013 English Wiktionary version. CogNet separately adds Wiktionary etymological entries and describes expanding the evidence pool from about 95,000 EWN relations to about 673,000 total relations. Its output tuple's evidence field distinguishes direct etymological, direct with transitivity and indirect evidence, but does not identify EWN versus the additional Wiktionary source, source page revisions, UKC components or PanLex source IDs. The paper reports 29.3% direct-only pairs and 50.1% transitive closure, which are aggregate proportions only. Therefore no row-level rights partition can be reconstructed from the published output schema. EWN and the additional Wiktionary route share source lineage and must not be counted as independent corroboration. The EWN 2013 archive is commonly labelled CC BY-SA 3.0 by secondary records, but the archive's own licence/readme was not directly verified; keep that attribution provisional. Updated the CogNet v2 rights report, LIC-15 and feature-source map. No rights status changed.


## CogNet historical Wiktionary licence-version timeline (2026-12-14)

Checked official Wikimedia/Creative Commons transition materials. Wikimedia projects moved new edits from CC BY-SA 3.0 to CC BY-SA 4.0 effective 2023-06-29; older revisions remain available under 3.0, while new edits after the transition use 4.0. CogNet v2's paper is from 2021 and identifies EWN mined from the 2013 English Wiktionary version. Thus CC BY-SA 3.0 is the stronger baseline for those historical source revisions; the current Wiktionary policy page's 4.0 text must not be applied retroactively. Exact Wiktionary dump/page revisions and external per-entry notices remain unknown. CC BY-SA 3.0 permits a later version with the same licence elements, but CC BY-NC-SA 4.0 adds a NonCommercial element; whether CogNet's use is adaptation, collection, database extraction or independent inference remains for qualified review. Added this timeline to the CogNet report, compatibility review and LIC-15. No manifest rights state changed.


## Etymological Wordnet 2013 archive licence corroboration (2026-12-14)

Two separate GitHub repositories reproduce the Etymological Wordnet 2013-02-08 archive README and its CC BY-SA 3.0 declaration: Seed-resources commit e5aec4b3103e492a5e377c772928cc4d445d3545 (LICENSES.md blob 55f4d86ed2a0dbef040f3a69eab88a7be07b1b41) and nikita-moor/etymological-dictionary signed commit f514f6e5a3b3fc4117d8d7b609ca68aa4e1b998f (readme.md blob 15c7997f971db93dd3015f50ade931adcc73fcf6). Both identify Gerard de Melo, English Wiktionary contributors, the 2013-02-08 archive and CC-BY-SA 3.0; the first reproduces the credits and full licence text. The Archive.org archive and metadata endpoints could not be directly inspected, so retain this as corroborated secondary evidence only. It does not prove the exact CogNet build used this archive or resolve the rights in manual additions. Updated the CogNet report and LIC-15 narrative; no rights state changed.

## Private relation-review queue execution and exact integrity verification (2026-12-14)

Downloaded the unexpired boku-derivation-relation-audit artifact from workflow run 49040927886 (artifact ZIP SHA-256 4b45b16a93f7233d13ca8376fd3bb80d770bbcd7ed24c462ffca31ef30b94dec; source snapshot revision 7251b0194967b607fb8126efce2d09b7c068e7ca). Reproduced the latest committed flattening and batching rules locally, including the correction that ignores optional source entries with empty locator/hash arrays. Flattened 4,606 pair-level review items into 11,378 unique source-row records: 4,512 MorphyNet, 4,507 UniMorph derivation and 2,359 Fixie. This yielded 2,242 multi-source pair items, three source files, seven reason buckets and eight dataset/file/reason groups.

Prepared 233 homogeneous batches with a maximum of 50 records; 225 batches contain 50 records. An independent strict integrity pass checked the exact batch inventory, privacy flags, manifest and descriptor schemas, batch IDs/offsets, canonical ordering, homogeneity, unique source identities, and exact comparison with the original private queue. Result: verified=true, 11,378 records, exact source_queue_match=true. The private queue and batches were stored outside the repository, and only aggregate metrics were recorded here. No raw lexical forms, definitions or source payloads were read or exported. No human decisions were made; every item remains needs_review.

## CogNet v2 source-provenance compression follow-up (2026-12-14)

Reviewed the 2021 CogNet v2 paper, UKC project information, PanLex source-registration documentation and PanLex's published system paper. CogNet v2 uses UKC and PanLex; UKC includes wordnets and Wiktionaries converted into wordnets, while about 500,000 PanLex words are added and aligned to UKC concepts. PanLex records source-specific permission categories and rights text, with historical source classes heterogeneous (copyright, CC, public domain, request, PanLex-specific permission and unknown). CogNet's distributed TSV schema preserves only meaning ID, word/language pairs and a coarse evidence class, not PanLex source IDs, UKC component source IDs or underlying Wiktionary/EWN revision identifiers. The UKC website reports that fine-grained provenance for words/concepts/relations was added in October 2023, but this does not prove such lineage survives in the 2021 CogNet v2 output. Updated the CogNet rights report, LIC-07/LIC-15 action narrative and distribution brief. Exact build and row-level source mapping remain required; no rights state changed.

## PanLex CC0 and underlying-source rights distinction (2026-12-14)

Added a separate analysis of PanLex's official assimilation, acquisition and resource-archive policies. PanLex says its standardized database facts are released under CC0 and source ownership/licence/use-rights metadata are retained. It also acknowledges uncertainty in its fair-use rationale and states that the restricted resource archive contains many copyright-protected original source copies that cannot be redistributed publicly. Thus the CC0 database output, source-specific rights records and original source files are distinct layers. CogNet's published TSV does not preserve the PanLex source IDs needed to reconstruct this lineage per output pair. Updated CogNet report, LIC-07/LIC-15 action register and HD-01 decision register. No rights state changed.
## CogNet/MorphyNet source dependency evidence update (2026-12-14)

Direct review of the MorphyNet paper confirms that CogNet is used as the cognate database for derivation enrichment. The paper's method infers a derivation in one language from a derivation attested in another language using cognate links, and reports a 25.6% overall derivation increase and a 3% English increase. The CogNet author repository README expressly declares CC BY-NC-SA 4.0. Its v2.0 archive was added on 2021-03-21 (commit 819c3aeb373ec66621a7ea6b74ff082a91d8b03a), a strong but unconfirmed candidate for the MorphyNet build. MorphyNet's repository README declares CC BY-SA 3.0, but its released TSV has no per-row marker for CogNet-inferred entries.

Updated the CogNet rights report, action register, decision register and distribution brief. LIC-07 now has a paper-confirmed CogNet dependency with exact build/version and row-level lineage still unresolved; LIC-15 remains open for upstream UKC/PanLex provenance. Qualified review is required to assess the CC BY-NC-SA 4.0 / CC BY-SA 3.0 relationship and downstream partition impact. No rights status changed and no production data was modified.

## MorphyNet release reproducibility follow-up (2026-12-14)

Inspected the public kbatsuren/MorphyNet repository tree and complete available commit history (100 commits returned). The repository is a data/README distribution: no enrichment implementation, CogNet dependency pin, build manifest or row-level source lineage is present in the current tree. English derivations were first committed on 2021-08-05 (b4293fb68c540644e3963f03a9f122d00bd00012) and coverage-upgraded on 2021-08-25 (f6cecb96a8bda785542f1c620462f0f4ca45ba86). The released TSV does not distinguish Wiktionary-extracted rows from CogNet-inferred rows.

The MorphyNet paper's derivation-enrichment method uses CogNet cognate links to infer a derivational relation in one language from an attested relation in another when source words, derived words and affixes are cognate. This is inferential transfer, not evidence that every row is a direct CogNet copy. The reported English 3% increase cannot be isolated in the public TSV. The March 2021 CogNet v2.0 archive remains a chronology-compatible candidate only, not a verified dependency pin. Requested next evidence is the authors' exact CogNet archive/version, enrichment code/build record, and row-level or reproducible source/enriched partition. No source data or production vocabulary changed; LIC-07 remains open.


## MorphyNet original extractor citation follow-up (2026-12-14)

A targeted read of the 2021 SIGMORPHON paper identified the exact paper-cited Wiktionary extractor repository: `https://github.com/kbatsuren/WiktConv` (Section 4, footnote 5). The paper distinguishes four pipeline stages: Wiktionary filtering, extraction, derivation/inflection enrichment, and resource generation. It describes the CogNet-based derivation inference rule and the chained-inflection enrichment rule. The WiktConv citation is specifically described as the Wiktionary extractor source, so it is not sufficient evidence that the CogNet enrichment code or complete build pipeline is included there.

The WiktConv URL returned 404 / Not Found through GitHub's public repository and contents endpoints on 2026-12-14. Cause is unknown: deleted, renamed, private, or temporary unavailability cannot be distinguished from this check. No historical source snapshot was recovered. The paper's algorithm description is useful methodological evidence but does not replace source code, pinned CogNet input, build configuration, or row-level lineage. LIC-07 remains open. No source data, production vocabulary, licence state, or deployment was changed.


## MorphyNet paper source-code scope and count reconciliation lead (2026-12-14)

Read the full MorphyNet paper around Section 3, Section 4, Figure 1, and footnotes 4–5. It explicitly states that the released resource includes the source code of the Wiktionary extractor and cites `kbatsuren/WiktConv`; it separately cites `kbatsuren/CogNet` for the cognate database. The paper's pipeline separates filtering, extraction, derivation/inflection enrichment, and resource generation. The MorphyNet data repository's lack of scripts must therefore not be generalized into a claim that the authors never published an extractor. The paper-cited WiktConv URL currently returns 404 through GitHub public endpoints, and the repository search found no current public replacement. Whether WiktConv also included the enrichment implementation remains unknown.

The paper's Table 3 gives 200,365 English derivational entries in the 2021 paper snapshot; the current Boku-inspected English MorphyNet file has 225,131 data rows. These are not yet comparable release snapshots. The paper reports English derivation enrichment of 3%, but does not mark enriched rows in the published TSV inspected by Boku. Follow-up: investigate file history and release snapshots to establish when the 200,365 to 225,131 difference arose, while avoiding assumptions about row semantics or enrichment provenance. No source data or production vocabulary changed; LIC-07 and LIC-15 remain open.


## MorphyNet current README count confirmation (2026-12-14)

Current public kbatsuren/MorphyNet README reports 225,131 English derivational entries, matching the Boku-inspected English file's 225,131 data rows. The 2021 paper's Table 3 reports 200,365 English derivational entries. This confirms that the larger count is present in a later upstream dataset state, rather than being solely a Boku-local inventory difference. The exact release/commit where the count changed and the record-level delta are not yet established. Do not attribute the 24,766 difference to CogNet enrichment: the paper's 3% English enrichment statistic refers to its paper-era snapshot and no row-level enriched partition has been recovered. Next work: trace the English derivation file history across subsequent updates and compare count-changing revisions without exposing private lexical payloads. No production data changed; LIC-07 remains open.


## WiktConv public issue confirms repository deletion and private code offer (2026-12-14)

Inspected MorphyNet GitHub issue #8, “WiktConv deleted”. A user opened it on 2024-09-20, stating the source-code repository had been deleted and asking whether it remained available. The issue was closed by owner Khuyagbaatar Batsuren on 2024-09-30. The owner's comment says some of the code can be shared privately by email. This establishes maintainer-confirmed public unavailability by September 2024 and a historical offer of private code sharing. It does not explain the deletion, establish the present availability of the offer, define which code is available, or establish redistribution rights. No email/contact was sent.

Follow-up is to prepare a permission-gated request for WiktConv source/version, CogNet derivation-enrichment implementation, full build/dependency configuration, exact CogNet input snapshot, row-level enrichment partition, and written licence/redistribution conditions. No contact without explicit user authorization. LIC-07 and LIC-15 remain open. No production data changed.


## WiktConv public recovery search (2026-12-14)

Rechecked the maintainer's MorphyNet issue #8 directly through GitHub's issue and comment endpoints. The issue was opened 2024-09-20 with the report that the source repository had been deleted; it was closed by the repository owner on 2024-09-30. The maintainer comment offers to share some code privately by email, without defining the files or redistribution terms. A current GitHub repository search for WiktConv returned no public replacement, the original repository endpoint remains 404, and the MorphyNet repository's public releases endpoint is empty. No public fork, archive, or replacement was recovered in this pass. This does not rule out unindexed forks, web archives, private/local copies, or a future author-provided copy.

No contact was made. The historical private-sharing offer is not permission to request, publish, or redistribute source code. The next evidence request, if authorized by the project owner, must separately cover the extractor source/version, CogNet derivation and inflection enrichment code, full build scripts and dependency pins, exact CogNet input archive/hash, English source-only/enriched row partition, and licence/redistribution conditions. LIC-07 and LIC-15 remain open. No source data, production vocabulary, deployment, or licence status changed.


## MorphyNet English derivation historical TSV diff (2026-12-14)

Retrieved the Git blobs for the English derivation file at the initial commit b4293fb68c540644e3963f03a9f122d00bd00012 (2021-08-05) and coverage-upgrade commit f6cecb96a8bda785542f1c620462f0f4ca45ba86 (2021-08-25). Compared complete TSV lines as exact strings, reporting only aggregate counts and not exposing lexical row payloads.

Initial snapshot: 186,279 rows, 186,089 unique complete lines, 190 duplicate rows. Coverage-upgrade snapshot: 225,131 rows, all unique complete lines. Exact set comparison: 50,286 additions, 11,244 removals, 174,982 retained exact rows, net increase 38,852. The 2021 paper's Table 3 count of 200,365 does not match either repository commit snapshot; current README's 225,131 count matches the later commit.

This is the first precise, reproducible change inventory across the two public English file snapshots. It does not explain the cause or linguistic validity of changed rows. In particular, it does not distinguish new Wiktionary extraction, CogNet-based inference, corrections, deduplication, or other transformations. No delta was assigned to CogNet enrichment. Follow-up: request build scripts, exact Wiktionary and CogNet snapshots, deduplication/correction rules, and row-level provenance sufficient to reproduce the change. LIC-07 remains open. No source data or production vocabulary changed.


## English TSV revision delta: prefix/suffix breakdown (2026-12-14)

The exact-line additions/removals were further grouped by the released TSV's own final type column, using unique complete rows only. Of 50,286 added rows, 35,893 are labelled suffix and 14,393 prefix. Of 11,244 removed rows, 7,099 are labelled suffix and 4,145 prefix. These are descriptive counts of the file's existing type field only. They do not explain why a row changed, validate its morphology, or identify CogNet-derived entries. No lexical payload was included in the report. LIC-07 remains open; do not attribute these changes to any upstream source or enrichment stage without reproducible provenance.


## 2026-12-18 — Dictionary PDF audit and entry-structure probe

- Inventoried six PDF paths in the private Hugging Face mirror; SHA-256 confirmed five unique PDFs, with the Easy Read PDF duplicated.
- Completed metadata, text-layer, and OCR feasibility probes. The aggregate reports are stored as GitHub Actions artifacts; no dictionary definitions or OCR text were retained.
- Identified the three Webster books and the 2019 Easy Read Wales Definitions Dictionary using public bibliographic records. The 926-page Large Dictionary remains unidentified.
- Added `docs/DICTIONARY_PDF_SOURCE_REVIEW_2026-12-18.md` with bibliographic findings, public-domain evidence where located, limitations, and source-specific research priorities.
- Added `research/datasets/probe_dictionary_entry_structure.py` to test entry-line, bold-headword, POS-label, numbered-sense, and etymology signals across a deterministic, stratified sample of 500 Boku headwords. It emits no source definitions.
- The new probe is wired into `.github/workflows/dataset-inventory.yml`. Its first run is in progress; see https://github.com/Bukoooooo/Boku/actions/runs/50304148661.
- Current data-model observation: the existing `vocabulary.json` contains 10,927 unique spellings in a four-field, one-definition-per-row format. `light` currently has one legacy record. This is insufficient to represent multiple POS groups and distinct senses without a separate sense-level structure; the new schema work remains pending.
- Research-only. No vocabulary records were imported and no live/main-branch website changes were made.


## 2026-12-18 — Light fixture provenance and current OEWN version check

- Inspected merged PR #219 and its exact fixture. It contains 15 provisional paraphrases: 5 noun, 3 verb, 6 adjective, and 1 adverb. All 15 OEWN source records currently have `sourceSynsetId: null`; the PR explicitly leaves exact synset alignment pending. Treat these as UI test content, not verified OEWN sense records.
- The official OEWN repository now lists a 2026 Edition released 11 December 2026, in addition to the pinned 2025 edition. The live `light` lemma page is current and must not be mistaken for the pinned 2025 source.
- Exploratory count on the current live page: 14 noun, 7 verb, 25 adjective (including satellites), and 1 adverb sense entry (47 total). This is not yet the verified 2025 count.
- Added `research/datasets/LIGHT_OEWN_VERSION_AUDIT_2026-12-18.md` with the provisional fixture assessment, current live sense categories, and exact next extraction steps.
- Next: extract exact Light synsets from the pinned OEWN 2025 JSON archive in the private mirror, then separately compare the 2026 entry and Webster entries. No production changes or imports.


## 2026-12-18 — Exact Light extraction from pinned OEWN 2025 completed

- Ran the isolated Light extraction workflow successfully: https://github.com/Bukoooooo/Boku/actions/runs/50304689552.
- Downloaded all 73 JSON files from the byte-verified private OEWN 2025 mirror revision `7251b0194967b607fb8126efce2d09b7c068e7ca`.
- Extracted the exact `light` lemma entry and resolved every linked synset: 47 senses total, 14 noun, 7 verb, 25 adjective (including satellite adjectives), 1 adverb. No unresolved synset references and no senses without glosses.
- Compared the source senses with merged PR #219's 15 provisional test paraphrases. Nine fixture items map directly; five combine/blur multiple source senses; one verb item ("become bright or begin to shine") has no matching OEWN 2025 `light` verb sense. Expanded combined groups cover 21 source senses; 26 source senses are not represented in the fixture.
- Added `research/datasets/LIGHT_OEWN_2025_SENSE_CROSSWALK.md` with exact sense IDs, synset IDs, POS, crosswalk statuses, and editorial cautions. The source-attributed JSON packet is available as workflow artifact `boku-light-oewn-2025-senses`.
- This confirms that the 15-item PR #219 fixture is a UI prototype, not a complete or fully source-aligned Light entry. Do not represent all 15 as exact OEWN senses.
- Next: compare Light against the Webster entries and finish the 500-headword dictionary structure/coverage probe. No production import or live-site changes.


## 2026-12-18 — Sense-level vocabulary schema proposal

- Added `research/datasets/SENSE_LEVEL_VOCABULARY_SCHEMA_PROPOSAL_2026-12-18.md`.
- The proposal separates word records, sense records, source assertions, and source-to-Boku mappings. It preserves one WordCard per spelling, multiple POS groups, distinct senses, legacy data, source IDs, licensing, and human-review states.
- It distinguishes direct, partial, combined, unsupported, and unresolved source alignments, using the Light fixture audit as the worked example.
- Primary meaning selection is explicitly separated from POS ordering and display ordering; source order alone is not treated as frequency evidence.
- Research-only proposal; no schema migration, production file changes, or website edits were made.


## 2026-12-18 — OEWN 2025/2026 Light delta completed

- Ran https://github.com/Bukoooooo/Boku/actions/runs/50306611489 successfully.
- Extracted the exact Light entry from the byte-verified 2025 private mirror and the official 2026 archive, verifying the latter against its recorded SHA-256.
- Both editions contain the same 47 Light senses: 14 noun, 7 verb, 25 adjective/satellite, 1 adverb.
- Exact comparison found 47 shared sense keys, no new or removed keys, and no changes to synset links, POS, glosses, examples, or synset member lists.
- Added `research/datasets/LIGHT_OEWN_2025_2026_DELTA.md`.
- Decision: keep the pinned OEWN 2025 Light source as the stable baseline; no Light-specific reason to upgrade the source version. This does not imply the two releases are identical for other words or relations.


## 2026-12-18 — Webster Light entry evidence identified

- OCR-assisted locator workflow found the Light entry in the three Webster PDFs. The relevant page-level extracts are from Complete 1886 PDF pp. 850–851 (p. 852 checked as following context), International 1907 PDF pp. 957–958 (printed pp. 851–852), and Reliable 1911 PDF p. 286 (printed p. 266).
- Added `research/datasets/LIGHT_WEBSTER_CANDIDATE_SENSES_2026-12-18.md` with candidate noun, adjective, verb, and adverb sense clusters and their OEWN overlap.
- Important correction: PR #219 verb v-03 ("become bright or begin to shine") has no OEWN 2025/2026 `light` verb synset, but Webster's Reliable 1911 explicitly supports an intransitive `light` meaning "become light or bright" (PDF p. 286 / printed p. 266). Keep this as a separately sourced candidate, not as an OEWN mapping.
- The 1907 International entry also explicitly records `Light` as an adverb, including a low-cost/cheaply use; this may be an additional sense beyond OEWN's travelling-with-few-burdens sense.
- Updated the OEWN crosswalk to distinguish "unsupported by OEWN" from "unsupported by all sources."
- Page-level extraction is complete; full dictionary sense segmentation and source-to-source alignment remain pending. No production import or website changes.


## 2026-12-18 — Modern learner-dictionary cross-check for Light

- Compared the candidate Light inventory against Oxford Advanced Learner's Dictionary and Cambridge English Dictionary entries.
- Current learner sources strongly corroborate the core noun, verb, adjective, and travel-light adverb senses. They also distinguish useful adjective contexts such as light meals, light sleepers, light eaters, light exercise, light scents, and mild/low-severity uses.
- The 1907 Webster adverb meaning "cheaply" was not found in the modern learner entries inspected; treat it as historical/rare pending further evidence.
- The "become bright" simple intransitive verb has historical Webster/Merriam-Webster support, but current learner sources chiefly show the brightening use under the phrasal verb `light up`. Keep it secondary and label appropriately.
- Added `research/datasets/LIGHT_MODERN_USAGE_CROSSCHECK_2026-12-18.md` with the prototype cross-check and editorial priority recommendations.
- Definitions/examples from copyrighted modern learner sources were not copied. No production import or website changes.


## 2026-12-18 — 500-headword entry-structure probe completed

- Dedicated workflow succeeded: https://github.com/Bukoooooo/Boku/actions/runs/50305743472.
- Used a deterministic sample of 501 existing Boku headwords from the pinned PDF revision `c45d802690ddd62a83dcc2abe3a25fe7432d18cd`.
- Webster Complete: 1,929/1,938 pages with extractable layout text; 423/501 sample words had at least one line-start candidate; 376 had nearby POS-label signals; 382 had numbered-sense signals; 230 had etymology-label signals.
- Webster International: 1,066/1,070 pages with extractable layout text; 393/501 sample words had line-start candidates; 356 had POS-label signals; 361 had numbered-sense signals; 204 had etymology-label signals.
- No bold-font lines were detected in either PDF. The line-start candidate counts are not verified headword coverage because ordinary definition lines can also start with a sampled word.
- Added `research/datasets/DICTIONARY_500_HEADWORD_STRUCTURE_PROBE_2026-12-18.md` with the metrics, caveats, and a recommended 50-headword manual precision validation.
- Next: validate a stratified subset of candidate entries and improve column/entry-boundary detection before bulk extraction. No production import or website changes.


## 2026-12-18 — Cross-source Light alignment documented

- Added `research/datasets/LIGHT_CROSS_SOURCE_ALIGNMENT_2026-12-18.md`.
- Mapped the Webster noun, adjective, verb, and adverb candidate clusters against the 47 OEWN 2025 sense IDs and the modern learner-source cross-check.
- Identified Webster-only candidate senses (e.g. day/dawn, vision, window aperture/pane, life/existence, prosperity/joy, and cheaply as an adverb) and marked them for usage review rather than automatic import.
- Confirmed that Webster Reliable's "become light or bright" verb is separately sourced and must not be assigned a fabricated OEWN synset.
- No production import or website changes.


## 2026-12-18 — Easy Read Definition Dictionary reviewed

- Confirmed the 94-page July 2019 document is an Easy Read glossary for difficult terms used in accessible information, not a general English dictionary.
- The L section (printed pp. 48–50) has no `light` headword. It does not add Light senses to Boku.
- It may inform general accessible-writing principles (short sentences, everyday language, one idea at a time), but its wording must not be copied.
- Easy Read Wales terms restrict content to personal, non-commercial use and prohibit changing or reproducing its text/resources without permission. No open reuse licence was identified.
- Added `research/datasets/EASY_READ_DICTIONARY_SOURCE_REVIEW_2026-12-18.md`. No content imported.


## 2026-12-18 — Large Dictionary identified

- OCR front-matter audit completed successfully: https://github.com/Bukoooooo/Boku/actions/runs/50308198386.
- The file named `largedictionary.pdf` is the first-edition *Oxford Collocations Dictionary for Students of English* (Oxford University Press, 2002), not a generic public-domain English dictionary.
- Evidence includes the 2002 editorial team (Jonathan Crowther, Sheila Dignen, Diana Lea), the 100-million-word British National Corpus methodology, and Oxford University Press copyright notice. Bibliographic records confirm the 2002 first edition; the 2009 second edition has different editors.
- It contains collocations, grammar patterns, usage labels, examples, and some definitions for polysemous headwords. This could inform a future collocations module, but it is not an open dataset.
- No open reuse licence found. Do not import definitions, collocations, examples, or study-page text without written permission from Oxford University Press.
- Added `research/datasets/LARGE_DICTIONARY_SOURCE_REVIEW_2026-12-18.md`. No content imported.


## 2026-12-18 — Consolidated uploaded PDF collection review

- Reconciled the extraction probe's SHA-256 hashes: 6 PDF paths represent 5 unique files; the Easy Read PDF is duplicated exactly.
- Corrected the Easy Read text-layer count to 2 meaningful text pages out of 94 (92 image-only), based on the stricter PyMuPDF probe. Its OCR sample is strong, but the L section contains no Light headword.
- The file called `largedictionary.pdf` is the first-edition *Oxford Collocations Dictionary for Students of English* (2002), not a generic English dictionary. It is an Oxford University Press copyrighted work with no open reuse licence identified; do not import its collocations, examples, or definitions.
- The three Webster dictionaries remain the strongest candidate sources for meaning enrichment. Exact file hashes, text-layer metrics, source identity, rights status, and next steps are consolidated in `research/datasets/DICTIONARY_PDF_COLLECTION_SUMMARY_2026-12-18.md`.
- Rights review for the Webster books is still jurisdiction-limited; Saudi/deployment-territory review remains open. No restricted-source content imported.


## 2026-12-18 — Historical WordNet tag-count evidence for Light

- Successfully matched the 47 OEWN 2025 Light sense keys against Princeton WordNet 3.0 `dict/index.sense` from the official WNdb archive.
- Result: 28 senses have positive semantic-concordance tag counts, 18 are present with zero tags, and one OEWN 2025 verb sense is absent from the WordNet 3.0 sense index.
- Highest historical counts: noun physical light/radiation 46, source of illumination 23, perspective 13; adjective low physical weight 14, pale colour 9; verb introduce light 12, begin to smoke/light up 10.
- The travel-light adverb has zero historical tags, but modern learner-dictionary evidence supports it.
- These are historical semantic-concordance counts; Princeton says the underlying tagged data were last updated in 2001 and warns against treating WordNet sense ordering as accurate current frequency. They are only one supporting signal.
- Added `research/datasets/LIGHT_WORDNET30_TAG_COUNT_EVIDENCE_2026-12-18.md` and linked the results from the Light crosswalk. No primary flags or production data changed.


## 2026-12-18 — 21-headword context validation rejects naive matching

- Completed the 21-word context packet workflow: https://github.com/Bukoooooo/Boku/actions/runs/50307781215.
- The first-ranked contexts were manually spot-checked. Most were false positives or could not be read reliably because the PDF text layer interleaves columns; common words generated many irrelevant candidates.
- The `light` example is decisive: the naive Complete 1886 matcher ranked PDF p. 592, while the actual entry is on pp. 850–852.
- Decision: do not use the current line-start matcher for bulk extraction. The 500-word counts remain structural indicators only, not verified headword coverage.
- Added `research/datasets/DICTIONARY_21_HEADWORD_CONTEXT_VALIDATION_2026-12-18.md` and updated the 500-word report.
- Next: implement column-aware extraction using PDF block coordinates, test on the known Light pages, then repeat the sample validation. No production import.


## 2026-12-18 — Webster Light column geometry identified

- Ran the block-coordinate layout probe successfully: https://github.com/Bukoooooo/Boku/actions/runs/50310077437.
- Complete 1886 and International 1907 have three main text columns with identifiable x-coordinate ranges. The Light noun/adjective/verb/adverb material can be located within those columns.
- The first clustering heuristic over-segmented page headers and indented fragments, but the main column positions are clear enough for a fixed-column or word-coordinate parser.
- Reliable 1911's block geometry collapses near the left margin and does not expose useful columns; use word-level coordinates or OCR layout analysis there.
- Added `research/datasets/WEBSTER_LIGHT_COLUMN_LAYOUT_FINDINGS_2026-12-18.md`.
- Next: implement and test column-aware extraction on the known Light pages before attempting broader dictionary parsing.


## 2026-12-18 — Light prototype primary-order recommendation

- Combined the stable 47-sense OEWN inventory, WordNet 3.0 historical tag counts, Webster candidates, modern learner-dictionary evidence, and the existing 15-item fixture.
- Recommended preserving Boku's current low-weight adjective as the default for continuity; it is also the highest-tagged adjective sense in the historical WordNet data.
- Suggested first senses within POS groups: noun physical light/radiation; adjective low weight; verb provide illumination; adverb travel light. Keep ignite close to the top as a modern core verb sense despite its lower historical tag count.
- Historical/specialist Webster-only senses should remain lower-priority and labelled. The 15-item fixture is a UI prototype, not a complete final entry.
- Added `research/datasets/LIGHT_PROTOTYPE_PRIMARY_ORDER_RECOMMENDATION_2026-12-18.md`. No display order or production default changed.


## 2026-12-18 — Sense schema frequency evidence refined

- Updated `research/datasets/SENSE_LEVEL_VOCABULARY_SCHEMA_PROPOSAL_2026-12-18.md` to separate sense-frequency evidence from headword-frequency evidence.
- Frequency evidence now preserves source, file/version, metric, count/unit, corpus date, zero/absent status, interpretation, limitations, and rights.
- Historical WordNet 3.0 tag counts are represented as a dated supporting signal, not a current frequency rank or automatic primary-sense rule.
- No production schema or website code changed.


## 2026-12-18 — Column-aware Light extraction succeeded

- Fixed-column extraction workflow completed: https://github.com/Bukoooooo/Boku/actions/runs/50310435870.
- Word-coordinate column bins separated the three main columns in Webster Complete 1886 and International 1907. The Light noun entry is visible in Complete PDF p. 850 (printed p. 772); adjective and verb material on PDF p. 851 (printed p. 773). International Light noun is on PDF p. 957 (printed p. 851), with adjective/adverb/verb material on p. 958 (printed p. 852).
- Complete 1886 provides 12 numbered noun senses, 17 numbered adjective senses, and multiple transitive/intransitive verb uses.
- International 1907 explicitly records `Light` as an adverb (lightly/cheaply) and has additional noun/adjective/verb distinctions.
- Reliable 1911 OCR (PSM 4/6, approximately 90% confidence) confirms the intransitive verb "become light or bright" and the settle/descend uses.
- Added `research/datasets/LIGHT_WEBSTER_DETAILED_ENTRY_MAP_2026-12-18.md` and corrected page references across the related reports.
- This is a Light-specific extraction success, not yet a general parser. No production import or website changes.


## 2026-12-18 — Preliminary Saudi rights review for Webster editions

- Reviewed Saudi Copyright Law Article 19 (life + 50 years for individual authors; 50 years from first publication for corporate/anonymous works) and Article 20's transitional rule.
- The 1886 Complete, 1907 International, and 1911 Reliable editions are all far beyond the ordinary 50-year publication-based term. Together with their US/source-country public-domain evidence, they appear likely outside the ordinary term in Saudi Arabia too.
- This remains a preliminary assessment, not final legal clearance. Confirm exact scans and any later editorial additions, and review other deployment territories before bulk republication.
- Added `research/datasets/WEBSTER_SAUDI_RIGHTS_PRELIMINARY_REVIEW_2026-12-18.md` and updated the collection summary. The 2002 Oxford Collocations and 2019 Easy Read works remain restricted.


## 2026-12-18 — PDF provenance schema strengthened

- Extended the sense schema proposal with exact PDF source location fields: file hash, PDF and printed page, column, block/line location, and page-image hash.
- Added extraction-quality fields for method, OCR engine/version, segmentation mode, confidence, layout profile, visual-page verification, and human verification.
- This addresses the observed risk of PDF text layers being interleaved or mismatched with page images. PDF candidates must not be promoted based on text-layer matches alone.
- No production schema or code changed.


## 2026-12-18 — Prioritised the 26 OEWN Light senses missing from the prototype

- Compared the 15-item fixture against all 47 OEWN 2025 Light senses; 26 source senses are not represented in the fixture.
- Classified the 26 into 9 high-priority current learner candidates, 10 medium-priority figurative/specialist candidates, and 7 low-priority historical/rare/sensitive candidates.
- High-priority examples include traffic-light signal, lighter/igniter, the phrasal verb `light up`, cheerful, light-headed, light sleeper, easily digested food, reduced-calorie food, and moderate consumption.
- Added `research/datasets/LIGHT_26_MISSING_SENSES_PRIORITY_REVIEW_2026-12-18.md` and linked it from the collection summary. These are future candidates, not additions to the current 15-item prototype.
