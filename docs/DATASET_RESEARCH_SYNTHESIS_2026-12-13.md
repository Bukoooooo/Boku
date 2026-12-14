# Boku dataset integration research synthesis

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Private source snapshot: `Gwizdo/Boku-Datasets@7251b0194967b607fb8126efce2d09b7c068e7ca`  
Status: consolidated research synthesis; latest integrated graph and aggregate-only artifacts verified in run `49105409561`.

## Executive summary

The eight-source inventory, source-specific schema and coverage inspections, licensing research, source adapters, typed assertion contract, lineage-aware comparison logic and integrated normalization/reconciliation are complete. The newest duplicate-preserving Linguabase semantic preview and the post-CatVar-correction integrated graph rerun both passed with zero schema failures. The current aggregate graph and comparison artifacts were downloaded and inspected.

This work establishes a research-grade, provenance-preserving candidate and review system. It does **not** establish that every candidate is linguistically correct, legally redistributable, editorially suitable, or ready for Boku production. No candidate is automatically accepted. No raw private dataset payload has been committed to the public repository. The live site, production vocabulary and `main` have not been changed by this research work.

## 1. Eight-source inventory and recommended roles

The private inventory covers 190 indexed files across eight collections, approximately 5.63 GiB of known source payload. The exact private source revision is pinned in the manifest. The table below distinguishes each source's useful role from its release constraints.

| Source | Inventory and research findings | Recommended Boku role | Licence and current boundary |
|---|---|---|---|
| CatVar 2.1 | 7 files; main resource has 51,972 clusters, with 82,676 word occurrences and 82,675 unique words reported upstream; a separate prep-verb resource has 242 clusters. | Broad lexical-family and POS-changing family candidates only. Not a modern derivation gold standard. | OSL 1.1. Keep out of public export until a qualified rights reviewer determines how OSL applies to extracted cluster data and the intended distribution model. |
| Fixie English Morpheme Segmentation Lexicon | 4 files; 8,740 analysed words, 171 affix/class rows, 3,940 morpheme records, 18,280 known words without shipped analyses and 2,195 words whose analysis is withheld. | Surface segmentation, underlying morphemes, prefixes, English base/root segments, suffixes and affix glosses. | CC BY-SA 3.0. Derivational segmentation derives from MorphyNet; not independent derivation corroboration. Fixie roots are not a complete Latin/Greek etymological-root dictionary. |
| Etymology-DB | Upstream Parquet release: 4,222,599 rows, 30 observed relation labels and 2,265 subject-language labels. Boku-scope preview: 330,467 schema-valid assertions, 0 validation failures, 18,912 structural group nodes and 9,319 endpoint/ID review items. | Historical etymology, language-of-origin paths and etymological relationships, preserving multilingual endpoints and upstream relation labels. | CC BY-SA 3.0 for data; Apache 2.0 for code. Upstream says parsed relationships have not been individually validated. Preserve unresolved IDs and ambiguous labels; do not infer modern morphology. |
| Linguabase | 73 files, 13 related tables across core/full tiers and paired compressed TSV exports. Full-data family-tier audit: core 1,384,963 unique directed pairs; full 5,984,828; 1,384,925 shared, 38 core-only and 4,599,903 full-only. Target-anchor overlap: 159,644 shared of 159,647 core pairs. | Definitions, broad family candidates, sense labels, antonyms, ranked associations, topics, clues, category/group resources and vocabulary coverage, each kept as a distinct resource type. | CC0 1.0. Core remains preferred for initial family candidates; full is a broader optional expansion, not a quality-equivalent replacement. Data quality, duplicate rows, model-estimated ratings, content suitability and sense identity remain review concerns even though licence friction is low. |
| MorphoSeg English | Official v7 splits total 364,153 rows: train 291,315, validation 36,417, test 36,421. An additional 28,398-row `val` file is exactly identified as a historical upstream file but is not a currently configured split. | Alternative surface and original segmentations, segment roles and morpheme candidates. Preserve multiple valid analyses. | CC BY-SA 3.0. Keep the extra historical `val` file separate and excluded from canonical splits pending owner clarification of its role. |
| MorphyNet English | 225,131 derivational TSV data rows; six columns, no header in the source file. | Directed base-to-derived relationships with source and Boku POS, relation and affix information. | CC BY-SA 3.0. Main derivation source. UniMorph derivation reformat and Fixie derivational segmentation share this lineage. |
| Open English WordNet | 73 JSON files exactly hash-match the official 2025 edition; 128,009 lexical entry records and 107,519 synset records match exactly, with no missing, extra or changed records. | Sense-linked definitions, synsets, POS, synonyms and typed semantic relations. | CC BY 4.0. Preserve WordNet/Princeton attribution and change notices. This is semantic/sense evidence, not morphology. |
| UniMorph English | Six files: `eng` 652,477 rows; `eng.args` 115,523; derivations 225,130; segmentations 649,594. These are distinct resources, not interchangeable tables. | Inflection paradigms and feature bundles; separate segmentation resource; derivation reformat retained with shared MorphyNet lineage. | CC BY-SA 3.0. Do not merge inflections with derivations or count its derivation table as an independent confirmation of MorphyNet. |

## 2. Normalization and technical verification

### Completed source-specific work

- A versioned JSON Schema and source adapters distinguish derivation, inflection, segmentation, morpheme entries, definitions, etymology, semantic relations, sense labels, POS assertions and broad family candidates.
- Provenance includes source dataset/version, source file, stable row locator, source-record SHA-256, licence ID, attribution ID, lineage group and source-specific metadata.
- General Boku-scoped normalization passed with 771,594 schema-valid candidate assertions.
- Etymology-DB normalization passed with 330,467 schema-valid assertions and zero schema failures.
- The latest duplicate-preserving Linguabase semantic preview passed with 3,781,826 schema-valid assertions and zero schema failures: 3,122,884 candidate-status assertions and 658,942 insufficient-evidence assertions.
- Linguabase clue-bundle normalization passed with 60,097 schema-valid bundles and zero schema failures. All remain audience-review pending; no raw clue text was uploaded.
- Linguabase group-resource normalization passed with 465,485 schema-valid resources and zero schema failures or structural review-queue items. All remain audience-review pending; no raw group payload was uploaded.
- Morphoseg official split provenance and the separate historical `val` file identity were verified.
- Open English WordNet was verified against the official 2025 release at file and record level.
- Fixture tests cover assertion schema validation, graph identity, endpoint-hash comparison, relation-pair artifacts, export privacy policy and the duplicate-preserving Linguabase policies.
- Linguabase definition duplicate full-data audit passed in run `49058362825`: 1,364 duplicate-key groups were emitted in a locator/hash-only artifact and independently inspected; no word or definition text was exported. The audit separates 18 exact repeated-definition groups, 1,289 core multi-definition groups and 57 full-fallback multi-definition groups.

### Current integrated rerun

The superseding post-correction run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) passed fixture validation, all three source normalization steps, aggregate candidate graph construction, candidate endpoint-form comparison, relation-pair comparison and aggregate-only artifact upload. It is the canonical current checkpoint; earlier run 49076355475 remains historical. It produced 4,628,037 unique edges: 3,973,513 candidate-status and 654,524 review-status edges, with zero accepted or rejected edges. The aggregate artifact was inspected and contains no lexical forms or raw source payloads.

The earlier integrated graph run [49058667667](https://github.com/Bukoooooo/Boku/actions/runs/49058667667) is retained only as the pre-preservation baseline: 3,982,766 unique edges and 9,253 review-only edges. The updated run added 645,271 unique review edges while leaving candidate edges unchanged.

## 3. Cross-source findings and interpretation

### Derivation, inflection and segmentation

- MorphyNet and UniMorph derivations share 222,638 exact directed pairs with matching normalized POS/affix analyses in the audited snapshot. This is a reformat/shared-lineage match, not independent corroboration.
- Fixie is derived from MorphyNet for derivational segmentation. Its segmentation and affix annotations are useful, but should not be counted as another independent derivation source.
- UniMorph inflection feature bundles remain a separate relation type. A shared lemma/form pair is not sufficient to convert an inflection into a derivation.
- Fixie/MorphoSeg comparisons retain multiple analyses, role conflicts and ambiguous affix classes for review rather than selecting a winner by frequency.

### Endpoint-form and relation-pair overlap

The earlier comparison figures in this paragraph are superseded. In current run 49105409561, the general set contains 143,357 unique non-target English endpoint forms and Etymology-DB contains 155,998; overlap is 89,101 (88,520 single-token and 581 multiword). These are aggregate hash-derived coverage metrics, not published forms or approved dictionary headwords.

Strict typed relation-pair overlap with Etymology-DB was zero for every general source under a contract requiring relation label, direction, endpoint metadata, POS and available sense identifiers to match. Broader unordered endpoint-pair overlap is useful only as a review lead. It does not establish equivalent meaning or modern derivation, especially because Etymology-DB includes historical borrowing, cognate, compound and other etymological relations.

The general-source pair comparisons also show a large MorphyNet/UniMorph overlap due to shared lineage. Linguabase broad family edges and CatVar clusters must not be treated as guaranteed derivations. Open English WordNet relations remain sense-linked semantic relations.

The current figures are from run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561). Strict typed-pair overlap with each general source remains zero; broader ordered endpoint overlaps are 2,278 with Linguabase, 66 with MorphyNet, 3,141 with Open English WordNet and 121 with UniMorph. Treat these only as manual-review leads.

## 4. Review queues and content risks

The consolidated review index is in `docs/DATASET_REVIEW_QUEUE_INDEX_2026-12-13.md`; its queue counts overlap and must not be added together.

| Review area | Current known scale | Safe disposition |
|---|---:|---|
| General normalization | 2,758 | Preserve duplicate definitions and malformed segmentation rows with locators/hashes; no arbitrary definition selection or repair. |
| Etymology-DB | 9,319 | Keep unmatched endpoints, unresolved IDs and empty non-structural endpoints review-only. |
| Linguabase semantic tables | 32,264 | Preserve duplicate keys and unresolved non-empty sense joins as insufficient evidence; no arbitrary sense assignment. |
| Linguabase duplicate payloads | 27,185 | Preserve distinct source rows and payload conflicts; do not union lists, average ratings or collapse topic records. |
| Linguabase duplicate headwords | 13,009 | Narrower overlapping audit, not an additive queue. |
| Clue-bundle preview | 17,176 | Locator/hash-only review; all 60,097 bundles remain audience-review pending. |
| Earlier clue audit | 15,295 | Separate earlier audit scope, not additive to clue-bundle review. |
| Fixie/MorphoSeg role reconciliation | 1,786 | Preserve alternative segmentations, missing roles and role conflicts. |
| MorphyNet/UniMorph/Fixie relation audit | 4,606 | Preserve multi-analysis pairs, ambiguous classes and source conflicts. |

Additional scale/context:
- Linguabase semantic preview retained 658,942 insufficient-evidence assertions. It separated 4,214 mismatches against unambiguous sense inventories from 14,561 rows blocked by duplicate sense inventories.
- Linguabase clue preview found 60,097 core/full bundles. All require audience/content review, including copyright/quotation, age suitability, sensitive content and relevance checks.
- Linguabase group-resource preview found 465,485 schema-valid resources across topic groups, category groups, category-antonym groups and opposite-topic pairs. These are group resources, not lexical antonym or derivation edges.
- Etymology-DB reports 84,491 `has_prefix_with_root` rows in Boku scope. Keep this upstream label verbatim because its prefix/suffix interpretation is ambiguous.
- Etymology-DB's 9,319 review items include 7,077 related English endpoints without matching English subject records, 2,189 absent/inconsistent related-term IDs and 53 empty non-structural endpoints.
- UniMorph segmentation has two rows with missing fields; neither should be repaired automatically.

## 5. Licensing and distribution

The eight sources do not share a common licence. The main dataset licences are CC0 1.0 (Linguabase), CC BY 4.0 (Open English WordNet), CC BY-SA 3.0 (MorphyNet, UniMorph, Fixie, MorphoSeg and Etymology-DB data), and OSL 1.1 (CatVar). Etymology-DB code is Apache 2.0, which does not replace the data licence.

Technical safeguards preserve licence and attribution identifiers per assertion. CatVar remains withheld from public export. The existing Simple English Dictionary corpus has a Dropbox-origin rights chain that still needs confirmation. The Boku repository has no root code licence; do not invent one. WordNet remains unresolved: the pinned `moos/wordnet-db` package identifies its database as WordNet 3.1 and embeds the 3.1/2011 notice in eight of nine database/index files, while its root `LICENSE` is headed WordNet 3.0/2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice but does not prove Boku's historical archive. Retain `release_version_reconciliation_required` and the existing Princeton notice pending qualified review; do not describe the issue as resolved or merely a licence-title distinction.

The licence reviews are preliminary research, not legal opinions. Before redistribution, a qualified rights reviewer must assess the intended Boku distribution model, CC BY-SA adaptation/collection treatment, CatVar OSL 1.1 scope, and the legacy corpus rights. Do not relabel all source-derived data under a single Boku licence.

## 6. Research completion versus approval

The project uses separate completion states:

- **Research complete:** all source-specific audits, integrated normalization, graph and overlap reconciliation, privacy checks and consolidated documentation are verified. Unresolved decisions may remain documented, but must have an owner, evidence and blocked action.
- **Rights-cleared:** the appropriate owner/legal reviewer resolves source rights and the intended distribution model.
- **Editorially approved:** linguistic and audience/content reviewers resolve the relevant source rows and product policy.
- **Production-ready:** rights and editorial gates pass, a reviewed import package exists, and the owner explicitly authorizes integration.

A 100% research-complete result does not imply rights clearance, editorial approval or production readiness. The research branch must not merge, deploy or modify `main` without explicit authorization.

## 7. Canonical evidence and next actions

1. Begin controlled source-row review using `docs/PRIVATE_SOURCE_HUMAN_REVIEW_PROTOCOL_2026-12-13.md` and the locator/hash-only queues. Record each decision with reviewer, evidence and rationale; do not expose private payloads in public artifacts.
2. Obtain owner and qualified rights-reviewer decisions for distribution model, CC BY-SA 3.0, CatVar OSL 1.1, Simple English corpus rights and the WordNet 3.1 embedded-notice versus 3.0 root-LICENSE discrepancy. The NLTK `wordnet31` registry is corroborating evidence only and does not establish Boku's historical archive. Keep `release_version_reconciliation_required` until the chain is resolved.
3. Obtain editorial/audience decisions for clue and group resources, ambiguous lexical relations, sense inventories and segmentation alternatives.
4. Keep production import, branch merge and deployment blocked until the owner explicitly authorizes them after applicable rights and editorial gates pass.

## Related records
- `docs/DATASET_RESEARCH_FINAL_GATE_AUDIT_2026-12-13.md`
- `docs/DATASET_HUMAN_REVIEW_EXECUTION_PLAN_2026-12-13.md`
- `docs/LINGUABASE_FAMILY_TIER_RECONCILIATION_2026-12-13.md`
- `docs/LINGUABASE_PREVIEW_AND_RECONCILIATION_2026-12-13.md`

- `docs/DATASET_INTEGRATION_PROGRESS_2026-12-12.md`
- `docs/DATASET_INTEGRATION_RESEARCH_LOG_2026-12-12.md`
- `docs/DATASET_INTEGRATION_PIPELINE_SPEC_2026-12-12.md`
- `docs/DATASET_FEATURE_SOURCE_MAP_2026-12-13.md`
- `docs/DATASET_LINEAGE_DEPENDENCY_MAP_2026-12-13.md`
- `docs/DATASET_REVIEW_QUEUE_INDEX_2026-12-13.md`
- `docs/DATASET_REVIEW_QUEUE_TRIAGE_2026-12-13.md`
- `docs/DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md`
- `docs/DATASET_HUMAN_DECISION_REGISTER_2026-12-13.md`
- `docs/DATASET_RESEARCH_COMPLETION_CRITERIA_2026-12-13.md`
- `docs/PRIVATE_SOURCE_HUMAN_REVIEW_PROTOCOL_2026-12-13.md`
- `docs/DATASET_LICENSE_REVIEW_2026-12-13.md`


## Post-CatVar-correction integrated checkpoint (2026-12-13)

The latest integrated reconciliation is [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561), completed successfully after the aggregate-fingerprint gate correction. Its inspected aggregate-only artifact contains no raw lexical forms, source payloads or hash arrays. The current graph remains 4,628,037 unique edges: 3,973,513 candidate and 654,524 review (2,180 conflict; 652,344 insufficient-evidence), with zero accepted or rejected. Strict typed relation-pair overlap with each general source is zero. Endpoint-form overlap is 89,101 (143,357 general forms; 155,998 Etymology-DB forms), and must remain a manual-review lead only. CatVar remains withheld pending OSL-1.1 review. The current report and corrected figures are recorded in `docs/NORMALIZER_PROVENANCE_AND_EXPORT_GATE_AUDIT_2026-12-13.md`.

This automation checkpoint does not reduce or resolve any human-review, rights, audience, product-owner or production-authorization dependency. The overall project estimate remains 80%; all ten automated research gates remain passed. The research branch remains isolated from `main`.


## WordNet rights-summary correction (2026-12-14)

Corrected the executive summary and next-action list to match the later primary-source reconciliation. The pinned `moos/wordnet-db` package identifies WordNet 3.1 data and embeds the 3.1/2011 notice in eight of nine database/index files, while its root LICENSE is headed WordNet 3.0/2006. NLTK's separate `wordnet31` registry corroborates the 3.1 notice but does not prove Boku's historical archive. The earlier wording that Princeton's published 3.0 license text supports an intentional pairing is superseded. Keep `wordnet_db` at `release_version_reconciliation_required` pending qualified review. No rights status changed.

## MorphyNet / CogNet rights dependency update (2026-12-14)

MorphyNet's paper confirms CogNet-based derivation enrichment and reports a non-zero English contribution for its evaluated version. CogNet v2 declares CC BY-NC-SA 4.0; MorphyNet declares CC BY-SA 3.0. The later Boku-matching MorphyNet file has 225,131 rows, compared with the paper's 200,365 English derivation entries, so the 3% figure cannot be applied directly to the later snapshot. The published file has no per-row provenance. If the enrichment is Adapted Material or protected database extraction, the NC-SA restrictions and ShareAlike compatibility rules may affect the MorphyNet, UniMorph derivation and dependent Fixie lineages. Exact CogNet snapshot, WiktConv extractor, historical Wiktionary dump and legal characterization remain unresolved under LIC-14.
