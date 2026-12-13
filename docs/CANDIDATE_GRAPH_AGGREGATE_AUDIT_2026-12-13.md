# Aggregate candidate graph audit

Date: 2026-12-13  
Current integrated workflow run: [49061565381](https://github.com/Bukoooooo/Boku/actions/runs/49061565381)  
Historical pre-preservation baseline: [49058667667](https://github.com/Bukoooooo/Boku/actions/runs/49058667667)  
Research branch: `research/dataset-integration-2026-12-12`  
General dataset revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Etymology-DB commit: `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`

## Current aggregate results

| Measure | Current count |
|---|---:|
| Input assertions | 4,685,550 |
| Non-edge or structural assertions skipped | 18,965 |
| Edge assertions | 4,666,585 |
| Duplicate assertion IDs skipped | 0 |
| Unique exact edges | 4,628,037 |
| Unique candidate-status edges | 3,973,513 |
| Unique review-status edges | 654,524 |
| Conflict-status edges | 2,180 |
| Insufficient-evidence edges | 652,344 |
| Accepted edges | 0 |
| Rejected edges | 0 |
| Repeated source-record assertion count | 0 |
| Duplicate source-payload records | 1,482 |
| Edges with duplicate source-payload records | 1,413 |

The graph builder uses exact identity over assertion kind, source surface and normalized endpoints, endpoint language, source POS, Boku POS, available sense IDs, complete relation payload, direction and validation status. Directional edges retain orientation; symmetric edges canonicalize endpoint metadata together. Candidate, conflict and insufficient-evidence statuses remain separate.

Arithmetic reconciles: 4,685,550 input assertions = 18,965 skipped structural/non-edge assertions + 4,666,585 edge assertions. The 4,666,585 edge assertions collapse to 4,628,037 unique typed edges under the documented identity contract.

## Source and relation coverage

| Assertion kind | Unique edges |
|---|---:|
| Derivation | 184,213 |
| Etymology | 305,625 |
| Broad family candidate | 158,477 |
| Inflection | 33,454 |
| Semantic relation | 3,946,268 |
| **Total** | **4,628,037** |

| Source lineage | Unique edges |
|---|---:|
| Linguabase | 3,870,718 |
| MorphyNet/UniMorph English derivation lineage | 184,213 |
| Open English WordNet | 234,027 |
| UniMorph English inflection lineage | 33,454 |
| Wiktionary Etymology-DB | 305,625 |
| **Total** | **4,628,037** |

| Source dataset | Unique edges |
|---|---:|
| Linguabase | 3,870,718 |
| Etymology-DB | 305,625 |
| Open English WordNet | 234,027 |
| MorphyNet | 92,107 |
| UniMorph | 125,560 |
| **Total** | **4,628,037** |

CatVar was excluded from this graph audit because its OSL 1.1 release/notice obligations remain unresolved. Fixie and MorphoSeg segmentation resources, lexical definitions, morpheme entries and standalone sense labels are also separate resource types and are not graph edges in this report.

## Change from the historical baseline

The pre-preservation run 49058667667 contained 3,982,766 unique edges: 3,973,513 candidate edges and 9,253 review-status edges. The current run contains 4,628,037 unique edges: the candidate count is unchanged, while review-status edges increased to 654,524.

| Measure | Historical baseline | Current run | Change |
|---|---:|---:|---:|
| Input assertions | 4,040,248 | 4,685,550 | +645,302 |
| Unique edges | 3,982,766 | 4,628,037 | +645,271 |
| Candidate edges | 3,973,513 | 3,973,513 | 0 |
| Review edges | 9,253 | 654,524 | +645,271 |
| Accepted edges | 0 | 0 | 0 |
| Rejected edges | 0 | 0 | 0 |
| Semantic-relation edges | 3,300,997 | 3,946,268 | +645,271 |

This is the intended effect of the duplicate-preserving Linguabase semantic update: unresolved non-empty semantic assertions are retained as review-only evidence instead of being dropped. The updated semantic preview counted 658,942 insufficient-evidence assertions across its semantic and sense-label outputs; standalone sense-label assertions are excluded from this graph's edge kinds, and repeated exact edge identities are collapsed while their source assertions/provenance remain accounted for. The resulting integrated graph adds 645,271 unique review edges while leaving the 3,973,513 candidate edges unchanged. The difference between added assertions and added unique edges reflects exact identity deduplication.

## Provenance, lineage and licensing metrics

- All 4,628,037 unique edges have exactly one distinct lineage group in this snapshot.
- All 4,628,037 unique edges have exactly one source dataset in this snapshot.
- No candidate edge has multiple distinct lineage groups.
- No exact edge overlap was found across different source datasets under the strict graph identity contract.
- MorphyNet and UniMorph derivations remain one shared upstream lineage and must not be treated as independent corroboration.
- The 1,482 duplicate source-payload records remain traceable through provenance; they are not counted as independent evidence.
- Licence provenance counts: CC0-1.0 3,870,718; CC BY-SA 3.0 523,292; CC BY 4.0 234,027. These are partition counts, not a legal compatibility conclusion.

## Endpoint and relation-pair comparison

The current integrated run also completed candidate endpoint-form and relation-pair comparisons. The resulting aggregate reports match the prior comparison checkpoint [49049537793](https://github.com/Bukoooooo/Boku/actions/runs/49049537793):

- General candidate endpoint forms: 144,163 unique hashes.
- Etymology-DB non-target English endpoint forms: 155,998 unique hashes.
- Shared endpoint forms: 89,172; union: 210,989.
- Etymology-DB English-to-English candidate relation pairs: 204,796 typed pairs, 204,186 ordered endpoint pairs and 203,429 unordered endpoint pairs.
- Strict typed-pair overlap with each general source remains zero.
- Endpoint-pair overlaps are review leads only. They do not prove equivalent relations, meanings, POS, senses or direction.
- MorphyNet and UniMorph share 90,574 ordered endpoint pairs and 90,570 unordered endpoint pairs, consistent with their shared derivation lineage.

Detailed pair and endpoint counts are in `docs/RELATION_PAIR_RECONCILIATION_RESULTS_2026-12-13.md`.

## Artifact verification and privacy

The aggregate-only artifact `boku-relation-pair-reconciliation-summary` (artifact ID `16656025171`) was downloaded and inspected. It contains exactly three JSON files:
- `candidate-graph-aggregate.json`
- `candidate-endpoint-overlap.json`
- `relation-pair-reconciliation.json`

The files contain aggregate counts, source identifiers/revisions, licence and lineage labels, input hashes and interpretation notes. They contain no lexical forms, definitions, clues, raw assertions, source row payloads or raw hash-array inputs. The graph report explicitly records `lexical_forms_exported=false`, `source_payloads_exported=false`, `raw_jsonl_uploaded=false`, `automatic_approval=false` and `production_import=false`. Temporary normalized JSONL and SQLite files remained runner-local.

Artifact digest reported by GitHub: `sha256:c5a449abe2855000ce60da6c37e8d9aed03c7265994611f4ed58ab88131a929a`. The artifact is retained by GitHub until 2026-12-20 04:07:33 UTC.

## Interpretation and remaining work

1. The 3,973,513 candidate-status edges are unapproved research candidates, not approved Boku dictionary relationships.
2. The 654,524 review-status edges remain separate from candidate edges. No accepted or rejected decisions were assigned.
3. There is no exact cross-source edge corroboration in this snapshot. Endpoint-pair overlap is only a manual review lead and does not prove relation equivalence.
4. Schema validity and deterministic graph identity establish technical consistency, not linguistic truth, legal clearance or audience suitability.
5. Human review, licensing decisions, content/audience review, final cross-document consistency checks and owner decisions remain open.
6. No candidate edge was approved, merged or imported into production. No merge, rebase, deployment or `main`-branch write was performed.

All changes remain on the research branch.
