# Repeated source-payload diagnostic results

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Workflow: [49415602168](https://github.com/Bukoooooo/Boku/actions/runs/49415602168)  
Artifact: `boku-relation-pair-reconciliation-summary` (ID `16823254452`)  
Commit: `5006a0b2d92e0b761c704beeffe91a868f1fa24a`

## Execution and artifact verification

All 12 workflow steps completed successfully. The workflow normalized the pinned private general datasets, Etymology-DB and Linguabase semantic relations locally; built the aggregate candidate graph; completed endpoint-form and relation-pair comparisons; and uploaded the aggregate-only report bundle.

The downloaded ZIP was inspected. It contains exactly three files: `relation-pair-reconciliation.json`, `candidate-endpoint-overlap.json`, and `candidate-graph-aggregate.json`. No normalized JSONL, lexical forms, source payloads or hash arrays were present. The reports explicitly state that hashes are not anonymization.

## Repeated source-payload findings

The graph audit reports **1,482 duplicate-payload record excesses across 1,413 affected edges**. The dataset breakdown is:

| Dataset | Source records | Distinct edge payloads | Duplicate-payload excess | Edges with records |
|---|---:|---:|---:|---:|
| Etymology-DB | 311,502 | 310,111 | **1,391** | 305,625 |
| UniMorph | 125,651 | 125,560 | **91** | 125,560 |
| Linguabase | 3,882,973 | 3,882,973 | 0 | 3,870,718 |
| MorphyNet | 92,107 | 92,107 | 0 | 92,107 |
| Open English WordNet | 254,352 | 254,352 | 0 | 234,027 |

The source-file diagnostic localizes the excess to:

- Etymology-DB, `upstream:etymology-db.parquet`: 1,391 excess payload records across 1,324 affected edges.
- UniMorph, `UniMorph/eng-master/eng`: 91 excess payload records across 89 affected edges.

All other audited source files have zero duplicate-payload excess. The two source-file excess totals sum to 1,482. The affected-edge counts sum to 1,413; an edge can have more than one repeated payload excess, which explains why the excess count is larger than the affected-edge count.

Crucially, the report records **zero repeated source-record assertions**. The diagnostic is about identical source payload hashes associated with distinct source-row locators for the same graph edge, not repeated assertion IDs or proof that source rows should be discarded. It is a data-quality investigation lead only.

## Graph totals and provenance

- 4,685,550 input assertions.
- 18,965 structural/non-edge assertions skipped.
- 4,666,585 edge assertions.
- 4,628,037 unique graph edges.
- 3,973,513 candidate edges.
- 654,524 review edges, including conflict and insufficient-evidence statuses.
- 0 accepted and 0 rejected edges.
- No exact cross-source edge overlap in this graph snapshot.

The dataset support counts are non-exclusive and are not independent evidence. MorphyNet and UniMorph derivation records share a lineage group; the graph does not treat them as independent corroboration.

## Interpretation and follow-up

The repeated payload excess is concentrated in the Etymology-DB and UniMorph inflection source files. The aggregate report cannot establish why those rows share payload hashes. The next safe step is a private, locator-scoped inspection of representative repeated groups against the pinned source rows, checking whether the repeated rows are expected repeated relations, source serialization duplication, or normalization/provenance behavior. Do not remove or merge records based on these counts alone.

No candidate was approved, rejected or imported. No licence status changed. No production files, website, `main` branch or live dictionary data were modified. Overall research completion remains **82%**; the automated reconciliation milestone is complete, while human linguistic review, rights clearance, audience/content review and product-owner decisions remain open.


## Version-aware multiplicity reconciliation verified (2026-12-15)

The version-boundary correction completed successfully in workflow [49428517869](https://github.com/Bukoooooo/Boku/actions/runs/49428517869), commit `c973124b83dd011d393045164c2c98f4c9855af3`. All 12 workflow steps passed. The aggregate-only artifact [16832042929](https://github.com/Bukoooooo/Boku/actions/runs/49428517869) was downloaded and inspected. It contains exactly three JSON reports and no normalized JSONL, lexical forms, source payloads, hash arrays or private row-level records.

The corrected multiplicity report groups by dataset ID, dataset version, source file, edge ID and source-record payload hash. This prevents identical payloads from separate dataset releases from being treated as duplicates. The source-file results are:

| Dataset/version and source file | Repeated groups | Groups of 2 | Groups of 3+ | Rows in repeated groups | Duplicate-payload excess |
|---|---:|---:|---:|---:|---:|
| Etymology-DB, `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`, `upstream:etymology-db.parquet` | 1,325 | 1,267 | 58 (52 triplicate, 4 quadruple, 2 quintuple) | 2,716 | 1,391 |
| UniMorph, `7251b0194967b607fb8126efce2d09b7c068e7ca`, `UniMorph/eng-master/eng` | 89 | 87 | 2 (both triplicate) | 180 | 91 |
| **Total** | **1,414** | **1,354** | **60** | **2,896** | **1,482** |

The multiplicity arithmetic was independently checked: the group distributions sum to 2,896 rows, and the sum of (multiplicity minus one) across groups is exactly 1,482. The dataset/source-file excess totals reconcile with the aggregate graph report. The 1,414 repeated payload groups are not the same metric as the 1,413 affected graph edges reported by the separate edge-level diagnostic.

The earlier 1,482 excess / 1,413 affected-edge totals were pre-version-boundary findings. Their excess total remains numerically unchanged in this pinned snapshot, but the earlier report did not distinguish dataset releases and did not include group multiplicity. Use this new version-aware report for multiplicity analysis. Neither report establishes that rows are erroneous or should be deleted. The graph still reports zero repeated source-record assertions.

The artifact's three-file structure and aggregate-only contents were checked after download. It contains no lexical forms, source payloads, hash arrays, or row-level private records; its safety metadata explicitly says hashes are not anonymization. Graph totals remain 4,628,037 unique edges, 3,973,513 candidate, 654,524 review, and zero accepted/rejected. The relation-pair and endpoint-form comparisons remain manual-review leads only. No candidate was approved or imported, no rights status changed, and no production files, website, or `main` branch were modified.
