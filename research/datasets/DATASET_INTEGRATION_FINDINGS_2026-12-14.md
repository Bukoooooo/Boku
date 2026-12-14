# Boku dataset integration findings — 2026-12-14

## Scope and reproducibility

This report records the metadata-only audit of the private Hugging Face mirror `Gwizdo/Boku-Datasets` at revision `7251b0194967b607fb8126efce2d09b7c068e7ca`.

- 8 dataset collections
- 190 files
- 6,042,845,469 known bytes (about 5.63 GiB)
- 133 data-file inspections
- 111 inspections with a usable structural record/count
- 0 data-file inspection errors
- Boku baseline: 10,927 vocabulary entries; 40 curated family groups; 254 unique family words

All generated artifacts contain aggregate counts and structural metadata only. Raw dataset payloads are not committed or uploaded as workflow artifacts.

## Vocabulary and family overlap

Coverage means normalized word-string overlap only. It does not establish semantic equivalence, spelling correctness, part-of-speech agreement, family membership correctness, or licensing permission.

| Dataset view | Unique words | Boku words matched | Boku coverage | Curated family words matched |
|---|---:|---:|---:|---:|
| CatVar | 74,097 | 10,514 | 96.22% | 233 / 254 |
| CatVar prep-verb | 261 | 137 | 1.25% | 0 / 254 |
| Fixie segmentation | 8,740 | 2,844 | 26.03% | 134 / 254 |
| Linguabase word families | 1,414,313 | 10,927 | 100.00% | 254 / 254 |
| Linguabase vocabulary core | 395,225 | 10,829 | 99.10% | 244 / 254 |
| Linguabase vocabulary full | 1,927,707 | 10,927 | 100.00% | 254 / 254 |
| MorphoSeg current train/validation/test union | 360,498 | 8,733 | 79.92% | 217 / 254 |
| MorphoSeg historical val | 28,388 | 426 | 3.90% | 12 / 254 |
| MorphyNet | 258,466 | 10,342 | 94.65% | 244 / 254 |
| Open English WordNet | 127,311 | 10,204 | 93.38% | 236 / 254 |
| UniMorph derivations | 258,466 | 10,342 | 94.65% | 244 / 254 |
| UniMorph inflection | 578,293 | 9,986 | 91.39% | 209 / 254 |
| UniMorph segmentation | 575,485 | 9,984 | 91.37% | 209 / 254 |

## Relation-source redundancy

The audit found:

- MorphyNet: 222,639 unique directed relation pairs.
- UniMorph English derivations: 222,638 unique directed relation pairs.
- Shared directed pairs: 222,638.
- MorphyNet-only directed pairs: 1.
- UniMorph-only directed pairs: 0.

For this snapshot, every unique directed pair in the UniMorph derivations export is also present in MorphyNet. These exports must not be counted as independent sources or added together. The source/license register records this observed redundancy.

Fixie separately states that its segmentation lexicon is derived from MorphyNet. It can provide useful segmentation annotations, but not independent evidence of the underlying derivational relationship.

### Exact directed-pair difference handoff

The one MorphyNet-only directed pair has now been isolated into a private, human-readable review packet. The comparison remains 222,638 shared directed pairs, one MorphyNet-only pair, and zero UniMorph-only pairs. The private packet preserves the source/target forms, original POS/affix analyses, source row locators, and source-record hashes; the public artifact remains hash/aggregate-only.

- Canonical private packet: [MorphyNet-UniMorph difference review v2](https://huggingface.co/datasets/Gwizdo/Boku-Datasets/blob/research-relation-lineage-review-2026-12-14/review-queues/morphynet-unimorph-difference-review-2026-12-14-v2.json)
- Private packet SHA-256: `4c355f86d4f3bbe7527d0c8630b1568df6d13a26bb739dd542502f7bce3b26ea`
- JSON re-download validation: passed in workflow [49251283755](https://github.com/Bukoooooo/Boku/actions/runs/49251283755).
- Aggregate artifact: [relation-lineage audit](https://github.com/Bukoooooo/Boku/actions/runs/49251283755/artifacts/16733506759).

The earlier unversioned private packet path is superseded; use v2. No source is treated as an independent vote, and the one pair remains `needs_review` with no decision.

## MorphoSeg split integrity

The canonical split files are train, validation, and test. The legacy `val` file is explicitly classified as historical and kept separate.

| Split comparison | Shared unique words | Jaccard |
|---|---:|---:|
| Current train / current validation | 546 | 0.17% |
| Current train / current test | 588 | 0.18% |
| Current validation / current test | 76 | 0.10% |
| Historical val / current train | 21,828 | 7.39% |
| Historical val / current validation | 2,757 | 4.45% |
| Historical val / current test | 2,849 | 4.60% |

The historical validation set has substantial word overlap with current training and must not be used as a clean holdout. Annotation-level comparison now distinguishes shared words from shared word-plus-segmentation pairs:

| Split comparison | Shared words | Same annotation sets | Different annotation sets | Identical word+segments pairs |
|---|---:|---:|---:|---:|
| Current train / current validation | 546 | 546 | 0 | 546 |
| Current train / current test | 588 | 588 | 0 | 588 |
| Current validation / current test | 76 | 76 | 0 | 76 |
| Historical val / current train | 21,828 | 1,713 | 20,115 | 1,714 |
| Historical val / current validation | 2,757 | 217 | 2,540 | 217 |
| Historical val / current test | 2,849 | 242 | 2,607 | 242 |

Every shared word in the three canonical split pairs has the same segmentation annotation set. This is a small but real cross-split duplicate-leakage signal for word-segmentation evaluation. The historical `val` split is more problematic: most shared words have different segmentation annotation sets, so it is not interchangeable with the current validation split.

These comparisons use normalized `word` and `segments` only; they do not claim that every other metadata column is identical. Do not alter upstream data. Before using these splits for evaluation, create a separate clean evaluation view that groups by normalized word and prevents identical word+segmentation pairs from crossing train/validation/test.

**Exact upstream identity and mirror verification:** the current processed dataset is pinned to `browndw/morphoseg-en` commit `b09130939d0e3fa453e50e80617f9383a0e6fd29`. The private mirror at revision `7251b0194967b607fb8126efce2d09b7c068e7ca` was checked by SHA-256: all three canonical split Parquet files match their upstream LFS hashes byte-for-byte. The historical `val` file also matches its separate older upstream pin `91d52022c47ffb61509ff7e1868bb9a05dd1ab4d`. Four files verified, zero mismatches. [Verification workflow](https://github.com/Bukoooooo/Boku/actions/runs/49254299079).


## Source licensing and provenance controls

The machine-readable register is `research/datasets/source_license_register.json`.

| Collection | License / status | Main control |
|---|---|---|
| CatVar | Open Software License 1.1; blocked | OSL 1.1 section 5 external-network distribution clause plus unresolved embedded WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Lexicon and LDOCE rights. No import or deployment. |
| Fixie | CC BY-SA 3.0; review required | Credit Fixie and MorphyNet; share adapted versions alike; derived from MorphyNet. |
| Etymology-DB | Data CC BY-SA 3.0; code Apache 2.0 | Relationship data is absent from the private mirror, but the official 2023-12 upstream relation export was separately acquired, checksummed and audited; raw archive is not committed. |
| Linguabase | CC0 1.0; candidate subject to validation | Preserve provenance; do not reconstruct private literary-quote material; filter the noisy full-tier tail and sensitive content. |
| MorphoSeg-English | CC BY-SA 3.0; review required | Attribute Zenodo and browndw processed release; exact commit and all four mirrored split files byte-verified; share-alike applies. |
| MorphyNet | CC BY-SA 3.0 base resource; English derivation distribution blocked pending CogNet rights review | The derivation enrichment uses CogNet cognate evidence; CogNet v2.0 declares CC BY-NC-SA 4.0. No per-row enrichment/source flag is documented, so enriched rows cannot currently be isolated. Inflection enrichment is a separate method. |
| Open English WordNet | CC BY 4.0 plus underlying Princeton WordNet terms; review required | Attribute both Princeton WordNet and Open English WordNet; pin exact mirrored release. |
| UniMorph | CC BY-SA 3.0; review required | Preserve attribution/share-alike; separately verify derivations-export provenance. |

No source is automatically approved for integration by this audit. License compatibility, attribution display, and share-alike obligations must be resolved before redistributing adapted material.

**MorphyNet/CogNet licensing gate:** the MorphyNet paper explains that derivation enrichment uses CogNet cognate pairs and reports a 3% enrichment effect for English. The likely historical CogNet v2.0 archive is pinned at commit `819c3aeb373ec66621a7ea6b74ff082a91d8b03a`; its README declares CC BY-NC-SA 4.0. MorphyNet's own repository declares CC BY-SA 3.0, but the exact CogNet build input and licensing scope of the enriched output are not proven. The published six-column English derivation file has no documented per-row enrichment/source marker. **Do not include the English derivation file in Boku until the licensing scope and the app's non-commercial status are clarified or affected rows can be separated.** Non-commercial use may be possible under CogNet's terms; commercial use is not cleared. The inflection file uses a distinct inflection-enrichment method and is not implicated by this specific CogNet derivation dependency.

Sources: [MorphyNet paper, derivation enrichment](https://aclanthology.org/2021.sigmorphon-1.5/); [CogNet v2.0 historical repository snapshot](https://github.com/kbatsuren/CogNet/tree/819c3aeb373ec66621a7ea6b74ff082a91d8b03a); [MorphyNet repository](https://github.com/kbatsuren/MorphyNet).


Source overlaps must also be interpreted through lineage: CatVar includes WordNet 1.6-derived material, while Open English WordNet descends from Princeton WordNet. Their overlap is therefore not independent confirmation. MorphyNet, UniMorph derivations, and Fixie also share Wiktionary/MorphyNet lineage.

Linguabase's publisher explicitly describes the release as a rich map rather than ground truth. The full tier includes a deliberately noisy low-familiarity tail, capitalization variants, multi-word expressions, and sensitive terms. Its word-family table contains morphological and etymological kin, so it cannot be imported wholesale as verified derivational families. Filter by familiarity and audience suitability, then review relationship types and POS.

**Status update:** MorphoSeg annotation-level overlap is complete. The canonical train/validation/test splits share a small number of identical word-plus-segmentation pairs, while the historical validation split has substantial overlap and many conflicting annotation sets. The detailed results are recorded above; the historical validation split is not a clean holdout.

## Remaining work (status reconciled 2026-12-14)

See [Dataset Upstream Pin Audit 2026-12-14](../docs/DATASET_UPSTREAM_PIN_AUDIT_2026-12-14.md) for exact commit IDs, file blob IDs, checksums, and remaining pinning gaps.

1. **Upstream pinning:** exact identities now include CatVar, MorphyNet and UniMorph repository commits/file blob IDs; Linguabase v1.0 and v1.1 commits plus related-words v1.1.0 assets; its private mirror was found to be modified/mixed (8 files match both releases, 12 v1.1 only, 40 neither), so it is not labelled v1.0 or v1.1; Fixie v1.0 DOI, exact Hugging Face commit and 3/3 byte-verified private mirror files (8,740 segmentations, 171 affix-sense rows); and MorphoSeg's original Zenodo DOI plus processed Hugging Face commit and split LFS SHA-256 values. The private mirror's three canonical MorphoSeg splits and separately pinned historical `val` file all passed byte-for-byte verification at immutable revision `7251b0194967b607fb8126efce2d09b7c068e7ca` (workflow 49254299079). Linguabase's dual-release byte audit found 8/60 files matching both v1.0 and v1.1, 12/60 matching v1.1 only, 0 matching v1.0 only, and 40/60 matching neither (workflow 49257969714). The private mirror is modified/mixed and is not labelled as either release pending size and record-level reconciliation. Fixie Zenodo provenance is now complete: record 24264741, version 1.0, publication date, all four publisher MD5 values, independently computed SHA-256 values, and a 4/4 direct Zenodo-to-Hugging-Face byte match are pinned (workflow 49261258861). MorphyNet's exact CogNet build input remains unproven; CogNet v2.0 is pinned as a strong historical candidate, but its CC BY-NC-SA 4.0 terms create a public/commercial distribution gate for the English derivation file. A further export safeguard now keeps MorphyNet and the near-identical UniMorph English derivation exports available only for local research JSONL; public aggregate endpoint/pair fingerprints are withheld for both until the CogNet-enriched rows are isolated or compatible permission is resolved. The policy and stable block-reason tests passed in [workflow 49262168771](https://github.com/Bukoooooo/Boku/actions/runs/49262168771) (8 tests). UniMorph inflection remains separately eligible under its own feature lineage. Etymology-DB and OEWN 2025 remain fully pinned as documented.
2. **Etymology-DB relation export:** complete. The official 2023-12 release was acquired, checksummed, parsed, classified, and compared with MorphyNet; raw data remains outside the public repository.
3. **MorphyNet/UniMorph residual:** one unique directed pair differs between the exports. Investigate its source record and label semantics before treating it as meaningful.
4. **MorphoSeg split integrity:** complete at normalized word, annotation-set, and byte-identity levels. The three canonical current splits are byte-identical to the pinned upstream commit; the historical `val` file is byte-identical to its separate older pin. Preserve the historical validation split as non-clean and do not use it as a holdout.
5. **Source-aware candidate queues:** implemented and executed for MorphyNet and Etymology-DB, including POS, morphology, family-anchor, OEWN, and familiarity signals. All queues remain review-only.
6. **Human decisions and redistribution clearance:** pending. Candidate spelling, POS, sense, derivational status, learner suitability, source attribution, license compatibility, and share-alike obligations still require review before any proposed integration.
7. **OEWN 2026 migration:** pending separate field-level and graph-level semantic review; the verified 2025 snapshot remains the baseline.

No automatic import is enabled. No production vocabulary, family JSON, main branch, or live website changes are authorized by these research results.

## CI

The successful baseline audit is GitHub Actions run [#38](https://github.com/Bukoooooo/Boku/actions/runs/49191370976). The directed relation and split-overlap audit is run [#39](https://github.com/Bukoooooo/Boku/actions/runs/49191819784). Later runs add the source/license register checks and the final split-integrity report.

**Safety boundary:** This work is confined to the research branch. It does not modify `main`, the deployed website, or the production vocabulary dataset.


## Source-aware MorphyNet family candidate pipeline (implementation milestone)

A review-only candidate queue generator has been added:

- `research/datasets/morphynet_family_queue.py`
- `research/datasets/test_morphynet_family_queue.py`
- `research/datasets/MORPHYNET_FAMILY_QUEUE_SPEC_2026-12-14.md`
- `.github/workflows/morphynet-family-queue-tests.yml`

The parser uses the official six-column English MorphyNet derivational format: source word, target word, source POS, target POS, morpheme, and prefix/suffix type. It preserves direction and original POS labels. It does not infer POS, normalize relation direction, add inflections, or edit production data.

The queue compares the endpoints against Boku vocabulary and curated-family membership separately. Existing vocabulary entries can therefore be proposed for family-link review without being mislabeled as new words. New lexical candidates and already-present vocabulary family-link candidates receive different statuses. Multiword candidates are retained for manual review. Malformed rows, self-relations, and unknown affix types are counted rather than silently accepted.

Every queued row carries MorphyNet source identity, CC BY-SA 3.0, upstream URL, paper citation, and warnings that UniMorph derivations and Fixie are not independent corroborating sources. A JSON summary explicitly records that automatic import is disabled and production files are unchanged.

CI initially caught an escaped-tab delimiter bug in the new parser. The parser and fixture were corrected, then the failed job was rerun against the updated research branch. GitHub Actions run [#1](https://github.com/Bukoooooo/Boku/actions/runs/49193431327) passed on its rerun; both unit tests succeeded. This is a useful guardrail: the first CI failure was fixed before proceeding.

**Status update:** the full pinned-snapshot queue was subsequently generated and ranked. The executed results, artifact hashes, refined family-anchor bands, morphology flags, OEWN lexical/POS/derivation checks, and strict human-review shortlists are documented in the sections that follow. This implementation remains research-only; no candidate count is an approved addition, and no production vocabulary, family JSON, main branch, or deployed website has been modified.


### Executed MorphyNet extraction results

The pinned-snapshot build completed successfully in GitHub Actions run [#5](https://github.com/Bukoooooo/Boku/actions/runs/49193783236). The queue and deduplicated index were uploaded as artifact `boku-morphynet-family-review-queue` (artifact ID `16708663614`, SHA-256 `f9ba1eadf90adf231c6a54f457ed18f9c154272633e323b19ce23370d1d59912`, expires 2026-12-28).

| Measure | Result |
|---|---:|
| MorphyNet source rows scanned | 225,131 |
| Relation review rows emitted | 95,024 |
| Unique candidate word surfaces | 91,580 |
| Unique new-vocabulary candidate words | 86,734 |
| Unique existing-vocabulary family-link candidates | 4,823 |
| Unique multiword manual-review candidates | 23 |
| Exact duplicate candidate rows skipped | 146 |
| Invalid/self-relations skipped | 4 |
| Relations with no known anchor or already covered by a curated family | 133,228 |

The 95,024 review rows are not 95,024 new words. They represent relation evidence. The deduplicated index collapses those rows to 91,580 distinct candidate surfaces while retaining relation counts, POS-tag sets, affix types, direction sets, and source attribution. Most unique candidates have one relation row (88,721); 2,859 candidate surfaces have two or more relation rows.

The 86,734 new-vocabulary candidate count is a broad discovery pool, not an approved addition list. It includes low-frequency, technical, archaic, inflected-looking, multi-sense, and potentially unsuitable forms until reviewed. Candidate rows preserve source POS tags and affix labels, but these are not proof of learner suitability or correct family grouping. The 4,823 existing vocabulary candidates are useful for connecting words already in Boku to a family, rather than expanding the vocabulary count.

The parser unit-test workflow also passed after the candidate-index change: [CI run #6](https://github.com/Bukoooooo/Boku/actions/runs/49193783179). The extraction workflow run #5 passed all steps and uploaded all three outputs: relation-level CSV, unique-candidate index CSV, and JSON summary.

**Next milestone:** reduce the 86,734-word discovery pool into a ranked, learner-suitable review queue. Linguabase core membership may be used as one weak familiarity signal only, alongside POS transitions, affix type, relation evidence count, and existing Boku vocabulary. It must not be treated as a correctness label or automatic acceptance criterion.


## Linguabase-assisted candidate prioritization (research-only)

A second ranking pass was added in `research/datasets/rank_morphynet_candidates.py`, with tests in `research/datasets/test_rank_morphynet_candidates.py`. The build workflow now downloads the pinned Linguabase vocabulary-core Parquet file and produces a prioritized CSV plus a machine-readable summary. Both the parser and ranking tests passed in [CI run #8](https://github.com/Bukoooooo/Boku/actions/runs/49193952146); the combined extraction and ranking workflow passed in [run #6](https://github.com/Bukoooooo/Boku/actions/runs/49193932952).

Results for 91,580 unique candidate surfaces:

| Priority band | Unique candidates | Meaning |
|---|---:|---|
| Existing Boku family-link review | 4,823 | Already in Boku vocabulary, but not yet in a curated family |
| Linguabase-core discovery | 22,114 | New single-word candidates also found in Linguabase core |
| Outside-core discovery | 64,620 | New single-word candidates not found in Linguabase core |
| Multiword manual review | 23 | Requires separate multiword analysis |

Linguabase core matched 26,940 candidate surfaces (29.42% of the full index). This total includes existing Boku family-link candidates; the 22,114 core-discovery band contains only new-to-Boku candidates.

The prioritization uses four transparent bands, not a predictive score. Existing Boku words that need family links are reviewed first, then new candidates with a Linguabase-core match, then candidates outside the core, with multiword candidates held for manual review. Relation count can order candidates within a band but is not treated as independent evidence.

**Interpretation guardrail:** Linguabase core is a weak discovery/familiarity signal only. It is not a frequency measure, learner-level guarantee, correctness label, or proof of derivation. Its publisher cautions that Linguabase is not end-to-end hand-verified. CC0 1.0 applies to Linguabase; MorphyNet candidate rows remain attributed CC BY-SA 3.0 source-derived data. No candidate was automatically accepted or imported.

The latest ranked artifact is from workflow [#6](https://github.com/Bukoooooo/Boku/actions/runs/49193932952), artifact ID `16709378462`, SHA-256 `f7b436fb867f3fd27e033fa36ea4f28a34bc8e329179c4e196e936f6581c355a`, expiring 2026-12-28. It contains the relation-level queue, unique-candidate index, prioritized candidate CSV, and both JSON summaries.


## Curated-family anchor audit and refined priority bands

A further audit distinguished a relation anchored by one of Boku's 40 curated family groups from a relation anchored only by a word in the general Boku vocabulary. This distinction is essential: being connected to any existing Boku word does not automatically mean the relation extends an established family.

Across the 91,580 unique candidate surfaces:
- 1,751 have at least one curated-family anchor.
- 89,852 have at least one vocabulary-only anchor.
- 23 candidate surfaces have both anchor types, so these counts overlap and should not be added.
- Among the 4,823 candidates already present in Boku vocabulary but not in a curated family, 49 have direct curated-family anchor evidence; 4,774 have vocabulary-only anchor evidence.
- Among the 86,734 new-to-Boku candidate words, 1,702 are directly linked to a curated-family anchor; the remaining candidates require a new-family root/group decision or lower-priority review.

The ranking now uses six evidence-aware bands:

| Priority band | Unique candidates | Review meaning |
|---|---:|---|
| Existing word, curated-family link | 49 | Already in Boku; directly linked to a curated family anchor |
| New word, curated-family extension | 1,702 | New-to-Boku candidate directly linked to a curated family anchor |
| Existing word, vocabulary-only relation | 4,774 | Already in Boku, but its anchor is not in a curated family |
| Linguabase-core discovery | 21,658 | New candidate found in core, without direct curated-family anchor |
| Outside-core discovery | 63,374 | New candidate outside core and without direct curated-family anchor |
| Multiword manual review | 23 | Separate manual handling |

This refined ranking supersedes the earlier broad four-band summary. The earlier 4,823 existing-vocabulary bucket is now split into 49 direct family links and 4,774 vocabulary-only relation cases. The earlier core-discovery bucket is also reduced because 456 candidates that match Linguabase core are now correctly assigned to the higher direct-family-extension band.

The 1,702 new direct family-extension candidates are mostly single-relation evidence (1,667 have one MorphyNet relation row, 30 have two, and 5 have three). Their source POS tags include N, V, J, and R; 571 show a possible source/target POS change in the retained POS sets. These are useful review signals, not proof of validity. The 49 existing-word direct family links include 39 candidates with a possible POS change. Every one of those 49 matched Linguabase core in this snapshot, but this remains only a familiarity signal.

Latest refined artifact: workflow [#10](https://github.com/Bukoooooo/Boku/actions/runs/49194288074), artifact ID `16709576708`, SHA-256 `8b6b2ea115c8ed2ca528b31878032480c3b7fdc1a5b1563a50cf109da3f7763e`, expires 2026-12-28. Unit tests passed in [CI run #13](https://github.com/Bukoooooo/Boku/actions/runs/49194288016). The artifact includes both anchor classifications in the relation-level queue and unique-candidate index, plus the refined priority CSV and summaries.


## Curated family group mapping

Candidate relations anchored by an existing curated family now retain the exact Boku family base identifier. This allows a candidate to be routed to the relevant group rather than merely labeled as connected to some family word. The unique-candidate index includes \`curated_family_bases\`; the relation-level queue includes \`anchor_family_bases\`.

The latest mapping build passed in workflow [#11](https://github.com/Bukoooooo/Boku/actions/runs/49194441047), and the expanded unit tests passed in [CI run #17](https://github.com/Bukoooooo/Boku/actions/runs/49194457987). Across the current snapshot, 1,751 unique candidate-to-family-group memberships map to all 40 existing curated groups.

Largest groups by candidate membership (counts can include both existing vocabulary entries and new-word candidates):

| Existing family base | Candidate memberships |
|---|---:|
| act | 305 |
| science | 95 |
| vary | 70 |
| educate | 66 |
| create | 61 |
| nation | 60 |
| differ | 58 |
| govern | 55 |
| manage | 55 |
| friend | 51 |
| inform | 51 |
| know | 48 |
| move | 48 |
| use | 48 |
| write | 47 |
| apply | 45 |
| separate | 45 |
| train | 45 |
| depend | 43 |
| employ | 32 |

These counts are a review workload map, not an endorsement of every relation. In particular, the large \`act\` cluster should be split by source/target POS, affix, and sense before any family update; the same caution applies to all groups. The source relation must remain directed and the original POS/morpheme fields must remain visible during review.

Latest group-mapped artifact: artifact ID \`16709364608\`, SHA-256 \`47191dfbc6becd1eda0ce4b40be4d9b95b15813831758451418f6778f4637a93\`, expires 2026-12-28. It includes the relation queue, unique index with group IDs, ranked candidates, and summaries. No family group has been modified.


## Inflection-risk screening

The MorphyNet relation queue now includes a conservative morphology review flag. It does not remove rows, relabel the source, or assert that a form is inflectional. It flags common potentially inflectional patterns for explicit review, including:
- noun/verb same-POS `-s` or `-es`;
- verb-to-verb `-ed`;
- verb `-ing` forms that may be participles, gerunds, or lexicalized derivatives;
- adjective-to-adjective `-er` or `-est`.

On the current 95,024 relation review rows:
- 374 were flagged as possible inflection;
- 621 were flagged as possible inflection or gerund;
- 83 were flagged as possible inflection or derivation;
- 93,946 did not match these limited common patterns.

At the unique-word level, 971 candidate surfaces had at least one possible-inflection/ambiguous flag (373 possible inflection, 515 possible inflection/gerund, 83 possible inflection/derivation). These counts overlap with the family and priority categories; they are not additional words to add to the total.

This is deliberately a narrow heuristic, not a comprehensive inflection detector. A row without a flag is not proven derivational. Every candidate still needs POS, sense, and morphology review. The original MorphyNet source POS, target POS, morpheme, affix type, direction, and provenance remain intact.

The flagged queue was generated successfully in [workflow #14](https://github.com/Bukoooooo/Boku/actions/runs/49194726247), with unit tests passing in [CI run #20](https://github.com/Bukoooooo/Boku/actions/runs/49194726161). Artifact ID `16709747255`, SHA-256 `2fb6d5f0ad9ea287b572de9ea336cef5c66c2c43340480ab376594fac20b388d`, expires 2026-12-28.


## Open English WordNet lexical headword attestation

The ranking workflow now checks candidate surfaces against the pinned private-mirror Open English WordNet entry files. This is a lexical headword-presence signal only. It does not verify MorphyNet's derivational relation, POS, sense, or family membership.

On the 91,580 unique candidate surfaces:
- 19,489 (21.28%) match an OEWN headword.
- 2,476 are outside Linguabase core but have an OEWN headword.
- 60,898 have neither a Linguabase-core match nor an OEWN headword match.
- The OEWN match count includes candidates already in Boku and candidates in direct curated-family extension bands; priority-band counts should be interpreted separately.

The new signal is useful because OEWN and MorphyNet have different primary lexical lineages, but it is not independent derivational confirmation. OEWN is derived from Princeton WordNet; CatVar also includes WordNet 1.6-derived material, so WordNet lineage overlaps must still be respected. The exact upstream OEWN release year/version remains unpinned in the source register, even though the private mirror revision used for this run is fixed.

The latest lexical-attestation build passed in [workflow #16](https://github.com/Bukoooooo/Boku/actions/runs/49194918397), and the updated tests passed in [CI run #23](https://github.com/Bukoooooo/Boku/actions/runs/49194905740). Artifact ID `16710365588`, SHA-256 `759329fbb01a9d300ee7a4fe983f88d17b5da35dd1bfbe86f38ba607d899603e`, expires 2026-12-28. It includes the group-specific family review index, morphology flags, Linguabase metadata, and OEWN headword-match indicator. No OEWN raw files are included in the artifact.


## OEWN part-of-speech cross-check

The OEWN JSON schema inspection showed that each headword is grouped by POS buckets (`n`, `v`, `a`, `s`, `r`). The pipeline now preserves the candidate endpoint's own MorphyNet POS separately from the relation's source/target POS sets and compares it with OEWN's available POS buckets.

For 91,580 candidate surfaces, the stricter all-POS comparison now reports:
- 12,763 have an OEWN headword and all candidate POS values are represented.
- 5,935 have a partial POS match: at least one, but not all, candidate POS values are represented.
- 764 have an OEWN headword but no candidate POS match.
- 72,099 have no OEWN headword match, which does not mean the word is invalid.
- 19 have an OEWN headword but the MorphyNet candidate POS cannot be compared with the available OEWN POS mapping.

The earlier 18,698 figure counted any POS intersection. It is superseded by the stricter full/partial distinction above.

The mismatch sample includes cases such as participial adjectives where MorphyNet's source POS and OEWN's headword POS may differ, so POS disagreement is a review signal rather than proof of error. The relation direction and candidate endpoint POS are now preserved separately to avoid comparing the wrong side of an edge.

The updated POS-aware build passed in [workflow #21](https://github.com/Bukoooooo/Boku/actions/runs/49195315170), with tests passing in [CI run #29](https://github.com/Bukoooooo/Boku/actions/runs/49195315176). Artifact ID `16710515310`, SHA-256 `48452def5d52029686dbf72693e0b67553fb085849395f95e3c150398c81297d`, expires 2026-12-28.


## OEWN derivational-link cross-check

The OEWN entry JSON contains sense-level \`derivation\` links. These were parsed into 36,405 unique directed lemma pairs and compared against the 95,024 MorphyNet relation-review rows.

- 7,804 relation rows match an OEWN derivation pair in the same direction.
- 7,158 unique candidate words have at least one such matching relation.
- No reverse-direction-only matches occurred in this snapshot.
- 99 unique candidates have an OEWN derivation match specifically on a relation anchored by one of Boku's curated family words: 13 existing Boku words and 86 new-word candidates.
- Those 99 direct curated-family corroborated candidates map to 33 of the 40 existing family groups.

Most direct curated-family corroboration is concentrated in these groups:

| Family base | Candidates with direct OEWN derivation match |
|---|---:|
| act | 8 |
| accept | 7 |
| know | 5 |
| move | 5 |
| use | 5 |
| apply | 4 |
| depend | 4 |
| rely | 4 |
| comfort | 3 |
| create | 3 |
| educate | 3 |
| help | 3 |
| hope | 3 |
| inform | 3 |
| manage | 3 |
| possible | 3 |
| predict | 3 |
| responsible | 3 |
| vary | 3 |
| wonder | 3 |

**Important correction to interpretation:** the earlier broad candidate-level count of 113 in the two curated-family priority bands included some words whose OEWN-matching relation was actually anchored only to a vocabulary-only word. The new fields \`oewn_derivation_curated_family_match\` and \`oewn_derivation_matched_family_bases\` now identify matches tied to the actual curated-family edge. The reliable direct curated-family corroboration count is 99, not 113.

Of the 7,804 matched relation rows, 7,474 had no common inflection-pattern flag, 311 were flagged as possible inflection/gerund, 15 as possible inflection/derivation, and 4 as possible inflection. Therefore, even an OEWN derivation match does not waive the inflection review gate. OEWN links are useful independent relation evidence, not an automatic acceptance rule.

The anchor-specific cross-check passed in [workflow #26](https://github.com/Bukoooooo/Boku/actions/runs/49195765052), with unit tests passing in [CI run #35](https://github.com/Bukoooooo/Boku/actions/runs/49195765074). Artifact ID \`16710307606\`, SHA-256 \`2dfb9c83e01cbcce1109e3fc86722a6ed8eb7666c8bc6cba47a993ffac8ada96\`, expires 2026-12-28.


## Human family-review decision workflow

A separate decision process is now available:
- \`research/datasets/prepare_family_review_template.py\` generates a review worksheet.
- \`research/datasets/family_review_decision_schema.json\` defines the decision row shape.
- \`research/datasets/validate_family_review_decisions.py\` validates completed decisions.
- \`research/datasets/test_prepare_family_review_template.py\` and \`research/datasets/test_validate_family_review_decisions.py\` cover the workflow.
- \`research/datasets/FAMILY_REVIEW_DECISION_PROCESS_2026-12-14.md\` documents the review rules.

The latest build generated a **1,751-row decision template spanning all 40 curated family groups**. Each row represents a candidate/family membership. Review decisions are blank; the template includes relation evidence, candidate POS, inflection flags, Linguabase familiarity metadata, OEWN headword/POS/derivation signals, and source attribution.

Supported decisions are: accept derivational, reject inflection, reject non-derivational, reject lexical, ambiguous, and defer. Acceptance requires explicit evidence and the exact family base. Potential inflection requires a documented override; OEWN POS mismatch requires an explanation. Multiword candidates cannot be accepted into the current single-word groups. Every completed decision requires a reviewer identifier and ISO 8601 timestamp.

The validator checks the exact candidate/family pair against the current group index, not merely whether the family name exists. It does not produce a production patch or change any vocabulary/family files. CI passed in [run #46](https://github.com/Bukoooooo/Boku/actions/runs/49196281242); the build/template artifact was produced by [workflow #29](https://github.com/Bukoooooo/Boku/actions/runs/49196108695), artifact ID \`16709389727\`, SHA-256 \`0ac046d642bff9931e0d7f805c8604e0f2d9fbf06ded3c1c2616a0abcb9b930d\`, expiring 2026-12-28.

This completes the research-side pipeline from source extraction through a validated human-review process. Human lexical decisions and any later approved family patch remain future work. No automatic import is enabled.


## Strict curated-family review shortlist

The broad 1,751-row family worksheet is retained, but a smaller, stricter worksheet is now generated for the highest-priority human review. A row is included only when:
1. the actual candidate-to-family relation has a direct OEWN derivation-pair match;
2. the candidate's MorphyNet endpoint POS matches an OEWN POS bucket;
3. the candidate has no common inflection-pattern flag;
4. the matched OEWN relation is anchored to the exact family base shown on that row.

The stricter all-POS shortlist now contains **76 candidate/family rows across 33 family groups**: 69 new-to-Boku candidates and 7 existing Boku vocabulary words. The earlier 97-row count used the more permissive any-POS-intersection rule and is superseded. The 21 partial-POS candidates remain in the full review worksheet but are excluded from this strict shortlist. This is a review shortlist, not an approved import list; OEWN/MorphyNet relations and learner suitability still require human judgment.

The full worksheet remains 1,751 rows across 40 groups. The strict shortlist is generated by the same decision-template tool with \`--oewn-confirmed-only\`. The enriched shortlist is ordered by Linguabase publisher familiarity rank (lower rank first), then family base and candidate word; this is only a weak prioritization signal, not a frequency or CEFR measure. The latest build passed in [workflow #45](https://github.com/Bukoooooo/Boku/actions/runs/49198977611), and tests passed in [CI run #73](https://github.com/Bukoooooo/Boku/actions/runs/49198963386). Artifact ID \`16712005983\`, SHA-256 \`b5aea14093dc674ada30db62aa9f7ef359011f62942e66c9fef1d26f8b3a0bf9\`, expires 2026-12-28. All 76 shortlist rows have exact MorphyNet relation evidence and both candidate and matched-anchor OEWN definitions.


## OEWN POS partial-match correction — 2026-12-14

A stricter audit of the prioritization logic found that a candidate with multiple MorphyNet POS analyses could be labeled as a full OEWN POS match when only one of its candidate POS values appeared in OEWN. That was too permissive for the strict corroboration shortlist.

The ranking now distinguishes:
- `match`: every candidate POS value is represented in OEWN;
- `partial_match`: at least one, but not all, candidate POS values are represented;
- `mismatch`: none of the candidate POS values are represented;
- `no_oewn_headword` and `not_comparable`: retained as separate states.

The strict OEWN-confirmed shortlist already requires the exact `match` state, so partial matches are now excluded rather than promoted. They remain visible in the full human-review worksheet and are not automatically rejected.

A regression test covers a candidate with two MorphyNet POS values and only one matching OEWN POS. A second test verifies that such a partial match cannot enter the strict shortlist. The full candidate queue build passed in [workflow #34](https://github.com/Bukoooooo/Boku/actions/runs/49197308772), producing artifact ID `16711410711` (SHA-256 `5b7f3aa9580d3dfc5439466a86796540a8c84bbb9d9c8de0e2c07c70e78a55e5`, expires 2026-12-28). The complete regression suite passed in [test run #58](https://github.com/Bukoooooo/Boku/actions/runs/49197393660).

This corrects a ranking/shortlist evidence threshold only. It does not establish that any candidate is a valid derivation, and it does not change the source relation data or production vocabulary/family files.


## OEWN sense-definition context for the strict shortlist

The build now downloads the pinned mirror's OEWN synset files and attaches sense glosses to the 76 strict candidate/family rows. Every row has at least one candidate definition and at least one matched-anchor definition in this snapshot. The worksheet includes:
- up to three candidate definitions filtered to the candidate's OEWN POS values;
- the exact OEWN-corroborated family anchor word(s), with up to two definitions per anchor;
- up to two definitions for the family base;
- OEWN source and licensing attribution.

These glosses help reviewers compare senses, but they do not prove the MorphyNet relation is derivational. The generated artifact contains the enriched 76-row worksheet and aggregate coverage summary, not the raw OEWN files. OEWN definitions are CC BY 4.0 with underlying Princeton WordNet terms; preserve attribution if adapting or redistributing this context.


## Etymology-DB official snapshot acquisition and cross-source audit

The official Etymology-DB release was successfully acquired from the publisher's pinned GitHub release asset:
- Release: [2023-12](https://github.com/droher/etymology-db/releases/tag/2023-12)
- Upstream commit: `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`
- Snapshot date: 2023-12-05
- Data license: CC BY-SA 3.0
- Asset: `etymology.csv.gz`, 143,436,769 bytes
- SHA-256: `e36eba331b73075fd74c8281b96eb3b31bebc510dad091ddeb815453a49d594d`
- The pinned `wiktionary_codes.csv` was downloaded from the same commit. The source data stores language names (for example, `English`), not the ISO codes in that map; the audit explicitly recognizes both code and mapped language-name forms.

### Snapshot inventory and Boku overlap

- Total relation rows: **4,222,599**
- Malformed rows: **0**
- Relation types present in the actual export: **30** (the README describes 31; the observed export count is retained as the measured result)
- Unique language values in the term column: **2,212**
- English term rows: **926,694**
- Unique English term surfaces: **360,838**
- English term surfaces overlapping Boku vocabulary or curated family words: **9,691**
- English-to-English relation rows: **615,503**
- English cross-language relation rows: **311,123**
- English rows with a Boku vocabulary/family endpoint: **216,036**
- English rows with a curated-family endpoint: **2,770**

The review-only crosswalk contains **221,558 candidate relation rows** and **161,604 unique candidate term surfaces**. These are not 161,604 verified additions. The rows are split by what the upstream relation actually describes:

| Relation category | Candidate rows | Unique candidate surfaces |
|---|---:|---:|
| Lexeme derivation relation | 86,115 | 84,843 |
| Affix-component relation | 67,103 | 62,079 |
| Word formation | 46,156 | 28,105 |
| Historical or semantic etymology | 22,107 | 14,854 |
| `derived_from`, ambiguous | 77 | 77 |

The lexeme-derivation category has 1,665 family-candidate memberships across 40 existing Boku family bases. Word-formation relations have 362 memberships across 33 bases. Affix-component relations have 311 memberships across 40 bases. These are review memberships, not approvals. Etymology-DB does not supply the POS and sense evidence needed to accept these rows into Boku's derivational families.

Affix-component relations such as `has_prefix`, `has_suffix`, `has_confix`, and `has_affix` often connect a word to a bound morpheme rather than to a lexical base. They are deliberately kept out of the direct lexical-pair comparison. `has_prefix_with_root`, `has_suffix_with_root`, and `back-formation_from` are handled as lexeme-level derivation relations. Compounds, blends, clippings, abbreviations, and initialisms remain a separate word-formation category. Borrowing, inheritance, cognates, and other historical/semantic relations are never silently converted into word-family edges.

### Etymology-DB versus MorphyNet pair comparison

The comparison uses normalized **undirected lexical pairs**. It deliberately ignores relation direction for pair matching and does not assert that source/target semantics are identical. The sources share Wiktionary lineage, so overlap measures redundancy and coverage, not independent corroboration or derivational correctness.

- MorphyNet unique undirected pairs: **222,603**
- Etymology-DB lexeme-derivation pairs: **211,663**
  - Shared with MorphyNet: **195,244** (92.24% of Etymology-DB pairs)
  - Etymology-DB-only: **16,419**
  - MorphyNet-only: **27,359**
- Etymology-DB word-formation pairs: **63,966**
  - Shared with MorphyNet: **1,091** (1.71%)
- Etymology-DB ambiguous `derived_from` pairs: **129**
  - Shared with MorphyNet: **0**
- All comparable Etymology-DB lexical pairs: **275,573**
  - Shared with MorphyNet: **196,194** (71.19%)
- Distinct affix-component edges: **280,558**, not comparable as lexical base/derivative pairs.

The high lexeme-derivation overlap confirms substantial redundancy between the two Wiktionary-derived sources. It must not be counted as two independent votes. The 16,419 Etymology-DB-only pairs and 27,359 MorphyNet-only pairs are discovery/reconciliation targets, not evidence that either source is correct. The 63,966 word-formation pairs must remain separate from ordinary derivational family links.

The acquisition and comparison passed in [workflow #27](https://github.com/Bukoooooo/Boku/actions/runs/49203942683). The attributed review artifact is ID `16713477323`, SHA-256 `d7edb8294cc0e433073fbf24f1939f6ae541a74d85df03c6ec20813c37b6c1bc`, expiring 2026-12-28. It contains the metadata-only audit, candidate review queue, pinned language map, source checksum, and pair-comparison summary. The raw 143 MB source file is not committed or uploaded.

No automatic import is enabled. No production vocabulary, family data, website, or `main` changes were made.


## Family-scoped relation evidence correction

The review index is now built directly from the relation-level queue, grouped by the exact \`(family_base, candidate_word)\` pair. This replaces the earlier expansion of a candidate-level aggregate, which could mix POS, morpheme, or morphology signals from a different family group when the same candidate connected to multiple bases.

Each family-specific row now preserves:
- exact MorphyNet source and target words and POS values;
- candidate endpoint POS values scoped to that family;
- known anchor words and the exact morphemes/affix types;
- relation direction and a JSON list of the underlying relation edges;
- family-scoped inflection flags and OEWN POS status;
- OEWN derivation matches and matched anchor words for that exact family.

The latest group index still has 1,751 candidate/family memberships across 40 groups. It identifies 99 direct OEWN derivation matches, and the strict family-specific intersection of direct match + complete POS match + no common inflection-pattern flag remains 76 rows. The count is unchanged, but the evidence attached to each row is now correctly scoped to its family.


## Boku-anchored Etymology-DB / MorphyNet reconciliation — 2026-12-14

A second review-only pass now compares each source's candidate/anchor pairs specifically around Boku vocabulary and the 40 curated family bases. It generates two attributed CSV crosschecks: Etymology-DB lexeme-derivation candidates with MorphyNet status, and MorphyNet candidates with Etymology-DB status.

| Measure | Etymology-DB | MorphyNet |
|---|---:|---:|
| Candidate relation rows | 86,115 | 95,024 |
| Unique undirected candidate/anchor pairs | 83,845 | 90,374 |
| Unique candidate word surfaces | 84,843 | 91,580 |
| Curated family-candidate memberships | 1,665 | 1,751 |

Across the two Boku-anchored queues:
- **79,316 distinct candidate/anchor pairs are shared.**
- **4,529 distinct Etymology-DB pairs are not present in MorphyNet.**
- **11,058 distinct MorphyNet pairs are not present in Etymology-DB.**

The row-level counts are higher because multiple source relation records can map to the same normalized candidate/anchor pair:
- Etymology-DB: 81,506 shared relation rows and 4,609 Etymology-DB-only rows.
- MorphyNet: 82,086 shared relation rows and 12,938 MorphyNet-only rows.

The MorphyNet Boku-anchored queue contains 88,421 new-vocabulary candidate rows, 6,580 already-in-vocabulary/family review rows, and 23 multiword manual-review rows. Its morphology flags include 374 possible-inflection rows, 83 possible-inflection-or-derivation rows, and 621 possible-inflection-or-gerund rows. These flags are conservative review signals, not automatic decisions.

All pair matching is undirected after normalization. It does not prove matching relation direction, POS, sense, spelling suitability, or synchronic derivational status. Both sources share Wiktionary lineage, so source overlap is not independent confirmation. Etymology-DB-only and MorphyNet-only pairs are prioritized research leads, not accepted family members.

The full reconciliation passed in [workflow #35](https://github.com/Bukoooooo/Boku/actions/runs/49204711722). Artifact ID `16713858103`, SHA-256 `6abaaf50807be02ef134e2b08b564fed5ecb763d7383294458514fa2497d1586`, contains both crosscheck CSVs, the full Etymology-DB candidate queue, aggregate summaries, and source checksum. The raw source data remains excluded.

No automatic import is enabled. Production vocabulary, family files, the live website, and `main` remain unchanged.


## Source-only candidate priority queues — 2026-12-14

The Boku-anchored crosschecks now produce deduplicated priority files with one row per undirected normalized candidate/anchor pair. The original source directions, relation types, POS/morpheme fields where available, anchor-family links, source identifiers, licenses, and citations are aggregated into each row.

### Etymology-DB-only queue

- 4,529 unique source-only candidate/anchor pairs from 4,609 relation rows.
- 70 single-token pairs anchored to curated Boku families.
- 4,423 single-token pairs anchored only to Boku vocabulary.
- 1 curated-family bound-form pair and 12 vocabulary-only bound-form pairs, explicitly demoted to manual review.
- 23 multiword pairs, explicitly marked for manual review.
- Etymology-DB does not supply the POS evidence needed for an inflection screen, so no inflection-free claim is made for this queue.

### MorphyNet-only queue

- 11,058 unique source-only candidate/anchor pairs from 12,938 relation rows.
- 162 curated-family pairs with no common inflection-pattern flag.
- 6 curated-family pairs with morphology review flags.
- 10,376 vocabulary-only pairs with no common inflection-pattern flag.
- 506 vocabulary-only pairs with morphology review flags.
- 8 multiword pairs, explicitly marked for manual review.

A missing common inflection-pattern flag is not proof of derivation. POS and morpheme information are preserved for review, and all flagged rows remain visible. The priority bands are triage order only, not automatic accept/reject decisions.

The bound-form correction was prompted by an Etymology-DB-only `-preneur` candidate linked to `entrepreneur`. Because `-preneur` is a bound form rather than a standalone lexical word, the priority generator now places it in a manual bound-form review band instead of treating it as a top single-word family extension.

The complete priority build and tests passed in [workflow #38](https://github.com/Bukoooooo/Boku/actions/runs/49205432044). Artifact ID `16714691188`, SHA-256 `e86f5fed312f62cd09498b816f2cda00c531446e3d4a716ace7c484fae1cf094`, contains the Etymology-DB audit, both Boku-anchored crosschecks, both deduplicated source-only priority queues, and their summaries. No automatic import or production change was made.


## Compact curated-family human-review shortlist — 2026-12-14

The current decision template contains **233 single-token source-only pairs linked to existing curated Boku families**:
- 65 Etymology-DB-only pairs.
- 168 MorphyNet-only pairs.
- Bound forms, whitespace-separated multiword candidates, hyphenated compounds, and vocabulary-only anchors are excluded from this compact shortlist; they remain in the full priority queues.

The template leaves every decision blank. The allowed decisions are `accept_derivational`, `reject_inflection`, `reject_non_derivational`, `reject_lexical`, `ambiguous`, and `defer`. A validator checks that each source/pair belongs to the current shortlist, that an accepted family base is one of the pair's existing curated family bases, and that acceptance includes evidence, reviewer identity, timestamp, and any required inflection override. A validated decision is still only a proposal and never edits production files.

The generator, validator, and regression tests passed in [workflow #64](https://github.com/Bukoooooo/Boku/actions/runs/49208448174). The current review artifact is ID `16716070696`, SHA-256 `00181a0c8bee4a845a49064fb6f866f36f5ff10b6f889ef91b6f41b56cb3eed5`. The template is included as `source-only-family-review-template.csv`.

No candidate has been accepted. No automatic import, production vocabulary/family change, website change, or `main` modification occurred.

## OEWN cross-check and evidence-ranked review order — 2026-12-14

The 233-row curated-family shortlist was cross-checked against the pinned Open English WordNet entry and synset shards. Headword attestation, POS comparison, direct candidate/anchor derivation pairs, and direct candidate/curated-family-base pairs are reported separately.

Aggregate evidence:
- OEWN headword attestation: **90 / 233** rows.
- Direct OEWN derivation pair match: **32 / 233** rows.
- Direct OEWN derivation link to a curated family base: **21 / 233** rows.
- POS statuses: **57 match**, **25 partial match**, **5 mismatch**, **3 not comparable**, and **143 no OEWN headword**.

Source-specific results:
- Etymology-DB: 3 headword attestations, all with POS not comparable because Etymology-DB does not supply candidate POS; 62 rows have no OEWN headword. No direct OEWN derivation pair or curated-family-base relation was found in this source-only subset.
- MorphyNet: 87 headword attestations, 57 full POS matches, 25 partial matches, 5 POS mismatches, and 81 candidates without an OEWN headword. It has 32 direct derivation-pair matches and 21 direct curated-family-base matches.

The 233 rows are ordered into evidence bands:
| Evidence band | Rows |
|---|---:|
| Direct OEWN relation to curated family base + full POS match | 10 |
| Direct OEWN candidate/anchor pair + full POS match | 11 |
| Family-base relation + partial POS match | 9 |
| Candidate/anchor relation + partial POS match | 2 |
| Headword + full POS, no direct pair | 36 |
| Headword + partial POS, no direct pair | 14 |
| Relation evidence with POS mismatch/unavailable | 2 |
| Headword with POS mismatch | 3 |
| Headword attested, POS unavailable | 3 |
| No OEWN headword or relation evidence | 143 |

The first two bands contain **21 strongest relation-plus-POS review leads**. They are not automatic approvals. Even a direct OEWN relation can connect different senses or historical/lexical uses; each candidate still requires manual spelling, sense, direction, lexicalization, and learner-suitability review. A headword match alone only attests lexical presence.

The initial sense-evidence packet joined the pinned entry shards to 45 companion POS-specific synset shards and covered 233 rows before the hyphenated-compound safeguard reduced the compact review set to 221. The latest 221-row packet has candidate-side definitions for 86 rows, definitions on at least one candidate/anchor/family-base sense for all 221 rows, and 3,183 definition-bearing sense records; no examples were present in the selected records. A later exact archive comparison resolved the source-version uncertainty: all 73/73 JSON files in the pinned private mirror match the official OEWN 2025-edition archive byte-for-byte. The 2026 edition is a separate migration candidate and is not the pinned mirror version.

The evidence-ranked queue, sense packet, and tests passed in [workflow #64](https://github.com/Bukoooooo/Boku/actions/runs/49208448174). Artifact ID `16716070696`, SHA-256 `00181a0c8bee4a845a49064fb6f866f36f5ff10b6f889ef91b6f41b56cb3eed5`, contains the ranked 233-row CSV, sense evidence packet, OEWN cross-check, review template, source-only priority queues, and underlying audit metadata. The raw Etymology-DB and OEWN source payloads are not included.

No human decisions have been entered. No automatic import or production change has occurred.


## OEWN exact release identity and Boku-scoped 2026 impact (2026-12-14)

The pinned private OEWN mirror is now verified as the exact official 2025-edition JSON archive: 73/73 file hashes match, with 128,009 entry keys and 107,519 synset keys identical. The exact release pin is recorded in `source_license_register.json`; OEWN remains research-only and `review_required`.

The official 2026 edition is a migration candidate, not a drop-in replacement. Its layout has 81 JSON files versus 73 in the 2025 mirror; 72 basenames match but zero file hashes do. Global comparisons find 3,129 changed shared entry payloads and 4,672 changed shared synset payloads, alongside entry/synset additions and removals. The nine new adverb shards replace the former single `adv.all.json` shard.

A Boku-scoped comparison of the 10,927-word vocabulary finds:
- 10,204 terms with OEWN entries in both releases and 723 with none in either.
- No entry-key coverage gains or losses for Boku terms.
- 250 Boku terms with changed entry payloads (251 changed shared entry records).
- 32 Boku terms with changed linked-synset sets.
- 1,158 Boku terms linked to at least one changed synset payload.
- Among shared synsets linked from Boku terms, 1,052 payloads differ; 13 linked synsets are 2026-only and 16 are 2025-only.

These figures are aggregate-only. They do not identify affected words or synsets and do not classify changed fields. The 2025 release remains the verified baseline. A future 2026 upgrade requires Boku-scoped field-level and graph-impact review, plus schema and notice migration. No automatic data changes or production approval follow from this audit.


The field-path follow-up (successful run [49231403880](https://github.com/Bukoooooo/Boku/actions/runs/49231403880)) shows that 947 of the 1,052 changed shared synset records linked from Boku terms have a changed `wikidata` field. Other overlapping changed-path counts include `example` 44, `members` 27, `definition` 19, `hypernym` 19, `similar` 16, `also` 8, `ili` 6, and `entails` 1. Changed entry paths include noun sense 175, verb sense 65, adjective sense 38, adverb sense 9, plus five whole POS-bucket changes. These are structural-path counts, not unique record totals or evaluations of the new values. Prioritize definition/example/membership/relation paths for human review; the dominant `wikidata` changes need identifier/provenance treatment. The exact field-path report is in `docs/OEWN_2026_RELEASE_UPGRADE_EVALUATION_2026-12-14.md`.


A hash-only Boku-scoped OEWN migration review queue is now generated by the comparison workflow [49231867561](https://github.com/Bukoooooo/Boku/actions/runs/49231867561), artifact `16725766471`: 251 entry-record rows, 1,081 linked-synset-record rows and 32 synset-link-set rows. It contains only locator/record hashes, structural field paths, release pins and `needs_review` statuses. No raw lexical forms, synset IDs or source payloads are emitted. This is a human-review handoff, not an accepted migration patch.

## MorphyNet family queue publication boundary (2026-12-14)

A previous public workflow run uploaded raw lexical review CSVs before the CogNet distribution gate was fully reflected in the artifact policy. The legacy artifact is [run 49262401368, artifact 16739560191](https://github.com/Bukoooooo/Boku/actions/runs/49262401368/artifacts/16739560191); GitHub reports expiry on 2026-12-28. It remains accessible until manual deletion or expiry. The connected GitHub actions available in this session cannot delete existing artifacts.

The workflow is now corrected:
- Full raw MorphyNet review materials are stored only in the private Hugging Face repository: [private review ZIP](https://huggingface.co/datasets/Gwizdo/Boku-Datasets/blob/research-morphynet-family-review-2026-12-14/review-queues/morphynet-family-review-queue-2026-12-14.zip).
- Private commit: [9748cbc036b6ad03add8cb6641d3cc685407a7b5](https://huggingface.co/datasets/Gwizdo/Boku-Datasets/commit/9748cbc036b6ad03add8cb6641d3cc685407a7b5); SHA-256: `34c493a492e2b004e0cfb1e21cf4cf9dfa9d6af8363e3e234f317b53cc957d59`.
- Public GitHub artifact is aggregate-only: [run 49263052906, artifact 16738482304](https://github.com/Bukoooooo/Boku/actions/runs/49263052906/artifacts/16738482304).
- The workflow tests ensure the public artifact excludes raw CSVs and that raw review materials are sent to the private repository.

## Private mirror inventory and Boku coverage refresh (2026-12-14)

The latest metadata-only audit inspected the pinned private Hugging Face snapshot `7251b0194967b607fb8126efce2d09b7c068e7ca`:

- 8 collections and 190 files inventoried.
- 6,042,845,469 known bytes across the mirror.
- 133 data files inspected and 21 documentation/licence files inspected.
- No inspection errors.
- 13 dataset word sets compared against 10,927 Boku vocabulary words and 254 unique curated-family words.

| Dataset word set | Unique words | Boku overlap | Boku coverage | Curated-family overlap |
|---|---:|---:|---:|---:|
| CatVar | 74,097 | 10,514 | 96.22% | 233 |
| CatVar prep/verb | 261 | 137 | 1.25% | 0 |
| Fixie | 8,740 | 2,844 | 26.03% | 134 |
| Linguabase family | 1,414,313 | 10,927 | 100.00% | 254 |
| Linguabase vocabulary core | 395,225 | 10,829 | 99.10% | 244 |
| Linguabase vocabulary full | 1,927,707 | 10,927 | 100.00% | 254 |
| MorphoSeg current | 360,498 | 8,733 | 79.92% | 217 |
| MorphoSeg historical `val` | 28,388 | 426 | 3.90% | 12 |
| MorphyNet | 258,466 | 10,342 | 94.65% | 244 |
| Open English WordNet | 127,311 | 10,204 | 93.38% | 236 |
| UniMorph derivation | 258,466 | 10,342 | 94.65% | 244 |
| UniMorph inflection | 578,293 | 9,986 | 91.39% | 209 |
| UniMorph segmentation | 575,485 | 9,984 | 91.37% | 209 |

Key interpretation:
- MorphyNet and UniMorph derivation exports have identical unique word sets in this snapshot, and the relation audit shows 222,638 shared directed pairs plus one MorphyNet-only pair. They are not independent evidence.
- Linguabase family and full vocabulary cover all current Boku vocabulary and all 254 curated family words, but that is lexical coverage only; Linguabase family links include broad etymological relatives and are not derivational proof.
- Fixie covers 134 of 254 curated-family words; it is a segmentation resource, not independent derivational evidence.
- MorphoSeg's historical `val` split remains a separate, non-clean holdout and must not be mixed with the canonical train/validation/test splits.
- Etymology-DB is intentionally absent from this private-mirror coverage table because the mirror contains only `wiktionary_codes.csv`; its official 2023-12 relation export was acquired and audited separately.

Audit outputs:
- Workflow: [49261598887](https://github.com/Bukoooooo/Boku/actions/runs/49261598887)
- Aggregate-only artifact: [16739412657](https://github.com/Bukoooooo/Boku/actions/runs/49261598887/artifacts/16739412657)
- Artifact SHA-256: `d0721f04d14e2c1c7fc3dbbc3e65dda57aeb7e57c7332091c2e91dccdf2675a5`

These counts describe source coverage and overlap, not safe additions. No source-derived word or family relationship is approved by this audit.
