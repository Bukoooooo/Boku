# OEWN 2025-2026 relation graph comparison

Date: 2026-12-14  
Research branch: `research/dataset-integration-2026-12-12`

## Decision status

**Research milestone complete. No release migration approved.** The 2025 snapshot remains the current Boku reference until the 2026 changes receive targeted semantic review. No vocabulary, word-family, production, `main`, or live-site data was changed.

## Reproducibility pins

- Private 2025 dataset: `Gwizdo/Boku-Datasets`
- Private snapshot revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`
- Official 2026 release: `2026-edition`
- Official commit: `31eff7383c1e4e23e795047ee6ffa5299cc21155`
- Official JSON archive SHA-256: `126d271824ccfb57a991bbdfdf4d73b2662bda54b461a010b1aed83eb2a04597`
- Official 2026 release documentation: https://github.com/globalwordnet/english-wordnet/blob/31eff7383c1e4e23e795047ee6ffa5299cc21155/README.md
- OEWN JSON conversion and inverse relation handling: https://github.com/globalwordnet/english-wordnet/blob/31eff7383c1e4e23e795047ee6ffa5299cc21155/scripts/to_json.py
- OEWN relation loading and inverse expansion: https://github.com/globalwordnet/english-wordnet/blob/31eff7383c1e4e23e795047ee6ffa5299cc21155/scripts/from_yaml.py

## Counting method

A stored edge is a directed tuple of (source record ID, relation type, target record ID). Synset and sense relations are extracted separately. The comparison then reproduces OEWN's inverse-relation expansion rules, adding an inverse only when the target record exists and the inverse edge is not already present.

The following are deliberately excluded from relation edges:
- Synset `members`, definitions, examples, ILI, Wikidata, POS and source metadata.
- Sense `synset` membership, `id`, adjective position, `sent` sentence templates and `subcat` syntactic behaviour.

This distinction matters: `sent` and `subcat` are not semantic relations. Treating them as edges produces false totals. Sense-to-synset `exemplifies` relations do not receive a backlink on the synset; sense-to-sense relations may receive inverse links. The loader's documented behaviour is implemented in the OEWN source.

The comparison is guarded by assertions against the official release totals. The workflow fails if either release's expanded relation total does not match the published metadata.

## Global relation totals

| Measure | 2025 private snapshot | 2026 official | Change |
|---|---:|---:|---:|
| Stored synset edges | 131,098 | 131,122 | +24 |
| Generated inverse synset edges | 103,712 | 103,748 | +36 |
| Expanded synset graph | 234,810 | 234,870 | +60 |
| Stored sense edges | 113,629 | 113,647 | +18 |
| Generated inverse sense edges | 6,625 | 0 | -6,625 |
| Expanded sense graph | 120,254 | 113,647 | -6,607 |
| **Expanded total relations** | **355,064** | **348,517** | **-6,547** |

The official headline reduction is therefore reconciled exactly. The stored source relation edges actually increase by 42 overall. The reduction is driven by a change in the inverse-expanded sense graph.

## Main explanation: `exemplifies` target type changed

The sense-level target-resolution audit found:

- 2025: all **6,625** `exemplifies` targets resolve to sense records.
- 2026: all **6,678** `exemplifies` targets resolve to synset records.

In 2025, the loader therefore adds 6,625 inverse `is_exemplified_by` sense edges. In 2026, these targets are synsets, and the OEWN loader explicitly does not add a backlink from a synset to a sense. The 2026 source also contains 53 more forward `exemplifies` edges.

This explains the major shift: the 2025 expanded graph includes 6,625 generated inverse edges that the 2026 representation no longer generates. It is not accurate to describe the headline -6,547 as 6,547 deleted lexical relations. The relation endpoint changed from sense-level to synset-level, and that change alters inverse-edge expansion.

A source-sense overlap audit strengthens this conclusion:
- All 4,329 2025 source senses carrying `exemplifies` remain present in 2026; there are 53 additional 2026 source senses.
- Every one of the 4,329 shared source senses has a changed `exemplifies` target set; none retains an identical target set.
- Within Boku vocabulary, all 512 shared source senses remain present, with 10 additional 2026 source senses. All 512 shared source senses have changed target sets. The Boku source-sense target count changes from 613 to 623.

Together with the target-resolution audit, this is strong evidence of a systematic endpoint migration, not random record churn. The 6,625 affected links still require semantic review to confirm that the target-level change preserves the intended meaning.

Other stored sense relation changes are comparatively small: `derivation` -22, `agent` -2, `also` -6, `event` -3, `pertainym` -1, and `result` -1; `exemplifies` increases by 53. Synset source edges increase by 24.

## Boku vocabulary impact

Boku baseline: **10,927 unique normalized vocabulary terms**.

| Boku-linked graph area | 2025 scoped edges | 2026 scoped edges | Actual removed edges | Actual added edges | Retained edges losing/gaining Boku linkage |
|---|---:|---:|---:|---:|---:|
| Synset edges touching Boku-linked synsets | 168,102 | 168,112 | 100 | 146 | 36 lost / 2 gained |
| Sense edges touching Boku-linked senses | 64,582 | 63,923 | 1,307 | 648 | 0 / 0 |
| **Combined** | **232,684** | **232,035** | **1,407** | **794** | **36 lost / 2 gained** |

The before/after scoped edge totals also reflect changes in which synsets are linked to Boku terms. The 36 retained synset edges that lose Boku linkage and 2 that gain linkage are not deleted or newly created graph edges; they change scope because the Boku-to-synset links changed. The hash-only review queue below contains actual added/removed graph edges, not these retained scope-only changes.

Boku-linked sense relation changes are dominated by the same `exemplifies` target shift:
- 622 old `exemplifies` edges and 622 generated `is_exemplified_by` edges are no longer present in the expanded sense graph.
- 623 new `exemplifies` edges target synsets.
- Other Boku-linked sense relation changes are small: 42 `derivation` edges removed, plus small changes in `agent`, `also`, `event`, `pertainym`, `result`, and `undergoer`.

Boku-linked synset changes include 53 removed and 57 added hypernym edges (and matching hyponym inverses), 28 removed and 6 added `similar` edges, and several smaller changes in `also`, `domain_topic`, and `entails`.

These are impact counts for relations touching synsets or senses linked to Boku terms, not a count of unique Boku words whose learner-facing display changes. No automatic vocabulary or relation import is justified by these aggregate results.

A hash-only Boku edge review queue was generated:
- 2,201 rows total: 1,407 removed and 794 added.
- 246 synset-edge rows and 1,955 sense-edge rows.
- Every row is marked `needs_review`.
- The public GitHub artifact contains relation type, change direction, hashed edge/source/target locators and hashed affected Boku-term locators only. No raw words or record IDs are included.
- A separate human-readable review packet was successfully written to the private Hugging Face dataset repository, on branch `research-oewn-relation-review-2026-12-14`, at `review-queues/oewn-relation-review-2026-12-14.json`.
- Private queue workflow: https://github.com/Bukoooooo/Boku/actions/runs/49242417409
- Private queue commit: https://huggingface.co/datasets/Gwizdo/Boku-Datasets/commit/3036f671b9d82e7b4020e419a1cd3a7633b35552
- Private queue SHA-256: `63f1fa376f165d824a24048ebb32d60df87672baf819cfe03f7d9ce00b86f134`.
- The private packet includes record IDs, affected Boku terms, POS, synset/member context and definitions for review. It was not printed in logs or uploaded as a public artifact.

## Safety and validation

- Twelve unit tests cover separate sense/synset edges, inverse expansion, sense-to-synset `exemplifies`, duplicate targets, non-relation metadata and malformed targets.
- The final comparison workflow passed, including tests and the release-total assertions.
- The output artifact contains aggregate counts and SHA-256 edge locators only. It does not publish lexical forms or raw record identifiers.
- No raw dataset files were added to the public repository.
- No `main` or live-site changes were made.

## Workflow and artifact

- Successful final run: https://github.com/Bukoooooo/Boku/actions/runs/49242417421
- Aggregate-only artifact: https://github.com/Bukoooooo/Boku/actions/runs/49241265365/artifacts/16730086584

## Next review tasks

1. Review the 2,201-row private queue, prioritizing the `exemplifies` target migration and Boku-linked hypernym/similar changes.
2. Check POS consistency and relation validity for the affected Boku-linked synsets.
3. Keep 2025 as the reference until semantic review and licensing/attribution checks are complete.
