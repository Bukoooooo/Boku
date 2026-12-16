# Dataset Integration Progress

Last updated: 2026-12-16  
Branch: `research/dataset-integration-2026-12-12`  
Private source revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`

## Current handoff checkpoint

See [the concise dataset research handoff](DATASET_RESEARCH_HANDOFF_2026-12-15.md) for the completion state, final reconciliation results, release blockers and exit criteria. The post-fix integrated reconciliation [workflow 49493669629](https://github.com/Bukoooooo/Boku/actions/runs/49493669629) completed successfully on 2026-12-15: all 14 steps passed, private normalisation and reconciliation finished, temporary normalized assertions were removed, the repeated-payload source-row packet was byte-verified in private Hugging Face storage, and aggregate-only artifact [16859428980](https://github.com/Bukoooooo/Boku/actions/runs/49493669629/artifacts/16859428980) was published. The handoff document records the aggregate counts and remaining human review gates. No candidates were approved or imported.

## Overall progress

The earlier **82% overall estimate is historical and has not been recalculated** after the additional engineering controls below. Do not interpret it as a current measured percentage.

- Research and source audit gates: **10/10 passed (100%)**.
- New automated release-control components: **11/11 implemented and CI-tested (100%)**.
- Real source rights/lineage approvals: **0 approved**.
- Real assertion/owner approvals for a release package: **0 approved**.
- Production authorization: **not issued**.

All 11 planned automated release-control components are now implemented and CI-tested. Human review, rights decisions, independent privacy review and release authorization remain separate and are not included in the engineering-control count.

## Completed

- Integrated eight-collection structural and coverage audit completed successfully (workflow `49279278350`): 8 private collections, 190 files, about 5.63 GiB inventoried, 96 data-file inspections and zero structural inspection errors. The aggregate report is `docs/DATASET_COVERAGE_AND_LINEAGE_AUDIT_2026-12-14.md`; the public artifact is metadata/count-only. It found all 222,638 UniMorph derivation pairs inside MorphyNet (plus one MorphyNet-only pair), so the exports are non-independent. Scope note: the 10,927 coverage denominator is vocabulary.json only; the 10,993 MorphoSeg/Fixie target set intentionally unions vocabulary.json with curated family words, adding 66 family-only targets. These are distinct, valid scopes rather than a count discrepancy.


- Inventory and first-pass structural inspection of all eight private dataset collections.
- Documentation and licence review, including the CatVar OSL 1.1 distinction and the separate data/code licences for Etymology-DB.
- Etymology-DB source and interpretation audit completed (2026-12-15): rechecked the exact pinned upstream README and Apache 2.0 code-licence file, confirmed the separate CC BY-SA 3.0 data declaration, documented the publisher's no-systematic-validation caveat and mixed historical/morphological/structural relation taxonomy, and checked the Boku adapter's review-only safeguards. No row-level decisions or rights clearance were made. See `docs/ETYMOLOGY_DB_SOURCE_AND_INTERPRETATION_AUDIT_2026-12-15.md`.
- Etymology-DB identifier failure-mode audit completed (2026-12-15): verified the pinned UUIDv5/Base64url algorithm against upstream `elements.py` and reproduced the documented diacritic-sensitive orphan-ID example from upstream issue #15. This narrows LEX-01 triage but does not quantify affected Boku rows or authorize normalization; exact IDs remain unchanged and review-only. See `docs/ETYMOLOGY_DB_IDENTIFIER_DIACRITIC_AUDIT_2026-12-15.md`.
- CatVar source-partition audit refined (2026-12-15): verified from the official CatVar 2.1 README and original paper that source signatures are provenance hints and that the LCS-only prep-verb supplement is intentionally separate because verb-preposition clusters are not typically morphological relations. The source register now explicitly prevents prep-verb rows from becoming word-family/prefix/suffix evidence and keeps source signatures/count scopes distinct. CatVar remains blocked from public export and production; no rights issue was cleared. See `docs/CATVAR_UPSTREAM_COMPONENT_AND_OSL_REVIEW_2026-12-14.md`.
- Simple English Dictionary lineage audit refined (2026-12-15): verified the pinned Tushar generator directly extracts WordNet synset definitions, examples, POS, lemma names, antonyms and hypernym context through NLTK. The standard NLTK corpus is likely Princeton WordNet 3.0, but the historical generation archive and Dropbox output bytes are not pinned. Tushar issue #2 asking about source/MIT compatibility remains open without a public response. Updated LIC-04 and the legacy source manifest; rights remain gated. See `docs/SIMPLE_ENGLISH_DICTIONARY_WORDNET_DEPENDENCY_AUDIT_2026-12-15.md`.
- The Simple English Dictionary WordNet dependency finding was cross-linked into `docs/THIRD_PARTY_NOTICE_GAP_AUDIT_2026-12-13.md` and LIC-04. The legacy manifest's existing pinned WordNet 3.0 registry evidence, Dropbox archive uncertainty, and Moby wordlist lineage were retained; neither dictionary source's rights state was upgraded.
- Supplemental WordNet lineage check (2026-12-16): inspected the original generator and current NLTK data index. NLTK lists separate `wordnet` 3.0 and `wordnet31` 3.1 packages; the generator uses the generic `wordnet` alias but pins neither NLTK nor the corpus package. This supports the existing 3.0 working hypothesis but does not identify the historical corpus bytes used to create the Dropbox output. The downstream MIT notice therefore remains insufficient to clear generated data. See `docs/SIMPLE_ENGLISH_DICTIONARY_WORDNET_LINEAGE_AUDIT_2026-12-16.md`.
- Supplemental ESDB/SCOWL lexical-source audit (2026-12-16): pinned the official ESDB source commit and its generated-output commit, inspected the full source copyright notice, and compared the generated US-English word list against Boku's public `main` vocabulary in memory. The pinned output contains 69,440 lowercase non-apostrophe forms not present in Boku's 10,927-entry vocabulary. These are spelling-surface candidates, not approved headwords; 65 already occur in curated family groups, while 543 have both POS and syllable metadata despite being absent from `vocabulary.json`. Only 5 of the 65 family-overlap forms have POS/syllable metadata. ESDB's notice expressly permits generated plain word lists with the main notice when Australian English is excluded; additional source conditions apply to other outputs and profiles. No word data were imported. See `docs/ESDB_SCOWL_SUPPLEMENTAL_LEXICAL_SOURCE_AUDIT_2026-12-16.md`.
- Parquet/JSON/CSV/TSV schema and record-count audit, including corrected UniMorph header handling.
- Boku vocabulary and curated-family lexical coverage comparison across the datasets.

- Improved OEWN review-context enrichment to retain synset IDs, member sense keys and lemmas alongside each gloss, with regression tests wired into the MorphyNet review workflow. This improves traceability but does not automatically choose the correct sense or establish semantic derivation; human sense selection remains mandatory. The new test has not yet been verified by a completed workflow run.
- Added a human semantic/morphological review protocol for the 93-row sense-POS no-conflict shortlist. It explicitly separates derivation from inflection, requires sense-specific semantic continuity and direction evidence, treats MorphyNet/UniMorph duplicate edges as non-independent, and keeps rights clearance and product approval as separate gates. No decisions were made and no data were imported. See `docs/MORPHYNET_FAMILY_SEMANTIC_REVIEW_PROTOCOL_2026-12-14.md`.

- MorphyNet/UniMorph derivation reconciliation: 222,638 exact directed pairs and matching normalized POS/affix analyses.
- Fixie class-aware reconciliation: separate derivational-only, inflectional-only and ambiguous affix classes; locator-only conflict queue.
- Locator-only relation review queue with 4,606 items in the latest successful audit.
- Draft normalized assertion schema with positive/negative tests for derivation, inflection, segmentation, morpheme entries, definitions, family candidates and sense-linked semantic relations.
- Source-specific adapters for derivations, inflections, segmentations, root/affix candidates, lexical definitions, broad family candidates and WordNet semantic relations.
- Source/attribution manifest and pipeline specification.
- Manifest integrity hardening: all eight research sources now have pinned licence descriptions, source names, attribution declarations and lineage groups; Etymology-DB and Open English WordNet exact upstream snapshot metadata are pinned. The seven legacy sources have exact repository URLs, reviewed commits and licence descriptions pinned, with active notice-content markers checked. Latest research manifest validation passed 22 tests (run 49096952076); latest legacy manifest validation passed 10 tests (run 49096784071). See `docs/THIRD_PARTY_NOTICE_GAP_AUDIT_2026-12-13.md`.
- Separate path-filtered workflows for inventory/coverage, relation audit, nested JSON inspection, general and Etymology-DB normalization, Linguabase semantic/clue/grouping/duplicate audits, and MorphoSeg role/extra-file provenance.
- General Boku-scoped normalization passed with 771,594 schema-valid candidates; the latest duplicate-preserving Linguabase semantic preview passed with 3,781,826 schema-valid assertions, zero validation failures, 3,122,884 candidate-status assertions and 658,942 insufficient-evidence assertions.
- Etymology-DB separate preview passed with 330,467 schema-valid candidates and zero validation failures.
- Privacy-safe unique candidate endpoint metrics identify 144,163 distinct non-target forms across derivation, inflection and broad-family candidate kinds; no forms were exported or approved.
- Linguabase grouping-table documentation, category CSV member parsing and count validation completed; all 72,802 category rows parsed and matched n_members, with 679,490 Boku-target member occurrences across 10,745 unique target words.
- Reproducibility review pinned dataset audit scripts to the exact reviewed Hugging Face source revision; follow-up workflows passed.
- Linguabase README semantics and target-scoped data-quality audit, including the expanded 27,185-row locator/hash-only duplicate review queue and field-level conflict analysis.
- Linguabase family tier comparison: core is documented as higher-quality; the normalizer now defaults to core plus Boku target anchors, with inbound/full options explicit.
- Full-data Linguabase core/full family-tier exact-pair reconciliation completed (run 49067051738): 1,384,925 shared pairs, 38 core-only and 4,599,903 full-only; target-anchor scope has 159,644 shared, 3 core-only and 91,937 full-only. Artifact inspected and aggregate-only. See `docs/LINGUABASE_FAMILY_TIER_RECONCILIATION_2026-12-13.md`.
- Etymology-DB upstream release recovered, hash-verified and normalized in a dedicated workflow: 330,467 schema-valid candidates, 0 schema failures, aggregate-only output.
- Open English WordNet private snapshot pinned to exact official 2025-edition release: all 73 JSON files hash-match; all 128,009 entry records and 107,519 synset records match exactly.

- Linguabase clues core/full coverage and quality audit completed and artifact verified: 10,893 core target words, 10,992 full, one missing from both; 15,295 locator/hash-only duplicate/outlier review items.

- Consolidated locator/hash-only review queue index published at `docs/DATASET_REVIEW_QUEUE_INDEX_2026-12-13.md`; queue totals are separate scopes and must not be added together.
- Research completion gates and private-source human-review procedures documented separately from legal, editorial and product-owner approval decisions (`docs/DATASET_RESEARCH_COMPLETION_CRITERIA_2026-12-13.md` and `docs/PRIVATE_SOURCE_HUMAN_REVIEW_PROTOCOL_2026-12-13.md`).
- Final ten-gate research completion audit published; all automated research gates pass, with lexical, rights, audience and product-owner decisions explicitly left open (`docs/DATASET_RESEARCH_FINAL_GATE_AUDIT_2026-12-13.md`).
- Dependency-ordered human review execution plan prepared, separating rights prerequisites, linguistic queue dependencies, audience review and product-owner approvals (`docs/DATASET_HUMAN_REVIEW_EXECUTION_PLAN_2026-12-13.md`).
- Strict private human-review decision schema and aggregate-only validator added; tests passed in workflow 49069183093, including UTC-only timestamp validation. Private decision files are never committed or uploaded.
- MorphyNet curated-family shortlist regenerated from the pinned private source and published successfully (workflow 49275933779): 97 strict review rows across 33 groups, with candidate and matched-anchor OEWN definitions on all 97 rows. Exact matched-relation POS evidence is now recorded separately while retaining the all-POS group gate. The raw packet is private-HF only; the public artifact contains aggregate summaries and schema. No human decisions or production imports were made.
- MorphyNet shortlist freshness discrepancy reconciled: the successful versioned build `49275933779` regenerated and privately published 97 rows across 33 groups; the earlier 76-row note was stale and corrected. The review audit now states the remaining limit precisely: OEWN matching is by normalized lemma pair and candidate headword POS, not complete target-sense POS. All 97 rows remain human-review-only.
- MorphoSeg/Fixie role reconciliation completed successfully (workflow 49277262169): 10,993 Boku target words; 2,443 shared words; 1,437 exact surface-segmentation pairs; 1,402 role agreements, 20 role-conflict pairs and 15 unresolved pairs. A locator defect that reset row numbers per Parquet batch was fixed; locators are now one-based global row numbers per split and are regression-tested. A 1,786-item hash/locator-only queue remains for human review; no raw lexical or segmentation payloads were published and no role was auto-resolved.
- A focused source-bearing packet for the 20 role-conflict and 15 unresolved pairs (35 records) was published privately to `Gwizdo/Boku-Datasets`; the latest versioned archive is `review-queues/morphoseg-fixie-role-review-2026-12-14-bff3d8fcd1b0.zip` (workflow 49278835896). It includes pair IDs, source forms, segmentations, role labels, locators, hashes, attribution and the strict decision schema. Nine validator tests, publisher tests and row-locator tests passed. The public GitHub artifact remains aggregate-only. All 35 decisions remain blank for human review.
- MorphoSeg candidate-asset rights gate tightened in `research/datasets/source_license_register.json`: `morph_candidates.json` is now explicitly separated from the processed dataset's CC BY-SA 3.0 declaration; its raw-data MIT claim, generator, exact v7 input identity and rights chain remain unresolved, and the asset is blocked from Boku import/derivation pending evidence (commit `6f6aca50eadc0bb68d3b0bfb026c8545549e9468`).
- MorphoSeg historical `val` provenance rerun completed successfully (workflow 49277597291): the separate 28,398-row historical file has 2,115 exact (word, segments) row matches with current official splits and 26,283 rows not found in their union. It remains excluded from current training/validation/test. The same run computed SHA-256 for the current official train/validation/test files and confirmed all three are byte-identical to the pinned upstream v7 release commit `b09130939d0e3fa453e50e80617f9383a0e6fd29`. This resolves official split file identity, but not the raw `morph_candidates` input lineage or per-source rights questions.
- Boku feature-to-source recommendation map completed, with explicit separation of derivation, inflection, segmentation, etymology, semantic relations and group resources (`docs/DATASET_FEATURE_SOURCE_MAP_2026-12-13.md`).

- Linguabase definition duplicate full-data audit completed and artifact inspected (run 49058362825): 1,364 duplicate-key groups preserved as locator/hash-only evidence; no words or definition text exported.
- Research-only clue-bundle and group-resource JSON Schemas added with passing fixture CI; no clue text or group payloads exported.
- Hash-only relation-pair fingerprinting, candidate/review status separation, ordered/unordered pair comparison, and lineage-aware overlap reporting added. Integrated workflow publishes aggregate counts only.

- Separate from dataset research, the current `main` branch WordCard foundation checks and GitHub Pages build/deployment both passed (runs `49040362681` and `49040414429`); the research branch remains unmerged.

## In progress

- MorphoSeg current-split byte identity is resolved against upstream v7, and the historical `val` file is conclusively separate. The remaining MorphoSeg source gate is the unproven origin/licensing chain for `morph_candidates.json`; the 35 direct role conflict/unresolved pairs are now in a private human-review packet, while the broader 1,786-item locator/hash queue remains open.

- Human content-level review remains open for the 2,758 general-normalization, 9,319 Etymology-DB, 32,264 Linguabase semantic, 27,185 Linguabase duplicate-payload, 15,295 clue, 4,606 derivation-relation and 1,786 segmentation/role review items. These artifacts expose only hashes and source locators, so review requires controlled access to the pinned private source; none are auto-approved. The definition normalizer preserves duplicate-key rows with separate statuses. General and Etymology-DB normalization, duplicate-preserving semantic preview (run 49061474221), integrated graph construction (current superseding run 49105409561), endpoint-form comparison, relation-pair comparison and aggregate-only artifact upload are complete. The semantic queue is reconciled as 4,214 labels absent from unambiguous inventories plus 14,561 sense-association rows blocked by duplicated inventories (13,912 labels present in conflicting rows; 649 absent from all rows); these blocked rows are not proven mismatches. See `docs/DATASET_REVIEW_QUEUE_TRIAGE_2026-12-13.md`.
- Automated category-group and group-resource normalization is complete. The pinned private-source preview passed with 465,485 schema-valid resources across topic groups, core/full/loose category groups, category-antonym groups and opposite-topic pairs; zero schema failures and zero structural review-queue items. Every resource remains `needs_review` with audience review pending. See `docs/LINGUABASE_GROUP_RESOURCE_NORMALIZATION_AUDIT_2026-12-13.md`.
- Automated clue-bundle normalization is complete. The core/full preview emitted 60,097 schema-valid bundles with zero schema failures and 17,176 locator/hash-only review items. All bundles remain `needs_review` and audience-review pending; no raw clue text was exported.
- Etymology-DB endpoint-form coverage metrics and pair-level reconciliation are complete. The integrated run 49049537793 passed; aggregate results are published at `docs/RELATION_PAIR_RECONCILIATION_RESULTS_2026-12-13.md`.
- Final integrated graph verification, deterministic deduplication, source-lineage reconciliation and research-only graph packaging are complete. Current post-CatVar-correction integrated run 49105409561 passed and its aggregate-only artifact was inspected. The graph contains 4,628,037 unique edges, 3,973,513 candidate and 654,524 review-only; accepted and rejected edge counts are both zero. No candidate approval or production packaging is implied.

## Blockers and unresolved decisions

1. **Human review:** the locator/hash-only queues remain unresolved. Etymology-DB's 9,319 rows comprise 7,077 related English endpoints without a matching English subject record, 2,189 absent/inconsistent related-term IDs, and 53 empty non-structural related terms. Upstream states individual parsed relationships are not validated.
2. **Linguabase duplicate keys:** 1,307 target headwords are duplicated across vocabulary, associations, senses and scores_labels; all vocabulary and association duplicate keys have conflicting payloads. Do not arbitrarily select or merge rows.
3. **Linguabase sense reconciliation:** the semantic preview separates 4,214 labels absent from unambiguous inventories from 14,561 sense-association rows blocked by duplicated sense-inventory keys (13,912 labels appear in conflicting duplicate rows; 649 appear in none). The 14,561 blocked rows are not proven mismatches. All remain review-only.
4. **License release gate:** CC BY-SA 3.0 and OSL 1.1 obligations need legal review; Boku has no repository LICENSE file. CMU, top-English CC BY 3.0, and both Simple English Dictionary repository MIT notices have been added on this research branch. The Dropbox-origin dictionary corpus rights still require confirmation. WordNet's 3.1 data notice and Princeton's published WordNet 3.0 license text are both evidenced, but the pinned `moos/wordnet-db` package also has an upstream root-LICENSE mismatch (3.0/2006 versus embedded 3.1/2011 notices). The NLTK `wordnet31` registry corroborates the 3.1 notice but does not prove Boku's historical archive. Keep `release_version_reconciliation_required` pending qualified review. Preserve source licences and attribution per assertion; do not assume a combined graph can be relicensed.
5. **MorphoSeg source lineage and review:** the current train/validation/test files are byte-identical to upstream v7 and the historical `val` file is separately hash-verified and excluded from current splits. The raw `morph_candidates.json` generator, input lineage and rights chain remain unproven. The 35 direct role conflict/unresolved pairs are privately packeted for human review; the broader 1,786-item queue and 1,014 different-surface cases remain unresolved.
6. **Segmentation/derivation classification:** Fixie class ambiguity, shared-lineage MorphyNet/Fixie/UniMorph conflicts and the 1,786 Fixie/MorphoSeg review items require human review.
7. **Grouping and clue resources:** schemas and private-source normalizers are complete. The clue adapter emitted 60,097 schema-valid bundles; the group adapter emitted 465,485 schema-valid resources with zero malformed rows. All remain audience-pending and are not learner-facing. Preserve audience/content ratings and model-estimated quality metadata; do not convert topic-level opposition into lexical antonym edges.

## Safety state

- This research branch has made no changes to `main`. The latest branch comparison reports 1,304 commits ahead and 31 behind `main`; the branches remain intentionally divergent. No rebase, merge or production change was performed by this workflow.
- This research work has not modified the live website or production vocabulary. The separate Boku Pulse theme change on `main` is outside this research branch.
- No raw private dataset files have been committed to the public Boku repository.
- No dataset changes have been merged or published.
- All normalized outputs remain candidate/research-only.


## Relation audit review breakdown

The 4,606-item review queue was inspected by reason code. It consists of 2,242 multi-analysis directed pairs, 2,359 Fixie class/conflict candidates (990 ambiguous without a MorphyNet match, 627 ambiguous with a match, 727 inflectional-only rows that match a MorphyNet derivation, and 15 derivational-only rows without a match), four MorphyNet self-edges, and one MorphyNet-only directed pair. The Fixie/MorphyNet matches are not independent corroboration because Fixie derives from MorphyNet. All remain review-only.


## WordCard integration compatibility

A read-only audit of current `main` confirms the existing `word-families.json` and WordCard renderer use flat family-group membership. They cannot express typed/directed derivation versus inflection, semantic or etymological relations, or per-edge provenance and review state. Preserve the new research output as a typed edge graph; only a later approved presentation layer should derive family links from accepted edges. No production WordCard or family files were changed.


## Newly identified Linguabase work

The inventory confirms additional Linguabase semantic tables: antonyms (4,030,320 full rows), associations (2,056,954), sense associations (6,123,433), topics (373,382), category antonyms (197,447), opposite pairs (162,942), and senses (1,561,710). The general morphology/definition normalizer covers definitions and broad family candidates. The separate semantic adapter for sense labels, ranked associations, antonyms and sense associations has passed with strict duplicate and sense-match safeguards. Topics, categories, category antonyms and opposite pairs have been structurally audited but are not yet normalized into a group-resource model.


## Linguabase semantic documentation reviewed

The README audit distinguishes four resource classes: axis-rated word antonyms; ranked word associations; ranked per-sense associations joined to model-generated sense labels; and topic/category grouping resources. Topic-level opposite pools are not lexical antonym edges. A separate aggregate-only semantic adapter emitted sense labels, ranked associations, axis-rated antonyms and sense associations; its artifact is verified with zero schema-validation failures. Duplicate-key and sense-join safeguards keep uncertain records in review.


Linguabase safety-label documentation is now understood: sensitivity is scored 1–5 with 5 meaning less sensitive/safer; content rating is G/PG/PG-13/R/X/NR; some late-added phrases have only content ratings and null remaining scores. All scores are model estimates. Missing labels must not be treated as safe. The target-scoped audit completed: 10,894 unique Boku target words have core safety-label rows, with duplicate headword conflicts retained for review.


## Linguabase data-quality blocker

Target-scoped semantic scans found 10,894 unique target words with core associations/senses/safety labels and 10,793 with antonym rows. Sense-association labels matched the raw union of word-sense labels in 68,305 of 73,168 target rows (93.35%), below the README's 99% overall figure. The more precise normalization audit isolates 4,214 true mismatches in unambiguous inventories and 10,314 rows blocked by duplicated inventories. More importantly, the same 1,307 target headwords are duplicated in the Linguabase vocabulary, associations, senses and scores_labels core tables. All duplicated vocabulary and association keys have conflicting payloads; senses and safety labels also have many conflicts. Antonym keys are duplicated for 756 of those words. These rows must be retained and reconciled by source row, not arbitrarily collapsed.


The earlier five-table Linguabase audit generated a 13,009-row locator-only queue. This has been superseded by the expanded seven-table audit with 27,185 source rows, including topics and sense associations. Both artifacts contain locators and hashes only; no lexical forms or payloads are exported, and no duplicate is automatically collapsed.


## Etymology-DB source recovery

Located the upstream Parquet release link in `droher/etymology-db` README (dataset snapshot dated 2023-12-05, CC BY-SA 3.0; parser code Apache-2.0). The source documents 4.2M+ relationships and claims 31 relation types, but explicitly says individual rows are unvalidated. The inspected Parquet contains 30 relation types. Its schema includes nested group tags, and README/code relation-label discrepancies are recorded for review. A privacy-safe download/schema audit completed; no raw export is committed.


Etymology-DB is no longer blocked by a missing export: the public 2023-12-05 Parquet file downloads successfully via the documented OneDrive link with `download=1`. It is 140,335,454 bytes, SHA-256 `8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1`, 4,222,599 rows, 35 row groups. Boku coverage is 9,691/10,993 target words (88.16%) across 92,374 rows. The file has 30 observed relation types, not 31, and exposes an upstream prefix/suffix-with-root label conflation. Graph-integrity checks passed before the dedicated Etymology-DB normalization preview.


Etymology-DB graph integrity: all 51,833 target parent-tag references resolve, and all 18,912 null-related-term rows are valid tagged group roots. 810 target terms have multiple IDs only because they have distinct surface-form variants. Of 6,475 Boku-to-Boku English edges, 6,363 related IDs match exactly; 112 are unresolved (61 have no subject record, 51 have a subject record but an absent/inconsistent related ID). A 9,319-item locator/hash-only review queue was generated; do not resolve these automatically.


Etymology-DB graph review queue is complete: 112 locator/hash-only items, split into 61 missing English subject records and 51 inconsistent related-term IDs. The queue is an artifact from run 49033574664; it contains no lexical forms and does not auto-repair endpoints.


Etymology-DB target scope now includes either endpoint: 92,374 rows have a Boku word as English subject and 244,568 have a Boku word as English related endpoint. The union is 330,467 rows, including 238,093 related-endpoint-only rows (202,780 English subjects, 35,313 other languages). This broadens potential graph coverage substantially; preserve relation direction and do not auto-promote to word families.


## Etymology-DB target-scope decision and adapter implementation (2026-12-13)

The upstream audit counted both directions of Boku English endpoint participation. There are 92,374 rows with a Boku English target as subject and 244,568 rows with a Boku English target as related endpoint; 6,475 rows have both endpoints in Boku scope. The union is 330,467 source rows. The adapter therefore uses either-endpoint scope and retains the source subject/object orientation and exact language labels, including non-English subject terms whose related endpoint is a Boku English word.

A separate aggregate-only adapter and workflow were added. The adapter verifies the upstream Parquet byte count and SHA-256 before parsing, preserves exact relation labels, IDs, language labels, nested group tags and row provenance, treats only `cognate_of`, `doublet_with` and `etymologically_related_to` as symmetric, and keeps `group_*` null-endpoint rows as structural nodes rather than ordinary lexical edges. The 112 unresolved related endpoint IDs remain conflict/insufficient-evidence review candidates. No raw source file is committed and no production data is changed. Dedicated workflow result re-verified in run `49036901735`: 330,467 candidates, zero schema failures, 9,319 review-only rows.


## Linguabase duplicate payload analysis

The 13,009-row duplicate queue was further characterized by field. All 1,307 duplicate vocabulary groups conflict in three scalar familiarity/rank fields; all 1,307 association groups have differing ranked lists; 1,305 sense groups have differing label lists; 1,284 safety-label groups have scalar conflicts; and 1,216 of 1,221 duplicated antonym (word, axis) groups have differing opposite lists. The audit found intersections in many list groups but does not justify unioning or selecting records. Preserve row provenance and keep all duplicate groups review-only.


The first Etymology-DB normalization run exposed 53 blank-endpoint records that did not satisfy the lexeme schema. The adapter now routes blank non-structural endpoints to review rather than manufacturing empty lexemes; structural group nodes remain separate. The corrected workflow passed in run `49037932202` with 330,467 candidate assertions and zero schema failures.


## Linguabase family-tier provenance check

The word-family README distinguishes a cleaned, higher-quality `core` tier from a merged `full` candidate superset. It recommends core when precision matters. Full-data exact pair comparison is complete in run 49067051738: core has 1,384,963 unique directed pairs; full has 5,984,828; 1,384,925 are shared, 38 are core-only and 4,599,903 are full-only. Core is 99.9973% contained in full, but full is not a strict superset. Full-tier relatives must not be treated as equivalent-quality to core. See `docs/LINGUABASE_FAMILY_TIER_RECONCILIATION_2026-12-13.md`.


### Linguabase family adapter scope correction

The full-data audit confirms core produces 1,401,681 edges under either-endpoint filtering, versus 6,127,155 for full. It also finds 159,644 shared target-anchor pairs, 3 core-only and 91,937 full-only target-anchor pairs. The default normalizer remains configured to use the cleaned core tier and target-anchor-only mode. Target-anchor edges are the expansion direction: each Boku word is the source headword and its listed relatives are candidate additions. Inbound edges from external anchors mostly point back to existing Boku words and can be enabled separately with `LINGUABASE_FAMILY_MODE=either_endpoint`; they are not mixed into the default expansion queue. Full tier remains an explicit exploratory option. The exact comparison report is `docs/LINGUABASE_FAMILY_TIER_RECONCILIATION_2026-12-13.md`.


## Etymology-DB normalization preview passed (2026-12-13)

The latest dedicated workflow run `49037932202` completed successfully. It re-downloaded and verified the upstream 140,335,454-byte Parquet file against SHA-256 `8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1`, then generated 330,467 candidate assertions across all 30 observed relation labels for the 10,993-word Boku target set. Every assertion passed the shared JSON Schema; schema failures: 0. The preview wrote aggregate counts only; JSONL was disabled, and no production data was changed.

Endpoint coverage: 85,899 subject-only rows, 238,093 related-endpoint-only rows, and 6,475 rows with both endpoints in Boku scope. It also preserved 18,912 structural `group_*` nodes without converting them into ordinary lexical edges. There are 235,302 exact related-endpoint ID matches and 9,319 review items: 7,077 related Boku terms with no English subject record, 2,189 absent/inconsistent `related_term_id` values, and 53 empty non-structural `related_term` values. The earlier graph audit's 112 unresolved IDs refer specifically to the 6,475 Boku-to-Boku subset (61 missing subject records, 51 inconsistent IDs); the broader adapter queue checks every related-endpoint row and is therefore larger. No IDs are auto-repaired and no candidate is accepted automatically.


## Linguabase family tier and edge-direction audit results

The second aggregate-only tier audit separated Boku target-anchor expansion from inbound evidence where an external anchor lists a Boku word as a relative.

- Core target-anchor mode: 169,704 source edges, 159,647 unique directed pairs, 9,533 repeated pair occurrences, and 79,878 unique relative forms (hashed only). Of those edges, 35,848 connect two Boku target words.
- Full target-anchor mode: 297,887 source edges, 251,581 unique directed pairs, 45,168 repeated pair occurrences, and 124,424 unique relative forms.
- Core inbound external-anchor mode adds 1,231,977 edges from 310,057 external anchor rows, but only 10,807 unique relative forms, which are Boku target words. Full inbound adds 5,829,268 such edges but only 10,987 unique relative forms.

This confirms the default should be core plus Boku target anchors only: it preserves the expansion direction and avoids millions of inbound links that do not introduce new relative forms. Inbound evidence remains available as an explicit `either_endpoint` mode for later graph reconciliation. The audit reports hashes/counts only, no lexical forms.


## Current Linguabase family expansion policy

Default normalization now reads `word_families.core.parquet` and emits relatives from Boku target anchor words only. The core tier produces 169,704 target-anchor source edges, 159,647 unique directed pairs and 79,878 unique related forms (hashed in the audit). Inbound edges from external anchors add 1,231,977 edges but only 10,807 unique related forms, all Boku targets; they are optional evidence, not default expansion candidates. The lower-precision full tier is also an explicit opt-in.

## Etymology-DB normalization result

The dedicated workflow passed with 330,467 assertions and zero schema failures. The 9,319-item review queue comprises 7,077 related Boku endpoints without an English subject record, 2,189 absent/inconsistent related-term IDs and 53 empty non-structural related terms. All candidates remain unapproved.


The private OEWN snapshot is now confirmed as an exact match to official `2025-edition`: 73/73 JSON files byte-identical, 128,009 lexical-entry keys and 107,519 synset records all identical. The 2026 release comparison confirms it is not the 2026 edition.


### Unique Linguabase family expansion forms

The refined core target-anchor audit identified 79,878 unique relative forms, of which 8,385 are already in the Boku target set and **71,493 are new candidate forms** not currently in that target set. These are hash-counted only in the audit and are not yet approved dictionary additions. The optional full tier yields 115,632 new candidate forms, but it is lower precision and remains opt-in.


## Extended Linguabase duplicate audit: sense associations and topics

The expanded field-level audit now covers `sense_associations.core` and `topics.full` as well as the five earlier tables.

- Sense associations: 73,168 Boku-headword rows, 71,025 unique (word, sense) keys, 2,112 duplicated keys represented by 4,255 rows (2,143 extra rows). Every duplicate group has a different associate list; 2,065 groups share some list items. Separately, 4,863 of 73,168 rows (6.65%) have a sense label that does not match the word's sense inventory.
- Topics: 49,266 Boku-headword rows, 42,187 unique (headword, sense) keys, 2,842 repeated keys represented by 9,921 rows (7,079 extra rows), with up to 63 rows for one key. All 2,842 duplicate groups differ in description and member list; 2,841 have at least one shared member. The README explains that a headword-sense pair may recur when the same idea comes from multiple source topics, so preserve these as distinct source-topic candidates rather than selecting or merging one.
- The topics table has 301,357 good and 69,030 maybe verdicts across target-relevant rows; content ratings include 8 X, 2,909 R, 37,463 PG-13, 75,206 PG and 254,800 G, plus one unlisted E10+ value. Do not silently interpret E10+ or expose content-rated topic material without an explicit audience policy.

No lexical forms or payloads were exported. The review queue remains locator/hash-only.


## Linguabase semantic normalization

A dedicated semantic adapter is running against the core senses, ranked associations, antonyms and sense-associations tables. It adds a standalone `sense_label` assertion kind, preserves association rank and antonym axis/strength, skips all conflicting duplicate keys, and sends unmatched sense labels and malformed/self items to a locator/hash-only review queue. The broad topics table and audience labels remain deferred; neither is automatically approved or exposed.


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


## Etymology-DB normalization re-run verified (2026-12-13)

Run `49036901735` completed successfully and its artifact was downloaded and inspected. It confirms **330,467 candidate assertions**, **zero schema failures**, aggregate-only output, and **9,319 locator/hash-only review items**. The queue breakdown is 7,077 related Boku English endpoints with no matching English subject record, 2,189 absent/inconsistent related-term IDs, and 53 empty non-structural related terms. The queue was checked for privacy: it contains only source file, row locator, row hash, reason and status, with no lexical forms or source payloads.

The upstream release audit counts 30 distinct relation labels in the full 4.22-million-row source. The Boku-scoped normalization artifact emits 29 relation labels across its 330,467 candidate assertions; the difference is scope, not a failed parse. The report preserves all observed in-scope labels, including the structural `group_*` nodes. Only `cognate_of`, `doublet_with` and `etymologically_related_to` are treated as symmetric; other non-structural relations retain source direction. No candidates are approved automatically.


## Linguabase definition tier decision

The target-scoped definition audit shows that core is the safer default. Core has 10,894 target words, but 1,307 duplicate word keys (1,289 conflicting groups; 18 identical groups), leaving 9,587 unique unambiguous core definitions. Full has 10,993 target words but 5,960 duplicate keys (5,943 conflicting groups). Only 99 target words are absent from core; among those full-only words, 42 have one unique definition and 57 have conflicting duplicate rows (60 extra rows). Of the 10,894 shared words, 4,785 have different definition hash sets between core and full, so full is not simply a byte-equivalent extension of core.

The general normalizer now defaults to `core_with_full_fallback`: use a unique core definition where available, quarantine every duplicate core word key, and use full only for target words absent from core when the full table has exactly one row. This yields 9,629 expected unique definitions (9,587 core plus 42 fallback); 1,307 core duplicate keys and 57 full-only duplicate keys remain review-only. Explicit `core` and `full` modes remain available for comparison.


- CatVar is marked research-only in the source manifest, and the normalizer blocks CatVar assertions from JSONL export unless an explicit OSL review override is set.

**Branch safety:** latest verified comparison at research head `933b9698` reports 1,040 commits ahead and 20 behind `main` (base `0ce5e3fd`). No merge or rebase has been performed. All research work remains isolated.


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

The private HF snapshot contains `MorphoSeg-English/MorphoSeg English/val-00000-of-00001.parquet` (28,398 rows; SHA-256 `83324245b4bd2ff75a322132a7b2cc0a9b1de7f7ae365528827d0c5f0a71ffdb`). Its hash exactly matches the historical public upstream file `browndw/morphoseg-en/data/val-00000-of-00001.parquet`, uploaded at commit `91d52022c47ffb61509ff7e1868bb9a05dd1ab4d` on 2025-10-25. The file's provenance is verified.

It remains separate from the current configured train/validation/test splits. The upstream repository still contains the historical `val` file, while the current dataset metadata/configuration names `train`, `validation`, `test`; older README prose retains legacy `train`, `val`, `test` wording. The file has only `word` and `segments` columns and does not include the current split's role/source metadata.

The overlap audit found 2,115 exact row+segmentation matches to the current official split union and 26,283 rows not found there. Of 28,388 unique words, 997 are absent from current official splits and 25,272 shared words have no exact segmentation match. These are historical segmentation candidates, not approved additions. Keep the file excluded from default training, validation and production inputs pending clarification of its historical role.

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
| Linguabase definitions with unique word keys (previous baseline) | 9,629 |
| MorphoSeg segmentations | 9,550 |
| Fixie segmentations | 2,871 |
| CatVar family candidates | 13,249 |

Other emitted assertion groups: Fixie morpheme entries 6,260; MorphoSeg morpheme entries 13,611; MorphyNet morpheme entries 1,654. MorphyNet and UniMorph derivation counts share lineage and must not be treated as independent corroboration. The corrected Linguabase scope filter skipped 345,891 external-anchor rows and emitted only 169,180 target-anchor edges.

Issue counts in this previous baseline: 2,639 core definition rows and 117 full-fallback rows were withheld by the old duplicate-key policy; 524 Linguabase self-relations were excluded; two malformed UniMorph segmentation rows were queued. The review queue contained 2,758 locator/hash-only items (2,639 core definition rows, 117 fallback rows, two malformed UniMorph rows), with no lexical forms or source payloads. The definition policy has since been improved: all nonempty duplicate rows are now preserved as separate assertions with `unreviewed` status for exact repeated payloads or `insufficient_evidence` for multiple distinct definitions. The 9,629 count above is a unique-word baseline, not the current total assertion count; the latest integrated run will supply refreshed totals.


## Fixie/MorphoSeg role reconciliation verified (2026-12-13)

Run `49039462224` passed. The audit compared Fixie's 2,871 Boku-target segmentation rows (2,871 unique words; no malformed rows or surface/underlying token-count mismatches) against the official MorphoSeg splits. MorphoSeg contributes 9,550 target rows for 8,795 unique words; 685 words have multiple analyses (615 with two rows, 70 with three).

- Shared target words: 2,443; Fixie-only: 428; MorphoSeg-only: 6,352.
- Exact surface segmentation: 1,429 shared words / 1,437 row pairs; different surface segmentation: 1,014 shared words.
- On exact pairs: 1,402 role agreements, 20 role conflicts, 15 unresolved role alignments.
- MorphoSeg has 94 blank `segment_pos` labels across 81 target rows and one segment/role length mismatch. The role labels are Base, Prefix, Suffix and Interfix; blank labels are missing data, not an `other` role.
- Review queue: 1,786 word-keyed items with source row locators and hashes only. No lexical forms or segmentation strings are exported, and no role is resolved automatically.

Fixie derives from MorphyNet; MorphoSeg and MorphyNet both have Wiktionary lineage. Agreement is useful for reconciliation but is not fully independent corroboration.


## Boku repository and dataset licensing review (2026-12-13)

A preliminary license audit was added at `docs/DATASET_LICENSE_COMPATIBILITY_REVIEW_2026-12-13.md`. The Boku public repository has no `LICENSE` file, so its own code has no declared reuse license. `THIRD_PARTY_NOTICES.md` currently includes pysyllables/syllpos MIT notices and Princeton WordNet 3.0 terms, but does not include the Simple English Dictionary MIT attribution or the top-English word-list CC BY 3.0 attribution described in README. Both `nightblade9/simple-english-dictionary` and `tusharlock10/Dictionary` publish MIT licenses; `david47k/top-english-wordlists` README states CC BY 3.0. Boku's README says WordNet 3.1 data, while the reproduced notice is WordNet Release 3.0; confirm the exact data version.

New research sources include CC0, CC BY 4.0, CC BY-SA 3.0 and OSL 1.1. The OSL 1.1 text contains reciprocal distribution conditions; whether it applies to CatVar as supplied and how it interacts with the other data sources is a legal review question. Keep per-assertion provenance and licenses, do not relicense a combined graph by assumption, and do not publish/import until the release gate is resolved. No license file or production notice was changed.


## Review-queue reason-code breakdowns (2026-12-13)

The successful general normalization artifact's 2,758 review rows are exactly 2,639 core definition rows in duplicated word-key groups, 117 full-fallback definition rows in duplicated word-key groups, and two malformed UniMorph segmentation rows. These are row-level quarantine counts, not necessarily distinct affected words.

The successful Fixie/MorphoSeg audit's 1,786 review items split into 1,014 shared-word surface-segmentation differences, 685 words with multiple MorphoSeg analyses, 81 rows with missing segment-role labels, 20 exact-surface role conflicts, 15 unresolved role alignments and one segment/role length mismatch. Categories can overlap within a queue item; do not sum reason labels as unique words.

Current research branch comparison is 376 commits ahead and three commits behind main. The three main-only commits are the Boku Pulse theme, Blue Graphite/Dim theme restoration, and hybrid top-navigation/workspace changes. No synchronization was performed.


## Open English WordNet relation-target coverage verified (2026-12-13)

The final general normalization run `49039902871` completed successfully with 771,594 candidate assertions and the same aggregate counts as the prior preview. It explicitly counted 131,098 OEWN relation-target references: all 131,098 resolved to a synset with lexical sense records, with zero missing targets. Within Boku scope, 256,471 sense-linked relation pairs were examined; 2,119 same-lemma pairs were intentionally skipped, leaving 254,352 semantic-relation assertions. The 104,506 out-of-scope sense pairs were not emitted. No OEWN missing-target review items were generated.


## Reproducibility and OEWN relation checks (2026-12-13)

A reproducibility review found several audit scripts using the private Hugging Face repository's moving default revision rather than the reviewed source snapshot. The coverage, nested-JSON, derivation-lineage, Linguabase semantic-table, duplicate-headword, duplicate-payload and family-tier audits are now pinned to source revision 7251b0194967b607fb8126efce2d09b7c068e7ca. The nested-JSON inspection's first rerun exposed a missing Hugging Face API client after the pinning change; that client was restored while keeping file reads pinned, and the subsequent workflow passed.

General normalization rerun 49039902871 passed with 771,594 assertions for 10,993 target words. The added WordNet metrics show all 131,098 relation targets resolved (zero missing), 256,471 in-scope sense-pair combinations considered, and 2,119 same-lemma pairs skipped, yielding 254,352 semantic-relation assertions. The source snapshot remains exact official Open English WordNet 2025-edition.


## Linguabase grouping resources: source semantics and parser correction (2026-12-13)

The source READMEs establish three distinct group resources. The 72,802-row categories table is an inverse category-to-members index; its members, members_core and members_loose fields are raw comma-separated strings, not JSON arrays. CSV-aware parsing passed for all 72,802 full members rows, every count matched n_members, and the review queue was empty. The full member list contains 679,490 target-word occurrences across 10,745 unique Boku target words. Core/loose target coverage is not counted until subset reconciliation against the validated full member list.

The 197,447-row category_antonyms table is category-level, axis-specific opposition with typed member arrays and 1–7 model-estimated ratings. The 162,942-row opposite_pairs table pairs whole topic pools, not individual word antonyms; its member arrays can be large (up to 969 and 875 items). Neither should be converted into direct word-family or word-antonym edges.

The topics table is a single-tier, grouping/game resource. Its README says repeated (headword,sense) pairs can represent the same idea sourced from multiple topics; retain row identity rather than collapsing these as ordinary duplicate records. The duplicate-payload review queue now labels these 9,921 rows as multiple topic-group records, not ordinary duplicate errors. Keep verdict, quality estimate, content rating and audience metadata attached. All group resources remain research-only pending audience/quality review.


## New candidate endpoint coverage and Linguabase sense reconciliation (2026-12-13)

The expanded normalization run 49040929969 still reports 771,594 schema-valid candidates, and now counts distinct non-target endpoint forms without exporting the forms: 144,163 unique forms across derivation, inflection and broad-family candidate kinds. Source-kind counts are 85,977 derivational forms (22 multiword), 11,220 inflectional forms (one multiword), 71,493 Linguabase core-family forms (14,594 multiword), and 8,030 CatVar forms. After kind-level overlap accounting, 58,548 are single-token broad-family forms; cross-kind overlaps are 1,206 derivation/inflection, 17,161 derivation/family and 8,852 inflection/family. These are unreviewed candidate forms, not additions.

Linguabase semantic normalization run 49039638506 passed with 0 schema failures and 3,122,884 candidate assertions (769,764 antonyms; 1,195,453 associations; 1,103,274 sense associations; 54,393 sense labels). Its 27,577 review items now distinguish 4,214 true sense-label mismatches against unambiguous inventories from 10,314 rows blocked by duplicated sense-inventory word keys (9,667 labels appear in conflicting duplicate rows; 647 appear in none). This replaces the earlier undifferentiated 14,528 unmatched-sense count. All outputs are aggregate-only or locator/hash-only; no raw payloads or production data were changed.


The corrected CSV member parser passed on all 72,802 categories rows: 3,623,325 full member entries parsed, every parsed count matched n_members, and the review queue was empty. The full category member field contains 679,490 occurrences of Boku target words spanning 10,745 unique target words. members_core and members_loose also parsed on all rows (1,329,096 and 1,353,059 entries respectively), but their target coverage remains withheld until subset reconciliation. A follow-up run now adds opposite_pairs topic_a_members/topic_b_members to target coverage scanning.


The follow-up grouping audit also validated all 5,443,845 category-antonym rating tokens across opposite_names and opposite_members as integers 1–7, with zero malformed tokens. After stripping the documented :rating suffix, opposite_members contains 793,609 Boku-target occurrences across 10,513 unique target words. In opposite_pairs, topic_a_members contains 835,118 target occurrences across 10,846 unique words, and topic_b_members contains 894,295 occurrences across 10,779 unique words. The grouping audit review queue remains empty.


## Latest verified normalization checkpoints (2026-12-13)

- General Boku-scoped normalization run 49042582108 passed: 10,993 target words; 771,594 schema-valid assertions; 2,758 review rows; Linguabase target-anchor mode retained 169,180 family edges and skipped 345,891 external-anchor rows. Aggregate-only artifact verified; no JSONL, no automatic approval, no production import.
- Separate Etymology-DB preview run 49042466253 passed: 330,467 schema-valid assertions, 9,319 endpoint review rows, zero schema failures, source commit/hash pinned. This is a separate candidate preview and must not be blindly added to the general assertion count because canonical overlap has not been resolved.
- Linguabase grouping-table audit script had a syntax/indentation defect after the earlier successful run. Fixed on research branch; run 49044959046 is pending artifact verification.


## Additional verified coverage and audit corrections (2026-12-13)

- Linguabase grouping audit run 49045089846 passed with zero review items. The three group tables contain 72,802 categories rows, 197,447 category-antonym rows and 162,942 opposite-topic-pair rows. Boku target coverage: categories members 679,490 occurrences / 10,745 unique target forms; category-antonym opposite_members 793,609 / 10,513; opposite_pairs topic_a_members 835,118 / 10,846 and topic_b_members 894,295 / 10,779. All 5,443,845 category-antonym rating tokens were valid integers 1-7. These remain group/topic associations, not direct lexical antonym edges.
- Corrected target-bearing row counters: 52,453 category rows, 144,192 category-antonym rows, and 146,672 opposite-pair rows contain Boku target members.
- Added per-row tier-overlap diagnostics for members_core and members_loose. The verified run found 11,245 core entries and 11,139 loose entries absent from the full members field, but source documentation does not promise subset inclusion. These are reported as overlap differences, not errors; no review items are created from this comparison.
- The separate Etymology-DB preview identifies 155,998 unique non-target English endpoint forms by hash (151,310 single-token, 4,688 multiword). These are unreviewed candidate endpoints, not new headwords.


## Branch isolation check (2026-12-13)

The research branch comparison is now 414 commits ahead and four commits behind main. The four main-only commits are Boku Pulse theme, Blue Graphite/Dim theme restoration, hybrid top-navigation/workspace changes, and hybrid navigation/workspace spacing refinement. No synchronization was performed; main and the live site remain separate.


- Category tier overlap audit run 49045613707 passed with zero review items. All 72,802 rows parsed for members, members_core and members_loose. Target coverage: full members 679,490 occurrences / 10,745 unique forms; core 462,694 / 10,497; loose 529,114 / 10,364. The two tiers are not strict subsets of each other or the full field; retain them as distinct group-membership views.


- Cross-source endpoint comparison: general normalization and Etymology-DB previews contain 210,989 unique non-target English endpoint-form hashes combined, with 89,172 overlapping hashes. The sets contain 192,263 single-token and 18,726 multiword forms. This is hash-only candidate coverage, not approved headwords; form overlap does not prove relation-pair equivalence.


## 2026-12-13 continuation: relation-pair reconciliation pipeline

Implemented on this research branch only:

- Added language-aware SHA-256 pair fingerprints to the shared relation-pair helper. Symmetric relations canonicalize endpoint metadata together with deterministic tie-breaking.
- General dataset normalization now emits `dataset-audit/relation-pair-hashes.json`, grouped by source and lineage, with typed-pair and endpoint-pair hashes only.
- Etymology-DB normalization now emits `etymology-db-normalization/relation-pair-hashes.json`. It includes only explicitly English-to-English pairs for comparison with the English morphology datasets; non-English endpoint rows remain in the existing normalized assertions and aggregate review process.
- Added an artifact comparator reporting cross-source pair overlaps among general datasets and between each general dataset and Etymology-DB.
- Added unit tests and CI workflows for pair hashing and artifact reconciliation. Latest observed test runs for both test suites completed successfully.
- Added a manual GitHub Actions workflow to download the two completed normalization artifacts and produce a hash-only reconciliation report.
- Updated the relation-pair contract with language policy, interpretation limits, and execution instructions.

Verification state at this checkpoint:
- General normalizer schema-validation step passed; full private Hugging Face normalization was still running.
- Etymology-DB schema/adapter self-test passed; full upstream download and normalization was still running.
- Earlier Etymology-DB attempt failed because the helper import assumed the repository root was on `sys.path`. The normalizer now has a script-directory fallback, and a fresh run was queued.
- Do not treat the pair-level overlap analysis as complete until both current normalization workflows finish successfully and the artifact reconciliation workflow is run.
- No lexical forms or raw assertions are written to the new pair-hash artifacts. No production dictionary or `main` branch changes were made.


Pair-fingerprint correction: canonicalized the English language spellings `en`, `eng`, and `English` to the same internal language key. This is necessary because the general datasets use `en` while Etymology-DB uses the label `English`. Added a regression test, and fresh normalization runs were queued against the corrected helper.


## 2026-12-13: Linguabase resource model contracts

Closed two schema-design gaps identified in the pipeline specification:

- Added `schemas/group-resource.schema.json` for topic groups, categories, category-antonym groups, and opposite-topic pairs. It preserves separate member pools, optional per-member 1-7 ratings, source order, headword/sense identity, and source quality/audience metadata. Group membership is explicitly not a lexical derivation or a direct antonym assertion.
- Added `schemas/clue-bundle.schema.json` for sense-aware Linguabase practice hints. It requires all 26 source clue fields, preserves raw clue value and trailing recommendation-star count separately, and requires an explicit audience-review status. It keeps `clue_DEF` distinct from dictionary definitions.
- Added fixture tests and a dedicated GitHub Actions workflow. These are contracts only: no clue text or group payloads were exported, no adapters were connected to WordCard, and no learner-facing content was approved.


## 2026-12-13 verification update

- Pair fingerprint unit tests passed after adding English-label canonicalization (en, eng, English).
- Artifact comparator tests passed after adding candidate-only versus review-status overlap separation, cross-general-source overlap, and shared-lineage reporting.
- Linguabase group/clue schema fixture tests passed.
- Etymology-DB normalization run 49048003613 passed with 330,467 schema-valid assertions, 9,319 review items, zero schema failures, and a first language-aware English-English pair artifact (213,064 unique typed pairs before the later validation-status split). That artifact is superseded for reconciliation by the status-aware rerun.
- Current status-aware Etymology-DB normalization rerun 49048533859 and refreshed general dataset normalization run 49048573438 were queued/running at the latest checkpoint. Use only their completed artifacts for final pair comparison.


Pair-fingerprint publication control: SHA-256 pair hashes are stable and potentially guessable, so they are not described as anonymization. Standalone general and Etymology-DB workflow artifacts now exclude relation-pair hash arrays. The integrated reconciliation workflow runs both normalizers in one runner, compares the local hashes, and uploads only aggregate overlap counts. This keeps pair-level fingerprints out of public workflow artifacts.


Research branch isolation recheck (2026-12-13): GitHub comparison reports 895 commits ahead of main and 13 commits behind main. No merge, rebase, cherry-pick, or main-branch write was performed.


Endpoint-hash publication control: the standalone general and Etymology-DB artifacts now exclude candidate-form hash arrays as well as relation-pair hash arrays. The integrated workflow computes both candidate-form overlap and relation-pair overlap locally, then uploads only the two aggregate reports. Hash arrays are stable fingerprints, not anonymization.


Deterministic graph packaging: added a local-only candidate graph builder with exact deduplication, separate validation statuses, symmetric/directional edge handling, full source/license/attribution provenance, and distinct lineage-group counting. It requires an explicit lexical-output flag and has synthetic fixture tests only. No real graph was exported or imported; packaging remains gated by human review and license decisions.


Latest standalone Etymology-DB preview run 49049347396 passed: 330,467 schema-valid assertions, 9,319 review items, zero schema failures, and 155,998 unique non-target English endpoint forms (hash-counted internally). Its public workflow artifact contains only aggregate preview/review files; neither candidate-form nor relation-pair hash arrays are included.


Candidate graph builder fixture CI passed in run 49050030560, including exact deduplication, shared-lineage counting, relation-kind separation, directional/symmetric behavior, validation-status separation, duplicate-ID conflict rejection, and conservative treatment of surface-form variants.


Candidate graph provenance refinement: source-specific POS labels are now preserved per source assertion in the provenance bundle, without being used to conflate or overwrite Boku POS. Latest graph test run 49050188667 passed.


## Integrated reconciliation completion

- General private-dataset normalization run 49049343711 passed with 771,594 candidate assertions, 10,993 target words, and aggregate-only output.
- Etymology-DB normalization run 49049347396 passed with 330,467 schema-valid assertions, 0 schema failures, 9,319 review items, and 155,998 unique non-target English endpoint forms.
- Integrated candidate-form and relation-pair reconciliation run 49049537793 passed. General/Etymology candidate endpoint forms overlap by 89,172 (union 210,989). Strict typed-pair overlap is zero across general sources; ordered and unordered endpoint-pair overlap metrics are reported separately, with unresolved Etymology pairs excluded from primary counts.
- MorphyNet/UniMorph share lineage and have 90,574 ordered endpoint-pair overlaps; these are not independent corroboration. The full source-level matrix and caveats are in the reconciliation results report.
- The integrated artifact contains only aggregate metrics. Candidate-form and relation-pair hash arrays were generated and compared locally, not uploaded.


## Automated research-stage completion checkpoint

The initial integrated dataset pipeline passed in run 49049537793. It has since been extended to preserve duplicate Linguabase definitions with explicit review statuses, include the full semantic assertion set in a runner-local graph audit, and report per-edge licence combinations. The revised integrated run 49058667667 has passed general, Etymology-DB and Linguabase semantic normalization. The local aggregate candidate graph audit is now running, followed by endpoint and relation-pair comparisons. Separate clue-bundle normalization has passed (49059699482); group-resource normalization is running (49060001914). The topic member-count audit and duplicate-payload/definition audits have also passed. Human-only gates remain: source-row/content review, conflicting duplicate/sense reconciliation, audience policy, licence/legal decisions, and final approval of graph edges. No production import or merge is authorized by this checkpoint.


## Source lineage and manifest integrity

The source manifest now represents UniMorph lineage per feature rather than assigning one lineage to the entire dataset. UniMorph English derivation rows share the MorphyNet/Fixie derivation lineage; UniMorph inflection and segmentation exports have separate feature-specific lineage groups. The manifest also records shared upstream dependencies, including the Wiktionary-derived relationship among MorphyNet, MorphoSeg and Etymology-DB. These upstream dependencies are not themselves proof that all datasets are identical or legally interchangeable. A new validator and five fixture tests enforce the eight-source inventory, pinned revision, attribution/licence fields, separate Etymology-DB data/code licences, CatVar's OSL review gate, non-public raw payload status, and non-authorized production import status. CI run 49052889253 passed; subsequent dependency metadata and tests are included in the latest branch commits and will be revalidated.


The source review queues now have a detailed triage report at `docs/DATASET_REVIEW_QUEUE_TRIAGE_2026-12-13.md`. It separates deterministic machine checks from decisions requiring source-row review, content/audience policy, or legal approval. It also records the extra MorphoSeg `val` file's 26,283 non-overlapping rows and 997 words absent from official splits, supporting continued exclusion.


Etymology-DB relation taxonomy audit: all 29 labels present in the Boku-scoped preview (330,467 rows) are now documented with counts and exact adapter treatment. The three group_* labels remain structural, the three cognate/doublet/etymological-related labels are symmetric, and other labels preserve source order. The ambiguous 84,491-row `has_prefix_with_root` label is retained verbatim and not guessed into prefix-root or suffix-root edges.


Candidate graph evidence-preservation refinement: each edge's provenance now retains the full normalized `evidence` object (including source_fields and source POS/morphology tags) and the `etymology` context when present. Synthetic CI coverage verifies these fields survive graph packaging; real source rows remain local-only and no graph has been exported.


Lineage-count interpretation: graph metrics now use `distinct_lineage_group_count`, not an `independent_lineage_count`. A distinct lineage group is a provenance partition only. It does not establish statistical or historical independence when two datasets share an upstream corpus such as Wiktionary.


MorphoSeg provenance follow-up: the audit now uses expanded Hugging Face file metadata. All five tracked files share the same dataset snapshot commit and timestamp; this does not establish the extra `val` file as an official split. The README does not name the extra filename, and its two-column schema plus 26,283 non-overlapping rows remain inconsistent with the official seven-column splits. The updated evidence and exclusion rationale are in `docs/MORPHOSEG_EXTRA_VAL_PROVENANCE_AUDIT_2026-12-13.md`.


Graph coverage expansion: the integrated aggregate graph audit now includes validated Linguabase antonym, ranked association and sense-association edges in addition to morphology, family, WordNet and Etymology-DB edges. Only validated semantic_relation assertions are written to a local runner JSONL; sense labels, duplicate-key rows and unmatched senses are excluded from the graph input. The JSONL is deleted before the aggregate-only artifact is uploaded.


Candidate graph audit refinements: exact cross-source edge overlap matrices are included for all statuses and candidate-only edges. Edge identity now includes source POS and Boku POS; source row locators are counted separately from identical source-payload hashes, and inconsistent hashes for the same dataset-version/file/row locator are rejected. Candidate graph builder and aggregate graph fixture suites passed in run 49055227982 and 49055227973.


Dataset direct-lineage groups and shared upstream dependencies are mapped in `docs/DATASET_LINEAGE_DEPENDENCY_MAP_2026-12-13.md`. This distinguishes same-lineage exports (MorphyNet/Fixie/UniMorph derivations) from separate but Wiktionary-dependent resources (MorphoSeg and Etymology-DB).


Source-manifest safeguard expansion: the validator now pins the reviewed licence identifier for each of the eight datasets, including CC BY 4.0 for Open English WordNet, CC0 1.0 for Linguabase, OSL 1.1 for CatVar, and the separate CC BY-SA 3.0 data / Apache 2.0 code declaration for Etymology-DB. Licence changes now fail manifest CI and require an explicit review.


Graph input scope refinement: local JSONL now contains only graph-eligible assertion kinds, reducing ephemeral payload size. Lexical definitions, segmentations, morpheme entries and standalone sense labels remain in their own audited pipelines and are explicitly declared as excluded from the graph report. CatVar remains excluded from lexical JSONL pending OSL-1.1 review while retaining its aggregate normalization/hash counts.


Verified CI checkpoints: source-manifest validation, including all eight pinned licence IDs and lineage safeguards, passed in run 49055559663. Candidate graph builder tests passed in run 49055227982; aggregate graph tests and direct CLI import check passed in run 49055227973. The expanded MorphoSeg file-history audit passed in run 49054494670. The integrated graph run is being rerun with graph-only JSONL filtering and the full Linguabase semantic relation input; its output is not yet verified.


## Additional provenance and release-gate work

- Audited current public Boku third-party notices against upstream repositories for the Simple English Dictionary and top-English word-list sources. Findings and exact reviewed commits are documented in `docs/THIRD_PARTY_NOTICE_GAP_AUDIT_2026-12-13.md`. The top-English compilation has an explicit CC BY 3.0 declaration in its upstream README. The Simple English Dictionary repositories carry MIT notices, but the repackaged corpus's upstream data provenance still needs rights confirmation. No notice or licence file was changed.
- Candidate graph metrics are being tightened to report licence-set combinations per exact edge and to call lineage groups provenance partitions, not independent evidence. This prevents misleading independence claims and helps isolate mixed-license candidate edges for legal review.


Third-party notice review was expanded: the active notices also lack the separate CMU Pronouncing Dictionary redistribution notice referenced by pysyllables. Exact CMU text was verified against `cmusphinx/cmudict` and drafted in the proposed-additions document. The Simple English Dictionary data chain's two MIT repository notices were verified, but the README's Dropbox repackaging origin means corpus rights remain a confirmation item. Active notices were not changed.


Linguabase semantic normalization run 49054718821 passed with 3,122,884 schema-valid assertions and zero failures. It contains 3,068,491 graph-eligible antonym, ranked-association and sense-association assertions plus 54,393 separate sense-label assertions. The review queue remains 27,577 locator/hash-only items; no lexical content was included in the artifact.


A machine-readable legacy third-party source manifest now pins the reviewed upstream revisions for the word-frequency, dictionary, syllable, POS and WordNet sources. Its validator enforces that missing notices, uncertain dictionary data rights and WordNet release-version discrepancies remain explicit. CI validation was added; this manifest does not grant licence clearance.


The remaining owner/legal/content decisions are tracked in `docs/DATASET_HUMAN_DECISION_REGISTER_2026-12-13.md`. It records why the current research outputs remain unapproved and what evidence is required before any production packaging.


Two existing notice gaps were closed on the research branch: the separate Carnegie Mellon University Pronouncing Dictionary redistribution notice and the top-English word-list CC BY 3.0 attribution are now included in `THIRD_PARTY_NOTICES.md`. The machine-readable legacy source manifest and validator now require both notices to remain present. The Simple English Dictionary/Tushar corpus remains on hold pending rights confirmation; no blanket MIT clearance is inferred.


The legacy source manifest validation CI passed after the CMU and top-English notices were added (run 49056305298). The candidate graph builder and aggregate graph audit CI also passed after licence-set handling was added (runs 49056198283 and 49056454262). A new aggregate test confirms that exact edges backed by multiple licences retain the complete licence set rather than collapsing it to a single source licence.


Latest graph tooling CI checkpoint on commit `07181558`: aggregate candidate graph audit tests passed in run 49056454262, including CLI import, strict edge identity, cross-source overlap, source-row/payload distinction, conflict rejection and privacy-safe aggregate output. The integrated full-data run 49056454301 is now processing the final graph-only inputs, including Linguabase semantic relations.


WordNet notice review was sharpened: `moos/wordnet-db` README identifies the bundled database as WordNet 3.1, but its bundled Princeton notice is headed WordNet Release 3.0. The package code's MIT licence is distinct from the database notice. This source-distribution discrepancy remains a rights-review item; the existing Princeton notice has not been replaced or reinterpreted.


The remaining owner/legal and private-source decisions are now consolidated into `docs/DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md`, prioritized into rights/distribution gates, source-content/linguistic review, and product-integration decisions. It lists explicit evidence, resolution criteria and blocked release areas; it does not mark any unresolved item as approved.


Definition-quality audit completed in run 49057441193. Core has 1,307 duplicate word-key groups across 2,639 rows: 18 groups repeat the same definition text, while 1,289 groups contain multiple distinct definitions (2,603 rows). Full fallback has 57 duplicate word-key groups across 117 rows, all with multiple distinct definitions. No normalization-equivalent-only groups were found. These 2,720 multi-definition rows may represent separate senses or alternatives, not conflicts. The current normalizer withholds all 2,756 duplicate rows; a follow-up change should preserve each definition as a separate candidate with row provenance while keeping review flags.


The two repository-level MIT notices for `nightblade9/simple-english-dictionary` and `tusharlock10/Dictionary` have now also been added to `THIRD_PARTY_NOTICES.md`, with both upstream revisions and a clear caveat about the Dropbox-origin corpus. The legacy manifest now tracks `notice_status` separately from `rights_status`, so a notice can be present while the underlying data-rights question remains unresolved. The validator and tests enforce that distinction.


Definition coverage impact: the prior general preview emitted 9,587 core and 42 full-fallback definition assertions. The completed audit shows that up to 12,385 target-scoped source rows are available; 2,720 of the currently withheld rows contain multiple distinct definition texts, and only 36 rows belong to exact repeated-definition groups. The all-rows-withheld policy is therefore too conservative for vocabulary coverage.


Linguabase definition duplicate audit run 49057441193 completed successfully. Core has 1,307 duplicate word-key groups: 18 are exact repeated-definition groups (18 excess rows), while 1,289 contain multiple distinct definition texts and remain review-only. Full-only fallback has 57 multi-definition duplicate groups and 42 unique fallback words. No normalization-equivalent case/whitespace variants were found. This confirms the existing 9,587 unique core + 42 unique full-only fallback = 9,629 definition-word output expectation, while retaining all ambiguous groups for review. Detailed breakdown added to the review triage document.


The definition duplicate classifier now verifies its source-row hashes match the general normalizer's existing contract. Its fixture suite passed in run 49057194028, and the full private-data audit passed in run 49058362825. Its 1,364-group locator/hash-only artifact was downloaded and inspected; it contains no raw words or definition text. The audit separates 18 exact repeated-definition groups from 1,289 core multi-definition groups and 57 full-fallback multi-definition groups; multiple distinct definitions are not assumed to be conflicts.


Linguabase duplicate payload analysis was refactored to use a pure, fixture-tested classifier. CI passed (run 49057452675), then the private audit reran successfully (run 49057468947) with the same 27,185 locator/hash-only review rows and table-by-table classification. The artifact was checked to contain no lexical forms or payload fields. Exact copies are identified but not deleted; conflicts remain review-only; topic groups remain distinct.


Linguabase semantic normalization rerun 49054718821 passed with 3,122,884 schema-valid assertions, zero schema failures and 27,577 locator/hash-only review items. It confirms the table-specific assertion totals and sense reconciliation reasons recorded in the triage document. The separate integrated graph workflow is additionally writing the semantic relation assertions to a temporary runner-local JSONL so they can be included in the aggregate graph; that raw file is deleted before the aggregate-only artifact upload.

The updated machine-readable source manifest, including the Linguabase definition duplicate caution and all eight pinned licence identifiers, passed validation in run 49057514289.


UniMorph segmentation structural audit tooling is now prepared for the two malformed rows at 222127 and 222128. The pure classifier distinguishes safe trailing-empty-field trimming from missing or extra nonempty fields; fixture and CLI compilation tests passed in run 49058015279. The private source-row audit is running separately and exports only hashes, locators and field-shape metadata.


UniMorph segmentation structural audit run 49058002958 scanned 649,594 rows. It confirmed that the two previously queued malformed records are genuinely short (two fields and three fields, respectively), and both source hashes match the prior queue. Neither is safe to repair automatically; no lexical fields were exported.

The UniMorph field audit completed in run 49058002958: 649,594 rows scanned; row 222127 has 2 fields and row 222128 has 3 fields. Both source hashes match the review queue, but both records are missing fields, not trailing-empty-column cases, so they remain excluded for human/source review.


The latest Linguabase duplicate payload audit (run 49058008228) now includes per-row conflict class and differing field names in the locator/hash-only queue. The artifact was verified to contain 27,185 rows without raw words or payloads; 60 rows belong to 30 exact-identical duplicate groups, while all other rows retain conflict/topic classifications. The pure classifier tests passed, and the private audit rerun passed.

The seven-table Linguabase duplicate-payload audit was rerun successfully in 49058008228, confirming the 27,185-item review queue and preserving the separate table-level conflict classifications. The uploaded artifact remains aggregate plus locator/hash-only review data.


The legacy-source manifest validator now checks the active `THIRD_PARTY_NOTICES.md` for required attribution/licence markers for each declared source, in addition to checking the machine-readable notice and rights statuses. CI passed after this extension (run 49058372829). It separately preserves the unresolved Simple English corpus-rights and WordNet version gates; a present notice is not treated as legal clearance.


Integrated run 49056454301 has now passed all three normalization stages: general private datasets, Etymology-DB, and Linguabase semantic relations. The combined graph audit is currently processing the local normalized assertions; endpoint and relation-pair comparisons and aggregate-only artifact upload remain queued behind that step. No lexical JSONL is included in the upload; the workflow deletes all three local JSONL files before artifact creation.


Cross-table Linguabase duplicate-key reconciliation: all 1,307 core definition duplicate word keys match all 1,307 duplicate keys in `vocabulary.core.parquet` (100% overlap using a canonical normalized key hash). The 57 full-fallback duplicate keys are outside the core vocabulary duplicate set. This supports preserving multiple definition rows instead of collapsing by word, while vocabulary score conflicts remain quarantined. The overlap does not establish row-level or sense-level pairing.


### Updated Linguabase definition assertion policy

The normalizer no longer discards duplicate definition rows. It computes a hash-only profile per normalized word key, emits every nonempty row with its own source locator/hash, and adds duplicate-group metadata. Exact repeated payloads are marked `unreviewed`; multiple distinct payloads are marked `insufficient_evidence` because no source sense ID is available. The 18 exact-repeat groups and 1,289 multi-definition core groups, plus 57 multi-definition full-only groups, remain review-only. A later presentation layer may deduplicate exact payloads only while preserving all provenance; no current production change is made.


The revised Linguabase definition retention policy is covered by CI (run 49058795843, success). It verifies unique rows, exact repeated payloads, multiple distinct payloads, and empty payload handling. The normalizer now preserves every nonempty duplicate definition row with a duplicate-group fingerprint and separate review status rather than discarding all rows for a repeated word key. The latest integrated run 49058667667 is validating the revised normalizer and will refresh aggregate counts.


## Clue-bundle normalization verified

Workflow run `49059699482` passed against pinned source revision `7251b0194967b607fb8126efce2d09b7c068e7ca`: 27,081 core and 33,016 full Boku-target bundles emitted, zero schema failures. Core has 1,528 duplicate (word, meaning) keys covering 3,083 rows; full has 5,952 duplicate keys covering 12,168 rows. There are 23 core and 41 full rows with no usable clue, plus 17 core and 27 full outlier/marker review rows. The locator/hash-only review queue contains 17,176 items across both tiers. All 60,097 bundles remain `needs_review` with audience review pending; no raw clue text or lexical forms were included in the artifact, and the local JSONL was deleted before upload.


Linguabase topic structural follow-up run `49059985465` passed: all 49,266 Boku-target topic rows have valid member counts, 2,842 repeated (headword,sense) groups are preserved as separate topic resources, and the review queue is empty. This is a structural count check only; it does not approve topic content or audience suitability.


The dedicated topic member-count audit passed (run 49059985465): all 49,266 Boku-target topic rows had valid member lists matching their `member_count`; 2,842 duplicate headword/sense groups remain separate, and the review queue was empty. The audit output contained no topic text or member forms. This is structural validation only, not audience/content approval.


Linguabase clue-bundle normalization preview run 49059699482 passed with zero schema failures. It emitted 27,081 core and 33,016 full target bundles, all audience-review pending; 17,176 locator/hash-only review items were produced. The artifact contains no clue text, meanings or lexical forms, and local JSONL was deleted before upload. The reason breakdown and outlier/redundancy counts are in the review triage document. The first preview attempt failed on incorrect source-field names; the actual pinned schema was verified and the corrected run passed.


Linguabase semantic normalization reference run `49054718821` passed with zero schema failures and 27,577 locator/hash review items. It emitted 769,764 antonym, 1,195,453 ranked-association, 1,103,274 sense-association and 54,393 sense-label assertions. Duplicate source-key rows and unmatched/ambiguous sense joins remain represented in the review queue; the current integrated run has passed the semantic normalization step and is aggregating the combined graph. These counts are a prior standalone checkpoint, not a substitute for the current integrated report.


Group-resource normalizer fixture CI passed in run 49060866993, including distinct membership tiers, CSV parsing, invalid member handling, count-mismatch handling, opposite-topic roles and duplicate topic row identity. The private source preview remains in progress; its artifact will contain only aggregate counts and locator/hash review items.


Graph identity hardening: candidate edge identity now includes both source-provided POS labels and Boku POS labels on each endpoint. A synthetic regression test ensures otherwise-identical edges with differing source POS are not merged. The graph audit uses the same identity function, so this rule applies to aggregate comparisons as well.


## Integrated graph audit verified

Integrated workflow run `49058667667` passed all normalization, graph-audit and relation-comparison steps. Its aggregate graph report contains 4,040,248 input assertions, 3,982,766 unique exact edges, 3,973,513 candidate-status edges and 9,253 review-status edges (2,180 conflict; 7,073 insufficient evidence). There are zero accepted/rejected edges and no exact cross-source edge overlap. All edges have one source dataset and one lineage in this snapshot. CatVar remains excluded pending OSL 1.1 review. Full metrics and caveats are in `docs/CANDIDATE_GRAPH_AGGREGATE_AUDIT_2026-12-13.md`. This is the historical graph baseline before the semantic duplicate-preservation update. The updated normalizer now retains duplicate source-key rows and unresolved non-empty sense joins as `insufficient_evidence`; standalone and integrated verification are in progress.


## Revised integrated graph audit completed

Integrated run 49058667667 passed all stages and uploaded the aggregate-only artifact. It processed 4,040,248 graph-eligible assertions into 3,982,766 unique exact edges: 3,973,513 candidate and 9,253 review-only (2,180 conflict; 7,073 insufficient evidence), with zero accepted/rejected edges. The graph includes 3,300,997 semantic relations, 305,625 etymology edges, 184,213 derivations, 158,477 broad-family candidates and 33,454 inflections. No exact edge had support from multiple datasets or lineage groups; no exact cross-source edge overlap was found. All exact edges had a single source licence ID in this snapshot: CC0-1.0 3,225,447, CC BY-SA 3.0 523,292 and CC BY 4.0 234,027. These are provenance metrics, not licence compatibility decisions or editorial approvals. The full report is `docs/CANDIDATE_GRAPH_AGGREGATE_AUDIT_2026-12-13.md`.


Branch isolation checkpoint after the integrated graph audit: `research/dataset-integration-2026-12-12` remains diverged from `main` (907 commits ahead, 15 behind). No merge, rebase or main-branch write was performed. Do not synchronize the branch automatically.


Semantic duplicate preservation update: the Linguabase semantic normalizer now retains duplicate word, word-axis, word-sense and duplicate sense-inventory rows as separate `insufficient_evidence` assertions, rather than dropping them from the normalized graph input. Missing or mismatched sense joins are likewise retained as review-only assertions when a nonempty source label exists. Empty labels, malformed list items and self-relations remain locator/hash review items without fabricated edges. Assertion identity now includes sense ordinal so repeated labels within one source row cannot collide. Fixture CI passed; standalone semantic normalization and the next integrated reconciliation are running to verify real-source schema validity and aggregate counts.


## Linguabase group-resource normalization verified

Run `49060001914` passed against pinned revision `7251b0194967b607fb8126efce2d09b7c068e7ca`: 465,485 Boku-target group resources emitted and schema-validated with zero failures and zero malformed-row review items. Counts: 49,266 topic groups; 52,453 full category groups; 34,535 core category groups; 38,367 loose category groups; 144,192 category-antonym groups; 146,672 opposite-topic pairs. All remain `needs_review` with audience approval pending. The workflow did not write a lexical JSONL file; its uploaded artifact contains only aggregate counts and an empty locator/hash-only review queue.


## Latest progress checkpoint (2026-12-13)

The grouping-resource preview is now complete and documented. Workflow run [49060001914](https://github.com/Bukoooooo/Boku/actions/runs/49060001914) emitted 465,485 schema-valid resources with zero schema failures and zero structural review-queue items. This is not content or audience approval; every resource remains review-only. The human-review register and dedicated audit document have been updated.

The historical MorphoSeg extra `val` file's exact SHA-256 identity and upstream historical commit are now pinned in the source manifest, and manifest CI passed in runs 49062925382 and 49063085149. It remains excluded from canonical current splits and is retained only as a separate historical research resource.

Historical checkpoint note: at the time of this entry, the duplicate-preservation implementation was awaiting full-data verification. That verification was subsequently completed by integrated run 49061565381; the current results are documented below.

Historical research completion checkpoint: **71%**. This is a planning estimate, not a record-coverage percentage. Human/legal decisions, content review, final current-version graph verification and consolidated reporting remain outstanding. No production import, merge, deployment or `main` modification is authorized.


Semantic duplicate-preservation standalone verification passed in run `49061474221`: zero schema failures, 32,264 locator/hash review items, 658,942 review-only assertions preserved, and 3,122,884 candidate assertions unchanged. The updated semantic report is in `docs/LINGUABASE_SEMANTIC_DUPLICATE_PRESERVATION_2026-12-13.md`. Historical checkpoint note: the integrated rerun `49061565381` was still running when this paragraph was first written; it subsequently passed graph aggregation, endpoint and relation-pair comparisons, and aggregate artifact upload. See the latest integrated reconciliation milestone below.


## Duplicate-preserving semantic normalization checkpoint (2026-12-13)

The updated Linguabase semantic normalizer completed its standalone pinned-source preview in [workflow run 49061474221](https://github.com/Bukoooooo/Boku/actions/runs/49061474221). It emitted 3,781,826 schema-valid assertions with zero schema failures: 3,122,884 candidate-status and 658,942 insufficient-evidence assertions. It retained duplicate word, word-axis, word-sense and sense-inventory source rows with review status rather than discarding them; unresolved non-empty sense joins are also retained as insufficient evidence. The locator/hash-only review queue now contains 32,264 items. The artifact was inspected and contains no raw lexical forms or semantic payloads; no automatic approval occurred.

The updated source manifest records the semantic, clue and group-resource preview metrics and validates count arithmetic and privacy/review gates in CI (run 49063623590, success). The integrated rerun was pending at this historical checkpoint; it has since completed successfully.

Historical research completion checkpoint: **73%**. This remains a planning estimate. Integrated graph verification, final cross-dataset comparison refresh, consolidated reporting, and human/legal/content decisions remain outstanding.


MorphoSeg source-manifest validation run `49063772977` passed after pinning the historical `val` file's exact upstream SHA-256, commit, path and current-config exclusion status. The manifest now requires the historical file to remain separate and unexported until its role is clarified.


The integrated rerun `49061565381` has now passed all three private normalization steps, including the expanded Linguabase semantic normalizer with 658,942 review-only assertions. The combined aggregate graph audit is running; endpoint and relation-pair comparisons follow it.


## Latest integrated reconciliation milestone (2026-12-13)

Integrated run [49061565381](https://github.com/Bukoooooo/Boku/actions/runs/49061565381) completed successfully. It passed fixture validation, all three private normalization stages, aggregate candidate graph construction, candidate endpoint-form comparison, relation-pair comparison and aggregate-only artifact upload.

The refreshed graph contains 4,685,550 input assertions, 18,965 non-edge/structural assertions skipped, 4,666,585 edge assertions and 4,628,037 unique exact edges. Of these, 3,973,513 are candidate-status and 654,524 are review-status (2,180 conflict; 652,344 insufficient evidence). Accepted and rejected edges remain zero. Compared with the pre-preservation baseline, candidate edges are unchanged and 645,271 additional unique review edges are retained. This verifies the intended duplicate-preserving semantic update.

The current artifact `boku-relation-pair-reconciliation-summary` (ID 16656025171) was downloaded and inspected. It contains only three aggregate JSON reports, with no lexical forms or raw source payloads. The endpoint and relation-pair comparison results match the prior comparison checkpoint; the current run is now the controlling integrated evidence.

Updated reports:
- `docs/CANDIDATE_GRAPH_AGGREGATE_AUDIT_2026-12-13.md`
- `docs/RELATION_PAIR_RECONCILIATION_RESULTS_2026-12-13.md`
- `docs/DATASET_RESEARCH_SYNTHESIS_2026-12-13.md`

Current estimated research completion: **80%**. The final cross-document and completion-gate audit is complete; all ten automated research gates pass. Remaining work is controlled source-row linguistic/content review, rights/distribution decisions and explicit product-owner decisions. These remain separate from automated research completion. No production import, merge, deployment or `main` modification is authorized.


## Private review validator end-to-end privacy checkpoint (2026-12-13)

Added a command-line integration test for the private human-review decision validator. The test runs the actual CLI against a synthetic private JSONL fixture containing one valid decision and one malformed private line, then checks the aggregate summary and verifies that private locator/hash/rationale/evidence values and malformed payload text are absent from stdout, stderr and the summary file. The first two CI attempts exposed test-fixture construction mistakes; both were corrected without changing validator behavior. The latest dedicated workflow [49069707797](https://github.com/Bukoooooo/Boku/actions/runs/49069707797) passed all ten tests, including both successful CLI execution and malformed-input privacy behavior. No real private source rows or decisions were used. The research branch remains isolated; no production import, merge, deployment or `main` modification occurred.


## Private review validator output-path protection (2026-12-13)

A further safety issue was closed: the CLI now refuses to write its aggregate summary to the same resolved path as either the private decision JSONL or the schema file. This prevents an accidental output-path choice from destroying the original review input or schema. A dedicated end-to-end test verifies both collisions return an argument error and leave the protected file byte-for-byte unchanged. The full validator suite passed in [workflow run 49069923920](https://github.com/Bukoooooo/Boku/actions/runs/49069923920). This is a tooling safety improvement only; it does not change any source-row decisions or the 80% project estimate.


## Linguabase grouping-table audit rerun closed (2026-12-13)

The repaired grouping-table audit rerun [49044959046](https://github.com/Bukoooooo/Boku/actions/runs/49044959046) succeeded. Its artifact was downloaded and independently inspected (artifact ID 16645754903; SHA-256 `e97f1dca8436561b2c3397ba1e264df9762752604dcafd3c10fc4b7a244a3deb`). It covered 72,802 category rows, 197,447 category-antonym rows and 162,942 opposite-pair rows; all three tables reported zero duplicate full rows. The locator/hash-only member-parse review queue contained zero items. The artifact contained aggregate statistics only, with no raw category names, words or source rows. This closes the earlier stale “rerun in progress” note. It does not resolve audience suitability, licensing or product decisions and does not change the overall 80% estimate.


## Private-review validator hard-link protection (2026-12-13)

A further filesystem safety gap was closed: a summary path that is a distinct hard link to the private input JSONL or schema is now rejected using same-file identity checks, in addition to resolved-path checks for direct paths and symlinks. A dedicated hard-link collision test confirms that both path names retain the original bytes. GitHub Actions run [49070449353](https://github.com/Bukoooooo/Boku/actions/runs/49070449353) passed all 12 validator tests (0.675 seconds), including hard-link collisions for both the input JSONL and schema. This is tooling safety only; no private review decisions were created or approved.


## Current branch-isolation recheck (2026-12-13)

A fresh GitHub compare reports `research/dataset-integration-2026-12-12` is **1,128 commits ahead and 25 commits behind `main`**. Current main head: `23aefcd7559acd93e51a6ee930ebb24e07009e64`; merge base: `0f0f96d01d38cfa806ff9b3550865b77b8f26e63`. The branch remains intentionally divergent. No merge, rebase, cherry-pick, deployment or write to `main` was performed. The 24 main-only commits are deliberately not pulled into this research branch; synchronization remains an explicit owner decision.


## Validator fixture correctness follow-up (2026-12-13)

The hard-link collision test fixture was corrected to write a real JSONL newline rather than a literal backslash-n sequence. This makes the protected input a valid JSONL record before the CLI's early path-collision rejection. The updated dedicated workflow [49070656034](https://github.com/Bukoooooo/Boku/actions/runs/49070656034) passed all 12 tests (0.506 seconds). Both input-file and schema hard-link cases remain covered. No private review decisions or source rows were used.


## Candidate graph output-path protection (2026-12-13)

A safety review found that the local lexical candidate graph builder and the aggregate graph auditor could write their outputs over an input normalized JSONL if the same path (or a hard-link alias) was supplied. Both CLIs now resolve and compare output paths against every input, including same-file checks for existing hard links, and refuse collisions before reading/writing. Regression tests cover direct-path and hard-link collisions for both tools. The candidate-graph workflow [49070910811](https://github.com/Bukoooooo/Boku/actions/runs/49070910811) passed 20 graph-builder tests and 11 aggregate-audit tests (31 total). This protects local normalized evidence from accidental destruction; it does not change graph contents or approvals.


## Private decision JSON strictness (2026-12-13)

The private decision validator now parses JSON with duplicate-key rejection for both schema and decision objects. Previously, standard JSON parsing silently retained the last duplicate key, which could make a status or identity ambiguous. An end-to-end regression test confirms duplicate-key decision records fail safely and their private values are not echoed into output. The initial duplicate-key regression run [49071808033](https://github.com/Bukoooooo/Boku/actions/runs/49071808033) passed 14 tests. It was superseded by the expanded private decision-validator run [49084563501](https://github.com/Bukoooooo/Boku/actions/runs/49084563501), which passed all 22 tests, including pseudonymous reviewer accountability, exact source-queue matching and protected source-queue path checks. No real review decisions were processed.


## Hash-audit output-path protection (2026-12-13)

The same input-preservation check has been added to the relation-pair fingerprint auditor, candidate-endpoint hash comparator, and relation-pair artifact comparator. Each now rejects an output path that resolves to either input, including existing hard-link aliases, before loading or writing. The relation-pair fingerprint unit workflow [49071004106](https://github.com/Bukoooooo/Boku/actions/runs/49071004106) passed after the fingerprint auditor change; the relation-pair artifact test workflow [49071043708](https://github.com/Bukoooooo/Boku/actions/runs/49071043708) passed after its comparator change. The endpoint comparator and candidate-form overlap CLI collision regressions are included in the integrated workflow's fixture step, pending the current run's completion.


## Normalizer output-path safety (2026-12-13)

A further audit found that both the general private-dataset normalizer and the Etymology-DB normalizer opened optional JSONL output paths without checking whether the path referred to a source/configuration file or a fixed aggregate output. Added shared helper `research/datasets/safe_output_path.py` to reject direct, symlink and hard-link aliases, and integrated it into both normalizers. The protected paths include Boku target inputs, the assertion schema, and the normalizers' fixed report/hash/queue outputs. Four dedicated tests passed in workflow [49072191777](https://github.com/Bukoooooo/Boku/actions/runs/49072191777). The integrated reconciliation workflow was restarted after these changes; earlier long-running attempts were cancelled by the workflow's concurrency policy as successive commits triggered newer runs. That run was superseded by the successful integrated reconciliation [49076355475](https://github.com/Bukoooooo/Boku/actions/runs/49076355475), which is recorded in the latest checkpoint below.


## Latest integrated and Linguabase preview checkpoint (2026-12-13)

The three previously pending workflows have now completed successfully: integrated relation-pair reconciliation [49076355475](https://github.com/Bukoooooo/Boku/actions/runs/49076355475), clue-bundle preview [49076414445](https://github.com/Bukoooooo/Boku/actions/runs/49076414445), and group-resource preview [49076419049](https://github.com/Bukoooooo/Boku/actions/runs/49076419049). Their dedicated normalizer tests [49076414500](https://github.com/Bukoooooo/Boku/actions/runs/49076414500) and [49076419047](https://github.com/Bukoooooo/Boku/actions/runs/49076419047), plus shared output-path safety tests [49076355492](https://github.com/Bukoooooo/Boku/actions/runs/49076355492), also passed.

The latest integrated graph still reports 4,628,037 unique edges (3,973,513 candidate and 654,524 review-only), with zero accepted/rejected. The clue preview emitted 60,097 bundles, all pending audience review, with 17,176 locator/hash-only review items and zero schema failures. The group preview reported zero schema failures and zero structural review-queue items, but all resources remain `needs_review` and audience review is pending. Artifact contents and SHA-256 digests were independently checked; see [the detailed checkpoint report](LINGUABASE_PREVIEW_AND_RECONCILIATION_2026-12-13.md).

The current branch compare is **1,137 commits ahead and 29 behind `main`**. No synchronization or production action was taken. Overall project progress remains **80%** because human linguistic/content review, rights/distribution decisions and product-owner approvals remain open.


## Review documentation refresh (2026-12-13)

Refreshed the queue index, queue triage, action register and group-resource audit to point to the latest verified previews and preserve the distinction between structural validation and human approval. The queue index now points to clue run 49076414445 and group run 49076419049; integrated graph evidence points to run 49076355475. Artifact-level details and digests remain centralized in `docs/LINGUABASE_PREVIEW_AND_RECONCILIATION_2026-12-13.md`. The branch compare immediately before this five-document refresh was 1,142 commits ahead and 29 behind `main`; the refresh is documentation-only. No merge, rebase, deployment, production import or `main` write was performed. Project estimate remains 80%; human review, rights and owner decisions remain open.


## Private human-review batch preparation added (2026-12-13)

Added `research/datasets/prepare_private_review_batches.py` with focused tests and a dedicated CI workflow. It accepts local JSON, JSONL or an `items` wrapper, groups records by dataset/version/source file/reason bucket/tier, and creates deterministic batches capped at 50 items. The output allowlist retains only source identity metadata needed by a reviewer; arbitrary input fields are discarded. The aggregate manifest contains no row locators or source hashes, and output paths are guarded against overwriting the input queue. Focused workflow [49081389773](https://github.com/Bukoooooo/Boku/actions/runs/49081389773) passed all 9 tests. The first test attempts exposed and corrected a one-record JSONL parsing edge case; the final run passed after the correction.

The batcher is preparation tooling only. No private queue was processed in this turn, no reviewer decisions were created, and no source payload was copied. The execution plan and private review protocol now document its use. Overall progress remains **80%** because the remaining work is primarily qualified human review, rights/distribution decisions and product-owner choices, not additional automated queue plumbing. The research branch remains isolated; no merge, rebase, deployment, production import or `main` write was performed.


## Private review batcher hardening (2026-12-13)

A follow-up security review found that the initial batcher accepted duplicate JSON object keys, passed through arbitrary queue status strings, and could leave a partially written output directory after an I/O failure. The batcher now rejects duplicate keys in JSON and JSONL, validates metadata types and bounds, restricts queue statuses to known pending states, validates reason metadata, and writes to a temporary staging directory before atomically publishing the completed batch directory. Failed exports clean up staging output. No queue payloads or review decisions were processed. The updated focused workflow [49081865386](https://github.com/Bukoooooo/Boku/actions/runs/49081865386) passed all 15 tests, including new malformed-input and simulated-write-failure regressions. Documentation was updated in `docs/PRIVATE_REVIEW_BATCH_PREPARATION_2026-12-13.md`. Overall progress remains **80%**; this improves review tooling but does not complete human, rights or owner decisions. The work remains on the research branch only.


## Distribution-model decision brief prepared (2026-12-13)

Prepared `docs/DATASET_DISTRIBUTION_MODEL_DECISION_BRIEF_2026-12-13.md` and linked it from the human decision register. It compares bundled offline data, served data, internal/research-only use and downloadable source-partitioned packages. The brief records the actual blockers (CC BY-SA characterization, CatVar OSL 1.1, Dropbox-origin Simple English corpus rights, WordNet release mismatch, and editorial approval) and recommends keeping the current research-only boundary until an owner-selected model and qualified rights review are in place. No distribution model was selected on the owner's behalf, and no licence, export, website, merge or production setting was changed. This is decision preparation, not rights clearance.


## Private decision-summary output hardening (2026-12-13)

The private human-review decision validator now refuses to overwrite any existing summary destination, including symlink destinations, and uses temporary-file staging plus atomic no-overwrite publication. This closes a gap where a user could accidentally replace an unrelated existing file with aggregate output. The shared output-path guard also protects the private decisions input and schema from direct, symlink and hard-link aliases. Dedicated workflow [49082086451](https://github.com/Bukoooooo/Boku/actions/runs/49082086451) passed all 16 tests, including existing-output and symlink-target preservation. No private decision files were processed, and no review decisions were created. This is tooling hardening only; overall research completion remains **80%**.


## Private review queue identity validation tightened (2026-12-13)

The batcher now treats the dataset/version/source-file/source-row locator as the unique source-row identity, so a repeated locator cannot slip through merely by presenting a different hash. An explicitly empty status or malformed explicit reason code is rejected rather than silently falling back. The updated batcher suite [49082184572](https://github.com/Bukoooooo/Boku/actions/runs/49082184572) passed all 19 tests. The earlier validator hardening suite [49082086451](https://github.com/Bukoooooo/Boku/actions/runs/49082086451) passed all 16 tests. The private review protocol and batcher guide now reflect these safeguards. No private queue was processed and no review decisions were created; overall research completion remains **80%**.


## Private review batch integrity verification (2026-12-13)

Added `research/datasets/verify_private_review_batches.py` and focused regression tests. The verifier independently checks prepared private batch directories against their manifest: exact file inventory, privacy flags, strict item allowlist, hashes, pending statuses, batch size, homogeneous grouping, canonical order, deterministic batch IDs, unique source-row identities across batches, and manifest totals/descriptors. It emits aggregate-only results and does not read source payloads or make decisions. The dedicated workflow [49082584664](https://github.com/Bukoooooo/Boku/actions/runs/49082584664) passed all six tests, including tampered-manifest, tampered-hash, unexpected-payload and cross-batch duplicate-identity cases, plus multi-group deterministic-offset verification. Earlier failed CI attempts exposed syntax and initialization defects in the new verifier; these were corrected, and the cited successful run is on the corrected branch head. No private queue was processed and no reviewer decisions were created. This improves pre-handoff integrity assurance only; it does not complete linguistic review, rights clearance or owner approvals. Overall research completion remains **80%**.


## Review-decision identity integrity fix (2026-12-13)

A focused audit found that the private decision validator's duplicate key included the source-record hash. That would have allowed two decisions for the same dataset/version/file/row locator and policy version to coexist if the supplied hash differed. This was corrected: the stable row locator plus pinned dataset identity and policy version define decision identity; the SHA-256 remains a separate integrity check and cannot create a second decision for the same row. A regression test exercises the changed-hash case. The updated private decision workflow [49084157402](https://github.com/Bukoooooo/Boku/actions/runs/49084157402) passed all 17 tests. The private review protocol now documents this rule. No private queue or reviewer decisions were processed or created. This closes a validator correctness gap, not a human-review or legal gate. Overall project estimate remains **80%**.


## Original private queue to batch reconciliation (2026-12-13)

Extended the batch verifier with an optional `--source-queue` mode. In addition to validating the batch directory and manifest, it now normalizes the original private queue using the same rules as the batch preparer and requires an exact match for each dataset/version/file/row locator, source SHA-256, reason bucket, status and tier. This closes the gap where a batch set could be internally consistent but still omit, alter, add or stale a row relative to its source queue. Tests cover exact matching and changed-hash tampering; the passing workflow [49084271193](https://github.com/Bukoooooo/Boku/actions/runs/49084271193) completed all 8 tests. The verifier reports aggregate results only. A first regression run exposed a malformed test fixture newline, which was corrected before the cited successful run. No private queue was actually processed, no reviewer decisions were created, and no content was approved. Overall project estimate remains **80%**.


## Strict private batch directory boundary (2026-12-13)

The private batch verifier now rejects symlinked manifests/batch files, unexpected files and subdirectories. A valid handoff directory must contain exactly the manifest plus the batch files enumerated by it. This avoids silently including unrelated private artifacts or following paths outside the prepared directory. The updated verifier workflow [49084338342](https://github.com/Bukoooooo/Boku/actions/runs/49084338342) passed all 10 tests, including the new filesystem-boundary cases. The source queue and generated batch files remain private; no review queue was processed and no content decision was made. Overall project estimate remains **80%**.


## Private decision-to-source queue binding (2026-12-13)

Extended `validate_private_review_decisions.py` with optional `--source-queue` validation. When enabled, each decision must match an exact dataset/version/file/row-locator/source-hash tuple from the original private queue. Unqueued locators, changed hashes and duplicate source-row identities in the source queue are rejected. The validator still emits aggregate-only summaries; no source identifiers, rationale or lexical payloads are published. Regression coverage includes direct function checks and CLI rejection of a changed source hash. Workflow [49084443055](https://github.com/Bukoooooo/Boku/actions/runs/49084443055) passed all 20 private decision tests. This guards against fabricated or stale decision references; it does not validate the linguistic truth of a reviewer's conclusion. No private queue was processed and no human decisions were created. Overall project estimate remains **80%**.


## Source-queue overwrite protection in decision validation (2026-12-13)

The decision validator's output-path guard now protects the original private source queue as well as the decision JSONL and schema. A summary path that aliases the source queue through a direct path, symlink or hard link is rejected before processing. Regression coverage confirms the original queue remains byte-for-byte unchanged. Updated private decision CI [49084499418](https://github.com/Bukoooooo/Boku/actions/runs/49084499418) passed all 21 tests. The decision validator now supports exact source-row/hash binding while preserving aggregate-only output. No private queue was processed and no reviewer decision was created. Overall project estimate remains **80%**.


## Pseudonymous reviewer accountability (2026-12-13)

The private human-review decision schema now requires a stable pseudonymous `reviewer_ref` in addition to the reviewer role. The schema explicitly prohibits storing real names, email addresses or other direct personal identifiers in this field. This supports traceable reviewer accountability while keeping direct identity details out of the decision record; any identity mapping, if needed by the project owner, must remain separately controlled and private. Regression coverage includes missing-reference rejection. Workflow [49084563501](https://github.com/Bukoooooo/Boku/actions/runs/49084563501) passed all 22 decision-validator tests. No reviewer has been assigned and no decisions were created. Overall project estimate remains **80%**.


## Strict batch manifest numeric types (2026-12-13)

The private batch verifier now rejects booleans and non-integer values in manifest totals and per-batch item counts. This prevents Python's boolean/integer equality behavior from allowing a tampered `true` count to pass as numeric one. The regression suite passed all 12 tests in [workflow 49084632079](https://github.com/Bukoooooo/Boku/actions/runs/49084632079). No private records or reviewer decisions were processed. Overall project estimate remains **80%**.


## Latest private-review integrity checkpoint (2026-12-13, 11:32 +03:00)

The private review handoff tooling has received a further source-evidence and filesystem-integrity pass. The decision validator now requires a pseudonymous reviewer reference, binds decisions to the exact original queue tuple when `--source-queue` is supplied, treats the stable source-row locator (not the hash) as part of decision identity, rejects duplicate JSON keys, and protects the original queue, decision input and schema from summary-output path collisions. Its latest focused workflow [49084563501](https://github.com/Bukoooooo/Boku/actions/runs/49084563501) passed 22 tests.

The batch integrity verifier now independently reconciles every prepared batch row against the original private queue, rejects extra/missing/altered/stale rows, enforces an exact directory inventory, rejects symlinks and unexpected entries, and requires true integer manifest counts rather than booleans. Its latest workflow [49084663864](https://github.com/Bukoooooo/Boku/actions/runs/49084663864) passed. No private queue has been processed, no reviewer has been assigned, and no human decisions have been created. These controls make future review handoffs safer but do not count as linguistic, audience or legal review.

Current branch comparison: **1,224 commits ahead and 31 behind `main`** (diverged). All work remains on `research/dataset-integration-2026-12-12`; no merge, rebase, deployment, production import or `main` write has occurred. Overall project estimate remains **80%**; automated research-completion gates remain **10/10 passed**.


## Source-manifest validator robustness checkpoint (2026-12-13)

A defensive review found that malformed manifest JSON structures (for example, a non-object top-level value, non-object source entries, malformed snapshot metadata or invalid nested lineage/taxonomy structures) could raise runtime exceptions instead of returning actionable validation errors. Both the eight-dataset source manifest validator and the legacy third-party manifest validator now reject these malformed structures cleanly. Regression workflows passed: [dataset source manifest validation 49087774338](https://github.com/Bukoooooo/Boku/actions/runs/49087774338), **16 tests passed**; [legacy source manifest validation 49087790342](https://github.com/Bukoooooo/Boku/actions/runs/49087790342), **5 tests passed**. These checks improve failure handling and do not change any source licence status or grant rights clearance.

Latest branch comparison after these commits: **1,230 commits ahead and 31 behind `main`**. The branch remains research-only and intentionally divergent. Overall project estimate remains **80%**; automated research-completion gates remain **10/10 passed**.


## Duplicate-key protection for provenance manifests (2026-12-13)

A further evidence-integrity check identified that JSON parsers normally accept duplicate object keys and silently keep the last value. For provenance and licence manifests, that could obscure conflicting declarations in a reviewed file. Both the eight-dataset manifest CLI and legacy third-party manifest CLI now reject duplicate JSON keys at any nesting depth before validation. Regression coverage passed: [dataset source manifest workflow 49090916451](https://github.com/Bukoooooo/Boku/actions/runs/49090916451), **17 tests passed**; [legacy source manifest workflow 49090929175](https://github.com/Bukoooooo/Boku/actions/runs/49090929175), **6 tests passed**. No manifest content or rights status was changed by this safeguard.

Latest branch compare: **1,237 commits ahead and 31 behind** `main`; research-only isolation remains intact. Overall project progress remains **80%**; the ten automated research gates remain passed. Human linguistic/audience review, rights clearance and product-owner authorization remain outstanding.


## Provenance manifest schema-edge-case validation (2026-12-13)

The source manifest validators received another defensive pass. Source IDs must now be non-empty strings, missing Etymology-DB licence identifiers produce validation errors instead of a runtime exception, and malformed relation taxonomy lists are rejected safely. Regression CI: [eight-source manifest workflow 49091058439](https://github.com/Bukoooooo/Boku/actions/runs/49091058439), **19 tests passed**; [legacy source manifest workflow 49091035088](https://github.com/Bukoooooo/Boku/actions/runs/49091035088), **7 tests passed**. One intermediate test run failed because a regression assertion still expected the old taxonomy-object error after the test was narrowed to a malformed list; the assertion was corrected and the latest run passed. No source manifest facts or rights decisions changed.

Latest branch comparison: **1,244 commits ahead and 31 behind** `main`. The research branch remains isolated. Overall project estimate remains **80%**; ten automated research gates remain passed, while human linguistic/content review, rights clearance and owner authorization remain open.

## Cross-register reconciliation checkpoint (2026-12-13)

The current evidence and queue-count consistency review is recorded in [`DATASET_REGISTER_RECONCILIATION_2026-12-13.md`](DATASET_REGISTER_RECONCILIATION_2026-12-13.md). It refreshes the latest manifest, private-review and integrated graph run references; confirms that overlapping queue counts are not additive; and preserves all human, rights, audience and product-owner decisions as unresolved. Branch compare at the start of this documentation reconciliation: 1,248 ahead and 31 behind `main`; the reconciliation itself then added documentation-only commits. No merge, rebase, deployment, production import or `main` write occurred.


## Duplicate provenance declaration rejection (2026-12-13)

Hardened `validate_source_manifest.py` against duplicate entries that could be hidden by dictionary/set reconciliation: repeated UniMorph feature-lineage declarations and repeated Etymology-DB symmetric/structural relation labels are now rejected, as are non-string labels in those declarations. Added regression tests for the duplicate cases. The final research source-manifest workflow [49098193051](https://github.com/Bukoooooo/Boku/actions/runs/49098193051) passed **26 tests**. Two intermediate CI attempts exposed test-message expectation mismatches; those assertions were corrected and the final run passed. No source declarations, lineage assignments, licence statuses or approvals were changed. Overall project estimate remains **80%**; human linguistic/content review, rights clearance and product-owner authorization remain outstanding.


## Normalizer provenance and CatVar export-gate hardening (2026-12-13)

Removed the `ALLOW_OSL_CATVAR_EXPORT` runtime override: CatVar graph assertions are now unconditionally blocked from the general normalizer's optional JSONL output while OSL 1.1 review is pending. Aligned attribution constants across the general, Etymology-DB and Linguabase normalizers with the reviewed manifest. Added AST-based consistency tests for source licence identifiers, attribution and lineage. UniMorph's dataset-level lineage remains `mixed`; each derivation, inflection and segmentation call is checked against its distinct manifest lineage. Focused CatVar/export tests passed in [49098770775](https://github.com/Bukoooooo/Boku/actions/runs/49098770775). Integrated workflow [49098774693](https://github.com/Bukoooooo/Boku/actions/runs/49098774693) passed its validation/test stage; full normalization and graph reconciliation were still running at the time of the checkpoint. Details: [normalizer provenance and export-gate audit](NORMALIZER_PROVENANCE_AND_EXPORT_GATE_AUDIT_2026-12-13.md). No rights status was upgraded and no production authorization was created. Overall project completion remains **80%**.


## Full integrated reconciliation completed (2026-12-13)

Integrated workflow [49098774693](https://github.com/Bukoooooo/Boku/actions/runs/49098774693) completed successfully. All validation, general normalization, Etymology-DB normalization, Linguabase semantic normalization, aggregate candidate-graph construction, endpoint comparison, relation-pair comparison and aggregate-only artifact upload steps passed.

The uploaded artifact was downloaded and inspected. It contains three aggregate-only JSON files: relation-pair reconciliation, candidate endpoint overlap and candidate graph aggregate. No lexical forms or raw source payloads are present. The integrated graph audit reports 4,685,550 input assertions, 4,666,585 edge assertions, 4,628,037 unique exact edges, 3,973,513 candidate edges and 654,524 review edges. Of the review edges, 2,180 are conflicts and 652,344 have insufficient evidence. Accepted and rejected counts are both zero. The graph includes 3,870,718 Linguabase edges, 305,625 Etymology-DB edges, 234,027 Open English WordNet edges, 184,213 shared-lineage MorphyNet/UniMorph derivation edges, and 33,454 UniMorph inflection edges. No exact cross-source edge overlap was found. This is aggregate research evidence, not linguistic approval or legal clearance.

The endpoint comparison reports 144,163 general and 155,998 Etymology-DB non-target English endpoint forms, with 89,172 shared. Strict typed relation-pair overlap remains zero. Unordered endpoint overlap is a manual-review lead only, not proof of relation equivalence.

After this run completed, the general JSONL release gate was tightened from a CatVar denylist to an explicit dataset/assertion-kind allowlist. Only MorphyNet derivation, UniMorph derivation/inflection, Linguabase broad family candidates and Open English WordNet semantic relations are allowed through that normalizer's graph JSONL gate. Unknown dataset IDs, mismatched assertion kinds, CatVar, and non-graph assertion kinds are rejected. Etymology-DB and Linguabase semantic normalizers remain separate paths. Focused tests and integrated rerun are pending at the time of this entry.

The integrated artifact does not approve candidates, change licensing status or authorize production import. Overall project estimate remains 80%. No merge, rebase, deployment, production import or `main` modification occurred.


## Explicit graph export allowlist regression result (2026-12-13)

The dedicated JSONL policy workflow [49104037105](https://github.com/Bukoooooo/Boku/actions/runs/49104037105) completed successfully. The policy now admits only five audited dataset/assertion-kind pairs: MorphyNet derivation; UniMorph derivation and inflection; Linguabase broad-family candidates; and Open English WordNet semantic relations. It rejects unknown IDs, all unlisted combinations, CatVar, segmentation, morpheme entries and lexical definitions. The full integrated rerun [49104037132](https://github.com/Bukoooooo/Boku/actions/runs/49104037132) was still pending at the latest check. Branch comparison: 1,335 commits ahead and 36 behind `main`. `main` remains untouched. Overall estimate remains 80%.


## Export-gate input validation follow-up (2026-12-13)

A second pass hardened the explicit JSONL export policy against malformed runtime arguments: non-string dataset IDs and assertion kinds now fail closed instead of raising a type error. Regression tests explicitly deny CatVar, Fixie, MorphoSeg, unknown IDs, invalid source/kind combinations, non-graph assertion kinds and malformed non-string inputs. The strengthened focused workflow [49104483677](https://github.com/Bukoooooo/Boku/actions/runs/49104483677) passed. An earlier run [49104033572](https://github.com/Bukoooooo/Boku/actions/runs/49104033572) failed only because a legacy test incorrectly expected Linguabase semantic relations to pass through the general normalizer; the test was corrected to reflect the separate semantic normalizer. The current integrated rerun [49104485998](https://github.com/Bukoooooo/Boku/actions/runs/49104485998) started and was in progress at the latest check. The research branch remains isolated; no `main` changes or production authorization.


## Export allowlist tied to the reviewed source manifest (2026-12-13)

Added a regression test ensuring every dataset ID admitted by the graph JSONL allowlist exists in the reviewed eight-source manifest. This reduces the risk of policy IDs silently drifting away from the canonical source register. Focused workflow [49104639140](https://github.com/Bukoooooo/Boku/actions/runs/49104639140) passed. Integrated reconciliation rerun [49104639130](https://github.com/Bukoooooo/Boku/actions/runs/49104639130) was queued/pending at the latest check. Branch compare at this checkpoint: 1342 commits ahead and 36 behind `main`. No `main` changes, merge or production import.


## CatVar aggregate-fingerprint withholding correction (2026-12-13)

A deeper audit found that the original CatVar JSONL exclusion was incomplete: the normalizer still fed CatVar family-candidate assertions into candidate-form and typed/endpoint-pair SHA-256 fingerprint sets. Those hashes are potentially guessable and must not be treated as anonymous aggregates while OSL-1.1 review is unresolved.

The normalizer now gates both relationship-pair and lexical-form fingerprint generation through `aggregate_fingerprint_allowed(dataset_id, assertion_kind)`, using the same explicit audited dataset/assertion-kind allowlist as graph JSONL. Source-level assertion counts remain available for internal research accounting, but CatVar fingerprints are excluded. Both hash report files now declare this policy. Focused policy tests include explicit CatVar/unknown-source denial and allowlisted-source checks. The focused workflow [49105409547](https://github.com/Bukoooooo/Boku/actions/runs/49105409547) passed after the correction; the integrated reconciliation [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) was still running at the latest check.

**Prior artifact clarification:** the earlier artifact from successful run [49098774693](https://github.com/Bukoooooo/Boku/actions/runs/49098774693), artifact ID `16671717783`, was generated before the fingerprint correction and its aggregate counts may include CatVar. However, inspection of the workflow confirms that the uploaded artifact contains only the three final summary reports; the intermediate `candidate-form-hashes.json` and `relation-pair-hashes.json` files are not uploaded. The summary scripts publish overlap/count totals, not the underlying hash arrays or lexical forms. The artifact expires on 2026-12-20. It is superseded for current-policy comparisons by a successful post-correction run, but there is no evidence that CatVar hash arrays were published in that artifact.

No raw source files or lexical payloads were committed. No changes to `main`, no merge, no production import, and no licensing clearance are implied.


## Integrated workflow syntax regression and correction (2026-12-13)

An integrated attempt, [49105365475](https://github.com/Bukoooooo/Boku/actions/runs/49105365475), stopped during fixture validation because an earlier scripted file edit had split the JSONL newline string literal in `normalize_dataset_assertions.py`. The normalizer source was restored from the intact prior revision while retaining the fingerprint gate and report metadata. The corrected source passes the normalizer fixture and source-metadata checks in the subsequent integrated run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561); its general-dataset normalization step is still in progress. The dedicated export-policy workflow [49105409547](https://github.com/Bukoooooo/Boku/actions/runs/49105409547) also passed all seven tests. Do not count the failed attempt as a completed integration.


## Post-correction integrated reconciliation completed and artifact inspected (2026-12-13)

Integrated workflow [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) completed successfully on commit `c0c9658ec81d6587149f401cc89febf342a4fa6c`. Every step passed: normalizer fixtures, private general dataset normalization, Etymology-DB normalization, Linguabase semantic normalization, candidate graph audit, endpoint comparison, relation-pair comparison, and aggregate-only artifact upload.

The uploaded artifact (ID `16673827488`, expires 2026-12-20) was downloaded and inspected. It contains exactly three JSON reports: `relation-pair-reconciliation.json`, `candidate-graph-aggregate.json`, and `candidate-endpoint-overlap.json`. It contains no raw lexical forms, source payloads, or underlying hash arrays. The intermediate general-normalizer hash-array files are not part of the uploaded artifact.

**Verified graph aggregate:** 4,685,550 input assertions; 4,666,585 edge assertions; 4,628,037 unique exact edges; 3,973,513 candidate edges; 654,524 review edges (2,180 conflicts and 652,344 insufficient-evidence); zero accepted and zero rejected. Edge kinds: 184,213 derivation; 305,625 etymology; 158,477 family_candidate; 33,454 inflection; 3,946,268 semantic_relation. Source lineage counts: 3,870,718 Linguabase; 305,625 Wiktionary Etymology-DB; 234,027 Open English WordNet; 184,213 shared MorphyNet/UniMorph derivation lineage; 33,454 UniMorph inflection. No exact cross-source edge overlap and no candidate edge with multiple distinct lineage groups. Duplicate source-payload records: 1,482 across 1,413 unique edges. CatVar is absent from the graph source breakdown and remains withheld pending OSL-1.1 review.

**Verified endpoint comparison:** general set 143,357 unique non-target English endpoint forms; Etymology-DB set 155,998; overlap 89,101. Single-token overlap 88,520; multiword overlap 581. These are aggregate hash counts, not published forms. They do not establish relation equivalence or headword approval.

**Verified relation-pair comparison:** Etymology-DB has 204,796 candidate typed pairs, 204,186 candidate ordered endpoint pairs, and 203,429 unordered endpoint pairs. Strict typed-pair overlap with each general source is zero. Ordered endpoint overlaps are 2,278 with Linguabase, 66 with MorphyNet, 3,141 with Open English WordNet, and 121 with UniMorph. These are manual-review leads only. MorphyNet and UniMorph derivation share lineage; their overlap is not independent corroboration.

The final artifact confirms the output boundary, not legal clearance or linguistic approval. No candidate was approved, merged or imported. No production data, website or `main` branch changed. The earlier progress entry's endpoint figures (144,163 and 89,172) were from a previous run; use the verified figures above for run 49105409561. The earlier statement that the integrated run was pending is superseded by this completed result.


## Superseding integrated reconciliation checkpoint (2026-12-13)

Use post-correction integrated workflow [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) as the current graph, endpoint and relation-pair evidence. It completed every stage successfully, and its aggregate-only artifact was downloaded and inspected. The artifact contains exactly three JSON summary reports and no raw lexical forms, source payloads or underlying hash arrays.

Verified current graph: 4,628,037 unique edges; 3,973,513 candidate; 654,524 review-only (2,180 conflicts; 652,344 insufficient-evidence); zero accepted or rejected. CatVar is absent from the graph source breakdown and remains withheld pending OSL-1.1 review. Endpoint comparison: 143,357 general non-target English forms, 155,998 Etymology-DB forms and 89,101 overlaps. Strict typed relation-pair overlap with each general source is zero; endpoint overlaps are manual-review leads only. See `docs/NORMALIZER_PROVENANCE_AND_EXPORT_GATE_AUDIT_2026-12-13.md` for the complete verified metrics and artifact digest.

This supersedes earlier references in this document to integrated runs 49076355475 and 49061565381 as the latest run. Earlier run references remain historical checkpoints. No candidate was approved, no human queue was processed, and no rights, audience, product-owner or production decision was inferred. Overall project estimate remains 80%; automated research gates remain 10/10 passed.


## Branch isolation refresh (2026-12-13)

After the latest documentation updates, the live compare is **1,366 commits ahead and 36 behind** `main` (diverged). This count supersedes earlier branch-count snapshots in this document. The research branch remains `research/dataset-integration-2026-12-12`; no merge, rebase, deployment, production import or `main` write occurred.


## Latest branch isolation and research evidence refresh (2026-12-13)

Live compare after this documentation pass: **1,384 commits ahead and 36 behind** `main`, status `diverged`. The branch remains `research/dataset-integration-2026-12-12`; no merge, rebase, deployment, production import or `main` write occurred.

The current integrated checkpoint remains successful run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561), with its aggregate-only artifact inspected. The focused CatVar/export-policy workflow [49105409547](https://github.com/Bukoooooo/Boku/actions/runs/49105409547) also passed. CatVar is excluded from graph JSONL and fingerprint arrays; no runtime override exists.

The WordNet evidence review now distinguishes WordNet 3.1 data from the title of Princeton's published WordNet 3.0 license text. Princeton's official license page says that license is supplied as the LICENSE file in any downloaded version. This supports the current upstream pairing, but no formal rights-status change was made.

Overall project estimate remains **80%**. Automated research gates remain **10/10 passed**; controlled human review, rights/distribution decisions and product-owner approvals remain separate outstanding dependencies.


## Synthesis and branch-isolation refresh (2026-12-13)

The consolidated synthesis was reconciled with the current post-CatVar-correction integrated run `49105409561`. The superseding endpoint metrics are 143,357 general non-target English forms, 155,998 Etymology-DB forms and 89,101 overlaps (88,520 single-token; 581 multiword). Strict typed-pair overlap remains zero. Broader ordered endpoint overlaps are review leads only. Earlier figures retained above are historical and must not be presented as current.

The WordNet source-chain review was also reflected in the synthesis and compatibility review: Boku identifies WordNet 3.1 data; the inspected upstream package identifies 3.1 database files while supplying Princeton's WordNet 3.0 license text; Princeton's official license page says that license file is supplied with downloaded WordNet versions. This supports an intentional pairing but is not legal clearance. Existing notice and attribution remain in place; no rights status changed.

Live branch comparison after these documentation commits: **1,390 commits ahead and 36 behind** `main`, status `diverged`. This supersedes the earlier 1,384-ahead snapshot above. Research branch remains `research/dataset-integration-2026-12-12`; no merge, rebase, deployment, production import or `main` write occurred. Overall project estimate remains **80%**, with **10/10 automated research gates passed**. Human linguistic/audience review, qualified rights review, distribution-model choice and owner authorization remain open dependencies.


## Legacy source-chain rights audit continuation (2026-12-13)

Two additional source-level clarifications were recorded on the research branch:

1. **syllpos / Brown Corpus:** the pinned `syllpos` tree contains `LICENSE.md`, whose MIT wording applies to "this code". Its README separately says the wordlists are taken from the Brown Corpus. The active notice now limits the MIT statement to code, and the manifest gates the Brown-derived wordlists under `data_chain_rights_confirmation_required`. The manifest validator and test workflow passed on [run 49116882345](https://github.com/Bukoooooo/Boku/actions/runs/49116882345).
2. **Google Books Ngram / top-English lists:** the pinned top-English README identifies Google Books Ngram English 2012 data and licenses its compilation under CC BY 3.0. Google's official Ngram Viewer documentation states that Ngram Viewer graphs and data may be freely used for any purpose, with acknowledgement appreciated. The manifest evidence and active notice now retain both the compilation attribution and Google source acknowledgement. The rights status was not changed. The refreshed manifest/notice checks passed on [run 49116924434](https://github.com/Bukoooooo/Boku/actions/runs/49116924434) and [run 49116940797](https://github.com/Bukoooooo/Boku/actions/runs/49116940797).

These findings improve source-level evidence and notice accuracy only. They do not constitute legal clearance, select a distribution model, approve human linguistic review, or change the research-only boundary. No production import, merge, deployment, or `main`-branch change occurred.


## Legacy notice-validator reconciliation (2026-12-13)

The current legacy rights-state table is now explicitly restated in the notice-gap audit. Its earlier historical table had left `syllpos` labelled `notice_present` after the source-chain correction; the superseding current state is `data_chain_rights_confirmation_required` for Brown-derived wordlists, with the MIT code notice still present. All test fixtures were aligned with the gated state, and [workflow 49117094790](https://github.com/Bukoooooo/Boku/actions/runs/49117094790) passed the manifest validator and tests.

The legacy notice validator now additionally requires the top-English notice to retain both the Google Ngram 2012 dataset identifier and the Google Books Ngram Viewer acknowledgement, not merely the CC BY compilation notice. The existing marker-removal regression test automatically checks each newly required marker. This is an attribution-integrity safeguard, not rights clearance.


- Legacy syllable-data source chain audited: the pinned pysyllables generation script downloads `Alexir/CMUdict` `cmudict-0.7b`, not directly from the separately recorded cmusphinx repository revision. The exact historical input commit and blob SHA are now recorded and validator-pinned; the mutable `master` URL is explicitly flagged. CMU file-level notice retained, no rights clearance inferred. See `docs/THIRD_PARTY_NOTICE_GAP_AUDIT_2026-12-13.md`.

- Legacy CMUdict and syllpos source-chain audit completed. The pysyllables direct CMUdict file input and syllpos dual-source generator were pinned/documented, with mutable or unpinned dependencies explicitly flagged. Combined validation workflow [49117993453](https://github.com/Bukoooooo/Boku/actions/runs/49117993453) passed all 13 manifest tests. Rights remain gated; no production data or main-branch changes.

- WordNet legacy notice corrected against the actual pinned database files: eight files embed Princeton WordNet 3.1 / Copyright 2011 terms, while the upstream root LICENSE still says WordNet 3.0 / Copyright 2006. The package's MIT declaration is separated from database terms. Boku's notice now reproduces the embedded 3.1 notice; release/licence reconciliation remains gated pending qualified review.

- Tushar Dictionary generator audit identified an additional probable Princeton WordNet 3.0 dependency through `nltk.corpus.wordnet`. The standard NLTK registry's WordNet 3.0 package identity/checksum is pinned as reference evidence; the generation-time runtime, `words.txt` input and Dropbox archive bytes remain unverified. Added a separate Princeton WordNet 3.0 notice while retaining the unresolved data-chain rights gate.

- Recovered Tushar's deleted `words.txt` from Git history and proved its blob is byte-identical to a pinned `dwyl/english-words` revision. The dwyl README traces it to InfoChimps Moby Word II / Grady Ward; InfoChimps metadata records a public-domain grant and a Project Gutenberg header/credit request. Tushar's copy omitted the header. The exact source is now pinned, but rights and header compliance remain gated.

- Expanded legacy-source provenance validation passed in workflow [49119164089](https://github.com/Bukoooooo/Boku/actions/runs/49119164089): manifest valid and all 16 tests passed, including Tushar's exact Moby-derived input blob and NLTK WordNet 3.0 dependency pins.

- Further confirmed Tushar's original initial commit contains `exp.py` and `words.txt` together; the original script blob is byte-identical to the later `data_maker.py`. This pins the actual generator/list pair in one historical source snapshot.

- Final paired Tushar generator/wordlist provenance workflow [49119361520](https://github.com/Bukoooooo/Boku/actions/runs/49119361520) passed with manifest valid and all 17 tests passing.

- Cross-checked the NLTK WordNet registry against a historical 2018 snapshot predating Tushar's initial 2019 commit. The default `wordnet` package was already version 3.0 and had the same MD5 as the current registry, strengthening but not proving the generation-time dependency inference.

- Historical NLTK WordNet 3.0 registry evidence passed the legacy source workflow [49119509245](https://github.com/Bukoooooo/Boku/actions/runs/49119509245): manifest valid and all 17 tests passed.

- Moby source-count gap recorded: Tushar/dwyl `words.txt` contains 466,547 entries, whereas the InfoChimps metadata describes 354,984 single words plus the Moby header's other categories. The source spreadsheet/archive was not retrieved, so the 466k list cannot be equated solely with the single-word subset.

- Moby word-count reconciliation gate passed in workflow [49119832037](https://github.com/Bukoooooo/Boku/actions/runs/49119832037): manifest valid and all 18 tests passed.
- Branch comparison at this checkpoint: research branch 1,474 ahead / 40 behind `main`, 159 changed files. `main` advanced independently with commit `141e5d6d67a4999c975fd2dd95796929b7aaf8fe` (MobileLayOut101 navigation/topics/browse-selection update). No research changes were applied to `main`, and no merge or deployment was performed from this branch.


## Moby input-list set reconciliation follow-up (2026-12-13)

A full exact-set comparison was completed between the recovered Tushar/Dwyl `words.txt` input and a pinned public Moby Words II `SINGLE.TXT` mirror. The recovered list has 466,547 non-empty rows / 466,544 distinct normalized entries; the Moby single-word file has 354,984 rows / 354,983 distinct normalized entries. Their normalized sets share 354,954 entries; 111,590 distinct entries occur only in the Tushar/Dwyl list, and 29 occur only in the Moby single-word list. Comparison uses trim + lowercase only; no stemming, fuzzy matching or punctuation removal. Raw lexical forms were not committed or exported. The result confirms that the recovered Tushar input is not simply the Moby single-word subset. A detailed reproducibility note is in `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md`. The official Project Gutenberg documentation and file endpoint are linked there; the full mirror blob was not independently hash-compared with the official endpoint. The original InfoChimps spreadsheet/archive and Tushar Dropbox output archive remain unverified, so category-level origin and rights are unresolved. No manifest rights state changed, and no production import, merge, deployment or `main` write occurred.


## Complete Moby category-union reconciliation (2026-12-13)

The Moby input-list investigation was extended from `SINGLE.TXT` to all 15 Moby Word II word-list category files at pinned `elitejake/Moby-Project` commit `0a780d8d6a83909f9538b01aba8c6848b6689935`. `USACONST.TXT` was excluded because it is constitutional text, not a word-list category. The 15-list union contains 601,642 distinct normalized entries; 466,049 of the 466,544 distinct Tushar/Dwyl input entries are present in that union (99.89% coverage). Only 495 Tushar/Dwyl distinct entries are absent from every compared Moby word-list category. Of the 111,590 entries absent from Moby `SINGLE.TXT`, 111,095 occur in other Moby categories. Category overlaps are not additive. `COMPOUND.TXT` was decoded from base64 because its bytes are not UTF-8. Full per-file counts, method and limitations are in `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md`. This strongly corroborates the Dwyl README's Moby/InfoChimps source attribution, but does not establish byte identity with the original archive or explain the 495 unmatched entries. The original InfoChimps spreadsheet/archive and Tushar Dropbox output archive remain unverified. Rights states are unchanged; no production import, merge, deployment or `main` write occurred.


## Coverage audit correction: historical MorphoSeg split isolation (2026-12-13)

A code review found that `compare_dataset_coverage.py` had combined MorphoSeg's historical `val-00000-of-00001.parquet` with the current train/validation/test splits, despite the separate research decision to retain that file only as a historical benchmark. The coverage script now emits `morphoseg_current` from train, validation and test, and `morphoseg_historical_val` as a separate research-only set. The historical split is no longer counted in canonical MorphoSeg coverage or pairwise comparisons under the current dataset label. The structural audit step completed successfully; the corrected coverage comparison is running in workflow [49123226520](https://github.com/Bukoooooo/Boku/actions/runs/49123226520). Final metrics and artifact inspection will be recorded after that run completes.

## Moby notice-validator reconciliation (2026-12-13)

The legacy source manifest workflow [49123289681](https://github.com/Bukoooooo/Boku/actions/runs/49123289681) passed after the active third-party notice was updated to retain both the 466,547 recovered Tushar/Dwyl entry count and the 354,984 Moby single-word reference count, with the 15-category union comparison and unresolved provenance/rights qualification. This restores the validator-required source-count evidence without claiming the recovered list is identical to the Moby single-word subset or changing any rights status.


## Dataset inventory cardinality reporting correction (2026-12-13)

The metadata-only structural audit previously counted only Parquet/CSV-style `rows`, `records` and `data_rows` fields when reporting how many files had usable record counts. Open English WordNet's `entries-*.json` files are dictionaries whose top-level keys are headword entries, so their cardinality was available as `top_level_keys` but was incorrectly reported as unavailable. A shared `has_record_count` policy now recognizes tabular counts, JSON dictionary key counts and fixed collection lengths. Four regression tests cover those cases and the no-count case. The private audit workflow now runs both the MorphoSeg split-policy tests and the inventory-count tests before reading source data. Latest workflow [49123579023](https://github.com/Bukoooooo/Boku/actions/runs/49123579023) is queued behind the active dataset comparison; final audit totals will be recorded after it completes.


## MorphoSeg split-policy regression and corrected coverage artifact (2026-12-13)

Workflow [49123443615](https://github.com/Bukoooooo/Boku/actions/runs/49123443615) passed after the canonical/historical split separation. Its metadata-only artifact was downloaded and inspected. The pinned Hugging Face snapshot remains `7251b0194967b607fb8126efce2d09b7c068e7ca`; it contains 190 files across eight collections (6,042,845,469 known bytes), and the structural audit reported zero file-inspection errors. The corrected coverage report contains 13 distinct dataset/resource sets. MorphoSeg is now reported as `morphoseg_current` (360,498 unique normalized words; 8,733 overlap with Boku vocabulary) and `morphoseg_historical_val` (28,388 unique normalized words; 426 overlap), with the latter excluded from canonical current-split coverage. This run predates the additional JSON dictionary count-availability correction; its Open English WordNet count-availability summary is therefore superseded by the next run.

The two new deterministic regression suites passed in workflow [49123579023](https://github.com/Bukoooooo/Boku/actions/runs/49123579023): MorphoSeg split partitioning and dataset inventory count availability. That workflow is now running the full private structural and coverage audit using both safeguards.


## Verified dataset inventory count-policy run (2026-12-13)

The full private dataset audit and coverage comparison passed in [workflow 49123579023](https://github.com/Bukoooooo/Boku/actions/runs/49123579023). Both regression suites passed (4 MorphoSeg split-policy tests and 4 dataset-count summary tests), followed by successful private structural inspection, coverage comparison and artifact upload. The artifact was downloaded and inspected; SHA-256: `ed646729136fdcef21e7a570cb91abc171360f4c77e4f7abfb449b0bfad7989a`.

The audit remains pinned to Hugging Face revision `7251b0194967b607fb8126efce2d09b7c068e7ca`: 190 files, eight collections, 6,042,845,469 known bytes, and zero structural inspection errors. The corrected count-availability summary now recognizes all 73 Open English WordNet JSON entry files as count-bearing because their top-level dictionary keys are headword entries (previously they were incorrectly reported as having no available counts). Other collection count-bearing file totals: CatVar 3/3 inspected, English Morpheme Segmentation 3/3, Etymology-DB 1/1, Linguabase 22/44, MorphoSeg 4/4, MorphyNet 1/1, Open English WordNet 73/73, UniMorph 4/4. The inventory count measures files with a structural cardinality field; it is not a claim that every dataset's full linguistic content has been semantically validated.

The coverage artifact independently records the same pinned source revision as the structural audit and retains 13 distinct resource sets. MorphoSeg current and historical sets remain separate (360,498 and 28,388 unique normalized words respectively). No raw source rows or lexical payloads were included in the uploaded artifact. No rights state, human review disposition, production approval, merge, deployment or `main`-branch change was made.


## Etymology-DB release integrity hardening (2026-12-13)

The standalone Etymology-DB release inspector now uses the exact upstream README revision associated with the audited Parquet release and enforces the same immutable SHA-256 (`8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1`) and byte count (140,335,454) already enforced by the normalizer. The inspector fails closed after writing its diagnostic report if the release cannot be verified; it no longer treats a download/checksum failure as a successful workflow completion.

The integrity constants and validator were extracted into side-effect-free `etymology_release_integrity.py`. This prevents importing the audit script in a unit test from launching a full download. The inspector supports both direct script execution and package import paths. Three deterministic tests cover the exact pinned release, a wrong byte count and a wrong checksum. All three passed in workflow [49124340166](https://github.com/Bukoooooo/Boku/actions/runs/49124340166); the full 140 MB release download and aggregate scan were still running when this note was written. Earlier attempts were cancelled by the workflow's single-run concurrency policy while the import design was being corrected; the latest run checks out the final helper and import fix.

No lexical payload, human-review decision, licence status or production data changed.


## Etymology-DB audit with canonical aggregate labels (2026-12-13)

Workflow [49124549948](https://github.com/Bukoooooo/Boku/actions/runs/49124549948) passed all four integrity/normalization unit tests and completed the full pinned 140,335,454-byte Etymology-DB Parquet inspection. The exact expected SHA-256 was verified: `8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1`. The artifact was downloaded and inspected; artifact SHA-256: `995d58b065ae3722d8a6838883369d010067c4d407e3fdf2fd9b8cb9e5295942`.

Aggregate language labels now collapse leading/trailing/repeated whitespace and case variants for counting only; source assertion labels remain preserved. This corrects the distinct subject-language count from 2,265 raw spellings to 2,212 canonical labels and related-language count from 2,701 to 2,700. The verified release remains 4,222,599 rows, 35 row groups and 30 relation labels. Boku endpoint coverage remains 10,844 distinct target terms (9,691 as subject and 10,377 as related endpoint; 1,153 occur only as related endpoints). Of 244,568 related-endpoint edges to Boku words, 235,302 IDs match exactly and 9,266 remain unresolved/mismatched; all 9,266 are represented by hashed review locators in the aggregate-only queue. All 51,833 target parent-tag references resolve; none are missing. No raw lexical forms or source rows were included in the artifact.

No relation was auto-approved, no source rights status changed, and no production import, merge, deployment or `main`-branch write occurred.


## Etymology endpoint review-queue reconciliation (2026-12-13)

The release audit now includes Boku-English subject rows with empty, non-structural related endpoints as hashed review items, while explicitly excluding the three structural `group_*` node types from this missing-edge category. Regression tests cover both classifications. Workflow [49124835626](https://github.com/Bukoooooo/Boku/actions/runs/49124835626) passed the integrity, label-normalization and endpoint-policy tests and completed the full pinned release audit. The downloaded aggregate-only artifact was inspected: 9,266 related-ID mismatch items plus 53 empty non-structural endpoint items = 9,319 total queue items. All 9,319 row locators are unique, with zero duplicate locators; queue source SHA-256 matches the verified upstream Parquet SHA-256. This reconciles the release-audit queue exactly with the 9,319-row normalization review total documented in LEX-01. Structural group nodes remain separate from ordinary lexical relations. No raw source records were exported and no review decisions were made.

## Delimited-file count correction and latest integrated inventory verification (2026-12-13)

The inventory audit's delimited-text row counter has been corrected and centralized in the side-effect-free `dataset_audit_summary.py` helper. It now reports zero data rows for an empty file and a header-only file, includes the first record for headerless files, and excludes the header for headered files. The audit script uses the same helper covered by its unit tests; tests no longer import the private-network audit entry point.

The latest research-branch workflow [49125412944](https://github.com/Bukoooooo/Boku/actions/runs/49125412944) completed successfully. All four MorphoSeg split-policy tests and all 13 dataset-audit summary tests passed, followed by private dataset inspection, coverage comparison and metadata-only artifact upload. The artifact was downloaded and verified against GitHub's SHA-256 digest: `203a45d60977268b80d11fa195e4c3c74b448e4014ef902aece1cb102747ed05` (artifact ID `16680064960`).

The structural audit remains pinned to private Hugging Face revision `7251b0194967b607fb8126efce2d09b7c068e7ca`: 190 files across eight collections, 6,042,845,469 known bytes, 133 inspected data files, 21 documentation/licence files and zero structural inspection errors. Count-bearing structural summaries are CatVar 3/3, English Morpheme Segmentation 3/3, Etymology-DB 1/1, Linguabase 22/44, MorphoSeg-English 4/4, MorphyNet 1/1, Open English WordNet 73/73 and UniMorph 4/4. Linguabase's paired compressed TSV files inherit structural row counts/schema from their corresponding Parquet files; this is not a claim that each compressed copy was independently decompressed and recounted. The Etymology-DB collection mirror still does not contain its relationship Parquet; that release is separately hash-verified and audited by the dedicated Etymology-DB workflow.

The coverage report independently confirms the same pinned source revision and compares 13 resource sets against 10,927 Boku vocabulary words and 40 curated family groups (254 unique curated family words). MorphoSeg current splits remain separate from its historical validation file. MorphyNet and UniMorph derivation each contain 258,466 normalized words and 222,639 / 222,638 unique directed pairs respectively; their undirected pair overlap is 222,606. This is a strong cross-source reconciliation signal, not independent proof of every relation's correctness. Linguabase family lexical coverage is 100% of the current Boku vocabulary, but this is lexical membership coverage, not approval of family relations.

The artifact contains aggregate metadata only: no raw private source records, word lists or lexical payloads were committed or uploaded. All candidate relations remain research-only; no relation was automatically accepted or rejected. Rights review, human linguistic review, audience/content approval and product-owner authorization remain separate open gates. No merge, deployment, production import or `main`-branch change occurred.

## WordNet notice evidence and cross-register correction (2026-12-13)

A later consistency pass temporarily interpreted Princeton's statement about its published WordNet 3.0 license text as sufficient to explain the 3.1 data / 3.0 notice pairing. That interpretation is superseded by the more complete upstream inspection: the pinned `moos/wordnet-db` README and database files identify WordNet 3.1 and embed a 3.1/2011 notice, but the package root `LICENSE` is headed WordNet 3.0/2006. The separate NLTK `wordnet31` registry entry corroborates the 3.1 notice and archive checksum, but does not establish that Boku's historical files came from that archive. Princeton's official page presents the 3.0 license text. The upstream packaging/notice discrepancy therefore remains unresolved for qualified review. Retain `release_version_reconciliation_required`; no rights status is upgraded and no licence conclusion is made.

The stale integrated-graph references in the completion criteria, final-gate audit and human decision/action registers now point to the post-CatVar-correction run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561). The inventory audit remains verified by [49125412944](https://github.com/Bukoooooo/Boku/actions/runs/49125412944), whose 17 focused tests and complete audit job passed; its aggregate-only artifact digest is `203a45d60977268b80d11fa195e4c3c74b448e4014ef902aece1cb102747ed05`.

These were documentation-only research-branch updates. No private source records, lexical decisions, licence states, production data or `main` branch content changed. Overall project estimate remains 80%; automated research gates remain 10/10 passed, with controlled human review and owner/legal decisions still open.

## Cross-report stale-evidence cleanup (2026-12-13)

A follow-up consistency scan found two remaining stale presentations: the distribution brief still quoted the pre-semantic-preservation graph totals, and the review queue index still displayed the earlier 3,982,766-edge run without identifying it as historical. The distribution brief now uses the current post-CatVar graph totals (4,628,037 unique edges; 3,973,513 candidate; 654,524 review-only), and the queue index explicitly labels run 49058667667 as a historical baseline. The queue index, triage, human registers, completion criteria, final-gate audit and distribution brief now point readers to the superseding integrated run 49105409561 where current graph evidence is intended.

Verification re-fetched the edited documents from `research/dataset-integration-2026-12-12` and checked for stale current-reference phrases and the superseded 3,982,766 figure. Remaining occurrences are explicitly historical snapshots in the progress log or the queue index's labelled historical baseline. The live branch compare at this checkpoint is 1,539 commits ahead and 45 behind `main`; it remains intentionally diverged. No merge, rebase, deployment, production import or `main` write occurred. This was a documentation-only correction; research estimates and all human/legal/product decision statuses remain unchanged.

## Private-review integrity hardening and evidence reconciliation (2026-12-13)

The private batch verifier now rejects malformed non-string statuses and source hashes, malformed descriptor metadata and invalid reason-bucket digests before canonical-order checks. Its follow-up CI run [49127560953](https://github.com/Bukoooooo/Boku/actions/runs/49127560953) passed all 15 tests. The private decision validator now validates its configured JSON Schema before reading decision records and cleanly rejects non-object or invalid schemas; its follow-up CI run [49127750860](https://github.com/Bukoooooo/Boku/actions/runs/49127750860) passed all 23 tests. Both are format/privacy safeguards only: no private review queue was processed and no human decision was generated.

A final evidence consistency pass refreshed the relation-pair report, Linguabase preview report, decision protocol, final-gate audit and cross-register reconciliation. Current graph and endpoint evidence remains post-CatVar-correction run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561): 4,628,037 unique edges (3,973,513 candidate; 654,524 review-only), 143,357 general endpoint forms, 155,998 Etymology-DB endpoint forms and 89,101 shared forms. Earlier CatVar-inclusive endpoint counts are explicitly historical. The overall research estimate remains **80%**; rights clearance, linguistic/content review and product-owner approvals remain open.


## Live branch and source-rights checkpoint (2026-12-13)

The live GitHub branch head immediately before this log update was `ade6c8117010fb7689360966b4f34c0850f3bfaf`; the compare at that point was **1,560 commits ahead and 45 behind** (status: diverged). This progress-log update created commit `ca3a9a3eef040ec7a9c78feca29ae6245fced1fe`. The resulting live compare is **1,561 commits ahead and 45 behind**. Older ahead/behind counts in this log are historical snapshots. The branch remains isolated. No merge, rebase, deployment, production import or `main` write was performed.

The machine-readable source registers were re-read at the same branch ref. The eight-dataset research manifest continues to distinguish source licence declarations, lineage and research disposition. The seven legacy-source manifest entries all have a notice recorded, but notice presence is not equivalent to data rights clearance. The Simple English Dictionary and Tushar Dictionary corpus chain remains gated because the Dropbox archive and generation-time inputs are not fully verified; the recovered Moby-derived wordlist still has an attribution/rights condition for qualified review. WordNet evidence confirms a 3.1/2011 embedded database notice and a separate Princeton 3.0/2006 root LICENSE in the pinned upstream package; NLTK's `wordnet31` registry corroborates the 3.1 notice but not Boku's historical archive. The packaging/notice discrepancy remains open for qualified review. No rights state was upgraded.

The current automated checkpoint remains 10/10 research gates passed, with the latest graph at 4,628,037 unique edges (3,973,513 candidate; 654,524 review-only; zero accepted or rejected). This does not close the controlled human linguistic/content queues, source-rights and distribution decisions, or product-owner approvals. The overall project estimate remains **80%**. This checkpoint records live-state verification only; no CI run was triggered by this documentation update.


## Moby-derived legacy wordlist lineage reconciliation (2026-12-13)

A source-level reconciliation was added in `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md`. The original Project Gutenberg Moby Word II record and the preserved dwyl header both state that the original Moby material was public-domain by grant from Grady Ward in January 2001. The original inventory lists multiple separate word collections; its 354,984 figure applies specifically to the single-word file, not to all Moby lists or downstream compilations. Infochimps metadata also records a Project Gutenberg header/schema-credit request. The recovered Tushar input remains 466,547 entries, so its composition cannot be explained by simply calling it the original Moby single-word file. The previous normalized comparison found 466,049 of 466,544 distinct Tushar entries matched the compared Moby reference, leaving 495 unmatched; this is not a full reconstruction of the file's source populations.

The Tushar/Dwyl byte identity and original Moby public-domain grant strengthen the lineage evidence, but the exact 466,547-entry composition, Dropbox-generated output archive, historical NLTK WordNet version and appropriate notice treatment remain unresolved. The legacy source rights states remain unchanged at `data_chain_rights_confirmation_required`. No rights clearance, source substitution, private data processing or production change was made.


The consolidated Moby lineage note supersedes the temporary duplicate lineage draft; the canonical report is `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md`. The legacy third-party notice audit now records the corrected remaining actions and the successful post-notice validation workflow [49128884140](https://github.com/Bukoooooo/Boku/actions/runs/49128884140), which passed all 18 tests. The test suite confirms the pinned recovered Tushar/Moby input blob and preserves the count discrepancy; it does not clear the Dropbox dictionary corpus or change any rights status. The overall project estimate remains 80%.


## Dropbox archive locator cross-check (2026-12-13)

A separate Stack Overflow answer (question 66639014, answer 66715411) independently links the exact Dropbox `data.7z` URL found in the pinned Tushar generator and Simple English Dictionary README, and describes it as the Tushar dictionary data. This is secondary corroboration that the locator was publicly circulated for that dataset, not proof of the original corpus creator, source edition, archive contents or licence. It is not the specific Stack Overflow answer ID cited by the Simple English Dictionary README. Attempts through the available public lookup interface to open the exact Dropbox URL and README-cited answer returned inaccessible/internal-error responses; that is a lookup limitation, not evidence that the links are unavailable generally. No archive bytes or checksum were obtained. The detailed audit is updated in `docs/SIMPLE_ENGLISH_DICTIONARY_DATA_CHAIN_AUDIT_2026-12-13.md`. Keep both Simple English Dictionary and Tushar Dictionary at `data_chain_rights_confirmation_required`; no rights state changed.

This was a documentation-only provenance update on the research branch. No private lexical payload, production data, merge, rebase, deployment or `main`-branch write occurred. Overall project estimate remains **80%**; automated research gates remain **10/10 passed**, with human linguistic/content review, rights/distribution clearance and product-owner decisions still open.


## Brown Corpus rights-evidence refinement and stale-link correction (2026-12-13)

The third-party notice gap audit now records primary Brown Corpus Manual restrictions and the NLTK data project's own classification of its `brown` and `brown_tei` packages under **Non-commercial Use Only / Educational Use**. The Brown Manual restricts reproduction and public use of corpus material, and identifies the tagged corpus as copyrighted in its entirety by W. N. Francis and Henry Kucera. NLTK's corpus-contribution guidance separately requires contributors to establish and document redistribution permission. This is material evidence for the Brown-derived POS wordlists in `syllpos`, but it does not by itself decide whether Boku's transformed word/tag inventory is covered by those restrictions or establish a separate grant for that extraction. The `syllpos` source remains `data_chain_rights_confirmation_required`; CMU-derived syllable counts remain a separate source chain. No rights status was upgraded.

The same consistency pass corrected a stale reference to the temporary Moby lineage draft so the notice audit now links the canonical `docs/MOBY_WORDLIST_SOURCE_RECONCILIATION_2026-12-13.md`. Evidence sources: [Brown Corpus Manual](https://listings.lib.msu.edu/public-corpora/cd421/manuals/brown/INDEX.HTM), [NLTK dataset licence index](https://github.com/nltk/nltk_data/blob/gh-pages/DATASET-LICENSES.md), and [NLTK corpus contribution guidance](https://github.com/nltk/nltk/wiki/Adding-a-corpus).

This was a documentation-only update on the isolated research branch. No corpus payload, private lexical records, production vocabulary, main branch, merge, rebase or deployment changed. Overall project estimate remains **80%**; automated research gates remain **10/10 passed**, while rights/distribution clearance, human linguistic/content review and product-owner decisions remain open.


## WordNet 3.1 registry corroboration (2026-12-13)

The legacy source manifest and license review now record an additional version-specific evidence point: NLTK's data registry separately lists `wordnet31` version 3.1, with Princeton's WordNet 3.1 / Copyright 2011 notice and a Princeton-style database licence declaration. Its registry entry supplies SHA-256 `2a9e7da7d0c17ad875e4171a4d28ae17ab6969c7d67f1cf0f59d65c66d0fdd37`. This corroborates the version-specific 3.1 notice but does not prove that Boku's legacy files came from that exact archive.

The pinned `moos/wordnet-db` snapshot still has an upstream mismatch: its README identifies WordNet 3.1 data and its database files embed the 3.1/2011 notice, while its root `LICENSE` is headed WordNet 3.0/2006. Princeton's official license page currently presents the 3.0 text. The package's MIT declaration remains scoped to wrapper code, not the database. Boku continues reproducing the 3.1 data notice and retains `release_version_reconciliation_required`; no rights status or clearance decision changed.

This was documentation and manifest-evidence work on the research branch only. No private lexical payload, production vocabulary, main branch, merge, rebase or deployment changed. Overall project estimate remains **80%**; automated research gates remain **10/10 passed**, while qualified rights/distribution review, human linguistic/content review and product-owner decisions remain open.


## WordNet consistency cleanup checkpoint (2026-12-13)

A second pass removed the last detected stale summary that still described the WordNet 3.0/3.1 notice concern as merely a licence-title distinction. The human review action register, decision register, distribution-model brief, licence compatibility review and this progress record now state the same disposition: eight of nine upstream WordNet 3.1 database/index files embed the Princeton 3.1/2011 notice, while the package root LICENSE is headed WordNet 3.0/2006; the NLTK `wordnet31` registry corroborates the 3.1 notice but does not prove Boku's historical archive. Keep `release_version_reconciliation_required` until qualified review resolves the chain. No rights state changed.

Latest live branch compare at this checkpoint: **1590 ahead and 46 behind** `main` (status `diverged`). Latest head: `50acf441b013485328cacc3b7f4145e915f0d6a3`. No merge, rebase, `main` write, production data change or deployment. This was a documentation-only correction; the legacy manifest workflow path filter does not include these documentation paths, so no new CI run is claimed. Last verified manifest validation remains [49129957084](https://github.com/Bukoooooo/Boku/actions/runs/49129957084): manifest valid, seven legacy sources pinned, rights clearance false, 18 tests passed.


## Brown POS extraction provenance refinement (2026-12-14)

The pinned `syllpos` generator was inspected at its exact reviewed commit. It obtains POS-tagged forms from `nltk.corpus.brown.tagged_words()`, strips tag suffixes and writes POS/syllable wordlists; its README says the POS tags form part of the Brown Corpus. The Brown Corpus Manual specifically identifies the tagged Form C corpus as copyrighted in its entirety and requires permission before any part is reproduced. NLTK's registry independently labels the Brown package for non-commercial use, and its dataset licence index places Brown packages in the non-commercial/educational category.

This clarifies the actual POS-data dependency beyond the syllpos repository's MIT code licence. It does not settle the legal treatment of the transformed word/tag inventory or establish a separate extraction grant. `syllpos` remains `data_chain_rights_confirmation_required`; CMU-derived syllable counts remain a distinct source lineage. Qualified review is still required before redistribution. No rights status was upgraded and no production data changed.


## Syllpos historical CMU package route investigated (2026-12-14)

The pinned `mewo2/syllpos` source commit is dated 2015-10-24. Its generator imports `pronouncing`, initializes CMU pronunciations, and consumes `pronouncing.pronunciations`; it does not identify a package version or lock its dependencies. PyPI's version-specific page for `pronouncing` 0.1.2, released 2015-06-23, explicitly says that a full copy of the CMU Pronouncing Dictionary is included in that distribution. The source archive was 912.8 kB and PyPI publishes SHA-256 `9d55afd69f27e2220524af19c6dc0e781c4fccd70b2bdea510dd8551f1fe103c`. The later 0.2.0 release history says that dictionary data was removed from the package in favor of a dependency on David L. Day's `cmudict` package on 2018-07-01.

This establishes a historically available CMU-bearing package candidate that predates the reviewed syllpos commit. It does not establish that the generator installed 0.1.2, that the package archive checksum above was the actual installed distribution, or which exact CMU dictionary file/version was inside the package. The CMU data notice remains distinct from the pronouncing wrapper-code licence. The manifest now records this as `historical_candidate_not_confirmed`; it is not a new clearance or a confirmed dependency. Brown-derived POS data remains a separate dependency and its rights state remains `data_chain_rights_confirmation_required`.

Evidence: [syllpos pinned generator](https://github.com/mewo2/syllpos/blob/768ded57432b8f1724fa42f7b851b73bcfbf7456/generate.py), [syllpos pinned commit metadata](https://api.github.com/repos/mewo2/syllpos/commits/768ded57432b8f1724fa42f7b851b73bcfbf7456), [PyPI pronouncing 0.1.2](https://pypi.org/project/pronouncing/0.1.2/), and [pronouncing release history](https://pronouncing.readthedocs.io/en/latest/history.html).

No rights status changed. No raw corpus payload, private lexical record, production vocabulary, main branch, merge, rebase or deployment changed.


## CogNet historical Wiktionary licence-version and evidence-granularity milestone (2026-12-14)

The CogNet v2 rights chain was refined using the published paper and official Wikimedia/Creative Commons transition materials. The paper attributes 94,832 cross-lingual etymological relations to Etymological WordNet, mined from 2013 English Wiktionary, and says additional Wiktionary etymological evidence expands the pool to about 673,000. Its output evidence field is a class label (direct, transitive-direct, indirect), not row-level source provenance. EWN and the additional Wiktionary route are therefore not independent evidence streams, and CogNet output cannot partition rights by EWN/Wiktionary page or PanLex source ID.

Wikimedia's transition took effect 2023-06-29 for new edits, while older revisions remain CC BY-SA 3.0. The 2013 EWN and 2021 CogNet source dates predate the transition; today's CC BY-SA 4.0 Wiktionary policy must not be applied retroactively. Exact page revisions, external material, EWN archive notice and historical UKC/PanLex source mapping remain open. Updated the CogNet report, compatibility review, LIC-15, feature map, final gate audit, root notices and this progress log. No rights state changed and no production data changed.

Latest verified branch isolation at this update: main was 690b40e196b734f2d7d7e34cca622d4a6ea731f6 and remained unchanged by these documentation commits. The research branch remains divergent; no merge, rebase, deployment or production import occurred. Overall progress remains 80%; the ten automated research gates remain passed, while human review, rights/distribution clearance and owner decisions remain open.


## Etymological Wordnet archive licence evidence corroboration (2026-12-14)

Two independently maintained GitHub repositories reproduce the Etymological Wordnet 2013-02-08 archive README and identify CC BY-SA 3.0: Seed-resources (commit e5aec4b3103e492a5e377c772928cc4d445d3545) and nikita-moor/etymological-dictionary (signed commit f514f6e5a3b3fc4117d8d7b609ca68aa4e1b998f). Both identify Gerard de Melo and English Wiktionary contributors and point to the same Archive.org ZIP. The first reproduces the archive's credits and licence text. The archive endpoint itself remained inaccessible to direct inspection; this strengthens but does not replace primary verification or establish that CogNet used the exact archive. LIC-15 remains open. No rights status changed.

## Private relation-review queue preparation milestone (2026-12-14)

The relation-audit artifact from run 49040927886 was downloaded and processed locally. Its 4,606 pair-level review items were flattened into 11,378 unique source-row review records: 4,512 MorphyNet, 4,507 UniMorph derivation and 2,359 Fixie. There are 2,242 multi-source pair items, three source files, seven reason buckets and eight dataset/file/reason groups. The private queue was prepared into 233 homogeneous batches with a 50-record maximum; 225 batches contain 50 records.

An independent integrity pass reconciled every prepared row against the original private queue and confirmed exact match: 11,378 records, zero duplicate identities, no missing or extra rows, no altered locators/hashes/group hashes, and valid batch ordering/IDs/manifest. The aggregate manifest contains no row locators or source hashes. No lexical forms, definitions or source payloads were read or exported. The private queue and batches remain outside the repository and were not committed. This completes the technical handoff-preparation milestone, not the human review: all rows remain needs_review and a qualified reviewer with access to the original private snapshot must make and record decisions. Overall project estimate remains 80%; automated research gates remain 10/10 passed; rights clearance, human review, audience review and owner decisions remain open.

## Uploaded reviewer package archive recheck (2026-12-14)

Independently inspected the uploaded reviewer ZIP: SHA-256 `fef60f19417fa7f30dab137ccd8c3a083cbf23771efe01e7e4de722fcf77024d`, 1,070,623 bytes. All 233 batch files and manifest are present, with the handoff README. Recomputed deterministic IDs and group ordering, verified descriptor alignment, 11,378 unique source-row locator identities, eight homogeneous groups, 50-item cap, manifest totals and privacy allowlist. All 11,378 statuses remain `needs_review`; no lexical forms or definitions were present. This is an archive-level integrity check, distinct from the prior exact source-queue reconciliation. No reviewer decisions or rights clearance were inferred. Overall project estimate remains 80%; automated gates 10/10 passed; human review, rights/distribution clearance and owner decisions remain open.

## Etymology-DB/OEWN focused review pack and latest CI checkpoint (2026-12-14)

The canonical Etymology-DB acquisition workflow now completes the full research-only chain: pinned official source acquisition, source/MorphyNet reconciliation, Boku-anchored candidate queues, OEWN headword/POS/relation cross-check, synset-definition enrichment, Linguabase-core familiarity enrichment, and a focused human-review pack.

Latest verified run: [49211000818](https://github.com/Bukoooooo/Boku/actions/runs/49211000818), run number 93, completed successfully on commit `22b08d4eb3f4ee0d3de019d89b8bfdd021b0c34c`. The artifact is ID `16716786465`, SHA-256 `8f12ad6d54563f6c69d081ef251df51d01e077a97f0247c78d52588ae8f4be6f`, with 14-day retention.

Current compact source-only review set:
- 221 single-token candidate/anchor rows: 65 Etymology-DB and 156 MorphyNet.
- 32 strongest direct OEWN relation plus full-POS leads: 19 direct family-base links and 13 direct anchor-pair links.
- All 32 have direct OEWN relation evidence and full POS matches; 30 also match Linguabase core v1.1.
- 23 curated family bases are represented.
- The focused CSV keeps every human decision field blank. Model-assisted triage notes are guidance only, not reviewer decisions.
- Hyphenated compounds, multiword forms and bound forms remain in separate review lanes.

This is a research-readiness milestone, not a linguistic, legal or product approval. No candidate has been accepted, no source licence has been cleared, and no production vocabulary, family JSON, website or `main` branch has been changed. The overall estimate remains 80%; automated research gates remain 10/10 passed. Human linguistic review, rights/distribution clearance, audience review and owner decisions remain open.


## OEWN exact 2025/2026 archive comparison workflows passed (2026-12-14)

Both release-comparison workflows completed successfully after a small fail-closed safeguard was added to reject ambiguous duplicate JSON basenames in the private mirror:
- 2026 core comparison: [run 49230271456](https://github.com/Bukoooooo/Boku/actions/runs/49230271456), artifact ID `16724870960`.
- 2025 baseline comparison: [run 49230279857](https://github.com/Bukoooooo/Boku/actions/runs/49230279857), artifact ID `16724788057`.

The workflows verified the exact pinned official archive sizes and SHA-256 digests, compared the archives against the pinned private snapshot, and uploaded aggregate-only artifacts. Detailed artifact interpretation remains open; do not infer the 2026 upgrade decision from successful execution alone. Keep the 2025 snapshot unchanged pending review of record/graph differences, parser compatibility and notices. No production files, website, or `main` branch were modified.


## OEWN 2025 mirror identity resolved; 2026 migration diff quantified (2026-12-14)

The aggregate-only release comparison artifacts were downloaded and independently inspected after successful workflows:
- 2025 official release: exact byte-for-byte match across all 73/73 private JSON files. All 128,009 entry keys and 107,519 synset keys match with zero payload differences, additions or removals. The private mirror is definitively OEWN 2025.
- 2026 official release: 81 files, 72 matching basenames, zero exact file hashes. Its new adverb layout replaces the private `adv.all.json` with nine adverb-category shards. The official 2026 archive has 56 entry keys absent from the private snapshot and 2 private-only entry keys; shared entries have 3,129 payload differences. It has 55 official-only synset keys and 39 private-only synset keys; shared synsets have 4,672 payload differences.

The source/license register now pins the verified 2025 tag, commit, archive size/hash, and exact file/key counts. A regression test asserts this identity and keeps OEWN at `review_required`; a dedicated lightweight GitHub Actions workflow was added to run that test. The 2026 evaluation now records the measured differences and keeps the 2025 baseline unchanged pending schema, graph-impact, notice and distribution review. No source replacement, rights clearance, production import, website change or `main` modification occurred.


The dedicated source-license register regression workflow passed on rerun [49230517149](https://github.com/Bukoooooo/Boku/actions/runs/49230517149), attempt 2. All five tests passed, including the new assertion that the private OEWN mirror is the exact 2025 release and that this research-only snapshot remains `review_required`. The first attempt exposed two stale Etymology-DB status assertions; the tests were corrected to reflect the already-acquired official snapshot, then rerun successfully. This was a test-fixture correction only; no licence clearance was inferred.


## Boku-scoped OEWN 2026 impact audit completed (2026-12-14)

The release comparison now measures how the 2026 changes affect Boku's existing 10,927-word vocabulary, not just the global OEWN archive. The tested, aggregate-only workflow [49231164832](https://github.com/Bukoooooo/Boku/actions/runs/49231164832) passed and produced artifact `16724549873`.

- 10,204 Boku terms have OEWN entries in both releases; 723 have none in either.
- No Boku term gained or lost entry-key coverage.
- 250 Boku terms have changed entry payloads (251 changed shared entry records).
- 32 Boku terms have changed linked-synset sets.
- 1,158 Boku terms have at least one changed linked-synset payload.
- Across synsets linked from Boku terms, 1,052 shared synset payloads differ; 13 synsets are official-2026-only and 16 are private-2025-only.

This establishes that the 2026 release is not a drop-in upgrade for Boku even though its entry coverage is unchanged. Keep the verified 2025 snapshot as baseline. The next work is a field-level, Boku-scoped classification of changed records and an impact review; no vocabulary or family data is automatically updated. No production or `main` change occurred.


## OEWN 2026 Boku-impact field classification completed (2026-12-14)

The Boku-scoped comparison now classifies changed record paths while exporting only field names and aggregate counts. The tested workflow [49231403880](https://github.com/Bukoooooo/Boku/actions/runs/49231403880) passed; artifact `16724328258`.

Among 251 changed Boku entry records, the most frequent paths are noun senses (175), verb senses (65), adjective senses (38), and adverb senses (9), plus five whole POS-bucket differences (two `a`, three `s`). Among 1,052 changed Boku-linked synset records, 947 have a changed `wikidata` field; smaller counts include `example` (44), `members` (27), `definition` (19), `hypernym` (19), `similar` (16), `also` (8), `ili` (6), and `entails` (1). Field counts overlap when a record changes in multiple places.

This narrows the review priority: external-identifier changes dominate, but definitions, examples, membership and relation changes are present and need separate review. It does not mean all 1,158 affected Boku terms have learner-visible changes. The 2025 baseline remains authoritative; no automatic update is made.


## OEWN upstream copyright notice chain checked (2026-12-14)

Compared the official `WNDB_License.txt` at the exact 2025 and 2026 release commits. The files are identical except the OEWN copyright line: the 2025 tag still says `Open English Wordnet 2023 Copyright 2023`, while the 2026 tag says `Open English Wordnet 2026 Copyright 2026`. Both retain CC BY 4.0 and the underlying Princeton WordNet 3.1 / Copyright 2011 notice. The source-license register now records the exact notice and a regression assertion preserves it. OEWN remains research-only and `review_required`; this comparison is not legal clearance.


## Boku OEWN migration review handoff prepared (2026-12-14)

The successful release-comparison workflow [49231867561](https://github.com/Bukoooooo/Boku/actions/runs/49231867561) now includes a locator/hash-only review queue in artifact `16725766471`:
- 251 entry-record rows.
- 1,081 Boku-linked synset-record rows.
- 32 synset-link-set rows.
- 100% remain `needs_review`.

The queue contains only deterministic hashes, changed structural field paths, source pins and review statuses. It contains no lexical forms, raw synset IDs or source payloads. This completes technical preparation for a human OEWN 2026 migration review; it does not accept any change or authorize an upgrade. The 2025 baseline remains unchanged.


The Boku OEWN review-queue artifact was independently rechecked after download: all 6,004 locator/record-hash fields are valid 64-character SHA-256 values, every row is still `needs_review`, and every entry/synset record row has a nonempty changed-field-path list. No raw lexical forms or synset IDs were found in the queue. The full dataset source/license audit [49231713393](https://github.com/Bukoooooo/Boku/actions/runs/49231713393) is also rerunning against the updated source register; its coverage and source/license tests have passed so far, with the final coverage comparison still in progress.


## OEWN derivation sense-POS audit completed (2026-12-14)

The MorphyNet-to-OEWN cross-check now goes beyond lemma-pair matching and candidate headword POS. A tested aggregate-only audit resolves OEWN's exact derivation source sense and target sense key, identifies the candidate endpoint, and compares its candidate-side sense POS with the MorphyNet candidate POS. It checks both edge orientations without losing endpoint identity.

Successful private-source workflow [49288310789](https://github.com/Bukoooooo/Boku/actions/runs/49288310789) passed the test suite, completed private review-material publication, and uploaded aggregate-only artifact `16751895846`. The artifact was downloaded and inspected:
- 95,024 MorphyNet queue rows audited.
- 7,804 rows have an exact OEWN derivation edge for the same normalized lemma pair.
- 6,914 rows have at least one candidate-side sense POS compatible with MorphyNet.
- 877 rows have a candidate-side POS conflict.
- 13 matched rows have an unmapped MorphyNet candidate POS.
- 1,067 matched rows have multiple candidate-side sense POS values.

The 6,914 concordant rows are not approvals. The counts are relation rows, not unique words or independent corroborations; matching POS does not establish semantic sense equivalence or learner-facing family suitability. OEWN and MorphyNet lineage and licensing restrictions remain. The diagnostic did not alter the 97-row human-review shortlist, make decisions, or import words. The public artifact contains aggregate counts only; raw review materials remain private.

This completes the bounded sense-level POS diagnostic milestone. The next priority is to turn the 877 POS conflicts and 13 unmapped rows into a private, evidence-bearing human review queue, while keeping the existing shortlist unchanged; continue rights-chain review separately. No production files, website, or `main` branch were modified.


## OEWN sense-POS conflict review queue prepared and privately published (2026-12-14)

The sense-level POS diagnostic was strengthened to distinguish clean POS concordance from mixed-sense evidence. A candidate relation row is now separately flagged when at least one linked OEWN candidate sense matches the MorphyNet candidate POS but another linked sense conflicts. This avoids treating multi-sense POS ambiguity as a clean match.

The successful, tested workflow [49290020214](https://github.com/Bukoooooo/Boku/actions/runs/49290020214) produced:
- 6,914 rows with at least one compatible candidate-side sense POS (including the mixed rows below).
- 877 rows with candidate-side POS conflict and no compatible sense.
- 32 mixed rows with both compatible and conflicting candidate-side senses.
- 13 rows with unmapped MorphyNet candidate POS.
- 922 total private human-review rows (877 conflict + 32 mixed + 13 unmapped).

The 922-row evidence-bearing CSV and decision schema were published in the private Hugging Face packet `review-queues/morphynet-family-review-queue-2026-12-14-9d48573e391d.zip` (16 files; 6,336,011 bytes; SHA-256 `9ee2e9624d87da76f4e508d0ba46f5e93a911efb619b2e6396389cf35f28846c`). Private publication commit: `da3cf1490dc7f5192337fbf4f3327bb17d6eb025`. The public aggregate-only artifact `16751897194` was downloaded and inspected; it contains no private queue or sense locators.

This is a completed review-preparation milestone, not a linguistic approval. The queue decisions remain blank. The 97-row shortlist, vocabulary, family database, website, and `main` are unchanged. Next: validate the review queue schema and evidence quality, then continue the remaining source-rights and semantic-sense gates.


## Private review decision validation gate tested (2026-12-14)

The new decision validator passed its regression suite and was run against the current private OEWN sense-POS queue in successful workflow [49290982273](https://github.com/Bukoooooo/Boku/actions/runs/49290982273). It confirms all 922 queue rows have corresponding decision records, all 922 remain pending, zero decisions have been entered, and the packet is structurally valid. It rejects duplicate/out-of-queue row locators, unsupported dispositions, incomplete reviewer metadata, invalid UTC timestamps, and missing rationale. The public aggregate artifact `16753517912` was downloaded and inspected; it contains only aggregate JSON summaries, not the private review CSV. The private packet remains in Hugging Face; no human review has been fabricated and no production import is possible through this validator.


## MorphyNet–CogNet rights boundary clarified (2026-12-14)

The MorphyNet paper explicitly describes CogNet as the cognate evidence used by its cross-lingual derivation-enrichment algorithm. It reports a 3% English derivation-enrichment effect, but that is an aggregate result from the 2021 paper, not a row-level provenance marker or a statement that 3% of the current English file is CogNet-derived. The paper-era table reports 200,365 English derivational entries; the current upstream README and Boku's pinned snapshot report 225,131. The paper percentage cannot be projected onto the later snapshot. The current CogNet upstream repository declares CC BY-NC-SA 4.0, while MorphyNet declares CC BY-SA 3.0; the exact CogNet release used by the pinned MorphyNet build remains unproven, and the six-column derivation file has no documented per-row enrichment flag.

The source-license register now records these limits and has passed the dedicated source-register test workflow [49291512947](https://github.com/Bukoooooo/Boku/actions/runs/49291512947). Detailed evidence and questions for qualified review are in `docs/MORPHYNET_COGNET_LICENCE_LINEAGE_REVIEW_2026-12-14.md`. MorphyNet English derivations remain research-only; no affected rows can currently be isolated and no public or commercial import is cleared. Primary evidence: [MorphyNet paper, Sections 3.1–3.2](https://aclanthology.org/2021.sigmorphon-1.5/), [MorphyNet upstream](https://github.com/kbatsuren/MorphyNet), and [CogNet upstream licence and README](https://github.com/kbatsuren/CogNet).


## Sense-POS review workload profiled without exposing lexical data (2026-12-14)

The aggregate audit now reports clean versus mixed POS concordance separately and adds non-lexical review workload statistics. Successful workflow [49291758458](https://github.com/Bukoooooo/Boku/actions/runs/49291758458) passed the full test/audit/validation/publish pipeline. Its inspected artifact `16753048087` shows 6,882 clean POS-concordant rows, 32 mixed-sense rows, 877 pure conflicts, and 13 unmapped POS rows. The resulting private review queue has 922 rows, 805 unique candidates and 784 unique relation pairs. All are suffix relations; relation directions are 418 source-to-target and 504 target-to-source. Candidate POS counts: N 459, J 223, V 203, R 24, U 13.

The aggregate artifact contains category counts only; the evidence-bearing review CSV and decision schema remain in the private Hugging Face packet. Decision validation remains valid with all 922 rows pending and no decisions entered. This helps prioritize manual review without changing the 97-row family shortlist or importing any words.


## Linguabase private-mirror file-level lineage gap identified (2026-12-14)

The earlier 60-file comparison has now been narrowed to the Boku-used files. In the pinned private mirror, both `vocabulary.core` formats, both `vocabulary.full` formats, and both `word_families.core` formats are classified as neither exact v1.0 nor v1.1 releases. By contrast, both `word_families.full` formats and its README match v1.1 only. This matters because the private `vocabulary.core` is used for weak familiarity ranking and the cleaned `word_families.core` tier is Boku's conservative family source.

The file-level comparison is from workflow [49257969714](https://github.com/Bukoooooo/Boku/actions/runs/49257969714), artifact `16736872062`; the source register now records these exact statuses and has regression assertions. Detailed findings are in `docs/LINGUABASE_CC0_UPSTREAM_SOURCE_SCOPE_REVIEW_2026-12-14.md`. The upstream CC0 declaration remains the publisher's stated licence, but the private modified files cannot be treated as a clean byte-verified release snapshot. Their transformation and source lineage need clarification before product import or any claim of fully cleared content. No vocabulary or family data was imported.


The expanded Linguabase file-level source-status regression tests passed in workflow [49292362407](https://github.com/Bukoooooo/Boku/actions/runs/49292362407), including assertions that the Boku-used `vocabulary.core` and `word_families.core` files are neither byte-identical v1.0 nor v1.1, while `word_families.full` matches v1.1 only.


## Sense-level review applied to the strict 97-row shortlist (2026-12-14)

The exact-edge join found that 4 of the 97 strict family shortlist rows (4 unique candidates) have a candidate-side OEWN sense POS conflict. The other 93 had no conflict flag in this diagnostic. All 97 had an exact OEWN-matched relation edge; none were mixed or unmapped. This is a diagnostic filter only, not acceptance or proof of sense equivalence.

Successful workflow [49293167243](https://github.com/Bukoooooo/Boku/actions/runs/49293167243) passed tests and published a private annotated 97-row worksheet, a 93-row no-conflict view, and a 4-row hold view. The versioned 19-file packet is `review-queues/morphynet-family-review-queue-2026-12-14-b070941bb9e2.zip` (6,347,892 bytes; SHA-256 `1945beffd20ce326cc86ae5bc406ea5770c5b821058cee57c21e43f02ecf7f46`). Public aggregate artifact `16752099463` was independently inspected and contains no private row-level worksheet.

The original 97-row shortlist remains unchanged. All 97 are still human-review-only, and the 93-row view must not be treated as import-approved. No vocabulary, family data, website or `main` changes occurred.


## Full private dataset audit rerun passed with updated rights gates (2026-12-14)

Workflow [49292362528](https://github.com/Bukoooooo/Boku/actions/runs/49292362528) reran the complete 8-collection inventory, coverage, relation/split and source-license checks after the Linguabase file-level mirror classifications and MorphyNet–CogNet rights clarification were added. All test and audit steps passed. Artifact `16753957997` was downloaded and inspected; the 10,927-word coverage baseline is unchanged, the key Linguabase file statuses remain as documented, and raw private payloads are neither committed nor artifacted.


## OEWN candidate-gloss POS fallback made explicit (2026-12-14)

The family-review definition enricher now records the candidate's preferred POS values, the POS values actually available for that lemma, and whether the selected glosses are an exact POS match or a fallback because no exact-POS gloss exists. Each selected gloss also carries its selection status and both preferred and available POS sets. Aggregate summaries count fallback and no-definition rows. This closes a reviewer-visibility gap in the previous behaviour, where the code could silently fall back to glosses from another POS.

A regression fixture now deliberately requests a verb gloss for a noun-only lemma and asserts that the noun definition is labelled `pos_fallback_no_exact_match`, with the requested and available POS values preserved. The implementation and test are committed on `research/dataset-integration-2026-12-12` (implementation commit `8436a005`; test commit `d6750fa9`). GitHub has not returned a workflow run for the test commit yet, so this change is not reported as CI-passed. The fallback remains reviewer context only; it does not infer POS compatibility or semantic equivalence. No production files, vocabulary entries, or family approvals were changed.


The aggregate evidence-quality audit and workflow summary now carry the candidate POS-selection status counts, including explicit fallback and no-definition totals, without exporting lexical forms or row-level definitions. Regression assertions cover the aggregate counters. Commits: audit `7b73abf6`, test `19070a21`, workflow summary `41c4f1ac`. The next workflow execution will exercise the end-to-end path; until a run is returned and inspected, these changes remain unverified by CI.


## Candidate gloss filtering corrected to use the relation's POS (2026-12-14)

A review of the shortlist schema found a more important issue in the first fallback-label implementation: it had used `oewn_pos_values`, which describes POS observed for the candidate lemma in OEWN, rather than the MorphyNet relation's `candidate_pos_values`. The enricher now maps MorphyNet POS codes to OEWN POS labels (N→n, V→v, J→a/s, R→r) and uses those expected values to select candidate glosses. It records the mapped expected POS alongside the lemma's available OEWN POS values and labels any cross-POS fallback explicitly. The regression fixture now deliberately gives a noun-only lemma a verb relation POS while setting the separate OEWN POS field to a conflicting value, proving that the relation POS drives selection.

The first CI attempts exposed an incomplete fixture update; the test was corrected rather than treating those failures as passing. The dedicated MorphyNet test workflow [49301979042](https://github.com/Bukoooooo/Boku/actions/runs/49301979042) passed, including the revised definition-enrichment regression test. At the time of this entry the full review-queue build was still running; its later successful completion and inspected aggregate results are recorded in the following section. No review decisions, vocabulary imports, family approvals, or production edits were made.


## End-to-end review-queue build verified (2026-12-14)

The corrected build completed successfully in [workflow run 49301979055](https://github.com/Bukoooooo/Boku/actions/runs/49301979055), and the dedicated test workflow passed in [run 49301979042](https://github.com/Bukoooooo/Boku/actions/runs/49301979042). The build executed the private review packet tests, MorphyNet queue generation, Linguabase ranking, human-review template generation, OEWN sense-POS audit, private Hugging Face publication, and aggregate-only artifact upload.

The run's aggregate evidence-quality summary reports:
- 97 strict shortlist rows across 33 curated family groups.
- 97/97 candidate glosses have an exact mapped MorphyNet-to-OEWN POS match; zero POS fallbacks and zero missing candidate definitions.
- 97/97 matched-anchor definitions and 97/97 family-base definitions.
- 97/97 rows have MorphyNet relation evidence; 6 have multiple relation edges.
- 4 shortlist rows remain flagged for candidate-sense POS conflict; the other 93 have no such flag. The 93-row view is not an approval list.
- 97 rows have no common inflection-pattern flag, which is not proof that every proposal is derivational.
- The broader sense-POS audit remains 922 pending rows (877 conflicts, 32 mixed, 13 unmapped), with zero human decisions recorded.

The uploaded public artifact `boku-morphynet-family-review-aggregate-summary` (artifact ID `16760252447`) was downloaded and inspected. It contains aggregate JSON summaries and the decision schema only; it contains no row-level lexical forms or sense locators. Raw review materials were published to the private Hugging Face repository. No vocabulary imports or family approvals were made, and no production files were modified.

This is a verified pipeline milestone, not completion of linguistic or rights review. Next work remains human review of the 93 unflagged proposals and 4 held proposals, sense-level semantic checking, and source-rights clearance before any Boku content promotion.


## OEWN sense-context truncation is now visible (2026-12-14)

The reviewer packet previously capped candidate glosses at three and anchor/family-base glosses at two without recording how many senses were omitted. The enricher now records, for each candidate, matched anchor, and family base, the number of available gloss records, number selected, and whether the context was truncated. The aggregate evidence-quality summary reports candidate, anchor, and family-base truncation counts. This does not remove the limits, but prevents a short displayed gloss list from being mistaken for a complete sense inventory.

Regression fixtures now include a candidate with four eligible gloss records and an anchor with three, asserting the selected/available counts and truncation flags. The workflow summary also reports truncation totals. The end-to-end build triggered by these changes is queued as [run 49302772548](https://github.com/Bukoooooo/Boku/actions/runs/49302772548); the test and aggregate results are pending. No production paths or Boku vocabulary/family data were modified.


## Definition-context regression build passed; anchor-list truncation gap addressed (2026-12-14)

The corrected end-to-end review build completed successfully in [workflow run 49306984361](https://github.com/Bukoooooo/Boku/actions/runs/49306984361), and the dedicated test workflow [49306984338](https://github.com/Bukoooooo/Boku/actions/runs/49306984338) passed. The earlier failed attempt exposed two real issues (a missing comma in summary metadata and an incorrect multi-POS fixture expectation); both were corrected, and the passing run exercised the complete workflow.

The downloaded public aggregate artifact `16761138143` was inspected. It contains aggregate JSON and the decision schema only, not private row-level lexical forms or sense locators. Its definition summary reports:
- 97/97 candidate rows with definitions, all exact preferred-POS matches; zero fallback and zero missing definitions.
- Candidate gloss context: 148 eligible records available across rows, 141 selected; 4 rows have more than the three-gloss limit.
- Matched-anchor gloss context: 69 rows have at least one anchor whose gloss list exceeds the two-gloss limit.
- Family-base gloss context: 82 rows have more than the two-gloss limit.
- The strict shortlist remains 97 rows across 33 curated families; 4 rows have candidate-sense POS conflicts and 93 have no such flag. No decisions were recorded for the 922-row broader sense-POS queue.

A further audit of the enricher found that although every matched-anchor name was retained, only the first three anchors received gloss context, without an explicit count showing when the anchor list itself was longer. The enricher now records available/selected/truncated counts for the matched-anchor list, and the regression fixture covers a four-anchor case. The workflow job summary now reports these totals. These latest anchor-list metadata changes are committed but await their own CI run; they must not be treated as verified until that run passes.

The passing build did not approve any proposals, import words, or modify production files. MorphyNet/CogNet rights questions and all human linguistic decisions remain open.

## Anchor-list truncation regression and full build verified (2026-12-14)

The follow-up anchor-list truncation change passed the dedicated test workflow and the full end-to-end workflow [run 49307715736](https://github.com/Bukoooooo/Boku/actions/runs/49307715736). The fixture deliberately supplies four matched anchors and verifies that the reviewer context reports four available, three selected, and `truncated=true`; the production shortlist currently has one matched anchor per row, so the latest aggregate correctly reports zero rows with a truncated anchor list and 97/97 matched-anchor words receiving context.

The run 127 public artifact (ID `16761778547`) was downloaded and inspected. It contains eight aggregate JSON summaries and the family-review decision schema only. It contains no private row-level lexical forms, definitions, or sense locators. Definition-context totals remain: 148 candidate gloss records available, 141 selected; 69 rows with at least one anchor gloss list truncated; 82 family-base rows with truncated gloss context; 97/97 candidate definitions exact preferred-POS matches, with no fallback or missing definitions.

Run 127 completed all steps successfully, including private review packet publication and aggregate-only artifact upload. The 922-row OEWN sense-POS review queue still has 0 completed decisions; the 97-row strict shortlist still has four candidate-sense POS conflict flags. Neither a no-conflict flag nor a definition is an approval.

Safety check: comparing `main` with `research/dataset-integration-2026-12-12` shows 2,696 commits ahead and 57 behind, with 283 changed files in the comparison response. The changed top-level areas are `.github`, `THIRD_PARTY_NOTICES.md`, `data/research`, `docs`, `research`, and `schemas`; no `src`, `public`, `assets`, root application entry, package manifest, or non-research `data` paths were changed. No merge, rebase, or production edit was performed.

## Upstream pin-gap audit and regression coverage (2026-12-14)

The previously defined Fixie/CogNet upstream pin-gap audit was given dedicated pure-function regression coverage and wired into its workflow before network acquisition. The new tests cover Zenodo licence metadata normalization, optional metadata handling, CogNet archive identity, and the critical distinction between a verified historical CogNet archive and an unproven exact MorphyNet build input. Existing streaming hash-integrity tests also run in the same job.

The workflow [run 49311805552](https://github.com/Bukoooooo/Boku/actions/runs/49311805552) passed. Its test step passed before the live upstream audit. The aggregate artifact (ID `16763787175`) was downloaded and inspected: all four Fixie release files match the Zenodo record's published size and MD5 and are byte-identical to the pinned Hugging Face mirror copies. Zenodo identifies Fixie version 1.0, DOI `10.5281/zenodo.24264741`, published 2026-11-15, under CC BY-SA 3.0. The CogNet v2.0 archive Git commit/blob identity also matches the pinned historical archive record. However, this still does not prove that MorphyNet's exact build used that CogNet archive, and the MorphyNet TSV still does not expose row-level CogNet enrichment flags. Keep LIC-07/LIC-15 and the affected derivation distribution restriction open.

The public artifact contains metadata, checksums, and file identities only; it contains no raw lexical rows. No private Hugging Face mirror payload was accessed by this audit, no source was imported, and no licence status was upgraded.


## Linguabase aggregate-fingerprint withholding (2026-12-15)

A policy audit found that Linguabase `family_candidate` hashes were still allowed into public aggregate fingerprint outputs despite unresolved source-to-table lineage and third-party rights questions under LIC-10/11/12. The source export policy now blocks those hashes with reason `linguabase_family_upstream_rights_unresolved`. Regression coverage was updated to require the block. This applies to public aggregate fingerprints only; local research JSONL behavior is unchanged. The CC0 declaration remains recorded as publisher-declared, not invalidated, and no rows were approved or imported. The dedicated JSONL export-policy workflow [49402383233](https://github.com/Bukoooooo/Boku/actions/runs/49402383233) completed successfully on 2026-12-15; its policy test step passed. This validates the guard and regression fixture, not legal rights or production eligibility.


## OEWN aggregate fingerprint withholding (2026-12-15)

A source-register consistency check found that OEWN semantic-relation fingerprints were allowed in public aggregate hash artifacts despite the explicit research-only distribution gate pending qualified review of CC BY 4.0 and underlying Princeton WordNet terms. The export policy now withholds those relation and endpoint fingerprints under reason `oewn_redistribution_review_required`; local research JSONL remains separate. Regression coverage now requires the block. No source data, licence status, or production approvals changed. The dedicated JSONL export-policy workflow [49402904601](https://github.com/Bukoooooo/Boku/actions/runs/49402904601) completed successfully on 2026-12-15; the export-policy test step passed. This validates the technical gate, not legal rights or production eligibility.


## Integrated relation-pair reconciliation verified (2026-12-15)

The integrated local reconciliation workflow [49402904740](https://github.com/Bukoooooo/Boku/actions/runs/49402904740) completed all 12 steps successfully. Its aggregate-only artifact (16817398089) was downloaded and inspected. The three JSON reports contain aggregate counts and source metadata only; no lexical forms, raw source payloads or hash arrays were uploaded. The endpoint report explicitly notes that hashes are potentially guessable and are not anonymization.

The graph audit reports 4,628,037 unique edges: 3,973,513 candidate, 654,524 review-only, 2,180 conflict-status and 652,344 insufficient-evidence. Accepted and rejected edge counts remain zero. Each unique edge has exactly one source dataset and one distinct lineage group in this snapshot; there is no exact cross-source edge overlap. The audit separately records 1,482 duplicate source-payload records across 1,413 edges, with zero repeated source-record assertions. These are provenance/data-quality diagnostics, not independent corroboration or grounds for automatic deletion.

The Etymology-DB comparison contains 204,796 candidate typed pairs. Against the only general-source pair set admitted by the current aggregate-fingerprint policy (UniMorph inflection), exact typed-pair overlap is zero; ordered endpoint-pair overlap is 61 and unordered overlap is 1,390. The endpoint-form comparison found 745 shared normalized-form hashes between 11,220 UniMorph endpoint forms and 155,998 Etymology-DB English endpoint forms. These form/pair overlaps are manual review leads only and do not prove relation equivalence, direction or sense identity.

The detailed report is docs/RELATION_PAIR_RECONCILIATION_RESULTS_2026-12-15.md. No candidate was approved or imported, no rights status changed, and no production files, website or main branch were modified. Overall completion remains 82%; automated research gates are complete, while human linguistic review, rights clearance, audience/content review and product-owner decisions remain open.


## Public review-queue fingerprint minimization (2026-12-15)

A further audit found that the Linguabase definition-duplicate public artifact contained word-key and definition fingerprint hashes in its review queue. Although plaintext was absent, these hashes are not anonymization and word-key hashes can be tested against known vocabulary. The queue output has been reduced to row locators, duplicate classifications and counts only; fingerprint values remain internal to the analysis and are not serialized to the public artifact. Regression coverage now rejects hash-bearing public queue fields. The regression workflow [49413653883](https://github.com/Bukoooooo/Boku/actions/runs/49413653883) passed, and the live audit workflow [49413647810](https://github.com/Bukoooooo/Boku/actions/runs/49413647810) completed successfully. Its uploaded artifact (ID `16818183764`) was downloaded and inspected: the public review queue contains 1,364 groups and no hash/fingerprint fields or plaintext lexical forms.

The authoritative integrated graph count is 4,628,037 unique edges (not 4,623,037). The latter figure appeared in an assistant progress message and was a reporting error; the downloaded workflow artifact and detailed reconciliation report agree on 4,628,037.


## Repeated source-payload diagnostic completed (2026-12-15)

The corrected aggregate diagnostics completed in workflow [49415602168](https://github.com/Bukoooooo/Boku/actions/runs/49415602168). All 12 workflow steps passed, and aggregate artifact [16823254452](https://github.com/Bukoooooo/Boku/actions/runs/49415602168) was downloaded and inspected. The 1,482 repeated source-payload excesses are now attributed by dataset and source file: Etymology-DB contributes 1,391 across 1,324 affected edges in `upstream:etymology-db.parquet`; UniMorph contributes 91 across 89 affected edges in `UniMorph/eng-master/eng`. Linguabase, MorphyNet and Open English WordNet contribute zero duplicate-payload excess in this snapshot. The audit records zero repeated source-record assertions. These are distinct-row payload repeats, not grounds for automatic removal or merging. The detailed report is `docs/REPEATED_SOURCE_PAYLOAD_DIAGNOSTIC_RESULTS_2026-12-15.md`.

The artifact contains exactly three aggregate JSON reports and no raw JSONL, lexical forms, source payloads or hash arrays. Graph totals remain 4,628,037 unique edges, 3,973,513 candidate, 654,524 review, and zero accepted/rejected. No production import, licence change, merge or deployment occurred. Overall research completion remains 82%; human content review, rights clearance, audience/content review and product-owner decisions remain open.


## Version-aware repeated-payload multiplicity audit verified (2026-12-15)

The dataset-version boundary correction and multiplicity distribution audit completed in workflow [49428517869](https://github.com/Bukoooooo/Boku/actions/runs/49428517869), commit `c973124b83dd011d393045164c2c98f4c9855af3`. All 12 steps passed, including private general-dataset, Etymology-DB and Linguabase normalization, graph aggregation, endpoint comparison, relation-pair comparison and aggregate-only artifact upload. The dedicated aggregate regression workflow [49428517933](https://github.com/Bukoooooo/Boku/actions/runs/49428517933) also passed.

Downloaded artifact [16832042929](https://github.com/Bukoooooo/Boku/actions/runs/49428517869) was inspected. It contains exactly three aggregate JSON reports, no normalized JSONL or private row-level material. The version-aware repeated-payload group report reconciles exactly:

- Etymology-DB: 1,325 groups (1,267 occurring twice; 58 occurring 3+ times: 52 triplicate, 4 quadruple, 2 quintuple), 2,716 rows and 1,391 excess records.
- UniMorph inflections: 89 groups (87 occurring twice; 2 triplicate), 180 rows and 91 excess records.
- Total: 1,414 groups, 2,896 rows and 1,482 excess records. The multiplicity distribution independently reproduces both row and excess totals.

The version is now part of dataset-level and source-file-level duplicate grouping, so repeated payloads across distinct dataset releases are not conflated. The earlier pre-version-boundary report's 1,482 excess / 1,413 affected-edge figures are superseded for multiplicity interpretation. The excess total happens to remain unchanged in this pinned snapshot; group count and affected-edge count are distinct measures. The audit still reports zero repeated source-record assertions. No records were removed or merged.

The public artifact was checked for privacy: exactly three aggregate reports; no lexical forms, raw source payloads, hash arrays or private row-level records. Hashes are explicitly not anonymization. Graph totals remain 4,628,037 unique edges (3,973,513 candidate; 654,524 review; zero accepted/rejected). No candidate was approved or imported, no licence status changed, and no production files, website, or `main` branch were modified. Overall research completion remains 82%; human linguistic review, rights clearance, audience/content review and product-owner decisions remain open.


## Public artifact privacy audit: Linguabase clue-bundle preview (2026-12-15)

A workflow-level review found that `.github/workflows/linguabase-clue-bundle-preview.yml` uploaded both the aggregate preview and `clue-bundle-review-queue.json`. The row-level queue did not contain plaintext lexical forms, but it did contain source-file names, row locators, and SHA-256 source-record fingerprints. Those fingerprints are not anonymization and create avoidable linkability in a public workflow artifact.

Corrected on the research branch in commit `9bcc17b717d826a78a0ef6edc4a242a5fb8e987b`:
- The workflow now deletes the local JSONL payload and row-level review queue before artifact upload.
- The uploaded artifact is restricted to `clue-bundle-preview.json`, the aggregate-only report.
- The workflow explicitly verifies both local files are absent before upload.
- The local queue remains available only during the runner job for internal processing; it is not included in the uploaded artifact.
- The workflow run is pending verification at the time of this documentation update.

This is a targeted safeguard, not a claim that every historical or current research artifact has been exhaustively privacy-audited. No production data, `main`, or live website was changed.


## Expanded public artifact privacy audit: row-level review queues (2026-12-15)

The audit expanded from the clue-bundle workflow to three additional normalization workflows. Their row-level review queues contained source-file names, source-row locators, and/or source-record SHA-256 fingerprints. They did not need to be public artifacts: the corresponding aggregate preview JSON/Markdown files already carry counts and reason summaries. A SHA-256 fingerprint is not anonymization, and row locators can make source rows directly retrievable by anyone with the source snapshot.

Corrected on the research branch:
- `.github/workflows/linguabase-clue-bundle-preview.yml`: deletes both local lexical JSONL and row-level clue review queue before upload; uploads only `clue-bundle-preview.json`. Commit `9bcc17b717d826a78a0ef6edc4a242a5fb8e987b`.
- `.github/workflows/dataset-normalization-preview.yml`: uploads only normalization preview JSON/Markdown; excludes `normalization-review-queue.json`. Commit `93fb388c6cb09573aff77257ad5a8ada0b2e96be`.
- `.github/workflows/etymology-db-normalization-preview.yml`: uploads only normalization preview JSON/Markdown; excludes `normalization-review-queue.json`. Commit `805a034609b2a3b2bb327be03e2c31be09463267`.
- `.github/workflows/linguabase-semantic-normalization-preview.yml`: uploads only semantic preview JSON/Markdown; excludes `semantic-review-queue.json`. Commit `d2eb03cf9ed0b6366fb98eb3110b36647f2ca939`.

The row-level queues remain local to their respective runner jobs and are not uploaded as public artifacts. This is a workflow configuration safeguard; individual workflow runs still need to complete and their resulting artifact manifests need verification. Historical artifacts created before these changes are not retroactively altered and require separate retention/deletion review if they remain accessible.

Audit scope remains targeted rather than exhaustive. No production vocabulary, `main`, or live website was changed; no candidate was accepted, rejected, or imported.


The same audit identified two more public artifact paths with row-level SHA-256 locator queues. Their queue files contain no plaintext word forms, but the hashes are linkable fingerprints and are unnecessary in public artifacts. Both workflows now upload only their aggregate report:
- `.github/workflows/oewn-relation-graph-comparison.yml`: artifact restricted to `relation-diff.json`; excludes `boku-relation-edge-review-queue.json`. Commit `dff4c6396cce531240fbb3016c8deac17aa68e1e`.
- `.github/workflows/linguabase-group-resource-preview.yml`: artifact excludes `group-resource-review-queue.json`; retains aggregate preview JSON. Commit `bea608869bc8638cab60ceba62aa42df344b1ba4`.

Additional reviewed workflows:
- `oewn-private-review-triage.yml` uploads only `aggregate-triage.json` and `aggregate-triage.md`; the detailed reviewer packet is uploaded to the private Hugging Face dataset repository, not the GitHub artifact.
- `morphynet-family-queue-build.yml` uploads aggregate summaries and decision schema files only; its raw review materials are published to the private Hugging Face repository.
- `linguabase-semantic-data-audit.yml` emits aggregate counts/distributions without row-level queues.
- `oewn-2025-release-comparison.yml` emits aggregate comparison metrics and explicitly omits lexical forms and synset identifiers.

The expanded audit is still not exhaustive. It covers selected artifact-producing workflows and their output-generation paths; historical artifact retention and the remaining workflows still need review.


Further artifact checks found two additional cases:
- `.github/workflows/linguabase-grouping-audit.yml` previously uploaded the entire output directory, including a row-level locator/hash queue and a JSON report with arrays of SHA-256 hashes of target member forms. The artifact is now restricted to the Markdown aggregate report, which contains aggregate table statistics and no raw category names, words, or source rows. Commit `242c2f57ecc334e59ecd8cb05e628b7f28a49cb2`.
- `.github/workflows/linguabase-topic-member-count-audit.yml` previously uploaded the entire output directory, including a row-level locator/hash queue. The artifact is now restricted to `topic-member-audit.json`, which contains aggregate counts and explicitly notes that hashes are not anonymization. Commit `c6c1dd9e29edab25370f85246819783c49ea3f29`.

In total, eight workflow artifact configurations have now been tightened in this targeted pass. This count describes configuration changes, not a completed audit of every historical artifact or all 55 workflow definitions.


## Derivation relation review queue moved to private storage (2026-12-15)

The derivation relation audit previously uploaded `relation-review-queue.json` as a public GitHub Actions artifact. It contained pair hashes, source row locators, and source-record hashes. Although it omitted plaintext forms, these hashes are linkage identifiers, not anonymization. The queue is no longer published in the public artifact.

Changes on the research branch:
- `research/datasets/audit_relation_lineage.py` now publishes the locator/hash queue to the private Hugging Face review branch `research-relation-lineage-review-2026-12-14`, alongside the private reviewer packet. It downloads the uploaded queue again and verifies the item count.
- `.github/workflows/dataset-relation-audit.yml` now uploads only `relation-lineage.json` and `relation-lineage.md`.
- `.github/workflows/private-review-queue-preflight.yml` now downloads the locator/hash queue directly from the private Hugging Face repository using `HF_TOKEN`, then flattens, batches, verifies, and removes all private review files in runner-local storage.
- Audit workflow run [49445417537](https://github.com/Bukoooooo/Boku/actions/runs/49445417537) passed. Its artifact ZIP was inspected and contains exactly `relation-lineage.json` and `relation-lineage.md`.
- Private queue preflight run [49445485112](https://github.com/Bukoooooo/Boku/actions/runs/49445485112) passed, including private queue download, batch integrity verification, and runner-local cleanup.

This moves the row-level review identifiers out of public artifacts while preserving the private reviewer workflow. No source assertions were accepted or rejected, and no production data was changed.


## Additional segmentation audit artifact safeguards (2026-12-15)

Two more artifact-producing workflows were checked:
- `.github/workflows/morphoseg-fixie-role-audit.yml` previously uploaded the whole output directory, which included a row-level review queue containing lexical word forms and source-row hashes. It now uploads only `role-audit.json` and `role-audit.md`; the word-bearing review packet remains private in the Hugging Face repository. Commit `5ef54c92ead97c5b7973ef8dcec981a30524cfd2`.
- `.github/workflows/unimorph-segmentation-field-audit.yml` previously uploaded JSON containing exact source-row hashes and locators. It now uploads only the Markdown structural summary, and that summary labels the two entries as review cases rather than exposing source row numbers. Commit `bcd45b7bd23359a32a41d3b0707c185f476abd17` updates the report generator; commit `4b50db1e9e22108286e296b64fe9fb813fd2ac77` restricts the artifact.

At this intermediate stage, eleven workflow artifact configurations had been tightened. Subsequent artifact inspections and additional workflow safeguards are recorded in the later dated sections below.


## OEWN relation aggregate hash-sample cleanup (2026-12-15)

Post-download inspection of the first corrected OEWN relation artifact found that `relation-diff.json` still included sample SHA-256 arrays from the graph-diff helper and changed-source locator helper. The row-level queue had been excluded, but these embedded hashes were still linkage identifiers and were not needed for aggregate comparison.

Corrected in `research/datasets/compare_oewn_relation_graphs.py`:
- The public report now strips sample edge-hash arrays and changed-source locator-hash arrays before serialization.
- The report policy now explicitly says aggregate counts only, with no record IDs or linkage hash arrays.
- The full private review queue remains runner-local and is not uploaded; only its aggregate summary is included.
- Latest workflow rerun is pending/in progress and must be inspected before calling the fix verified.

Historical artifact `16833409709` from run [49444912804](https://github.com/Bukoooooo/Boku/actions/runs/49444912804) contains the earlier hash-sample arrays. It contains no plaintext lexical forms or record IDs, but the hash arrays are not anonymization. The available GitHub connector does not expose artifact deletion, so this historical artifact has not been deleted by this audit. Its recorded expiry is 2027-01-14; the repository owner can delete it from the workflow run's Artifacts section if immediate removal is desired.

The MorphoSeg role-audit artifact from run [49445704157](https://github.com/Bukoooooo/Boku/actions/runs/49445704157) was inspected and contains exactly `role-audit.json` and `role-audit.md`. The UniMorph field-audit artifact from run [49445789934](https://github.com/Bukoooooo/Boku/actions/runs/49445789934) contains exactly `field-audit.md`, with no row locator or hash JSON.


OEWN hash-sample cleanup verification:
- Updated workflow run [49446012013](https://github.com/Bukoooooo/Boku/actions/runs/49446012013) passed.
- Artifact `16835740668` was downloaded and inspected. It contains exactly `relation-diff.json`; recursive key inspection found no hash arrays or locator-hash samples. The official release archive checksum remains as a public integrity pin, not a lexical-record fingerprint.

A further low-risk queue exclusion was applied to `.github/workflows/linguabase-definition-duplicate-audit.yml`: the public artifact now contains only the aggregate JSON/Markdown reports and excludes the row-locator review queue. Commit `336f6f57ac7ab31419ff45841d4a34352b9850a8`. The post-change workflow run still needs artifact inspection.

This intermediate count was superseded by subsequent changes. The current targeted configuration count is fifteen; the group-resource preview has since completed and the semantic preview remains in progress.


Historical derivation relation artifact retention check:
- The pre-change artifact from run `49040927886` is `16645415837`, expires 2027-01-11, and is not expired. It was the locator/hash-only source queue used by the old preflight workflow. It contains no plaintext lexical forms, but it is a public linkage artifact and is superseded by the private-HF queue flow verified in run `49445485112`.
- Like the earlier OEWN hash-sample artifact, this historical artifact has not been deleted because the available connector exposes artifact listing/download but no delete action. The repository owner can remove it from the run's Artifacts section for immediate cleanup.


## Critical Etymology-DB public artifact exposure and remediation (2026-12-15)

The expanded audit found that `.github/workflows/etymology-db-acquisition-audit.yml` uploaded eleven source-bearing CSV review files to public GitHub Actions artifacts. Inspection of artifact `16744957235` confirmed candidate terms, related terms, source words, candidate words, and source/relation metadata in the CSVs. This was not merely a hash/locator exposure. The artifact archive was about 19.3 MB compressed, with large uncompressed CSVs. Three historical artifacts from this workflow remain unexpired:
- `16744957235`, run `49275341448`, expires 2026-12-28.
- `16744577439`, run `49275532446`, expires 2026-12-28.
- `16733069189`, run `49250328327`, expires 2026-12-28.

Corrective changes on the research branch:
- Added `research/datasets/publish_private_etymology_review_materials.py` with metadata-only manifest generation, immutable/idempotent private uploads, and post-upload byte verification.
- Added `research/datasets/test_publish_private_etymology_review_materials.py` to verify manifest privacy and fail-closed behavior.
- Updated `.github/workflows/etymology-db-acquisition-audit.yml` to publish the eleven source-bearing CSVs to private Hugging Face storage and restrict the public artifact to aggregate JSON summaries, a public language-code mapping, and source checksum metadata.
- Updated `.github/workflows/etymology-db-source-audit.yml` to send its candidate queue to the private Hugging Face repository and publish only the metadata summary publicly.
- The private destination is `Gwizdo/Boku-Datasets`, branch `research-etymology-db-review-2026-12-15`; the source-audit workflow uses a separate private folder so its packet cannot overwrite the acquisition-audit packet.

The corrected acquisition workflow run is still in progress; the private upload and artifact manifest must be verified before this fix is marked complete. The three historical public artifacts have not been deleted by this audit because the available GitHub connector does not expose artifact deletion. They remain accessible until their expiry dates unless the repository owner deletes them manually from each workflow run's Artifacts section. Immediate manual deletion is recommended.


Etymology-DB remediation verification:
- Corrected acquisition workflow run [49446883887](https://github.com/Bukoooooo/Boku/actions/runs/49446883887) passed all steps, including publisher tests, private upload, and aggregate artifact upload.
- The private Hugging Face publisher uploaded 11 CSVs totaling 308,118,544 bytes and 419,421 data rows to `Gwizdo/Boku-Datasets`, branch `research-etymology-db-review-2026-12-15`, path `review-queues/etymology-db-source-review-2026-12-15`. Each file was downloaded again and SHA-256 verified. No review decisions were made.
- Public artifact `16836451697` was downloaded and inspected. It contains exactly 12 aggregate/metadata files; none of the eleven source-bearing CSV review files are present.
- The focused source-audit publisher mode is covered by unit tests and uses a separate private destination folder.

The three older public CSV-bearing artifacts listed above still require manual deletion by the repository owner. They are not altered by the successful new run.


## OEWN release-impact queue and private relation packet verification (2026-12-15)

- `.github/workflows/oewn-release-comparison.yml` now uploads only aggregate `release-comparison.json` and `release-comparison.md`; the locator-hash-only Boku impact queue is published to the private HF branch `research-oewn-release-review-2026-12-15`, versioned by workflow commit SHA.
- Workflow [49447990023](https://github.com/Bukoooooo/Boku/actions/runs/49447990023) passed. Its private queue was uploaded and re-downloaded for summary verification: 251 entry rows, 1,081 synset rows, and 32 synset-link-set rows, all pending human review. The public artifact `16836383021` contains exactly the two aggregate report files.
- The separate OEWN relation review packet publisher is now versioned and idempotent. Workflow [49448111865](https://github.com/Bukoooooo/Boku/actions/runs/49448111865) passed and published a private 2,201-row packet (1,407 removed, 794 added; 246 synset and 1,955 sense rows), all pending human review. No public raw review rows were produced.
- Linguabase group-resource preview [49444918945](https://github.com/Bukoooooo/Boku/actions/runs/49444918945) passed; artifact `16836602965` was inspected and contains exactly `group-resource-preview.json`, not the local row-level queue.
- The semantic normalization preview remains in progress and still needs artifact verification.

The Etymology-DB publisher's immutable guard correctly rejected two subsequent outputs that differed from the first private version rather than overwriting review evidence. The workflow now versions each private packet path by the research commit SHA; run [49447556797](https://github.com/Bukoooooo/Boku/actions/runs/49447556797) passed with all eleven CSVs re-published under a new versioned folder and byte-verified.

The artifact-configuration count is now fifteen; the private relation preflight was also updated to retrieve its queue from private Hugging Face storage. The targeted audit remains non-exhaustive for historical artifacts and the remaining workflow definitions.


## Linguabase row-level review queues moved to private storage (2026-12-15)

Three more workflows previously uploaded their entire output directories, including locator/hash-only review queues. The queue builders were checked: they contain source file names, row locators, SHA-256 fingerprints, classifications/reasons, and field names, but no plaintext words, definitions, clue text, or source payload values. The queues are useful for later review, so they were moved to private storage rather than discarded.

A shared validator/publisher was added:
- `research/datasets/publish_private_linguabase_review_queue.py` enforces a strict allowed-field schema and rejects raw lexical/payload keys, then publishes each queue to private Hugging Face storage using a commit-versioned path and byte-verifies the upload.
- `research/datasets/test_publish_private_linguabase_review_queue.py` covers valid locator/hash rows, raw-field rejection, unexpected-field rejection, and source-revision mismatch.
- Private destination: `Gwizdo/Boku-Datasets`, branch `research-linguabase-review-queues-2026-12-15`.

Verified workflow results:
- Clue audit [49449439946](https://github.com/Bukoooooo/Boku/actions/runs/49449439946): 15,295 private review rows; public artifact `16837652036` contains only `clue-audit.json` and `clue-audit.md`.
- Duplicate-payload audit [49449432750](https://github.com/Bukoooooo/Boku/actions/runs/49449432750): 27,185 private review rows; public artifact `16836193260` contains only `duplicate-payload-audit.json` and `duplicate-payload-audit.md`.
- Duplicate-headword audit [49449425409](https://github.com/Bukoooooo/Boku/actions/runs/49449425409): 13,009 private review rows; public artifact `16837870505` contains only `duplicate-audit.json` and `duplicate-audit.md`.

All 55,489 Linguabase queue rows remain pending human review. No automatic deduplication, acceptance, rejection, or production import occurred. No historical artifacts from these three workflows were present before the corrected runs.

The targeted pass now covers eighteen artifact-producing workflow configurations. Two report generators were additionally sanitized: the dataset inventory no longer exports documentation excerpt text, and the Linguabase semantic documentation audit now exports headings and character counts only. The private preflight workflow was also adapted to retrieve its relation queue directly from private Hugging Face storage.


## Documentation excerpt minimization verification (2026-12-15)

- The Linguabase semantic documentation report now contains only README paths, document/section character counts, and section headings. It no longer exports README body text or content hashes.
- Workflow [49449091433](https://github.com/Bukoooooo/Boku/actions/runs/49449091433) passed. Artifact `16837272376` was inspected: it contains only `linguabase-semantic-docs.json` and `linguabase-semantic-docs.md`; the JSON schema has only `path`, `character_count`, and `sections`, with section `heading` and `character_count` fields.
- The broader dataset inventory report generator now records counts of licence-relevant documentation lines instead of exporting those lines. Its verification run [49448607280](https://github.com/Bukoooooo/Boku/actions/runs/49448607280) is still running; artifact inspection remains pending.


## Etymology-DB release graph queue privacy safeguard (2026-12-15)

The upstream release audit also generated `etymology-db-graph-review-queue.json` with row locators and source-record hashes. It contained no lexical values, but the queue is now private rather than part of the public artifact.
- Added `research/datasets/publish_private_etymology_graph_queue.py` and privacy tests. The publisher accepts only the source checksum plus row locator/hash, reason, and status fields; it rejects term/related-term and other raw record fields.
- Updated `.github/workflows/etymology-db-release-audit.yml` to publish the queue to the private Etymology review branch and upload only the aggregate JSON/Markdown reports.
- No previous artifact for this workflow existed at the time of the change. Corrected workflow run [49450127921](https://github.com/Bukoooooo/Boku/actions/runs/49450127921) is in progress; its private queue and artifact manifest still require verification.

The targeted artifact configuration count is now nineteen. The remaining workflow definitions and all historical artifact retention are not yet exhaustively audited.


## Final verification of pending aggregate-only runs (2026-12-15)

- Linguabase semantic normalization run [49445046720](https://github.com/Bukoooooo/Boku/actions/runs/49445046720) passed. Artifact `16837542622` contains exactly `semantic-preview.json` and `semantic-preview.md`; the row-level semantic review queue is not present.
- Etymology-DB release graph run [49450127921](https://github.com/Bukoooooo/Boku/actions/runs/49450127921) passed. The locator/hash queue (9,319 rows) was uploaded and byte-verified in private HF storage. Artifact `16836318821` contains only the aggregate JSON and Markdown report.
- Dataset inventory run [49448607280](https://github.com/Bukoooooo/Boku/actions/runs/49448607280) passed. Artifact `16835949220` was inspected: its documentation audit contains headings, licence indicators, boolean flags, and a relevant-line count only; no documentation excerpt text is present.

These checks close the pending verification items for the targeted artifact privacy pass. The audit is still not exhaustive across all historical artifacts or every workflow file.


## Historical public artifact inventory: priority cleanup list (2026-12-15)

A repository-wide Actions artifact listing and representative ZIP inspections found eighteen unexpired historical artifacts that should be manually deleted. The available GitHub connector can list/download artifacts but cannot delete them.

**High priority: word-bearing source review material (4 artifacts).** These include lexical forms and source-derived review data; the MorphyNet packet also includes definition-enriched shortlist CSVs.
- MorphyNet family review queue: artifact `16739560191`, run [49262401368](https://github.com/Bukoooooo/Boku/actions/runs/49262401368), expires 2026-12-28. ZIP inspection confirmed multiple word-bearing CSVs, including the full family review queue, candidate index, cross-checks, and definition-enriched shortlist.
- Etymology-DB acquisition artifacts: `16744957235` / run [49275341448](https://github.com/Bukoooooo/Boku/actions/runs/49275341448), `16744577439` / run [49275532446](https://github.com/Bukoooooo/Boku/actions/runs/49275532446), and `16733069189` / run [49250328327](https://github.com/Bukoooooo/Boku/actions/runs/49250328327). These contain source-bearing candidate and cross-check CSVs. All expire 2026-12-28.

**Hash/locator-only artifacts (14 artifacts).** Representative ZIPs were inspected; they contain no plaintext lexical forms, but do contain linkable hashes and/or source-row locators. They are superseded by private-queue workflows or aggregate-only artifacts and should also be deleted:
- MorphoSeg role-review queues: `16748531549`, `16748305571`, `16748060591`, `16747756371`, `16747135351`, `16747055641`, `16746802154`, `16746782302` (all expire 2027-01-13).
- Derivation relation queues: `16734120504`, `16733506759`, `16733192413`, `16733018261` (all expire 2027-01-13).
- OEWN relation graph hash samples: `16833409709` (expires 2027-01-14).
- UniMorph segmentation row/hash audit: `16835333444` (expires 2027-01-14).

**Optional lower-priority cleanup:** Linguabase definition-duplicate artifact `16818183764`, run [49413647810](https://github.com/Bukoooooo/Boku/actions/runs/49413647810), contains row locators and classifications only, without plaintext forms or hash arrays; expires 2026-12-21.

The corrected current workflows publish source-bearing review material to private Hugging Face storage or keep it runner-local, and upload only aggregate reports. Do not delete the newer safe aggregate artifacts with similar names, including MorphyNet aggregate artifact `16761778547`, current Etymology-DB aggregate artifacts `16836451697` and `16835704284`, current relation audit `16835397999`, current MorphoSeg aggregate `16836185145`, current OEWN relation diff `16835740668`, or current UniMorph Markdown artifact `16835258652`.

Immediate cleanup recommendation: delete the four word-bearing artifacts first, then the fourteen hash/locator artifacts. On each linked Actions run page, open the Artifacts section and use the artifact's delete control. These deletions are not performed by this research branch and do not affect production data.


## Full Actions artifact inventory: legacy word-family branch (2026-12-15)

The repository Actions artifact API returned 1,524 artifacts across 16 pages. The legacy `boku-word-family-research` artifact family alone contains 1,083 unexpired artifacts, all from branch `research/word-family-expansion-2026-12-09`, created 2026-12-09 through 2026-12-12 and expiring 2027-01-08 through 2027-01-11. Their combined stored size is 157,959,814,271 bytes (147.11 GiB).

A representative ZIP (`16261444697`) contains `word-family-candidates.json` (121 MB uncompressed), `word-family-validation.json` (126 MB uncompressed), and source licence files. The old `word-family-generator.yml` is manual-dispatch only, but its artifact definition also includes the OEWN 2025 XML archive and source-derived files. The 1,083-artifact family is therefore a substantial public distribution of source-derived lexical material, not just progress summaries. No changes were made to that old branch.

Additional unexpired artifact families with source-bearing outputs were counted:
- Etymology-DB English review audit: 65 artifacts, 1.01 GiB total; two are newer aggregate-only artifacts, while the older runs contain source-bearing CSV review queues.
- MorphyNet family review queue: 39 artifacts, 0.19 GiB total; representative ZIP inspection confirmed word-bearing candidate, cross-check, and definition-enriched CSVs.
- MorphoSeg integration audit: 29 artifacts; representative ZIP inspection confirmed segmentation word forms and review files.
- Word-family candidates: 5 artifacts; representative ZIP contains candidate JSON with lexical entries.
- Etymology-DB official audit: 2 artifacts; representative ZIP contains the candidate review CSV.

Together these six artifact families account for 1,223 artifact records and 148.37 GiB stored. This is a family-level inventory; individual runs may have partial outputs, and the two newest Etymology-DB artifacts are safe aggregate-only versions. The older source-bearing artifacts are still unexpired. The high-priority deletion list now includes the entire legacy `boku-word-family-research` family (1,083 artifacts), plus the older word-bearing Etymology-DB, MorphyNet, MorphoSeg integration, word-family-candidates, and official-audit artifacts described above.

The old `word-family-generator.yml` is not part of the active dataset-integration branch and was not edited. It is manual-dispatch only, so it will not create more artifacts unless someone starts it again. Immediate bulk deletion of the historical artifacts is recommended, but requires repository-owner approval and GitHub Actions write access. The available connector cannot delete artifacts.


## Branch and production-safety check (2026-12-15)

Compared `main` with `research/dataset-integration-2026-12-12` after the artifact safeguards:
- Branch status: diverged, 2,816 commits ahead and 59 behind.
- 295 changed paths are present in the comparison.
- Zero application/site code paths were changed. The only path outside research/docs/workflows/data-research/schemas/notices is `THIRD_PARTY_NOTICES.md`.
- No merge, deployment, production import, or source assertion acceptance/rejection was performed.

Overall dataset-integration research completion remains 82%. The targeted current-workflow artifact privacy hardening is complete for the nineteen identified workflow configurations and two report generators. Historical public artifact deletion remains a repository-owner action and is not included in the completion percentage.


## Historical public artifact cleanup completed (2026-12-15)

A targeted GitHub Actions cleanup workflow was added on the research branch and completed successfully: [run 49453073372](https://github.com/Bukoooooo/Boku/actions/runs/49453073372). It verified each artifact's exact name before deletion, then verified that each artifact was no longer listed. The three deleted artifacts were:
- `16739560191` — `boku-morphynet-family-review-queue`, which contained word-bearing family candidates, relation evidence, and OEWN definition-enriched CSVs.
- `16747055641` — `boku-morphoseg-fixie-role-audit`, which contained row locators and hashes, not plaintext lexical forms.
- `16734120504` — `boku-derivation-relation-audit`, which contained row locators and hashes, not plaintext lexical forms.

The cleanup workflow's exact-ID/name guard and post-delete checks passed. A fresh repository-wide artifact listing no longer includes any of these three IDs. Current workflows retain source-bearing review packets in private Hugging Face storage and publish aggregate-only public artifacts. This is a targeted cleanup, not proof that every historical artifact has been exhaustively reviewed.


## Expanded historical artifact cleanup completed (2026-12-15)

A second, repository-wide paginated cleanup reviewed the following historical artifact classes. The workflow selected only exact artifact names and files larger than 100,000 bytes, preserving the small aggregate-only outputs produced by the corrected workflows. Run [49453803138](https://github.com/Bukoooooo/Boku/actions/runs/49453803138) completed successfully and verified all 141 artifacts it processed were absent from a fresh paginated repository artifact listing. An earlier partial attempt had already removed 11 more, for **152 historical artifacts removed in total** across these classes:
- Etymology-DB English review audits: 61
- Etymology-DB official audits: 2
- MorphyNet family review queues: 38
- MorphoSeg integration audits: 29
- MorphoSeg/Fixie role audits: 11
- Derivation relation audits: 8
- OEWN relation graph diffs: 3

The removed artifacts included raw lexical candidate/relation data, segmentation outputs, and hash/locator review queues. The cleanup intentionally preserved small, current aggregate-only reports. It did not target the separate legacy `boku-word-family-research` artifacts from the earlier manual research stage; those remain outside this targeted cleanup and require a separate retention decision. Other artifact families, including normalization previews and older inventory reports, are still being sampled before any further cleanup.


## Historical normalization hash-queue artifacts removed (2026-12-15)

The next artifact sample found four older normalization-preview families that bundled large row-level hash/locator review queues and hash arrays, despite having aggregate-only preview reports. These are now private-only outputs. Cleanup run [49454496471](https://github.com/Bukoooooo/Boku/actions/runs/49454496471) completed successfully and verified all 24 selected artifacts absent from a fresh paginated listing:
- Linguabase semantic normalization previews: 6
- Linguabase clue-bundle previews: 3
- General dataset normalization previews: 6
- Etymology-DB normalization previews: 9

The current small aggregate-only previews were preserved by the exact-name plus 100,000-byte threshold. No words or raw source records were imported into production. The legacy word-family research artifacts and older dataset-inventory artifacts remain separate retention-review items.


## Historical Linguabase and inventory artifacts cleaned (2026-12-15)

The sampled historical Linguabase artifacts also bundled row-level locator/hash review queues even when their Markdown/JSON summaries described the output as aggregate-only. The old Etymology-DB release audits likewise bundled graph row queues. Older dataset-inventory artifacts exported licence-relevant README lines. Those historical artifacts were removed; corrected aggregate-only outputs were retained.

Cleanup run [49454855955](https://github.com/Bukoooooo/Boku/actions/runs/49454855955) completed successfully and verified 82 deletions against a fresh paginated listing:
- Older dataset-integration inventory artifacts: 49 removed; current sanitized artifact `16835949220` preserved.
- OEWN release-comparison hash/locator queue: 1 removed.
- Etymology-DB release graph review queues: 4 removed.
- Linguabase duplicate-payload review queues: 10 removed.
- Linguabase definition-duplicate review queues: 6 removed.
- Linguabase grouping review queues: 7 removed.
- Linguabase duplicate-headword review queues: 3 removed.
- Linguabase clue review queues: 2 removed.

Across the three cleanup passes, **258 historical artifacts** have now been removed, with all selected IDs checked absent. Small aggregate-only artifacts were retained. The remaining large legacy `boku-word-family-research` artifacts are intentionally not deleted in this automated cleanup because they belong to the earlier manual-research stage and require a separate retention decision. The latest artifact inventory showed 1,083 such bundles; one inspected bundle contained full lexical graph/candidate JSON and WordNet-enriched review material. These artifacts are still publicly retained and remain a known legacy exposure/retention item, not part of the dataset-integration outputs.


## Source-license and export-policy cross-check (2026-12-15)

The eight-source register and local/public export gates now have a combined regression test. It verifies that the two CogNet-tainted derivation exports remain local-only, UniMorph inflection is the only currently permitted aggregate fingerprint among the allowlisted relation sources, Linguabase family fingerprints remain blocked for unresolved upstream lineage, OEWN semantic fingerprints remain blocked pending redistribution review, CatVar/Fixie/MorphoSeg remain outside the generic graph normalizer, and Etymology-DB remains on its separate research-only release path.

Workflow [49455225673](https://github.com/Bukoooooo/Boku/actions/runs/49455225673) passed all 22 tests across the source-license register and JSONL export-policy suites. This validates consistency of the current controls; it is not legal clearance or a change in any dataset's integration status. The separate private inventory workflow [49455212773](https://github.com/Bukoooooo/Boku/actions/runs/49455212773) is still running its pinned-source inspection and coverage comparison.


## Linguabase CC0 and third-party lineage clarification (2026-12-15)

A direct review of the immutable upstream v1.1 repository documentation clarified why the publisher's CC0 notice is not, by itself, sufficient for all downstream relation exports:
- The [v1.1 README](https://github.com/michaeldouma/linguabase/blob/v1.1.0/README.md) identifies historical inputs including WordNet, Roget's Thesaurus, NASA Thesaurus, and Library of Congress classifications. It does not map those sources to individual tables or rows.
- The [v1.1 CC0 licence text](https://github.com/michaeldouma/linguabase/blob/v1.1.0/LICENSE) section 4(c) expressly disclaims responsibility for clearing rights belonging to other persons.
- The [word_families table guide](https://github.com/michaeldouma/linguabase/blob/v1.1.0/word_families/README.md) describes inflections, derivatives, and compounds and notes an etymology audit, but does not provide row-level source attribution.

The source-license register and dataset source manifest now explicitly record this unresolved third-party/table-level lineage. The local candidate preview remains research-only, and public family relation fingerprints remain blocked. Regression run [49455653278](https://github.com/Bukoooooo/Boku/actions/runs/49455653278) passed all 24 combined source-license and export-policy tests after the clarification. No legal clearance or production approval is implied.


## Legacy manual-research artifact inventory (retention decision pending)

A full paginated inventory after the first cleanup pass showed that nearly all remaining large storage is concentrated in the earlier `research/word-family-expansion-2026-12-09` branch:
- `boku-word-family-research`: 1,083 artifacts, 157,959,814,271 bytes reported in total (about 157.96 GB decimal / 147.05 GiB), with the largest single artifact about 509 MB.
- `boku-word-family-candidates`: 5 artifacts, 19,356,101 bytes in total.

A representative run for these artifacts is [48272057865](https://github.com/Bukoooooo/Boku/actions/runs/48272057865), on the legacy manual-research branch. The inspected bundles contain lexical candidate graphs and source-enriched review material. They are not part of the current dataset-integration workflow and were deliberately excluded from the 258-artifact cleanup so historical research would not be erased without a separate retention decision. The current dataset-integration artifact families are now small aggregate-only outputs; no large row-level queues remain in the targeted current families.


## Complete current-branch workflow artifact-path scan (2026-12-15)

All 56 workflow YAML files on the dataset-integration branch were scanned; 33 contain an artifact-upload step. The current upload paths were checked for source-bearing output exposure. The reviewed workflows now upload summary JSON/Markdown, schema metadata, language-code mapping, or other aggregate reports only. Workflows that generate row-level Linguabase queues either publish them to the private Hugging Face review branch or remove the local queue before artifact upload. Etymology-DB source-bearing review CSVs are published privately; public artifacts contain only summaries and the language-code mapping. OEWN graph comparison removes linkage-hash samples before writing its public aggregate report, and its raw review queue is not in the upload path.

This is a current-workflow configuration scan plus sampled artifact inspection, not a full byte-by-byte review of every historical artifact. The 1,083 legacy manual-research bundles and five candidate bundles remain explicitly outside this current-branch conclusion.

The cleanup workflow is now guarded to delete only matching artifacts whose originating workflow run is on `research/dataset-integration-2026-12-12`. Guarded verification run [49456515837](https://github.com/Bukoooooo/Boku/actions/runs/49456515837) succeeded and selected zero additional artifacts.


## Historical structural-audit sample rows removed (2026-12-15)

A further sample of the old `boku-dataset-structural-audit` artifact exposed a hidden issue: its JSON included `first_row_or_columns` values from inspected source files, including sample lexical rows, despite the report saying raw payloads were not exported. The four historical artifacts were deleted and verified absent by cleanup run [49456817808](https://github.com/Bukoooooo/Boku/actions/runs/49456817808). The current inventory workflow does not emit those sample values; it exports structural counts and metadata only.

The total number of historical artifacts removed by the targeted cleanup is now **262**. This still excludes the separate legacy word-family research artifacts, which remain subject to a retention decision.


## Current private inventory and Boku target-scope reconciliation (2026-12-15)

Private dataset inspection and coverage comparison completed successfully in workflow [49455212773](https://github.com/Bukoooooo/Boku/actions/runs/49455212773). The artifact `16840253718` was inspected and contains only schemas, row counts, licence indicators, byte-identity metadata, and aggregate coverage/overlap counts; no source rows, lexical samples, or raw review queues are present.

The report records 190 files across the eight source collections, 5.628 GiB total, with no inspection errors. It also clarifies a scope-count distinction: Boku's current `vocabulary.json` has 10,927 unique words, while `word-families.json` contributes 254 unique family words. The normalizer's 10,993 target words are the **union** of those two sets, not a stale vocabulary count. Therefore 188 family words overlap the vocabulary and 66 are family-only anchors.

Coverage against the 10,927 vocabulary words: CatVar 10,514 (96.22%), Fixie 2,844 (26.03%), MorphoSeg current splits 8,733 (79.92%), MorphyNet 10,342 (94.65%), OEWN 10,204 (93.38%), UniMorph inflection 9,986 (91.39%), and UniMorph segmentation 9,984 (91.37%). UniMorph derivation has exactly 100% directed-pair overlap with MorphyNet (222,638 shared pairs, one additional MorphyNet pair), so those derivation datasets are not independent corroboration. Linguabase family relations cover all 10,927 vocabulary words and all 254 curated family words, but this is coverage only, not evidence that its family edges are correct or independently sourced.

MorphoSeg's current split sets show 21,828 unique-word overlaps between train and the historical `val` split; that historical split remains separately identified and is not silently treated as current validation data. The full split-integrity and annotation-overlap report remains review-only.


## Historical word-bearing artifact availability recheck (2026-12-15)

Two previously downloaded historical public artifacts were inspected locally because they were no longer present in the current first-page artifact inventory:
- MorphyNet family review artifact `16739560191` contained word-bearing CSVs, including source/target/candidate words, POS, morphemes, and an OEWN-definition-enriched shortlist. It was a historical public review package, not an aggregate-only artifact.
- Etymology-DB acquisition/reconciliation artifact `16744957235` contained term/related-term/candidate fields and word-bearing family-review CSVs, including OEWN sense evidence and Linguabase enrichment.

A fresh download attempt for each exact artifact ID returned GitHub API 404 (not found). They are therefore not currently downloadable through the artifact endpoint. This check cannot establish whether they expired under repository retention or were deleted by an administrator, and it does not prove that no external copies were made while they were available.

The current research-branch workflows have since been constrained: `morphynet-family-queue-build.yml` uploads aggregate summary JSON files only and publishes the source-bearing review material to private Hugging Face; `etymology-db-acquisition-audit.yml` likewise publishes source-bearing CSVs privately and uploads aggregate summaries only. The separate `etymology-db-source-audit.yml` publishes metadata-only output. These current workflow definitions were inspected, but no assumption is made that historical copies are recoverable or that all historical artifacts across every workflow have been exhausted.

Two additional historical artifacts were also inspected: MorphoSeg/Fixie role queue (`16747055641`, 1,786 items) and MorphyNet/UniMorph relation-lineage queue (`16734120504`, 4,606 items). Their queue payloads contain only pair hashes, source row locators, source-record hashes, reason codes, and review statuses; they contain no lexical forms or segmentations. They are not the word-bearing exposures described above.


## Historical artifact cleanup confirmed (2026-12-15)

The branch already includes `.github/workflows/cleanup-exposed-historical-artifacts.yml`, which uses a narrowly scoped artifact-name/branch allowlist, validates each artifact's metadata before deletion, and performs a fresh paginated listing to verify absence. Its successful cleanup runs removed 251 historical research artifacts in total:
- [49453803138](https://github.com/Bukoooooo/Boku/actions/runs/49453803138): 141 artifacts, including 38 MorphyNet family-review queue artifacts, 59 Etymology-DB English-review artifacts, and other relation/MorphoSeg exports.
- [49454496471](https://github.com/Bukoooooo/Boku/actions/runs/49454496471): 24 normalization and clue-bundle preview artifacts.
- [49454855955](https://github.com/Bukoooooo/Boku/actions/runs/49454855955): 82 Linguabase and dataset-integration artifacts.
- [49456817808](https://github.com/Bukoooooo/Boku/actions/runs/49456817808): 4 remaining legacy structural-audit artifacts.

Each run reports `verified_absent` equal to the number selected for removal. The specific word-bearing artifacts inspected above (`16739560191` and `16744957235`) now return 404 on download, consistent with their removal by the historical cleanup. This prevents further retrieval through the GitHub Actions artifact endpoint; it cannot recall any copies downloaded before removal.

One intervening cleanup run [49456515837](https://github.com/Bukoooooo/Boku/actions/runs/49456515837) selected zero artifacts. The total of 251 counts only the successful nonzero cleanup runs above, not attempted/failed runs.


## Full workflow artifact-path review (2026-12-15)

All 56 workflow definitions present under `.github/workflows/` on the dataset-integration branch were enumerated and their artifact-upload declarations reviewed. The current branch's public outputs are scoped to aggregate reports, schema/metadata profiles, or explicitly hash/locator-only diagnostics; source-bearing review CSV/JSONL materials are sent to private Hugging Face storage by the MorphyNet, Etymology-DB, Linguabase and OEWN private-review workflows. Broad directory upload paths were checked against the scripts that populate those directories; the inspected outputs contain only their declared aggregate report files. The earlier targeted queue migration notes document the specific queues moved from public artifacts to private storage.

This workflow-definition review does not mean every historical artifact from every branch has been inspected. The legacy word-family branch required a separate historical-artifact cleanup and is documented above. Public hashes are never treated as anonymization, and no linguistic candidate has been approved by these privacy checks.

Latest research-branch comparison with `main`: 2,848 commits ahead, 61 behind, 296 changed paths, and zero application/site code paths in the compare result. No merge, deployment, production import, or `main` edit was performed.


## Legacy word-family artifact cleanup completed (2026-12-15)

The complete paginated GitHub Actions artifact inventory for `research/word-family-expansion-2026-12-09` identified 1,088 historical build artifacts. A representative `boku-word-family-research` package was inspected: it contained full public-source archives (including OEWN and Linguabase files), lexical candidate graphs, source-bearing review queues and derived word-family indexes. A representative `boku-word-family-candidates` package contained a large word-family candidate JSON. These are build outputs, not the retained research notes or decision ledgers.

The existing cleanup workflow was extended with an exact legacy-branch and artifact-name allowlist, strict branch/name validation, and fresh paginated absence verification. Two successful runs removed:
- [49468112438](https://github.com/Bukoooooo/Boku/actions/runs/49468112438): 1,049 `boku-word-family-research` artifacts and 2 legacy dataset-integration inventory artifacts; 1,051 total, all verified absent.
- [49469943914](https://github.com/Bukoooooo/Boku/actions/runs/49469943914): the remaining 34 small `boku-word-family-research` artifacts and all 5 `boku-word-family-candidates` artifacts; 39 total, all verified absent.

A fresh paginated artifact listing returns zero artifacts associated with the legacy word-family branch. Across the two dataset-integration cleanup phases and the legacy cleanup, 1,341 historical artifacts were deleted and verified absent: 251 in the initial targeted pass, 2 additional dataset-integration artifacts in run 49468112438, and 1,088 from the legacy branch. This prevents further downloads through GitHub Actions artifact endpoints; it cannot recall copies downloaded before deletion. The old branch's source code, documentation, research notes and decision ledgers were not deleted. Its generator remains manual-only.


## Repeated-payload private source-row sampling pipeline (2026-12-15, validation pending)

Added `research/datasets/inspect_repeated_payload_rows.py` and regression tests. The sampler groups normalized assertions using the same canonical graph edge identity as the aggregate graph audit, selects a deterministic multiplicity-stratified sample (20 groups per source), resolves the original Etymology-DB Parquet and UniMorph inflection TSV rows, and verifies every selected row against the exact source-record hash used by the normalizer. The selected raw rows, locators and hashes are published only to private Hugging Face storage on branch `research-repeated-payload-review-2026-12-15`; the public workflow artifact is restricted to aggregate summary JSON/Markdown. All selected groups remain `needs_review`, with blank decisions. No records are deduplicated, accepted, rejected or imported.

The integrated workflow's initial fixture/test step passed in run [49471104854](https://github.com/Bukoooooo/Boku/actions/runs/49471104854). Full normalization, private packet upload/byte verification and public artifact inspection are still pending. The summary field that distinguishes a full Etymology-DB archive checksum from UniMorph's pinned revision and selected-row hash checks will be finalized after the run is inspected.


## Historical public Actions artifact exposure review (2026-12-15)

A targeted inspection of older retained ZIP artifacts found two historical artifacts that contain plaintext lexical review material. These are distinct from the current corrected workflows, which now publish detailed review material privately and upload aggregate summaries only.

1. MorphyNet family review artifact ID `16739560191`: eight CSV files, approximately 376,904 CSV data rows in total. The files contain candidate/source/target words, POS and morphology fields, and one 97-row shortlist with OEWN candidate and anchor definitions and source/license metadata. This is research review material, not an approved Boku import. The current `.github/workflows/morphynet-family-queue-build.yml` uploads aggregate summary JSON/Markdown and explicitly publishes the raw review packet to private Hugging Face storage.
2. Etymology-DB comparison artifact ID `16744957235`: twelve CSV files, approximately 428,072 CSV data rows in total. These include term/related-term/candidate lexical forms, pair cross-checks, priority tables, and OEWN/Linguabase evidence fields. The current `.github/workflows/etymology-db-release-audit.yml` uploads only aggregate JSON/Markdown and sends the locator/hash graph queue to private Hugging Face storage.

Two additional historical artifacts were inspected and contain no plaintext lexical forms, definitions, or source payloads, but do contain SHA-256 pair fingerprints and review metadata:
- MorphoSeg role review artifact `16747055641`: 1,786 rows with pair hashes, reason codes, source labels, and status.
- Relation-lineage artifact `16734120504`: 4,606 rows with pair hashes, reason codes, source labels, and status.
These fingerprints are not anonymization and should remain treated as sensitive review identifiers; the corrected workflows no longer upload their detailed queues publicly.

The two plaintext historical artifacts remain a cleanup item. The connected GitHub capability available in this session can read and download Actions artifacts but does not expose an artifact-delete operation, so these historical ZIPs could not be removed here. A repository administrator should delete artifact IDs `16739560191` and `16744957235` from the repository's Actions artifact storage. Until deletion, treat their contents as publicly accessible. Their existence does not change any import decision: zero candidates were approved or imported, and no production files were changed.

This was a targeted historical check of the artifacts available for download, not a guarantee that every historical artifact or every repository artifact page has been exhaustively inspected. Current workflow safeguards have been verified for the named MorphyNet, Etymology-DB, Linguabase, and relation-audit pipelines.


### Follow-up artifact inventory status

The repository Actions artifact listing returned 174 currently retained artifact records across two API pages at the time of this follow-up. The four previously downloaded historical IDs `16739560191`, `16744957235`, `16747055641`, and `16734120504` were not present in that current listing. Their downloaded ZIPs were still available in this audit workspace and confirmed the contents described above, but their present GitHub availability could not be established from the listing. They may have expired or been removed; this audit did not delete them, and does not claim they remain publicly accessible. Other older artifact records in the current listing were sampled: the OEWN triage and validation artifacts contained aggregate JSON/Markdown or validation summaries, the Etymology-DB release artifact sampled contained an empty candidate queue, and the dataset normalization preview contained only two locator/hash review items. The sampled locator/hash queues contain no plaintext lexical values, but their hashes remain sensitive identifiers rather than anonymization.

The newest reconciliation workflow [49455569932](https://github.com/Bukoooooo/Boku/actions/runs/49455569932) also passed. Artifact `16842587688` was inspected and contains only three aggregate JSON reports, with no row-level queues or lexical values.


### Correction: historical artifact cleanup was successfully executed

The earlier note that the connected GitHub capability could not delete Actions artifacts is superseded. A repository workflow, `.github/workflows/cleanup-exposed-historical-artifacts.yml`, was already available and ran successfully with the repository's Actions token. Its successful runs verified deletion through fresh paginated artifact listings:

| Cleanup run | Selected and verified absent | Breakdown |
|---|---:|---|
| [49453803138](https://github.com/Bukoooooo/Boku/actions/runs/49453803138) | 141 | 59 Etymology-DB English review, 38 MorphyNet family review, 29 MorphoSeg integration, 6 derivation relation, 4 MorphoSeg/Fixie role, 3 OEWN relation diff, 2 Etymology official audit |
| [49454496471](https://github.com/Bukoooooo/Boku/actions/runs/49454496471) | 24 | Linguabase semantic/clue previews and Etymology normalization previews |
| [49454855955](https://github.com/Bukoooooo/Boku/actions/runs/49454855955) | 82 | Dataset inventory, OEWN release comparison, Etymology release, Linguabase duplicate/payload/grouping/clue audits |
| [49456817808](https://github.com/Bukoooooo/Boku/actions/runs/49456817808) | 4 | Dataset structural audits |
| [49468112438](https://github.com/Bukoooooo/Boku/actions/runs/49468112438) | 1,051 | 1,049 legacy word-family research artifacts and 2 older dataset-integration inventories |
| [49469943914](https://github.com/Bukoooooo/Boku/actions/runs/49469943914) | 39 | 34 legacy word-family research artifacts and 5 legacy word-family candidate artifacts |

**Total: 1,341 artifacts deleted and verified absent.** This includes the historical plaintext-bearing MorphyNet family and Etymology-DB English review artifacts previously inspected as IDs `16739560191` and `16744957235`; neither appears in the current retained-artifact listing. The two historical hash/locator-only artifacts previously inspected were also covered by the relevant cleanup target groups. The downloaded ZIP copies used for this audit are local inspection copies, not repository artifacts.

The cleanup workflow did not delete the current aggregate inventory artifact `16835949220`. The current branch's latest artifacts were re-listed after cleanup and retained as aggregate-only outputs. This correction supersedes the earlier statement that administrator-side manual deletion was required.


### OEWN hash-bearing artifact cleanup extension (2026-12-15)

A second targeted historical pass found small superseded OEWN comparison artifacts that were below the earlier size threshold but still carried sample edge/key hashes. The cleanup workflow was tightened to remove all `boku-oewn-relation-graph-diff` artifacts and all superseded `boku-oewn-release-comparison` artifacts, while preserving the latest aggregate-only release comparison artifact `16836383021`.

- Cleanup run [49474455189](https://github.com/Bukoooooo/Boku/actions/runs/49474455189) deleted 17 artifacts: 8 relation-graph-diff artifacts and 9 superseded release-comparison artifacts.
- All 17 were verified absent through a fresh paginated artifact listing.
- Verified retained: only release-comparison artifact `16836383021`; no relation-graph-diff artifacts remain.

Cumulative cleanup is now **1,358 artifacts deleted and verified absent** across seven successful cleanup runs. The retained artifact set contains the one current aggregate-only OEWN release comparison; the older hash-bearing comparison files are no longer listed.


## Approval-phase preparation checkpoint (2026-12-15)

The automated research phase remains complete. The next phase is human-controlled approval, not another broad ingestion pass.

- Added `docs/DATASET_APPROVAL_AND_RELEASE_CHECKLIST_2026-12-15.md`, a seven-gate process separating source integrity, linguistic/editorial review, rights/distribution, audience/content, product-owner approval, candidate-package verification and explicit production authorization.
- Registered the final reconciliation's repeated-payload diagnostic as LEX-14 in `docs/DATASET_HUMAN_REVIEW_ACTION_REGISTER_2026-12-13.md`. The private sample contains 86 hash-verified source rows across 40 groups; all remain `needs_review`. The review procedure is added to `docs/DATASET_HUMAN_REVIEW_EXECUTION_PLAN_2026-12-13.md`. No row has been accepted, rejected, merged or deleted.
- Updated `docs/DATASET_RESEARCH_HANDOFF_2026-12-15.md` to link the checklist and LEX-14 review task.
- Added `docs/DATASET_BRANCH_INTEGRATION_SAFETY_NOTE_2026-12-15.md` after a GitHub compare check returned a diverged branch: 2,873 commits ahead and 63 behind `main`; the compare response returned 300 changed-file entries and is therefore not a complete inventory. This branch must not be treated as a merge-ready release branch. No rebase, merge, reset or deployment was attempted.

**Next actual dependency:** qualified human review of private source rows and owner/rights decisions. Automated tools can prepare, validate and summarize decisions, but cannot make those decisions. Continue isolated preparation only; production import and `main` changes remain unauthorized.


## Rights-review intake preparation (2026-12-15)

Added `docs/DATASET_RIGHTS_REVIEWER_INTAKE_BRIEF_2026-12-15.md`, a scoped intake document for a qualified rights reviewer. It organizes LIC-01 through LIC-15 into a dependency-aware review sequence, identifies source-specific questions and required written opinion fields, and indexes the existing evidence packet. It does not provide a legal opinion, clear any source or change any rights status. LIC-01 owner selection of the distribution model remains the prerequisite for a final distribution-specific review. All existing source holds remain active.

## Controlled integration pipeline design (2026-12-15)

Added `docs/DATASET_CONTROLLED_INTEGRATION_PIPELINE_DESIGN_2026-12-15.md`. It defines a one-way staged path from private immutable snapshots through normalized assertions, scoped human decisions, rights partitions, owner allowlist, deterministic candidate package, independent inspection and separate release authorization. It specifies provenance envelopes, exact-scope decision records, source-specific attribution bundles, fail-closed validation, privacy controls, CI separation, rollback/versioning and a negative-test matrix. This is design documentation only: no builder was implemented or run, no source data was moved, no records were approved, and no production authorization was created. The design explicitly requires a clean future integration branch from then-current `main`, rather than merging the heavily diverged research branch wholesale.


## Implementation-readiness audit (2026-12-15)

Added `docs/DATASET_IMPLEMENTATION_READINESS_AUDIT_2026-12-15.md` after a static inspection of the canonical assertion schema, private human-decision schema and validator, source export policy, normalizer, source manifest/integrity controls, private review batch tools and relevant Actions workflows. Existing foundations are substantial, but a real release pipeline is not implemented. Critical gaps remain: exact assertion-to-decision mapping, scoped rights decisions, owner allowlist resolver, deterministic package builder, partition-specific notice assembly, package-wide privacy scan, independent candidate inspection and explicit production authorization.

A fail-closed correction was made to `research/datasets/validate_dataset_assertions.py`: candidate JSONL now rejects embedded `accepted` or `rejected` statuses so human dispositions must remain in the separate decision ledger. The self-test covers both blocked dispositions. The workflow that runs this self-test is manual-dispatch only; no workflow run was triggered in this audit, so runtime CI verification remains pending. Static code changes are committed, but do not treat them as runtime-tested.

No source or record was approved, no licence was cleared, no production data was changed, and `main` remains untouched. Next engineering work can safely proceed with a dedicated rights-decision schema and exact-scope validator, using synthetic fixtures only.


## Exact-scope rights decision controls (2026-12-15)

Added a dedicated JSON Schema for rights decisions, a validator and synthetic negative/positive tests. Scope binds dataset ID/version, source snapshot SHA-256, source partition, transformation ID, output channel, distribution model, commercial-use assumption and jurisdiction. Clearance requires a qualified rights reviewer, a decided distribution model and known commercial-use assumption. Conditional decisions require conditions; mismatched scopes and duplicate decision IDs fail closed. The implementation-readiness audit and handoff now document the control and its limits. These tests have not yet been run in a runtime; no source is cleared and no production release is authorized.


## Rights-decision test milestone verified (2026-12-15)

Added CI workflow `.github/workflows/rights-decision-tests.yml` and changed the synthetic test suite to load the actual schema at `schemas/rights-decision.schema.json`. The first run correctly caught an over-escaped UTC timestamp pattern; the schema was fixed using explicit numeric character classes. The follow-up GitHub Actions run passed: https://github.com/Bukoooooo/Boku/actions/runs/49511167147 at commit `de6459c701fcfb8c830776878ba2e4b32367acda`. This only validates synthetic fixtures and the validator's engineering behavior. Assertion-level mapping, upstream dependency enforcement and owner allowlisting remain unimplemented. No rights status changed and no production data was touched.


## Assertion-to-rights mapping milestone verified (2026-12-15)

Implemented a private mapping schema, fail-closed validator, eight synthetic tests and CI workflow. Each mapping binds one assertion ID and exact source-row identity (dataset/version/file/locator/hash) to one rights-decision ID and its complete nine-field scope. The validator checks assertions and rights decisions against canonical schemas, enforces qualified reviewer plus `cleared_for_scope`, verifies exact identity/scope matches and emits aggregate-only summaries. The successful run is https://github.com/Bukoooooo/Boku/actions/runs/49511627309 at commit `274b81862458c00d470973a4a5b2130f445af37b`. No real mapping ledger or source data was created or published. Upstream lineage enforcement and owner allowlisting are still required before any release candidate.


## Upstream lineage closure milestone verified (2026-12-15)

Added a private dependency-attestation schema, fail-closed rights-closure validator, nine synthetic tests and a dedicated GitHub Actions workflow. Cleared rights scopes require qualified confirmation of no upstream dependencies or a complete chain of resolved dependency scopes, each backed by its own cleared rights decision for the same distribution context. Missing/unresolved dependencies, non-cleared dependencies, unqualified claims, duplicate/ambiguous scopes and cycles are rejected. CI passed: https://github.com/Bukoooooo/Boku/actions/runs/49512239039 at commit `2e2ff8d749221be4ef76e240addb67000d5f98a8`. The current control relies on complete human lineage attestations; it does not automatically derive dependency requirements from the source manifest. No source or production data was approved or changed.


## Owner allowlist resolver milestone verified (2026-12-15)

Added the owner-decision schema, fail-closed resolver, eight synthetic tests and CI workflow. Each project-owner decision is bound to an exact assertion content digest, candidate package/version and distribution context. The resolver reruns assertion validation, exact source-row rights mapping and upstream dependency closure; any upstream gate failure results in zero eligible owner approvals. The successful run is https://github.com/Bukoooooo/Boku/actions/runs/49512760996 at commit `b5dbb7ff2f6baa2218daae7c851a53ff6c0d3464`. It emits aggregate-only counts and does not build or publish a package. No real owner allowlist or production approval exists.


## Private candidate package builder milestone verified (2026-12-15)

Added a deterministic private candidate package builder and eight synthetic tests. It reruns assertion schema validation, exact rights mapping, upstream dependency closure and project-owner allowlisting, then writes a new package only under a private output root outside the repository. It rejects path traversal and overwrites. Package metadata explicitly records that source notices and independent privacy inspection are incomplete and production is not authorized. CI passed: https://github.com/Bukoooooo/Boku/actions/runs/49513313218 at commit `5fc60b9f87b0922ae37fbf00d83003190d7d9d74`. The workflow did not build or upload a real package; tests use synthetic fixtures only.


## Source-partition notice milestone verified (2026-12-15)

Added a deterministic notice assembler and eight synthetic tests. Notices are generated per exact dataset/version/source-file partition, cross-checked against the pinned source manifest and licence register, include attribution, licence conditions and upstream cautions, and omit row locators and source-record hashes. They are labelled as requiring qualified rights review, not as cleared. The private candidate package builder embeds notices for approved assertions, but deliberately leaves notice review, notice completeness and independent privacy inspection incomplete. CI passed: notice tests https://github.com/Bukoooooo/Boku/actions/runs/49513680240 and package integration https://github.com/Bukoooooo/Boku/actions/runs/49513905192. No real package was built.


## Public-package privacy scan milestone verified (2026-12-15)

Added a recursive public-package privacy scanner and nine synthetic tests. It rejects forbidden private fields, source-row locators, 64-character digests, private repository references, symlinks and unsupported file types, and returns aggregate-only results. The private candidate package is expected to fail the public scan and remains private. CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49514200898. Independent package inspection is still required; the scanner cannot guarantee detection of every sensitive-data representation.


## Independent private candidate inspection milestone verified (2026-12-15)

Added a separate inspector for private candidate packages with seven synthetic tests. It verifies assertion integrity, deterministic ordering, source and rights scope consistency, notice coverage and that the package remains candidate-only and unauthorized. CI passed: https://github.com/Bukoooooo/Boku/actions/runs/49514454394. This is a structural check only. Human review, independent privacy inspection, rights clearance and explicit production authorization remain separate gates.


## Production authorization schema milestone verified (2026-12-15)

Added a separate production authorization schema, validator, seven synthetic tests and CI. Authorization requires exact package/inspection digests, release target, distribution context, rollback plan, all nine gate results and four distinct approval roles. Validation does not deploy. CI passed at https://github.com/Bukoooooo/Boku/actions/runs/49514739088. No authorization decision was created and production remains unauthorized.


## Mandatory human-review gate strengthened (2026-12-15)

Every assertion-to-rights mapping now requires two separate accepted human decisions in addition to rights clearance: a linguistic/editorial decision and an audience decision. Both are bound by canonical decision-record SHA-256 to the exact source row, must use the correct reviewer roles, and must come from distinct pseudonymous reviewers. The owner resolver and private package builder now require this ledger, and the private candidate inspector checks that both decision references are present. Updated synthetic CI passed across mapping, owner, package builder and inspector workflows. Total current synthetic coverage: **81 tests across nine dedicated workflows**. No real human decisions, source approvals, owner allowlist entries or candidate package have been created.


The private human-review ledger validator now treats reviewer role as part of decision identity. It therefore permits separate linguistic and audience decisions for the same source row, while duplicate decisions by the same role remain rejected. The existing human-review validator suite and the expanded assertion mapping suite both passed CI.


## Manifest-derived lineage requirement gate completed (2026-12-15)

The dependency-completeness engineering gate is now implemented. The generated inventory contains **12 upstream dependency requirements and 43 source-register rights/lineage review conditions across eight source datasets**, derived from the pinned source manifest and source licence register. Every cleared rights scope must have a scoped disposition for every generated upstream dependency requirement; missing or unresolved requirements block owner allowlisting and private package construction. The inventory freshness check and synthetic coverage tests passed in CI. This raised the automated release-control count to **10/11** at that milestone; the final sanitized public export draft builder has since completed the eleventh component. Human lineage decisions remain unentered: the 55 inventory entries (12 dependencies plus 43 review conditions) are review aids, not clearances.

Current synthetic coverage: **98 tests across 10 dedicated CI workflows**. No real rights, linguistic, audience or owner decisions have been entered, no real candidate package has been built, and production remains unauthorized.


## Sanitized public export draft builder completed (2026-12-15)

The eleventh planned engineering control is complete. The public export draft builder takes an inspected private candidate package, emits only allowlisted lexical/relation fields, assigns sequential public record and notice references, preserves attribution, licence conditions and public source references, removes private locators/hashes/reviewer and decision identifiers, and runs the privacy scanner before retaining the draft. The output remains a non-publishable draft with notice review, independent privacy review and production authorization explicitly false. Nine synthetic tests passed at https://github.com/Bukoooooo/Boku/actions/runs/49518542139.

**Engineering-control milestone: 11/11 (100%).** Current synthetic coverage: **112 tests across 11 new control workflows**, plus 24 tests in the existing private-review decision suite. This is not overall project completion. Real rights, lineage, linguistic, audience and owner decisions remain at zero; no real package or public draft has been built; production remains unauthorized.


The assertion mapping gate also runs the canonical private human-decision ledger validator, rejecting conflicting duplicate decisions for the same source row and reviewer role/policy while allowing distinct linguistic and audience reviewers. Mapping, owner, package and inspection CI all passed after this integration.


The production authorization validator also requires four distinct reviewers across the owner, rights, privacy and technical release roles. The added independence test passed in CI at https://github.com/Bukoooooo/Boku/actions/runs/49519383376.


## Consolidated end-to-end control suite passed (2026-12-15)

Added a single CI workflow that verifies the generated lineage inventory and runs all 13 test modules together. The consolidated run passed: **136 tests in 2.183 seconds**, including private review decisions, rights decisions, assertion mapping, lineage closure/coverage, owner allowlisting, private/public package tooling, source notices, privacy scanning, package inspection and production authorization. Run: https://github.com/Bukoooooo/Boku/actions/runs/49520530048. This confirms the implemented automation is internally consistent on synthetic fixtures. It does not mean any real dataset has been approved or released.


## Dependency inventory refined for correct review type (2026-12-15)

The generated inventory now distinguishes **12 actual upstream dependency requirements** from **43 complete source-register licence, attribution, lineage-independence and scope-review conditions**. This avoids treating obligations such as attribution/share-alike or cautions such as the paper-era 3% enrichment note as if they were separate upstream datasets. The 12 dependencies are subject to exact-scope lineage attestations; all 43 review conditions remain visible in source notices for qualified rights/editorial review. Inventory freshness and the complete suite passed again: https://github.com/Bukoooooo/Boku/actions/runs/49520035200, with **135 tests across 13 modules**.


Source notices now carry the generated review-condition identifiers for each source dataset. The private package inspector checks that these references are valid and unique, and the public export draft preserves them alongside attribution, licence conditions and source references. The consolidated suite passed after this final change: **136 tests in 2.183 seconds**.


## Source-register review-condition completeness audit (2026-12-15)

A deeper audit found the previous keyword filter omitted source-register conditions that did not match its terms. It also exposed incorrect register-key mappings for MorphoSeg-English and Open-English-WordNet. The generator and mappings are corrected. The inventory now contains **12 upstream dependency requirements and all 43 source-register review conditions**. Candidate packaging verifies the inventory against freshly generated output from the pinned manifest/register; independent inspection and public draft construction repeat that check and enforce exact notice-condition coverage. The reviewer matrix has been regenerated. These controls prevent omissions relative to the pinned registers, not undisclosed upstream dependencies. Human decisions remain unentered.


## Corrected source-register completeness and final consolidated CI (2026-12-15)

The previous 19-condition count was incomplete. A full source-register audit showed the keyword filter had omitted conditions with other wording, and the source notice builder had incorrect register keys for MorphoSeg-English and Open-English-WordNet. The generator now preserves every source-register condition, both keys are corrected, and the inventory contains **12 upstream dependency requirements plus all 43 source-register review conditions**. Package construction and independent inspection/public-draft generation verify the inventory against freshly generated output from the pinned source manifest and licence register. All eight source datasets now have a valid notice-register mapping.

The corrected end-to-end suite passed: **143 tests in 1.775 seconds**, including inventory freshness and source mapping checks. Run: https://github.com/Bukoooooo/Boku/actions/runs/49522547698, commit `7412e5a2a61c52609cf88a4a956e285697cacc9a`. This verifies automation against synthetic fixtures and pinned register completeness only. It does not prove undisclosed upstream inputs are absent or grant legal clearance. All human decisions remain unentered; no real candidate package or public draft has been built.


## Fail-closed source inventory and notice generation (2026-12-15)

The standalone notice generator now verifies the complete inventory against the supplied manifest and licence register before producing any notice. The inventory generator rejects malformed/duplicate source manifest IDs, missing source-register mappings and missing register entries. The mapping test checks all eight source datasets against both generator and notice-builder register mappings. Classification of lineage-independence and provenance conditions was refined.

The consolidated end-to-end suite now passes **149 tests in 1.744 seconds**: https://github.com/Bukoooooo/Boku/actions/runs/49523573273 (commit `f7d39c09854f9023d9a67cb6a2d27fb9db5e545e`). The inventory has 12 upstream dependency requirements and 43 complete source-register review conditions. This remains synthetic engineering verification only. Human dispositions are still zero; no real candidate package or public export draft has been built.


## Exact source-snapshot descriptor binding (2026-12-15)

Every normalized assertion and private review resource now carries `source_snapshot_sha256`, calculated from the canonical pinned top-level snapshot descriptor plus the exact source entry in the source manifest. This is a manifest-descriptor identity, not a raw file/row hash. Rights mappings must match it exactly to the rights decision scope. Human decisions, private review queues and batches are bound to the same digest; package inspection verifies it again. Public export sanitization strips it.

Previously prepared private review queues without this field must be regenerated before use. No human decisions or candidate package were entered.

The full expanded CI suite passed **259 tests in 1.814 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49526571511 (commit `208e6869dc594cb602874333ea376af40011cedf`). It now includes snapshot helper tests, normalizer metadata tests, source/resource schemas, private review-batch tests and all release-control tests.


A final normalizer-version check now ensures all assertion/resource normalizers use the exact revision and upstream file pins recorded in the manifest. The generic normalizer refuses an environment override that differs from the pinned revision. The consolidated suite passed 259 tests in 1.814 seconds.


## Snapshot-bound private notices and review queue validation (2026-12-15)

The snapshot descriptor now scopes source-partition notices as well as assertion mappings and review decisions. Private notices include the digest; independent inspection checks notice-to-assertion snapshot agreement. The public export builder resolves the correct private notice using the digest but strips the digest from public output. Private review-batch preparation and decision validation compare queue digests to the pinned manifest.

Consolidated CI passed **265 tests in 2.108 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49528381787. No real review decisions, package or public export draft were created.


## Dataset-version pinning completed across private review and release gates (2026-12-15)

A canonical dataset-version index is now derived from the pinned source manifest: the six datasets normalized against the private repository snapshot use that exact revision; Etymology-DB uses its pinned upstream commit; Open English WordNet uses its pinned release version. The source-version helper rejects malformed source inventories, missing versions and duplicate dataset IDs. Assertion mappings, owner allowlisting, private candidate construction, source notices, independent package inspection, private review queue preparation/validation and relation-review queue flattening now enforce exact manifest-pinned dataset versions as well as the per-source snapshot descriptor digest.

The stricter controls initially exposed stale synthetic fixtures and private review packets that lacked or used incorrect snapshot/version metadata. Fixtures were corrected; the private relation preflight now succeeds using runner-local temporary storage and aggregate-only summaries. No raw private queue or row locator/hash was committed or exported.

Consolidated CI passed **277 tests** at https://github.com/Bukoooooo/Boku/actions/runs/49529923049 (commit `359293a6c71f1edca8ccf482abff5f6468d74128`). Private relation queue preflight passed at https://github.com/Bukoooooo/Boku/actions/runs/49529923088; review batch integrity passed at https://github.com/Bukoooooo/Boku/actions/runs/49529807517; source notice tests passed at https://github.com/Bukoooooo/Boku/actions/runs/49529910552; private review decision validation passed at https://github.com/Bukoooooo/Boku/actions/runs/49529918627. This is synthetic and structural verification against the pinned source manifest, not linguistic approval, legal clearance, or production authorization. No real human decisions, candidate package or public draft have been created.


## Private relation review packet preflight completed (2026-12-15)

A real private locator/hash-only queue was preflighted against the pinned source manifest. The runner-local flatten/batch/verify cycle covered **4,606 pair-review items** (2,242 multi-source), **11,378 source-row records** (MorphyNet 4,512; UniMorph 4,507; Fixie 2,359) and **233 batches** of at most 50. Exact source-queue equality passed; raw lexical fields were not exported; automatic decisions remained false. Temporary private files were deleted. Run: https://github.com/Bukoooooo/Boku/actions/runs/49530058881.

No human dispositions were made. This is packet integrity and preparation verification, not linguistic or rights approval.


## Pinned-version integrity and relation-review preflight (2026-12-15)

The canonical source identity helpers now require a valid lowercase 40-character pinned Git SHA for the top-level snapshot and Etymology-DB upstream commit, reject duplicate/malformed source entries, and derive each dataset version using the same rules as its normalizer. The full consolidated suite passed **320 tests in 1.551 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49530505946 (commit `9f99416321d9b951803c9643edef6df24722af1a`).

The private relation-review preflight also completed successfully with exact source-queue reconciliation. Aggregate-only results: **4,606 relation-pair review items**, **11,378 source-row review records** across Fixie (2,359), MorphyNet (4,512) and UniMorph (4,507), **2,242 multi-source pair items**, and **233 batches** (maximum 50 records each). Verification reported exact queue match, no raw lexical fields exported and no automatic decisions. The temporary review queue and batches were deleted from runner-local storage after verification; they were not committed to the public repository or persisted to Hugging Face. This establishes a reproducible private review packet, not human review or approval.


## Explicit transformation identity bound across the review chain (2026-12-15)

Added the canonical `boku-dataset-assertion-normalization-v1` transformation identifier to normalized assertions and Linguabase resources, rights scopes, assertion-to-review mappings, private human-review decisions, source-row review queues and review batches. Validators now reject a rights decision or review row that substitutes a different transformation. The private review batch verifier checks the same identifier in each batch descriptor and row; the public export sanitizer deliberately strips the private transformation identifier. This closes a scope gap where matching source dataset/version/partition alone could have conflated outputs produced by different transformations.

The consolidated suite passed **323 tests in 1.362 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49531987397 (commit `8a6b44efb808e40efdaf176e1fb70be4963e63fa`). The private relation queue preflight passed after transformation binding at https://github.com/Bukoooooo/Boku/actions/runs/49531424614, with the same aggregate 4,606 pair items, 11,378 source-row records and 233 verified batches; exact queue match remained true, no lexical fields were exported, and no automatic decisions were made. Runner-local private queue and batch files were deleted after the run.


## Opt-in private review packet publication path prepared (2026-12-15)

Added manual-only workflow `.github/workflows/private-review-batch-publish.yml` and runbook `docs/PRIVATE_REVIEW_PACKET_PUBLICATION_RUNBOOK_2026-12-15.md`. It re-resolves the private HF queue branch to an exact commit, rebuilds and verifies the locator/hash-only batches, and can optionally upload them to a new private HF branch. The publication input defaults to false; no upload was triggered. If selected, the workflow byte-verifies every uploaded file and removes runner-local staging afterward. The token must have write access to the private dataset repository. The packet excludes the original queue, lineage artifact, lexical forms, definitions and raw payloads. Publication remains a review-packet handoff only, not a human decision or clearance.


## Private review publisher safety checks passed (2026-12-15)

The opt-in publication workflow now has static YAML/safety tests in the consolidated suite. CI verifies it is manual-only, requires an explicit boolean opt-in defaulting to false, verifies that remote files are byte-checked after upload, and requires runner-local cleanup with an `always()` condition. The consolidated suite passed **328 tests in 1.550 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49532921782 (commit `5d5e55e5171625aca9f50d969d7315fd2ccc11fc`). No publication run was triggered and no private Hugging Face write occurred. The private packet can be persisted only through a manual workflow run with `publish_private_batches=true` and an HF token with write access.


## Public export privacy boundary tightened (2026-12-15)

The sanitized public draft now uses a new deterministic public package ID derived only from public content, a public draft version, and an allowlisted package scope. It no longer carries private candidate package IDs/versions or the private Hugging Face dataset snapshot version/digest. Public notices instead use the upstream release label where available and the public upstream repository commit for source provenance. The privacy scanner now rejects private dataset-version, snapshot-digest, transformation, row-review, decision and batch identifiers, and detects private package IDs/versions nested inside `package_scope`.

Synthetic tests verified the public draft does not expose the private package ID/version, private dataset snapshot version, source snapshot digest, transformation ID, row locators/hashes or review/decision identifiers, while preserving public upstream release/revision and attribution information. The consolidated suite passed **331 tests in 1.869 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49534124449 (commit `fef2089faeb5181fdce63c68f5edb44b98db0d3b`). No real public draft was built or published.


## Strict public export draft contract completed (2026-12-15)

Added `schemas/public-export-draft.schema.json` and made the public draft builder validate every generated draft against it before writing. The schema is closed to additional fields, permits only public distribution scopes, and permanently marks drafts as not independently privacy-reviewed, not notice-reviewed, not release-ready and not production-authorized. Public notices use upstream release labels and public upstream commit revisions; private dataset snapshot versions/digests remain excluded. Nested segmentation records are recursively allowlisted, while reviewed semantic labels and etymology fields are preserved. The builder fails closed when a source lacks public upstream version/revision evidence.

The public export test suite now verifies schema conformance, rejection of private/undecided scopes, removal of nested source-role metadata, preservation of permitted semantic/etymology content, and rejection of private identifiers. Consolidated CI passed **335 tests in 2.819 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49535137156 (commit `79b4b7969acb40dbeaebe8be9f096cc9e2ef0283`). No real public draft was built or published.


## Canonical licence links and upstream dependency notices completed (2026-12-15)

The source licence register now records canonical legal-text URLs for all eight source datasets, including OSL 1.1, CC BY-SA 3.0, CC0 1.0 and CC BY 4.0, plus the exact pinned OEWN notice URL and CogNet's CC BY-NC-SA 4.0 licence link. Source-partition notices now carry the primary licence URL, any source-specific notice URL and structured upstream dependency licence references. The public export schema requires the canonical licence URL and preserves upstream dependency references, so the MorphyNet notice can explicitly disclose CogNet's separate non-commercial licence rather than flattening it into a generic note.

Synthetic tests verify all eight source-register entries have canonical data-licence links and the pinned MorphyNet notice includes the CogNet licence and unresolved exact-release status. The consolidated suite passed **336 tests in 2.476 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49535863161 (commit `97f7cd182d617b1c55480206c3ee350e3ae94480`). This improves attribution and review evidence; it does not clear any source or settle compatibility.


## Source licence register schema and validation completed (2026-12-15)

Added `schemas/source-license-register.schema.json` and made source-notice generation validate the versioned register before producing notices. The schema requires explicit licence declarations, absolute HTTPS links, conditions and integration status; every declared upstream dependency must carry its own licence, licence URL, repository URL and role. The pinned register's eight primary source entries all have canonical data-licence URLs, and the MorphyNet notice retains CogNet's separate CC BY-NC-SA 4.0 licence and its unresolved exact-release caveat. Invalid or missing licence URLs now fail closed.

Source-notice, private package, inspection and public export tests passed. The consolidated suite passed **341 tests in 3.519 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49537142763 (commit `05ef5c585735ee1454dc91638cf5bee72bc03fa7`). This is evidence organization and validation, not legal clearance or a compatibility determination.


## Source-specific licence notice coverage expanded (2026-12-15)

Added focused checks that the OEWN notice carries its exact underlying `WNDB_License.txt` link, Etymology-DB notices use the data licence rather than the separate code licence, and CatVar notices preserve the OSL 1.1 legal-text link. The source-notice generator also validates the source licence register's versioned root structure, primary licence URLs and nested dependency references. The consolidated suite passed **344 tests in 2.214 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49537461858 (commit `5178a70455a9f7559ff6408eb6f18e6e92a4d075`). No source has been legally cleared.


## Release-readiness completion view (2026-12-15)

This is a gate view, not a single additive project percentage. The engineering work is complete; release approval remains dependent on real human and owner decisions.

| Workstream | Progress | Current state |
|---|---:|---|
| Dataset research and structural audit | 100% | 10/10 research/audit gates passed |
| Automated release-control tooling | 100% | 11/11 planned components implemented and CI-tested |
| Consolidated synthetic verification | 100% | 344 tests passing |
| Source licence and lineage decisions | 0% approved | 12 upstream requirements and 43 register conditions await qualified review |
| Linguistic and audience decisions | 0% approved | No human decision records entered |
| Product-owner release allowlist | 0% approved | No assertions approved for release |
| Independent public-artifact privacy review | 0% | No real public draft exists |
| Production authorization | 0% | Not issued |
| Clean integration branch | 0% | Research branch remains diverged from `main`; no port attempted |

A single overall percentage would be misleading because these gates are sequential and some require an explicit distribution-model decision and qualified external review. The current consolidated suite passed 344 tests at https://github.com/Bukoooooo/Boku/actions/runs/49537687829. The private review publisher remains manual-only and opt-in; no packet was uploaded.


## POS-specific candidate coverage and private staging cleanup (2026-12-15)

The aggregate normalizer now reports unique non-target endpoint forms by source, assertion kind and canonical Boku part of speech, plus single-token/multiword splits and overlap with the existing vocabulary/family set. Unknown POS is retained as an explicit bucket. Counts are aggregate-only; candidate hashes and row-level review queues remain local and are not included in artifacts. The integrated reconciliation artifact now includes the general, Etymology-DB and Linguabase-semantic aggregate previews, while a final cleanup removes private queues, fingerprints, normalized row streams, local repeated-payload packets and the entire Hugging Face cache before upload. The manual normalization-preview workflow has the same cleanup protection.

The static safety tests and consolidated suite passed **351 tests in 3.180 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49539483308 (commit `7990431d93dfbbc5fac0bce920a81b6a908c563f`). A fresh full-data reconciliation run is currently processing the private sources; no new candidate counts are claimed until its aggregate artifact is complete.


## Candidate preview approval flags and long-run reliability (2026-12-15)

The normalization preview now explicitly sets `candidate_forms_approved=false`, `rights_clearance_confirmed=false`, `human_linguistic_review_complete=false`, `audience_review_complete=false`, `owner_release_approval_complete=false` and `production_authorized=false`. Its Markdown summary repeats that no candidate is approved or authorized for import. The long-running private reconciliation workflow now queues new runs rather than cancelling an in-flight normalization run when documentation or test-only commits arrive. Consolidated CI passed **351 tests in 3.457 seconds** at https://github.com/Bukoooooo/Boku/actions/runs/49539917388 (commit `7623b47826a52184308a2818b797a5e2832fa0d5`).


## Latest verification refresh (2026-12-15)

The consolidated dataset integration control workflow passed at [run 49539917388](https://github.com/Bukoooooo/Boku/actions/runs/49539917388). It verifies generated lineage requirement freshness and runs 26 test modules containing **351 test methods** by static inspection. The latest successful full reconciliation [49539827184](https://github.com/Bukoooooo/Boku/actions/runs/49539827184) completed every step and uploaded aggregate-only artifact [16885575591](https://github.com/Bukoooooo/Boku/actions/runs/49539827184/artifacts/16885575591). A later reconciliation run [49539917228](https://github.com/Bukoooooo/Boku/actions/runs/49539917228) was cancelled during Linguabase semantic normalization; the cleanup step succeeded, and the cancellation cause is not known. The prior successful run remains valid.

A refreshed compare still shows the research branch diverged from `main`: 3,451 commits ahead, 64 behind, with only 300 changed-file entries returned. It is not merge-ready. No merge, rebase, production import or deployment was performed.


## Private human-decision intake automation added (2026-12-15)

A manual-only, read-only intake workflow now downloads a submitted decision ledger and its exact source queue from private Hugging Face branches, pins each branch to its resolved commit before download, validates every decision against the pinned source snapshot and exact queued row, and uploads only an aggregate summary. Private decision/queue files and the Hugging Face cache are removed by an unconditional cleanup step. The workflow does not publish or mutate the private repository and has not yet been manually run. Six static safety tests were added to the consolidated suite. The complete suite now passes **357 tests across 27 modules**: [run 49559503745](https://github.com/Bukoooooo/Boku/actions/runs/49559503745), 3.391 seconds. Human dispositions remain zero.


The decision-intake workflow was hardened with strict branch/path allowlists, suppressed download progress and genericized download errors. Its six static safety tests pass as part of the complete **357-test, 27-module** dataset integration suite: [run 49559999998](https://github.com/Bukoooooo/Boku/actions/runs/49559999998). The operational guide is `docs/PRIVATE_REVIEW_DECISION_INTAKE_GUIDE_2026-12-15.md`. The workflow remains manual-only, read-only and unused against real submissions.


The private decision intake static tests now parse the embedded Python downloader as well as checking YAML, path restrictions, pinned downloads, aggregate-only artifact scope and cleanup. The complete suite passed **358 tests across 27 modules** in 2.543 seconds: [run 49560341666](https://github.com/Bukoooooo/Boku/actions/runs/49560341666). The manual-only intake has not been run against real reviewer submissions.


Private decision intake now verifies the source Hugging Face repository is private and each downloaded branch resolves to a full immutable commit SHA. The complete suite passed **358 tests in 2.910 seconds**: [run 49560618224](https://github.com/Bukoooooo/Boku/actions/runs/49560618224). No real decision intake was run.


## Full private-source reconciliation completed (2026-12-15)

Integrated reconciliation run [49650778759](https://github.com/Bukoooooo/Boku/actions/runs/49650778759) completed successfully. All workflow stages passed, including private general-dataset normalization, Etymology-DB normalization, Linguabase semantic normalization, aggregate graph construction, repeated-payload sampling, endpoint and relation-pair comparisons, private staging cleanup, and aggregate-only artifact upload. Artifact [16936130593](https://github.com/Bukoooooo/Boku/actions/runs/49650778759/artifacts/16936130593) contains aggregate reports only and is retained until 2026-12-22.

The resulting graph contains **4,685,550 input assertions**, of which **18,965 structural/non-edge assertions** were skipped and **4,666,585 edge assertions** were processed. These resolve to **4,628,037 unique edges**: 3,973,513 candidate-status edges and 654,524 review-status edges (2,180 conflict; 652,344 insufficient evidence). There are **zero accepted edges and zero rejected edges**. No edge has support from multiple distinct lineage groups or multiple source datasets, so the graph supplies no independent cross-source corroboration. Assertion kinds: 184,213 derivation; 33,454 inflection; 305,625 etymology; 158,477 broad family candidates; and 3,946,268 semantic relations.

Linguabase semantic normalization alone produced 3,713,793 local semantic-relation assertions and 68,033 sense-label assertions, with zero schema-validation failures. Its review queue contains 32,264 issues. Of the semantic relation assertions, 645,302 are review-only (33,872 antonym, 223,807 association, 387,623 sense-association); the remaining rows are candidate status only, not approved content. Duplicate source keys and ambiguous/missing sense joins were retained for review rather than merged or selected.

Repeated-payload analysis found 1,482 excess duplicate source-payload records: 1,391 in Etymology-DB and 91 in UniMorph. The private review sample contains 86 checksum-verified rows (44 Etymology-DB and 42 UniMorph), remains marked `needs_review`, and has zero automatic decisions. Public artifact summaries contain no lexical values, source hashes or row locators.

Endpoint-form comparison found 745 overlaps between 11,220 general-source non-target endpoint-form hashes and 155,998 Etymology-DB endpoint-form hashes; these are hashes and not approved headwords. Relation-pair comparison found zero exact typed-pair overlap, 61 ordered endpoint-pair overlaps and 1,390 unordered endpoint-pair overlaps. Pair overlaps are manual-review leads only, not proof of equivalent relation meaning or independent evidence.

The workflow's unconditional cleanup stage passed before artifact upload. Raw normalized assertions, private review queues, candidate fingerprints, row-level staging and the Hugging Face cache were removed from the runner. The aggregate artifact is temporary and expires after seven days. A second queued run [49651403215](https://github.com/Bukoooooo/Boku/actions/runs/49651403215) is separate and is not needed to establish the successful result above; its final status will be checked independently.

This completes the full technical reconciliation pass, not the release process. Rights clearance remains unresolved for multiple upstream lineages; no linguistic/audience decisions, product-owner allowlist approvals, independent review of a real public draft, or production authorization have been recorded. No candidate words or relations were imported into Boku, and `main` and the live website were not modified.


## MorphyNet-to-CogNet inference clarification (2026-12-16)

A primary-paper re-check confirms that MorphyNet explicitly uses CogNet cognate pairs to infer some cross-lingual derivational relations. This supplements the MorphyNet README's Wiktionary source list and CC BY-SA 3.0 distribution declaration. The paper's inference rule combines cognate evidence for source words, target words and affixes with a derivation observed in another language. It does not establish that every MorphyNet relation is inferred, nor does the public TSV description provide row-level direct/inferred provenance. Accordingly, the 225,131 English derivational records must not be treated as uniformly direct Wiktionary extractions or uniformly CogNet-derived. The CogNet v2 upstream chain and its CC BY-NC-SA 4.0 declaration remain a qualified rights-review issue for any inferred subset. MorphyNet remains research-only for Boku pending row-level provenance or author clarification and qualified rights review; no relation is approved or imported. Detailed update: `docs/COGNET_UPSTREAM_COMPONENT_RIGHTS_REVIEW_2026-12-14.md`.


## Superseding research checkpoint: full reconciliation and ESDB audit (2026-12-16)

The latest full private-source reconciliation, [run 49814149602](https://github.com/Bukoooooo/Boku/actions/runs/49814149602), completed successfully through private-source normalization, aggregate candidate graph construction, endpoint-form and relation-pair comparisons, cleanup of private staging/review data, and aggregate-only artifact publication. The inspected report confirms **4,628,037 unique candidate/review edges**, with **zero accepted edges**. This is the current integrated graph checkpoint; earlier 2025 run figures above are historical snapshots and must not be mistaken for a new approval state.

The separate ESDB/SCOWL supplemental audit is pinned to upstream source commit `92f7c7b7943e0f51d29a267cb5f402d5ed78f28b` and generated-output commit `fb126c0b3666c73ee6e2e76a0302c3725cca0ac7`. Its controlled US-English plain-word-list comparison identified **69,440 novel lowercase non-apostrophe surface-form candidates** against the 10,927-entry Boku vocabulary. These are not approved lemmas or WordCards. ESDB has a maintainer-authored permission notice for qualifying plain word lists, but it is not SPDX-labelled MIT; its scope does not automatically cover the full database or unrelated derived outputs. The external-source register records the exact pins, notice conditions, audit run and aggregate counts. ESDB remains `review_required`.

The complete dataset integration control suite passed **733 tests** in [run 49836399845](https://github.com/Bukoooooo/Boku/actions/runs/49836399845), and dedicated source-licence register tests passed in [run 49836399881](https://github.com/Bukoooooo/Boku/actions/runs/49836399881), on commit `4f03edc9922866df60cd1d35cb4f70b968ac002c`. This supersedes the prior 732-test checkpoint. Later commits in the research branch update documentation only; no dataset or application import is implied by these tests.

**Current boundary:** automated reconciliation, aggregate reporting, ESDB candidate registration and regression controls are complete for the audited snapshot. Rights/distribution review, source-specific linguistic decisions, audience suitability, product-owner taxonomy/scope decisions and explicit production authorization remain open. No raw private payloads were committed; no candidate was accepted or imported; no merge or deployment was performed by this research work. The research branch remains separate from `main` and the live Boku website.


## Additional external lexical-source screening (2026-12-16)

A focused follow-up screen identified three external learner/dictionary resources and recorded their intended use and limitations in `docs/ADDITIONAL_LEXICAL_SOURCE_SCREENING_2026-12-16.md`:

- **EnglishCue** publishes a 2,525-row topic/CEFR vocabulary dataset and a 1,000+ verb-form dataset, each explicitly declared CC BY 4.0 with commercial reuse allowed subject to attribution. These are promising learner-content and inflection-coverage candidates, but the download links are dynamic; no immutable snapshot or byte-level schema/quality audit has yet been completed. Phrase rows must remain separate from single-word WordCards.
- **Wordset** provides a collaborative dictionary with definitions, POS, examples and synonyms, but its own README says it began from Princeton WordNet and was modified by volunteers. Treat it as a definition/sense comparison source, not independent OEWN corroboration; review CC BY-SA 4.0, WordNet attribution and content suitability.
- **WortUniversum** reports 11,539 UK-English lemmas with CEFR/curriculum tags, pronunciation, inflections and semantic enrichment under CC BY-SA 4.0. It is a composite of sources already represented in Boku's research and is better suited to coverage benchmarking than independent evidence or direct ingestion.

No new dataset payloads were downloaded or committed in this screen. These sources do not increase Boku's approved vocabulary count, and no records were imported. All three remain research-only candidates; `main`, production data and the live site were not changed.


## Learner vocabulary and attestation source screening (2026-12-16)

A second external-source screen is documented in `docs/ADDITIONAL_LEXICAL_SOURCE_SCREENING_2026-12-16_PART2.md`:

- **Openjam v0.7.0** reports 19,282 English lemmas, 32,609 senses, 14,857 inflected forms, 17,359 IPA entries and topical categories, with examples/audio/Persian translations. Its repository declares MIT, but its attribution register and integration guide conflict on release version and whether translations have been human-reviewed; CEFR/frequency provenance also needs reconciliation. Prioritize pinned-release/schema/source audit, not import.
- **English OpenList** reports about 344,830 word forms with per-word attestation against Wiktionary, WordNet, SCOWL, LibreOffice, ENABLE and wordfreq. It provides no definitions/POS/pronunciation and explicitly does not relicense its source data. Use only as a source-attestation cross-check, not a new 345k-word import.
- **Word Atlas** advertises 7,298 learner/IELTS words and CC BY 4.0 text/audio, but explicitly says content is AI-generated and not fully manually reviewed. Candidate for coverage benchmarking only.
- **Carryword English Vocabulary** reports 2,138 sense-level synonym entries under MIT, generated with AI assistance and automated/per-entry semantic audit. Candidate for future synonym QA only, not morphological families.

These are screening findings, not new approved vocabulary. Record units differ and sources overlap; do not sum their row counts or treat synonym, semantic, topic or inflection links as derivational families. No payloads or records were imported. No changes to `main` or the live website.


A schema-level follow-up found that Word Atlas records include POS-tagged senses, English definitions/examples, collocations, estimated CEFR/topic tags, and a `fam` word-family array. This makes it a possible low-confidence family-candidate cross-check, not just a coverage benchmark; its own README says the content is AI-generated and not fully manually reviewed, so no family edge should be accepted without independent validation. Openjam's schema and file inventory also show documentation drift: `word_forms` exists in the schema and data files but is omitted from the SQL README inventory, while that README still calls key files “coming in v0.1.0” despite the integration guide describing v0.7.0. This is now explicitly recorded as a release-pinning/provenance gate.


## Learner dictionary and corpus-source screening (2026-12-16)

A third external-source screen is recorded in `docs/ADDITIONAL_LEXICAL_SOURCE_SCREENING_2026-12-16_PART3.md`:

- **TKG English Learner's Dictionary** declares CC0 1.0 for original dictionary data and reports 5,097 entries, all passed through its multi-model review pipeline, with zero drafts in its 2026-12-14 run. It is a useful headword/phrase and learner-definition comparison source, but its publisher explicitly says most entries have not been checked by humans. Frequency bands are editorial estimates, not CEFR or corpus counts.
- **Nonkid** offers 5,000 common words with POS, plain-English definitions and examples, plus 2,646 confused-word pairs, under CC BY 4.0. Definitions are AI-assisted and grounded on OEWN, with automated checks; treat as coverage/style comparison and confusables evidence, not independent OEWN corroboration.
- **Lingevo OANC-derived lists** provide 31,754 written lemma/POS/frequency rows, 11,155 spoken word forms and collocations for 6,323 headwords. The publisher says OANC-derived lists may be commercially reused with credit, but warns the corpus is small, American/journalistic and automatically tagged. Use as supplemental frequency/collocation evidence, not family relations.

No source row counts are additive to ESDB/MorphyNet totals; phrases, lemmas, inflections and relations remain separate. No payloads were imported and no live or main-branch files were changed.


A further morphology-focused screen identified the **Wiktionary Morphology Dataset**: its English configuration reports 97,303 word records and includes POS/senses, inflection paradigms, `derived` and `related` links, plus an English-only decomposition field extracted from explicit Wiktionary affix/compound templates (reported coverage about 55% of derivations/compounds). It is CC BY-SA 4.0 and derived from English Wiktionary, so it is not independent of MorphyNet's Wiktionary lineage. It is nevertheless a high-priority direct-template comparison source for separating explicit derivation/compound evidence from broader same-root relations and for POS/sense alignment. No rows were downloaded or imported; the exact revision and row-level comparison remain future audit work. Details are in `docs/ADDITIONAL_LEXICAL_SOURCE_SCREENING_2026-12-16_PART3.md`.


## Openjam documentation contradiction recheck (2026-12-17)

A direct recheck of the current public repository and integration guide confirms that the human-review claim for translations is unresolved and internally contradictory. The README's source-attribution section says translations were AI-generated with community human review; the v0.7.0 integration guide explicitly says translations are AI-generated (Claude Haiku 4.5) and **not yet human-reviewed**. The integration guide also reports 19,282 English lemmas, 32,609 senses, 14,857 inflected forms and 17,359 IPA entries, but those aggregate figures do not establish row-level quality or source rights. The SQL schema identifies Princeton WordNet 3.1 as the word/sense seed, so Openjam must not be counted as independent lexical/sense corroboration against OEWN/WordNet. Keep it as a promising structured learner-dictionary comparison source, but require an immutable release pin, exact data files and hashes, per-release attribution/source mapping, and clarification from the maintainer before any reuse decision. No records were downloaded, accepted or imported. No changes to `main` or the live site.


## Wiktionary Morphology dataset revision and schema caution (2026-12-17)

A fresh Hugging Face recheck confirms the dataset card currently describes three configs (de, en, fr) and lists 97,303 English records, with English-only decomposition extracted from explicit Wiktionary affix/compound templates. The current viewer defaults to German, so its visible 92.2k-row preview is not the English count. The public history also shows the English count was previously 96,729 in an earlier card revision, while a later card reports 97,303; schema fields have also changed (including POS on inflection forms and senses). Therefore 97,303 is a publisher-reported current card count, not a pinned immutable snapshot count. Before comparison, the pipeline must pin the full Hugging Face commit SHA, select config en, record the Parquet LFS SHA-256 and schema, and reconcile the count against the actual file. The dataset remains CC BY-SA 4.0 and Wiktionary-derived, hence not independent of MorphyNet's upstream lineage. This reinforces its value for explicit-template morphology comparison while leaving rights and import approval open. No data were downloaded or imported.


## Wiktionary Morphology current-card scope recheck (2026-12-17)

The current public dataset card now describes five language configs (de, en, fr, zh, tr), not only the three configs captured in the earlier screen. Its current publisher-reported counts are English 97,303; German 92,088; French 69,476; Chinese 41,059; Turkish 12,556. Total repository rows are 405,754, which must not be confused with the English count. Boku's current research use remains English-only. The English schema is particularly useful because it separates `derived` from `related`, stores POS at word/sense/inflection-form levels, and provides `decomposition` only when explicit English Wiktionary affix/compound templates were parsed. The card says decomposition is present for roughly 55% of English derivations/compounds; null is missing evidence, not evidence of no morphology. It also states the English source extract is dated 2026-06 and the dataset is a Wiktionary snapshot licensed CC BY-SA 4.0 (with underlying Wiktionary GFDL noted). A historical visible commit (5371fe829224bad3dbfad9241d0badbf317c87bd) changed the README and German Parquet file, but it is not established as the current repository HEAD or as the English Parquet revision. Therefore no immutable English data pin or file hash is claimed yet. The next valid comparison requires resolving the current repository commit, selecting config en, and capturing the English Parquet LFS object SHA-256 and actual row count before any Boku comparison. No dataset rows were downloaded, accepted or imported.


## Wiktionary Morphology immutable English file pin (2026-12-17)

The Hugging Face repository's current `main` tree resolves to commit `80b841afc9c40fa100bf9efbd4403275eb123171` (the repository tree currently lists six configs: `de`, `de_with_dictcc`, `en`, `fr`, `tr`, `zh`; the viewer/card language tags omit some configs). The English Parquet file's latest visible file-history commit is `eba5b5740000d3597e8b84d23feba767be8bd4a9`, and its Xet pointer reports SHA-256 `b6aaaf25711f02075fcb322bfb7588e25a9c9be50f0a22959c336cae4d00c8ef`, size 63.5 MB. The English file was not changed by the later README-only repository commit, so this is a defensible immutable file pin for a future download/inspection. However, the README itself contains a count discrepancy: the machine-readable dataset metadata says `num_examples: 98,319`, while the prose language summary says 97,303. An older visible dataset-viewer cache showed a third figure (91,381) and is stale relative to the current file history. Therefore use **98,319 as the current metadata-declared row count**, but require an actual Parquet row-count check after downloading before reporting a verified count. The card's current config table documents English-specific `decomposition`, `derived`, `related`, POS-tagged senses/inflection forms, frequency fields and syllable-like hyphenation; `decomposition` is explicit-template-only and null for many entries. Current repository configs include Turkish and Chinese plus `de_with_dictcc`; do not repeat the earlier five-language count. License remains CC BY-SA 4.0 with underlying Wiktionary GFDL attribution. No data payload was downloaded, row-count-verified, compared, approved or imported. Research-only status remains unchanged.


## CommonMorph inflection-source screen (2026-12-17)

A fourth morphology-source screen identifies CommonMorph English (UK), which reports 5,091 verified forms under CC BY 4.0 and provides UniMorph-compatible lemma/form/tag exports, extended stem/formula/realization data, and a lexicon/stems export. Its expert-initialization, contributor-elicitation and community-validation workflow makes it a useful candidate for inflectional coverage and paradigm cross-checking, not derivational-family expansion. The public page does not yet provide a pinned release/hash or row-level provenance, and the platform paper does not report an English-UK-specific final quality audit. Keep dialect labels and UniMorph inflection tags separate from derivational families. No payload was downloaded or imported. Full assessment: `docs/ADDITIONAL_LEXICAL_SOURCE_SCREENING_2026-12-17_PART4.md`.


## OpenGloss v2.4 inflection-source screen (2026-12-17)

OpenGloss v2.4's corrected inflections export is a high-priority candidate for form normalization and inflection-paradigm comparison. Its card reports 160,707 form rows (97,308 lemma rows; 91,382 lexemes with at least one row), not 160,707 new vocabulary items. It separates plural, tense/participle, comparative, superlative and derivation rows. The publisher describes a November 2026 correction with deterministic checks and a 60-row blind sample reported as 60 OK, but the result is publisher-reported and not a per-row guarantee. Keep derivation rows in a separate review queue: the gate includes WordNet derivational/pertainym pointers plus shared-stem-prefix matching, which is not enough by itself for Boku family approval. The card identifies 40,643 tier-5 lexemes as Princeton WordNet 3.0-derived; preserve that partition's notice and do not count it as independent WordNet corroboration. Content is synthetic and model-written. No payload was downloaded or compared; no records imported. Full assessment: `docs/ADDITIONAL_LEXICAL_SOURCE_SCREENING_2026-12-17_PART5.md`.


## Morphoneme / UniMorph / CityLex bundle audit (2026-12-17)

A direct inspection of `connoryang331/morphoneme`'s bundled `data/morphoneme.tsv` (blob `9a5f87c553fe0a13c68edd8bb64df854fcce91df`) confirms 611,050 rows and 611,049 distinct strings, but this is not a clean vocabulary count. Only 591,317 rows are ASCII-letter-only; the file also contains markup-like, wildcard, path-like, numeric, multiword and other non-lexical strings, and 205,249 rows have zero frequency. The CityLex column is populated on 68,646 rows; the umLabeller column on 605,470. No POS or definitions are included. The front-end MIT licence does not relicense embedded data. CityLex is multi-source and its ELP segmentation source is CC BY-NC 4.0, while CELEX requires separate agreement; the bundled CityLex source-selection manifest is absent. The package's parser also infers a root by choosing the longest segment, which is not a validated linguistic rule. Do not ingest the combined bundle. UniMorph resources can be screened separately by their own pins and licences; tokenizer compositionality, inflection and derivation remain distinct relation types. Full audit: `docs/ADDITIONAL_LEXICAL_SOURCE_SCREENING_2026-12-17_PART6.md`.


## UniMorph English direct-file audit (2026-12-17)

Directly counted the current public `unimorph/eng` files. `eng.derivations.tsv` contains 225,130 data rows, 222,941 unique source-target pairs and 2,189 duplicate pair rows; its scale closely matches the 225,131 MorphyNet English relationship export, so it is likely duplicate/shared lineage rather than an independent additional family source. POS transitions include unknown `U` tags and some questionable pairs. `eng.segmentations` contains 649,594 form rows, including repeated forms across POS/feature bundles and unsegmented `-` values; this differs from the UniMorph website's 115,523-form / 22,765-paradigm display and needs snapshot/definition reconciliation. The repository README declares CC BY-SA 3.0 and names Wikipedia as source. Keep inflection rows as a separate cross-check, derivations out of accepted family totals pending direct MorphyNet comparison. No import. Full audit: `docs/ADDITIONAL_LEXICAL_SOURCE_SCREENING_2026-12-17_PART7.md`.


**UniMorph raw-versus-scoped count reconciliation:** the direct raw `eng.derivations.tsv` inspection yields 222,941 distinct source-target word pairs, while the existing normalized Boku comparison reports 222,638 directed pairs in scope. The 303-pair difference is not yet explained and must not be silently collapsed. The inspected file blobs match the existing source manifest's immutable pin (`66e0e9e8e2dcd196da081a25a48e5c1fe3d8b49b`). Boku's 33,496 UniMorph segmentation rows are target-scope rows, not the full raw file's 649,594 rows. Reconcile the 303-pair difference against the pinned MorphyNet artifact before quoting exact derivation overlap. See `docs/ADDITIONAL_LEXICAL_SOURCE_SCREENING_2026-12-17_PART7.md`.


**UniMorph derivation equivalence resolved (2026-12-17):** a direct row-by-row normalized comparison of the exact pinned UniMorph `eng.derivations.tsv` blob against the current MorphyNet `eng.derivational.v1.tsv` blob confirms all **225,131 of 225,131 rows** match, including POS transitions, affix strings and prefix/suffix type; both contain 222,942 unique directed source-target pairs. UniMorph's file is a reformatted MorphyNet export, not an independent source and not an extra 225k relations. The earlier 222,638 figure in Boku's feature-readiness report is a narrower in-scope comparison count, not the raw global count. Never sum the two exports or treat them as independent corroboration. Detailed row-level aggregate methodology: `docs/ADDITIONAL_LEXICAL_SOURCE_SCREENING_2026-12-17_PART7.md`.
