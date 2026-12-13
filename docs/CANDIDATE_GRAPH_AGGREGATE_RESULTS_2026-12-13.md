# Integrated candidate graph aggregate results

Date: 2026-12-13  
Integrated workflow run: `49058667667`  
Research branch: `research/dataset-integration-2026-12-12`  
Source revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Etymology-DB source commit: `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`

## Result summary

The integrated local graph audit completed successfully after all three normalization stages. It processed 4,040,248 graph-eligible assertions from the general dataset normalizer, Etymology-DB and Linguabase semantic normalizer. The raw JSONL files and temporary SQLite database remained runner-local; only aggregate counts and hash-only overlap metrics were uploaded.

| Metric | Result |
|---|---:|
| Input assertions | 4,040,248 |
| Structural/non-edge assertions skipped | 18,965 |
| Graph edge assertions | 4,021,283 |
| Unique exact graph edges | 3,982,766 |
| Unique candidate edges | 3,973,513 |
| Unique review edges | 9,253 |
| Accepted edges | 0 |
| Rejected edges | 0 |
| Edges with multiple source datasets | 0 |
| Candidate edges with multiple distinct lineage groups | 0 |
| Exact cross-source edge overlap | 0 |

Review edges remain distinct: 2,180 have status `conflict`, and 7,073 have status `insufficient_evidence`. The graph audit did not convert any review edge into a candidate.

## Unique edges by assertion kind

| Assertion kind | Unique edges |
|---|---:|
| Semantic relation | 3,300,997 |
| Etymology | 305,625 |
| Derivation | 184,213 |
| Broad family candidate | 158,477 |
| Inflection | 33,454 |
| **Total** | **3,982,766** |

The large semantic-relation count is primarily Linguabase associations, antonym relations and sense associations. These remain source-typed candidate edges, not editorially validated facts or approved learner-facing relations.

## Unique edges by source dataset and lineage

| Source dataset | Unique edges | Lineage group |
|---|---:|---|
| Linguabase | 3,225,447 | `linguabase` |
| Open English WordNet | 234,027 | `open-english-wordnet` |
| MorphyNet | 92,107 | `morphynet-unimorph-english-derivations` |
| UniMorph | 125,560 | Feature-specific: derivation shared with MorphyNet; inflection separate |
| Etymology-DB | 305,625 | `wiktionary-etymology` |

MorphyNet and UniMorph derivation exports remain a shared upstream lineage, not independent corroboration. The UniMorph total also includes its separate inflection lineage. The aggregate found no exact edge supported by more than one source dataset or lineage group under the strict identity rule.

## Licence-set aggregation

| Licence ID | Unique edges |
|---|---:|
| CC0-1.0 | 3,225,447 |
| CC BY-SA 3.0 | 523,292 |
| CC BY 4.0 | 234,027 |

Every exact edge in this snapshot has a single licence ID in its provenance set. No exact edge combined source assertions under different licence IDs. This is a provenance observation only. It is not a legal compatibility determination and does not remove the need to review each source's redistribution obligations.

CatVar was excluded from lexical graph JSONL pending OSL 1.1 review. The graph audit also excluded lexical definitions, morpheme entries, segmentations and sense-label assertions from the graph edge model. Group resources are separately normalized and are not lexical edges.

## Duplicate source payloads

- 1,482 duplicate source-payload records were identified across 1,413 exact edges.
- No repeated source record generated duplicate assertions under the assertion-ID check.
- Source rows and their provenance were retained. These counts are not cross-source corroboration and do not authorize row deletion or deduplication without review.

## Relation-pair and endpoint-form comparison

The same integrated workflow also completed the independent endpoint and relation-pair comparison:

- General and Etymology-DB endpoint forms: 144,163 and 155,998 unique forms, with 89,172 shared and a 210,989-form union.
- Strict typed relation-pair overlap between Etymology-DB and each general source: zero.
- Unordered endpoint-pair overlap is larger but ignores direction and relation labels; it is a manual-review lead only. For example, MorphyNet/Etymology-DB share 80,225 unordered endpoint pairs, not proof of equivalent modern derivations.
- MorphyNet and UniMorph share 90,574 ordered derivation endpoint pairs and 90,570 unordered pairs under their shared derivation lineage.

See `docs/RELATION_PAIR_RECONCILIATION_RESULTS_2026-12-13.md` for the full source-by-source overlap matrix and limitations.

## Safety and release status

- No lexical forms or source payloads were included in the uploaded artifact.
- All three normalized JSONL files were deleted before artifact upload.
- The aggregate report explicitly records `automatic_approval=false` and `production_import=false`.
- All 3,973,513 candidate edges remain unapproved research candidates. Candidate status means the schema and source adapter accepted the assertion; it does not establish linguistic truth, learner suitability or editorial approval.
- The 9,253 conflict/insufficient-evidence edges remain review-only.
- No source was re-licensed, no mixed-licence edge was created, and no production dictionary or `main` branch was changed.


## Latest integrated rerun (2026-12-13)

A later complete run, [49098774693](https://github.com/Bukoooooo/Boku/actions/runs/49098774693), refreshed the aggregate graph after preserving the full review-status set from Linguabase semantic normalization. Its uploaded aggregate-only artifact reports:

| Metric | Latest result |
|---|---:|
| Input assertions | 4,685,550 |
| Non-edge/structural assertions skipped | 18,965 |
| Graph edge assertions | 4,666,585 |
| Unique exact edges | 4,628,037 |
| Candidate edges | 3,973,513 |
| Review edges | 654,524 |
| Conflict review edges | 2,180 |
| Insufficient-evidence review edges | 652,344 |
| Accepted edges | 0 |
| Rejected edges | 0 |
| Exact cross-source edge overlaps | 0 |

Latest unique-edge counts by lineage: Linguabase 3,870,718; Wiktionary-derived Etymology-DB 305,625; Open English WordNet 234,027; shared MorphyNet/UniMorph derivation lineage 184,213; UniMorph inflection 33,454. The large Linguabase share is not independent confirmation from other sources. No candidate was approved.

Duplicate source-payload records: 1,482, affecting 1,413 unique edges. No repeated source record generated duplicate assertions under assertion-ID validation.

The endpoint/relation-pair comparison in the same artifact reports 144,163 general endpoint forms, 155,998 Etymology-DB endpoint forms and 89,172 shared forms. Strict typed relation-pair overlap remains zero. Unordered endpoint overlap remains only a manual-review lead.

The artifact contains only three aggregate JSON reports and no lexical forms or raw source payloads. Temporary normalized JSONL files were deleted before artifact upload. These results supersede the earlier aggregate table above for this run, but do not retroactively alter the historical run metrics or approve any source/edge.
