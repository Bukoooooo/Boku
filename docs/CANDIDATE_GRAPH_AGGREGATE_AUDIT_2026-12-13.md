# Aggregate candidate graph audit

Date: 2026-12-13  
Historical baseline integrated workflow run: `49058667667` (before semantic duplicate-preservation update)  
Research branch: `research/dataset-integration-2026-12-12`  
General dataset revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`  
Etymology-DB commit: `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`

## Aggregate results

| Measure | Count |
|---|---:|
| Input assertions | 4,040,248 |
| Non-edge or structural assertions skipped | 18,965 |
| Edge assertions | 4,021,283 |
| Unique exact edges | 3,982,766 |
| Unique candidate-status edges | 3,973,513 |
| Unique review-status edges | 9,253 |
| Conflict-status edges | 2,180 |
| Insufficient-evidence edges | 7,073 |
| Accepted edges | 0 |
| Rejected edges | 0 |
| Duplicate source-payload records | 1,482 |
| Edges with duplicate source-payload records | 1,413 |

The graph builder uses exact identity over assertion kind, source surface and normalized endpoints, endpoint language, source POS, Boku POS, available sense IDs, complete relation payload, direction and validation status. Directional edges retain orientation; symmetric edges canonicalize endpoint metadata together. Candidate, conflict and insufficient-evidence statuses remain separate.

## Source and relation coverage

| Assertion kind | Unique edges |
|---|---:|
| Derivation | 184,213 |
| Etymology | 305,625 |
| Broad family candidate | 158,477 |
| Inflection | 33,454 |
| Semantic relation | 3,300,997 |

| Source lineage | Unique edges |
|---|---:|
| Linguabase | 3,225,447 |
| MorphyNet/UniMorph English derivation lineage | 184,213 |
| Open English WordNet | 234,027 |
| UniMorph English inflection lineage | 33,454 |
| Wiktionary Etymology-DB | 305,625 |

| Source dataset | Unique edges |
|---|---:|
| Linguabase | 3,225,447 |
| Etymology-DB | 305,625 |
| Open English WordNet | 234,027 |
| MorphyNet | 92,107 |
| UniMorph | 125,560 |

CatVar was excluded from this graph audit because its OSL 1.1 release/notice obligations remain unresolved. This is a licensing gate, not a finding that its relations are invalid.

## Provenance and independent support

- All 3,982,766 unique edges have exactly one distinct lineage group in this snapshot.
- All 3,982,766 unique edges have exactly one source dataset in this snapshot.
- No candidate edge has multiple distinct lineage groups.
- No exact edge overlap was found across different source datasets.
- MorphyNet and UniMorph derivations remain one shared upstream lineage and must not be treated as independent corroboration.
- The 1,482 duplicate source-payload records remain attached to 1,413 exact edges through source provenance; they are not counted as independent evidence.
- The licence counts are CC0-1.0: 3,225,447 edges; CC BY-SA 3.0: 523,292; CC BY 4.0: 234,027. These are provenance counts, not a legal compatibility conclusion.

## Exclusions and safety

The aggregate audit excludes CatVar pending OSL 1.1 review, and excludes non-graph resource kinds: lexical definitions, morpheme entries, segmentations and standalone sense labels. Clue bundles and grouping resources remain separate resource types and are not lexical graph edges.

The report artifact contains aggregate counts, source IDs, licence IDs and lineage labels only. It contains no lexical forms or source payloads. The temporary normalized assertion JSONL files and local SQLite database were not uploaded.

## Interpretation and remaining work

1. The 3,973,513 candidate-status edges are unapproved research candidates, not approved Boku dictionary relationships.
2. The 9,253 review-status edges remain separate from candidate edges. No accepted or rejected decisions were assigned.
3. There is no exact cross-source edge corroboration in this snapshot. Endpoint-pair overlap from the separate relation-pair report is only a manual review lead and does not prove relation equivalence.
4. This report is a historical graph baseline from before the semantic duplicate-preservation update. Standalone semantic preview `49061474221` has since preserved 658,942 duplicate/unresolved semantic assertions as `insufficient_evidence` with candidate counts unchanged. Integrated graph rerun `49061565381` is in progress; its result will supersede these baseline graph totals.
5. No candidate edge was approved, merged, or imported into production. Legal review, source-row review, editorial sense mapping and audience/content decisions remain open.

All changes remain on the research branch. No merge, rebase, main-branch write or production dictionary change was performed.


## Supersession note (2026-12-13)

The baseline counts above do not include the 658,942 review-only semantic assertions newly retained by the Linguabase normalizer. The candidate-status semantic counts are unchanged. Treat this document as the pre-preservation baseline until integrated run `49061565381` completes and a refreshed aggregate report is published.
