# Dataset candidate-form and relation-pair reconciliation results

Date: 2026-12-13  
Research branch: `research/dataset-integration-2026-12-12`  
Historical endpoint/pair comparison checkpoint: `49061565381` (success; artifact inspected); superseded for current endpoint metrics by post-CatVar-correction integrated run `49105409561`
Earlier comparison baseline: `49049537793`  
General dataset revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Etymology-DB commit: `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`

## Normalization checkpoints

| Pipeline | Run | Result |
|---|---:|---|
| General private datasets | `49049343711` | Success; 771,594 candidate assertions; 10,993 Boku target words; aggregate-only output |
| Etymology-DB | `49049347396` | Success; 330,467 schema-valid assertions; 0 schema failures; 9,319 review items |
| Integrated candidate-form and relation-pair comparison | `49049537793` | Success; both normalizers and both aggregate comparators passed |

Etymology-DB contributes 155,998 unique non-target English endpoint forms: 151,310 single-token and 4,688 multiword forms. The general pipeline contributes 144,163 unique non-target forms across derivation, inflection and broad-family candidate kinds.

## Candidate endpoint-form overlap

| Scope | General | Etymology-DB | Overlap | Union | General only | Etymology only |
|---|---:|---:|---:|---:|---:|---:|
| All non-target English forms | 144,163 | 155,998 | 89,172 | 210,989 | 54,991 | 66,826 |
| Single-token forms | 129,544 | 151,310 | 88,591 | 192,263 | 40,953 | 62,719 |
| Multiword forms | 14,619 | 4,688 | 581 | 18,726 | 14,038 | 4,107 |

Etymology-DB overlap by general source and assertion kind:

| General source | General forms | Shared with Etymology-DB |
|---|---:|---:|
| CatVar family candidates | 8,030 | 4,385 |
| Linguabase family candidates | 71,493 | 21,393 |
| MorphyNet derivations | 85,977 | 82,102 |
| UniMorph derivations | 85,977 | 82,102 |
| UniMorph inflections | 11,220 | 745 |

MorphyNet and UniMorph derivation endpoint-form sets are identical in this snapshot and share the same derivational lineage. Their coverage must not be added or counted as independent corroboration. Form overlap only indicates a shared normalized endpoint form; it does not establish that the relation, direction, part of speech, sense, or meaning matches.

## Relation-pair overlap

The Etymology-DB English-to-English pair set contains:

- 204,796 unique typed candidate relation pairs.
- 204,186 unique ordered endpoint pairs.
- 203,429 unique unordered endpoint pairs.
- 8,279 unique typed pairs and 8,270 ordered / 8,252 unordered endpoint pairs from conflict or insufficient-evidence assertions, kept separate as review-only.

Typed-pair overlap with Etymology-DB is zero for every general source under the strict identity rule. This rule requires the endpoint forms and languages, relation label, direction, POS, and available sense identifiers to match. The zero result means the sources do not encode an identical typed assertion under this strict contract. It does not mean the underlying words are unrelated.

| General source | Typed pairs | Ordered endpoint pairs | Etymology ordered overlap | Etymology unordered overlap | Review-only unordered overlap |
|---|---:|---:|---:|---:|---:|
| CatVar | 12,931 | 11,943 | 367 | 4,922 | 42 |
| Linguabase | 148,593 | 148,593 | 2,278 | 22,614 | 754 |
| MorphyNet | 91,690 | 90,575 | 66 | 80,225 | 4,575 |
| Open English WordNet | 234,027 | 222,068 | 3,141 | 4,111 | 55 |
| UniMorph | 121,841 | 111,686 | 121 | 80,797 | 4,603 |

Unordered overlap deliberately ignores direction and is a broad manual-review lead. The large MorphyNet/UniMorph-to-Etymology unordered overlaps must not be interpreted as confirmation of modern derivation: Etymology-DB includes historical, borrowing, cognate, compound and other etymological relation types. The ordered overlap is much smaller, and relation labels are not equivalent by default. Review-only overlaps are excluded from the primary candidate overlap counts.

## General-source overlap and lineage

The largest ordered endpoint-pair overlap is MorphyNet versus UniMorph: 90,574 pairs. The two sources share lineage group `morphynet-unimorph-english-derivations`, so this is not independent corroboration. Their unordered overlap is 90,570.

Other notable unordered endpoint-pair overlaps include:

- Linguabase and UniMorph: 27,536.
- Linguabase and MorphyNet: 19,238.
- CatVar and UniMorph: 7,837.
- CatVar and MorphyNet: 6,594.
- CatVar and Linguabase: 9,376 ordered and unordered pairs.

These overlaps are candidate pairings only. Linguabase family edges are broad and untyped; CatVar's variable relations are not automatically derivations; and Open English WordNet edges are sense-linked semantic relations rather than morphology. Relation labels, source definitions, direction and licensing must be reviewed before any graph edge can be accepted.

## Interpretation and release status

1. Candidate-form overlap is not an approved headword count. The 89,172 shared forms still need lexical validation, POS/sense checks, duplicate resolution and editorial review.
2. Strict typed-pair overlap is zero because the sources use different relation taxonomies and metadata. Do not infer semantic equivalence from endpoint overlap.
3. Ordered endpoint overlap preserves source direction. Unordered overlap ignores direction and is useful only to find possible reverse-oriented matches for manual review.
4. Etymology-DB's conflict and insufficient-evidence assertions remain separate from candidate evidence.
5. MorphyNet, UniMorph English derivations and Fixie share lineage; they must not be scored as independent evidence.
6. Broad Linguabase family candidates, CatVar relations, WordNet semantic relations and Etymology-DB historical relations remain distinct types.
7. The integrated workflow kept form and pair hash arrays local to the runner. The published artifact contains only aggregate counts and overlap metrics. Hashes are stable, potentially guessable identifiers, not anonymization.
8. No graph edge was approved, merged into production, or imported into Boku. The deterministic graph builder is tested on synthetic fixtures only and requires explicit local lexical-output permission.

## Remaining gates

- Human review of the locator/hash-only queues, including 9,319 Etymology-DB endpoint issues, 2,758 general normalization issues, 4,606 relation-audit items, 1,786 segmentation/role items, and the Linguabase semantic, duplicate and clue queues.
- Resolve duplicated Linguabase headword and sense keys without arbitrary row selection.
- Apply an explicit audience/content policy before any clue or grouping resource is exposed.
- Legal review of CC BY-SA 3.0 and OSL 1.1 obligations and completion of missing third-party notices.
- Verify MorphoSeg extra-file provenance; the unverified extra validation split remains excluded.
- Only after those gates: run the local candidate graph builder under controlled review and decide which, if any, edges may be packaged for production.

All work described here remains on the research branch. No merge, rebase, main-branch write, or production dictionary change was performed.


## Scope note on Linguabase semantic tables

The pairwise matrix above uses the general normalizer's morphology/family/WordNet assertions and the separate Etymology-DB assertions. It does not include the separately normalized Linguabase antonym, ranked-association or sense-association tables. Those semantic relations are now included in the streaming aggregate candidate graph audit, which reports strict cross-source exact-edge overlaps across all included sources. Its output is published separately as `candidate-graph-aggregate.json` in the integrated workflow artifact. The two reports therefore answer different questions and their counts must not be added.


The candidate endpoint-form union and overlap figures in this report also exclude Linguabase's separately normalized semantic tables. They include Linguabase family candidates from the general normalizer, but not the 3,068,491 semantic relation assertions described in the review triage report. Those semantic relation endpoints enter the integrated candidate graph audit, not this endpoint-form hash comparison. Do not interpret the 210,989 union as a count across every semantic resource in all eight datasets.


## Integrated graph aggregation follow-up

The later full integrated run `49058667667` also built the graph aggregate from 4,040,248 graph-eligible assertions, producing 3,982,766 unique exact edges. It found zero exact cross-source edge overlap and no mixed-licence edge sets. The full source/lineage/licence counts and review-status breakdown are documented in `docs/CANDIDATE_GRAPH_AGGREGATE_RESULTS_2026-12-13.md`. This follow-up does not change the interpretation of endpoint overlap: unordered pairs remain manual-review leads only.


## Latest integrated rerun verification

The endpoint-form and relation-pair comparisons were rerun as part of integrated workflow [49061565381](https://github.com/Bukoooooo/Boku/actions/runs/49061565381), after the duplicate-preserving Linguabase semantic normalizer passed. The new aggregate comparison artifact matches the endpoint and pair counts in this report: 144,163 general endpoint hashes, 155,998 Etymology-DB endpoint hashes, 89,172 shared forms, 204,796 Etymology-DB typed candidate pairs, and zero strict typed-pair overlap with each general source. The comparison artifact contains aggregate metrics and input hashes only.

The integrated graph changed because review-only Linguabase semantic assertions are now retained. Candidate-status graph edges remain 3,973,513; review-status graph edges are now 654,524. The refreshed graph totals and status breakdown are documented in `docs/CANDIDATE_GRAPH_AGGREGATE_AUDIT_2026-12-13.md`. The new review-only edges do not change the candidate-only endpoint/pair comparison scope.

Current artifact: `boku-relation-pair-reconciliation-summary`, ID `16656025171`, GitHub digest `sha256:c5a449abe2855000ce60da6c37e8d9aed03c7265994611f4ed58ab88131a929a`. It was downloaded and inspected; it contains three aggregate-only JSON files and no lexical forms or raw source payloads.

## Superseding post-CatVar-correction comparison checkpoint

Use integrated workflow [49105409561](https://github.com/Bukoooooo/Boku/actions/runs/49105409561) for current graph, endpoint and relation-pair evidence. The inspected aggregate-only artifact reports 143,357 general non-target English endpoint forms and 155,998 Etymology-DB endpoint forms, with 89,101 shared (88,520 single-token and 581 multiword). Strict typed relation-pair overlap with each general source remains zero. The run's unordered/ordered endpoint overlaps remain manual-review leads only; they do not prove relation equivalence. CatVar is excluded from the current graph and fingerprint arrays pending OSL-1.1 review, so older CatVar-inclusive endpoint matrices in this document are historical comparison snapshots, not current counts. The current graph totals are 4,628,037 unique edges: 3,973,513 candidate and 654,524 review-only, with zero accepted or rejected. See `docs/NORMALIZER_PROVENANCE_AND_EXPORT_GATE_AUDIT_2026-12-13.md` for the artifact digest and complete metrics.
