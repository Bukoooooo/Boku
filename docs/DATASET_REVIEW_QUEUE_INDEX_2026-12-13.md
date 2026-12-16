# Boku dataset review-queue index

**Snapshot:** 2026-12-13  
**Branch:** `research/dataset-integration-2026-12-12`  
**Policy:** review queues are locator/hash-only. They contain no raw lexical forms, definitions or segmentation payloads. Nothing is auto-approved or imported into production.

| Queue | Items | Latest verified run | What is being reviewed |
|---|---:|---|---|
| General normalization | 2,758 | [49058667667](https://github.com/Bukoooooo/Boku/actions/runs/49058667667) | 2,639 core-definition rows across 1,307 duplicate word keys (18 exact repeated-definition groups and 1,289 multi-definition groups), 117 full-fallback rows across 57 multi-definition groups, plus two malformed UniMorph segmentation rows, later confirmed as missing-field rows in the dedicated structural audit. The definition audit shows 2,720 rows have multiple distinct definitions, not proven conflicts (run [49058362825](https://github.com/Bukoooooo/Boku/actions/runs/49058362825)). The full-data artifact from run `49058362825` was downloaded and inspected: 1,364 duplicate-key groups, with only source file names, locators, hashes, counts and reason codes; no raw word or definition text. The updated normalizer preserves each nonempty source row with its locator/hash: unique rows remain candidate, multiple distinct definitions are insufficient_evidence, and exact repeated payloads remain unreviewed. These statuses do not approve definitions for learner display. |
| Etymology-DB | 9,319 | [49042466253](https://github.com/Bukoooooo/Boku/actions/runs/49037932202) | 7,077 related English endpoints without a matching English subject record, 2,189 absent/inconsistent related IDs, and 53 blank non-structural endpoints. The verified preview also counts 155,998 unique non-target English endpoint forms by hash; no forms are exported or approved. |
| Linguabase semantic tables | 32,264 | [49061474221](https://github.com/Bukoooooo/Boku/actions/runs/49061474221) | Updated duplicate-preserving preview: duplicate word, word-axis and word-sense keys; duplicate list members; self-relations; 4,214 mismatches against unique inventories; and 14,561 rows blocked by duplicated sense inventories (13,912 labels present in conflicting rows, 649 absent). All uncertain non-empty rows are retained as insufficient_evidence assertions; no payloads exported. |
| Linguabase duplicate payloads | 27,185 | [49058008228](https://github.com/Bukoooooo/Boku/actions/runs/49058008228) | Conflicting or repeated payload rows across seven tables. The 9,921 topic rows are multiple topic-group records sharing a headword/sense key, not ordinary duplicate errors; preserve each row and group identity. |
| Linguabase duplicate headwords | 13,009 | [49040889621](https://github.com/Bukoooooo/Boku/actions/runs/49040889621) | Duplicate source rows across vocabulary, associations, senses, scores_labels and antonyms. 12,949 queue rows have differing payloads; 60 are identical copies. This is a narrower overlapping audit, not an additional unique queue. |
| Linguabase clue audit | 15,295 | [49038021617](https://github.com/Bukoooooo/Boku/actions/runs/49038021617) | Earlier duplicate/outlier clue records and target-scope quality checks; this is separate from the full bundle preview below. |
| Linguabase clue-bundle preview | 17,176 | [49076414445](https://github.com/Bukoooooo/Boku/actions/runs/49076414445) | Core/full clue bundles, duplicate word-meaning keys, unusable clues and outlier/marker review; raw clue text was not uploaded. |
| Fixie/MorphoSeg role reconciliation | 1,786 | [49039462224](https://github.com/Bukoooooo/Boku/actions/runs/49039462224) | Different surface segmentations, multiple MorphoSeg analyses, blank role labels, role conflicts and one role-length mismatch. |
| MorphyNet/UniMorph/Fixie derivation audit | 4,606 | [49040927886](https://github.com/Bukoooooo/Boku/actions/runs/49040927886) | 2,242 multi-analysis directed pairs; 2,359 Fixie class/conflict candidates; four MorphyNet self-edges; one MorphyNet-only directed pair. |
| Linguabase grouping tables | 0 | [49045613707](https://github.com/Bukoooooo/Boku/actions/runs/49045444322) | All 72,802 category rows parse across members, members_core and members_loose; category-antonym ratings and opposite-pair member pools validated. Core/loose are distinct tighter/looser views, not strict subsets; overlap differences are diagnostic, not errors. |
| Linguabase group-resource normalization | 0 structural queue items | [49076419049](https://github.com/Bukoooooo/Boku/actions/runs/49076419049) | Latest pinned-source preview: 465,485 distinct emitted resources across topic, category, category-antonym and opposite-topic types; zero schema failures. All resources remain needs_review and audience-review pending. The 125,355 category groups are partitioned into core/full/loose tiers (34,535/52,453/38,367), not three additional resource classes. Zero structural queue items is not content approval. |


**UniMorph segmentation structural follow-up:** [run 49058002958](https://github.com/Bukoooooo/Boku/actions/runs/49058002958) scanned all 649,594 rows and confirmed the two queued records are missing fields (two fields and three fields, respectively). Both source hashes match the queued hashes; neither is safe to repair automatically. This is a focused follow-up to the two rows already counted in General normalization, not an additional queue.

## Important interpretation notes

- These queue counts are **not additive**. The same source word or source row may appear in more than one audit because the audits answer different questions.
- A review item is not necessarily an error. It may be a duplicate key, an alternate analysis, an unresolved relation, an untyped family edge, or a missing source label.
- The semantic queue's earlier unmatched-sense counts have been refined by the duplicate-preserving preview: 4,214 are true mismatches against unambiguous inventories, while 14,561 association rows are blocked by duplicate inventories. These are review reasons, not proven semantic errors.
- The 27,185 Linguabase payload queue includes topic rows that may represent the same idea from multiple source topics. Do not collapse them by headword/sense.
- MorphyNet and UniMorph derivations share lineage; Fixie derives from MorphyNet. Their matching rows are not independent corroboration.
- MorphoSeg and MorphyNet both have Wiktionary lineage. Role agreement is useful for reconciliation but not fully independent evidence.
- The extra private MorphoSeg `val` file is excluded rather than queued: its exact identity as a historical upstream artifact is verified, but it is not a currently configured official split and has many alternate segmentations. Linguabase `members_core` and `members_loose` are separate category-membership cuts; do not enforce subset relationships or queue differences as errors.
- All candidate assertions remain separate from the live Boku vocabulary and WordCard. Do not merge, publish or import them without explicit approval and the license release gate being resolved.


## Detailed triage

The aggregate queue metrics, exact duplicate-payload classifications, definition duplicate groups, clue-tier outliers, MorphoSeg role conflicts, extra-val exclusion evidence, and safe-versus-human-only action boundaries are documented in [`DATASET_REVIEW_QUEUE_TRIAGE_2026-12-13.md`](DATASET_REVIEW_QUEUE_TRIAGE_2026-12-13.md). Queue counts remain overlapping scopes and are not additive.


Etymology-DB's 29 Boku-scoped relation labels, conservative direction rules, structural group-node treatment, and unresolved `has_prefix_with_root` ambiguity are documented in `docs/ETYMOLOGY_DB_RELATION_TAXONOMY_AUDIT_2026-12-13.md`.


Dataset direct-lineage groups and shared upstream dependencies are mapped in `docs/DATASET_LINEAGE_DEPENDENCY_MAP_2026-12-13.md`. This distinguishes same-lineage exports (MorphyNet/Fixie/UniMorph derivations) from separate but Wiktionary-dependent resources (MorphoSeg and Etymology-DB).


The remaining owner/legal/content decisions are tracked in `docs/DATASET_HUMAN_DECISION_REGISTER_2026-12-13.md`. It records why the current research outputs remain unapproved and what evidence is required before any production packaging.


## Group-resource normalization follow-up

A separate local-only adapter covers Linguabase topics, categories (full/core/loose memberships), category-antonym groups and opposite-topic pairs. It preserves source row identity, complete group members, topic/sense labels, axis/rating/order and audience/content metadata. These are group resources, not lexical antonym or derivation edges. Workflow `49060001914` completed with 465,485 schema-valid resources, zero schema failures and zero structural review-queue items. All emitted resources are marked `needs_review` with audience approval pending. Its artifact contains aggregate counts only. This group-resource audit is separate from the earlier structural grouping-table audit with zero parse issues. See `docs/LINGUABASE_GROUP_RESOURCE_NORMALIZATION_AUDIT_2026-12-13.md`.


## Clue-bundle normalization follow-up

A separate local-only adapter preserves each core/full clue source row as a sense-aware clue bundle, including all 26 verified clue fields, senses, sense words, meaning, raw values and trailing recommendation markers. Duplicate (word, meaning) rows remain separate; outliers, duplicate clue cells, missing usable clues and unusual marker counts remain review-only. Workflow `49059699482` completed with 60,097 schema-valid bundles and zero schema failures. Every bundle is marked `needs_review` with audience approval pending. The adapter writes lexical clue JSONL only to a local runner file and deletes it before uploading aggregate counts and locator/hash-only review items.


Linguabase topic member-count follow-up: run `49059985465` passed all 49,266 Boku-target topic rows. All member counts are valid, 2,842 duplicate (headword,sense) groups are confirmed as distinct topic-group records and remain separate, and the locator/hash-only review queue is empty. This validates structure/counts only, not topic content or audience suitability.


The 17,176 clue-bundle review rows are broader than the earlier 15,295-item clue audit queue: they include 15,251 duplicate (word, meaning) reason occurrences, 64 rows without usable clues, 44 rows with outlier/marker flags (48 field occurrences), and 3,705 duplicate-clue-cell reason occurrences. Reason occurrences overlap, so they must not be summed as unique review rows.


## Integrated graph audit result

Current post-CatVar-correction integrated run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) passed and supersedes the older run `49061565381`. The refreshed aggregate graph contains 4,628,037 unique exact edges: 3,973,513 candidate-status and 654,524 review-status (2,180 conflict, 652,344 insufficient evidence). Zero edges were accepted/rejected, and no exact cross-source edge overlap was found. All edges have one source dataset and one lineage. CatVar remains excluded pending OSL 1.1 review. See `docs/CANDIDATE_GRAPH_AGGREGATE_AUDIT_2026-12-13.md`. These are research counts, not an approved import total.


**Historical pre-semantic-duplicate-preservation graph baseline:** [run 49058667667](https://github.com/Bukoooooo/Boku/actions/runs/49058667667) passed the earlier normalization, graph aggregation and overlap comparison steps. Its 3,982,766-edge result and 9,253 review-only edges are retained as a historical baseline, not the current graph. The superseding post-CatVar-correction graph is run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561), documented above. The historical artifact contained no lexical forms or source payloads.


Semantic duplicate policy update: the normalizer now emits duplicate source-key rows and unresolved non-empty sense joins as separate `insufficient_evidence` assertions instead of dropping them from graph input. The standalone semantic preview (`49061474221`) completed successfully with 3,781,826 schema-valid assertions, 658,942 insufficient-evidence assertions, zero schema failures and a 32,264-item locator/hash-only queue. The initial integrated graph run (`49061565381`) was subsequently superseded by successful current post-CatVar-correction integrated run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561), which completed normalization, graph aggregation, endpoint and relation-pair comparisons, and aggregate-only artifact upload. It added 645,271 unique review edges relative to the pre-preservation graph while leaving candidate edges unchanged. The downloaded artifact was inspected and contains aggregate metrics only. No semantic assertion is approved automatically.


## MorphoSeg historical validation provenance

The extra `val-00000-of-00001.parquet` file's SHA-256 exactly matches the historical upstream `browndw/morphoseg-en/data/val-00000-of-00001.parquet` file at commit `91d52022c47ffb61509ff7e1868bb9a05dd1ab4d`. Source identity is verified; the remaining question is its role because the current metadata/configuration names `train`, `validation`, `test` while the repository retains the older `val` artifact and legacy prose. It is now classified `historical_upstream_val`, kept separate and excluded from canonical splits pending role clarification. Source manifest CI pins the hash and commit.


## Latest preview and graph artifact verification (2026-12-13)

The newest completed previews are [clue-bundle run 49076414445](https://github.com/Bukoooooo/Boku/actions/runs/49076414445), [group-resource run 49076419049](https://github.com/Bukoooooo/Boku/actions/runs/49076419049), and [integrated graph run 49076355475](https://github.com/Bukoooooo/Boku/actions/runs/49076355475). Dedicated clue/group normalizer tests (49076414500 and 49076419047) and shared output-path safety tests (49076355492) passed. Their aggregate artifacts were downloaded and inspected; the exact contents and ZIP SHA-256 digests are recorded in `docs/LINGUABASE_PREVIEW_AND_RECONCILIATION_2026-12-13.md`.

The clue preview contains 60,097 bundles, all pending audience review, and 17,176 locator/hash-only review items with zero schema failures. The group preview contains 465,485 distinct resources, zero schema failures and zero structural review-queue items; every resource remains `needs_review`, with audience review pending. The integrated graph contains 4,628,037 unique edges: 3,973,513 candidate and 654,524 review-only, with zero accepted or rejected. These queues overlap other audits and must not be added together. No raw clue text, lexical forms or raw group payloads were uploaded.

## Cross-register reconciliation checkpoint (2026-12-13)

The current evidence and queue-count consistency review is recorded in [`DATASET_REGISTER_RECONCILIATION_2026-12-13.md`](DATASET_REGISTER_RECONCILIATION_2026-12-13.md). It refreshes the latest manifest, private-review and integrated graph run references; confirms that overlapping queue counts are not additive; and preserves all human, rights, audience and product-owner decisions as unresolved. Branch compare at the start of this documentation reconciliation: 1,248 ahead and 31 behind `main`; the reconciliation itself then added documentation-only commits. No merge, rebase, deployment, production import or `main` write occurred.


## Superseding integrated reconciliation checkpoint (2026-12-13)

Use post-correction integrated workflow [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) as the current graph, endpoint and relation-pair evidence. It completed every stage successfully, and its aggregate-only artifact was downloaded and inspected. The artifact contains exactly three JSON summary reports and no raw lexical forms, source payloads or underlying hash arrays.

Verified current graph: 4,628,037 unique edges; 3,973,513 candidate; 654,524 review-only (2,180 conflicts; 652,344 insufficient-evidence); zero accepted or rejected. CatVar is absent from the graph source breakdown and remains withheld pending OSL-1.1 review. Endpoint comparison: 143,357 general non-target English forms, 155,998 Etymology-DB forms and 89,101 overlaps. Strict typed relation-pair overlap with each general source is zero; endpoint overlaps are manual-review leads only. See `docs/NORMALIZER_PROVENANCE_AND_EXPORT_GATE_AUDIT_2026-12-13.md` for the complete verified metrics and artifact digest.

This supersedes earlier references in this document to integrated runs 49076355475 and 49061565381 as the latest run. Earlier run references remain historical checkpoints. No candidate was approved, no human queue was processed, and no rights, audience, product-owner or production decision was inferred. Overall project estimate remains 80%; automated research gates remain 10/10 passed.


## MorphyNet / UniMorph / Fixie relation-review queue handoff (2026-12-14)

The locator/hash-only artifact from [dataset relation audit run 49040927886](https://github.com/Bukoooooo/Boku/actions/runs/49040927886) was downloaded and structurally inspected. It contains 4,606 pair-level review items. Joining its nested source references to the companion lineage report maps these to 11,378 unique source-row review records: 4,512 MorphyNet rows, 4,507 UniMorph derivation rows and 2,359 Fixie rows. The queue contains 2,242 multi-source pair items (one optional source entry has empty locator/hash arrays and is ignored), spans three source files and eight reason groups, and has no duplicate source-row identities or locator/hash-array length mismatches. The artifact contains no lexical forms.

New local-only utility research/datasets/flatten_relation_review_queue.py converts the pair-level queue plus lineage metadata into a flat private JSONL queue. It carries a review_group_hash so source rows from different datasets can be associated with the same relation pair. The private batcher and verifier now preserve and validate this optional group hash; the aggregate manifest omits it. The hash is a linkage key, not anonymization.

A local grouping preflight predicts 233 homogeneous batches with a 50-record maximum. This is not a claim that the committed batcher/verifier has been run against the actual artifact. The private artifact still needs to be flattened, batched and verified in the controlled review environment. Generated queue/batch files must not be committed or published. No linguistic decisions were made and every item remains needs_review.


## Superseding actual-artifact review handoff verification (2026-12-14)

The relation review queue is now end-to-end verified against the actual artifact in [run 49184143915](https://github.com/Bukoooooo/Boku/actions/runs/49184143915). It produced 11,378 source-row records from 4,606 pair-level items, prepared 233 batches at a 50-record maximum, and passed exact source-queue reconciliation. Source counts: MorphyNet 4,512; UniMorph derivations 4,507; Fixie 2,359. The verifier confirmed no raw lexical fields exported and no automatic decisions. The temporary queue/batch files were deleted from the runner; no private review artifact was uploaded. All records remain needs_review. This supersedes the earlier estimate-only status above.


## Completed private relation-review queue preparation and integrity check (2026-12-14)

The artifact from workflow run 49040927886 was downloaded and processed locally after the flattener's optional-empty-source correction. The artifact ZIP digest is sha256:4b45b16a93f7233d13ca8376fd3bb80d770bbcd7ed24c462ffca31ef30b94dec; its source revision is 7251b0194967b607fb8126efce2d09b7c068e7ca.

The 4,606 pair-level review items were flattened into 11,378 unique source-row review records: 4,512 MorphyNet, 4,507 UniMorph derivation and 2,359 Fixie. There are 2,242 multi-source pair items, three source files, seven reason buckets and eight dataset/file/reason groups. The local batch set contains 233 homogeneous batches with a 50-record maximum; 225 batches contain 50 records. The independent integrity pass checked the manifest schema and privacy flags, exact file inventory, unique source-row identities, canonical batch ordering and IDs, per-batch homogeneity and exact source-queue reconciliation. It returned verified=true, source_queue_exact_match=true, 11,378 records, zero missing/extra/altered rows.

The private manifest contains no row locators or source hashes. No lexical forms, definitions or raw source payloads were read or exported. The private JSONL queue and batch files were kept outside the repository and were not committed. This completes queue preparation only: every item remains needs_review, no linguistic decision was made, and a qualified reviewer must inspect the original private source rows. This supersedes the earlier preflight-only statement above; the earlier estimate of 233 batches is now confirmed by an actual artifact run.


## Supplementary external-candidate review status (2026-12-16)

BAWF V1 and Lira Phonics have completed aggregate-only structural/coverage audits and are recorded separately from the eight-source private inventory. They do **not** yet have row-level review queues because the project owner has not selected either source for integration.

| Candidate | Aggregate review items | Current safe disposition | Next step if adopted |
|---|---|---|---|
| BAWF V1 | Two conflicting duplicate word keys in each compound/statistics file; 63 exact repeated rows in the alternative-baseword file; source-specific licensing and AI-quality concerns across family/baseword/root/affix/compound/etymology classes. | Research-only; no raw rows or word hashes exported; no automatic family edges. | Generate locator/hash-only queues for the conflicting compound duplicates and a stratified linguistic sample, preserving separate feature classes and source lineage. |
| Lira Phonics | 16 Boku syllable-count mismatches, 8 variant-count disagreements; 503 Boku words missing a count have Lira data, 369 with all pronunciation groups structurally reconstructable; silent-letter and alignment issues remain. | Research-only; no Boku metadata changes; no raw rows exported. | Generate locator/hash-only review batches for the 503 missing-count candidates and mismatch/variant cases, then conduct a stratified linguistic review before any import proposal. |

These aggregate counts are not queue item counts and are not additive to the original eight-source review queues. No human decisions or approvals have been recorded for either candidate.


## ESDB and Simple English Dictionary candidate queue status (2026-12-16)

| Candidate | Aggregate evidence | Current queue state | Next step if selected |
|---|---|---|---|
| ESDB/SCOWL | 69,440 novel lowercase forms; 8,720 additional apostrophe-bearing forms held separately; 543 candidates already have POS and syllable metadata; 65 overlap curated family groups. | No row-level review queue generated. External candidate only; no raw forms or hashes published. | After owner selection and qualified rights review, generate private locator/hash-only candidate batches and a lexical triage protocol. Keep inflections, spelling variants, abbreviations and uncertain forms distinct from headwords. |
| Simple English Dictionary | WordNet-derived JSON output; exact historical corpus version and generated snapshot/notice chain unknown. | No queue. Excluded from ingestion and independent evidence counts. | First obtain and pin the exact output archive, generation environment and WordNet notice; only then reconsider a private review queue. |

These candidate counts are not additive to the eight-source relation queues. No human decisions have been submitted.
