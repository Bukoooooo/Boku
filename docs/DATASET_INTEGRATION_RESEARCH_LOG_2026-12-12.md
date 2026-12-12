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
| Open English WordNet | 73 | 128,009 headword keys, 107,526 synset keys and 39 frame keys in this snapshot. Exact upstream release is not yet confirmed. | Sense-level definitions, POS, synonyms and semantic relations. |
| UniMorph English | 6 | eng: 652,477 rows; eng.args: 115,522; eng.derivations.tsv: 225,130; eng.segmentations: 649,593. These are different tables, not one interchangeable record set. | Inflection paradigms/features, derivation candidates and morphological segmentations. |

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
5. Open English WordNet's private snapshot has 107,526 synset keys, while the current upstream README lists 107,535 for the 2026 core edition. Record the snapshot as version-unconfirmed.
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
