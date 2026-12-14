# Integrated relation-pair reconciliation results

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Workflow: [49402904740](https://github.com/Bukoooooo/Boku/actions/runs/49402904740)  
Artifact: `boku-relation-pair-reconciliation-summary` (ID `16817398089`)  
Source revisions: general snapshot `7251b0194967b607fb8126efce2d09b7c068e7ca`; Etymology-DB commit `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`.

## Execution and artifact verification

All 12 workflow steps completed successfully, including the private-source normalization stages, local candidate graph audit, endpoint-form comparison, relation-pair comparison, and aggregate-only artifact upload. The uploaded ZIP was downloaded and inspected. It contains exactly three JSON reports:

- `relation-pair-reconciliation.json`
- `candidate-endpoint-overlap.json`
- `candidate-graph-aggregate.json`

No raw JSONL, lexical forms, source payloads, or hash arrays were included. The endpoint report explicitly warns that its input hashes are potentially guessable and are not anonymization; those arrays were retained locally and only aggregate counts were published.

## Relation-pair comparison

The Etymology-DB English-to-English scope contained:

- 204,796 candidate typed pairs
- 204,186 candidate ordered endpoint pairs
- 203,429 candidate unordered endpoint pairs
- 8,279 review typed pairs
- 8,270 review ordered endpoint pairs
- 8,252 review unordered endpoint pairs

The only general source admitted to this comparison by the current aggregate-fingerprint gate was UniMorph inflection. Its 30,152 typed pairs had **zero exact typed-pair overlap** with Etymology-DB. The comparison found 61 ordered endpoint-pair overlaps and 1,390 unordered endpoint-pair overlaps. Of these broader endpoint-only matches, one ordered and 34 unordered overlaps were review-only.

These are locator-free aggregate hash counts. Endpoint overlap ignores relation labels, POS and sense identifiers, so it is only a manual investigation lead. It does not establish equivalence, direction, or independent corroboration. No candidate was approved, merged or imported.

## Candidate endpoint-form comparison

The UniMorph inflection endpoint set had 11,220 unique normalized endpoint-form hashes. The Etymology-DB English non-structural endpoint set had 155,998. Their intersection contained 745 hashes; the union contained 166,473.

The overlap is a form-level match only. It does not establish that either dataset assigns the same inflectional or etymological relation, sense, or direction. No lexical forms were exported.

## Integrated candidate graph

The local aggregate graph audit reported:

- 4,685,550 input assertions
- 18,965 non-edge or structural assertions skipped
- 4,666,585 edge assertions
- 4,628,037 unique edges
- 3,973,513 candidate edges
- 654,524 review edges
- 2,180 conflict-status edges
- 0 accepted edges and 0 rejected edges

Every unique edge had support from exactly one source dataset and one distinct lineage group in this snapshot. No candidate edge had multiple distinct lineage groups; there was no cross-source exact-edge overlap. This means the current graph provides no exact-edge multi-source corroboration. Dataset counts and source-lineage counts must not be mistaken for independent evidence.

The audit separately identified 1,482 repeated source-payload hashes across 1,413 edges. These are duplicate-payload diagnostics, not proof of duplicate row assertions: the report recorded zero repeated source-record assertions. They remain a data-quality review lead.

## Rights and export boundaries

The aggregate graph includes local research assertions from Linguabase, MorphyNet/UniMorph, OEWN and Etymology-DB. Its source counts are not a licence decision. In particular:

- MorphyNet and UniMorph derivation lineage remains blocked from public aggregate fingerprints pending CogNet provenance and rights resolution.
- Linguabase family-candidate fingerprints are withheld pending table-level upstream source and rights resolution.
- OEWN semantic-relation fingerprints are withheld pending qualified review of its declared CC BY 4.0 terms and underlying Princeton WordNet material.
- UniMorph inflection is the only general-source relation kind admitted to this aggregate comparison under the current fingerprint gate; its CC BY-SA 3.0 attribution and share-alike obligations remain applicable.
- Etymology-DB data remains a separate CC BY-SA 3.0 research-only input with its own adapter and review controls.

This report is an aggregate research result, not legal clearance or product approval. No source licence status changed. No human decision was recorded. No production vocabulary, family data, website, or `main` branch was modified.
