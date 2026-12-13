# Linguabase previews and integrated reconciliation checkpoint (2026-12-13)

## Workflow outcomes

The following final runs completed successfully:

- [Historical interim integrated relation-pair reconciliation, run 49076355475](https://github.com/Bukoooooo/Boku/actions/runs/49076355475)
- [Superseding post-CatVar-correction integrated reconciliation, run 49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561)
- [Clue-bundle normalization preview, run 49076414445](https://github.com/Bukoooooo/Boku/actions/runs/49076414445)
- [Group-resource normalization preview, run 49076419049](https://github.com/Bukoooooo/Boku/actions/runs/49076419049)
- [Clue-bundle normalizer tests, run 49076414500](https://github.com/Bukoooooo/Boku/actions/runs/49076414500)
- [Group-resource normalizer tests, run 49076419047](https://github.com/Bukoooooo/Boku/actions/runs/49076419047)
- [Shared output-path safety tests, run 49076355492](https://github.com/Bukoooooo/Boku/actions/runs/49076355492)

The preview workflows used pinned Linguabase source revision `7251b0194967b607fb8126efce2d09b7c068e7ca`.

## Clue-bundle preview

Artifact: `boku-linguabase-clue-bundle-preview`, ID `16660332655`, 727,157 bytes. ZIP SHA-256: `8c7849eb6ba28446b748b862d1d93b2576b942097268d387fa2d80ce6e5f0dcb`.

- Core: 435,622 source rows; 27,081 target rows/bundles emitted; 1,528 duplicate word-meaning keys; 4,323 bundles with data-quality review reasons; 23 rows without usable clues.
- Full: 1,694,311 source rows; 33,016 target rows/bundles emitted; 5,952 duplicate word-meaning keys; 12,853 bundles with data-quality review reasons; 41 rows without usable clues.
- Total emitted bundles: 60,097. All 60,097 remain audience-review pending.
- Schema failures: 0. Locator/hash-only review queue: 17,176 items.
- The aggregate preview confirms raw clue text and lexical forms were not exported and automatic approval is false. The review queue contains source locators, record hashes, reason codes and pending statuses, not clue text.

## Group-resource preview

Artifact: `boku-linguabase-group-resource-preview`, ID `16661307723`, 858 bytes. ZIP SHA-256: `bbc97b1fb4e0a08e163036398997b04e9b64011505d71f916f3ac481165ee39e`.

Source row counts: categories 72,802; category-antonyms 197,447; opposite pairs 162,942; topics 373,382. Reported resource categories: category-antonym group resources 144,192; category group resources 125,355 (partitioned into core 34,535, full 52,453 and loose 38,367); opposite-topic pair resources 146,672; topic group resources 49,266. These four resource kinds total **465,485 distinct emitted resources**. The three category-tier counts are a breakdown of the 125,355 category group resources and must not be added again.

- Schema failures: 0.
- Review queue items: 0 for the structural/member-parse checks implemented by this normalizer.
- Raw group payloads exported: false; automatic approval: false.
- Audience review remains pending. All records remain `needs_review`.
- These group resources are not lexical antonym, derivation or family edges. An empty structural review queue does not mean the content has been approved.

## Integrated candidate graph

Artifact: `boku-relation-pair-reconciliation-summary`, ID `16661966201`, 4,280 bytes. ZIP SHA-256: `447254af7dc5656d164201545b0e72be53aaf2cf1968435440a58b13a3a7ea2c`. It contains exactly three aggregate JSON reports: relation-pair reconciliation, candidate endpoint overlap and candidate graph aggregate.

- Input assertions: 4,685,550; non-edge/structural assertions skipped: 18,965; edge assertions: 4,666,585.
- Unique edges: 4,628,037; candidate: 3,973,513; review-only: 654,524 (2,180 conflict; 652,344 insufficient evidence).
- Accepted: 0; rejected: 0. Automatic approval and production import: false.
- Duplicate source-payload records: 1,482, affecting 1,413 unique edges. Candidate edges with multiple distinct lineage groups: 0; edges with multiple source datasets: 0.
- Linguabase accounts for 3,870,718 unique edges. The remaining edge counts are split across Wiktionary Etymology, Open English WordNet, the shared MorphyNet/UniMorph derivation lineage, and UniMorph inflection. These counts do not make related datasets independent corroboration.
- CatVar remains excluded pending OSL-1.1 review.

## Endpoint and relation-pair overlap interpretation

The normalized endpoint-form comparison reports 89,172 shared non-target English endpoint hashes across a union of 210,989. Single-token forms: 88,591 shared across a union of 192,263. Multiword forms: 581 shared across a union of 18,726. These are normalized-form hashes, not lexical forms, and the source report explicitly warns that hashes are not anonymization.

For Etymology-DB versus each general source, strict typed-pair overlap is zero in this run. Ordered endpoint-pair overlaps are: CatVar 367, Linguabase 2,278, MorphyNet 66, Open English WordNet 3,141, UniMorph 121. Broader unordered endpoint overlaps are respectively 4,922; 22,614; 80,225; 4,111; 80,797. These are manual-review leads only, not semantic equivalence.

MorphyNet and UniMorph share the documented derivation lineage. Their overlap is 90,574 ordered endpoint pairs and 90,570 unordered endpoint pairs, with endpoint-pair Jaccard 0.81096278. This is not independent corroboration.

## Artifact integrity and boundaries

All three workflow artifacts were downloaded and inspected. Their contents match the stated aggregate-only design:
- Integrated artifact: three aggregate JSON reports, no raw lexical forms or source payloads.
- Clue artifact: one aggregate preview and one locator/hash/reason review queue; no clue text or lexical forms.
- Group artifact: one aggregate preview and an empty structural review queue; no raw group payloads.

The artifact ZIP digests are recorded above. The raw local JSONL generated during the clue preview was deleted before artifact upload; it was not uploaded.

## Branch isolation and project status

A fresh compare reports the research branch is 1,137 commits ahead and 29 commits behind `main`. It remains intentionally divergent. No merge, rebase, cherry-pick, deployment, production import or write to `main` occurred.

The overall research estimate remains **80%**. These successful runs close the pending automated normalization/reconciliation checkpoint, but they do not close linguistic review, audience/content review, rights/distribution questions or product-owner approvals. No source row or candidate relation is approved by these workflows.

## Superseding integrated graph and endpoint checkpoint

The clue-bundle and group-resource preview runs above remain the verified preview artifacts for those resource types. For current integrated graph and endpoint/relation-pair metrics, use post-CatVar-correction run [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561), not the earlier interim run 49076355475. Its inspected artifact reports 4,628,037 unique edges (3,973,513 candidate; 654,524 review-only), 143,357 general endpoint forms, 155,998 Etymology-DB endpoint forms and 89,101 shared forms. Strict typed-pair overlap remains zero. CatVar is excluded from current graph/fingerprint outputs pending OSL-1.1 review. The earlier 89,172 endpoint overlap and related matrix in this document are historical CatVar-inclusive comparison results, not current counts. No candidate or preview resource is approved by these results.
