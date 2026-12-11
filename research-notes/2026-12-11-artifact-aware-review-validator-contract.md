# 2026-12-11: Artifact-aware review validator contract

## Purpose

The per-record JSON Schemas validate shape and local decision gates. They cannot prove that a decision refers to a real edge or family membership in the exact graph artifact. The next validator must load the pinned directed graph and both decision ledgers together.

## Existing graph identity contract

The current exporter in `scripts/export_directed_word_family_graph.py` constructs edge IDs as:

`edge:` + the first 20 hexadecimal characters of SHA-256 over canonical JSON identity containing:
- normalized source lemma;
- normalized target lemma;
- source POS;
- target POS;
- relationship type;
- morpheme;
- sorted unique source-row IDs;
- evidence field.

The exporter uses sorted keys, compact JSON separators, UTF-8, and `ensure_ascii=False`. The edge record also carries source/target node IDs, lemmas, POS, source evidence, and source rows.

A validator must not recompute edge IDs from a reduced identity or normalize values differently. Prefer comparing the supplied edge ID to the exact edge record in the pinned graph artifact, then compare every duplicated identity field in the decision record to that record. If ID recomputation is implemented as a second integrity check, it must exactly mirror the exporter and have golden fixtures.

## Required artifact checks

For each edge decision:
1. The provenance graph artifact identifier, filename, SHA-256, workflow run, and source dataset hashes must match the validator's explicitly selected artifact manifest.
2. `edge_id` must exist exactly once in the graph's `edges` collection.
3. Source/target node IDs, normalized lemmas, POS, and all source-row IDs must match the graph edge.
4. Source-row comparison is set equality after a documented type normalization, not subset membership. Preserve the original JSON values in the decision record.
5. Evidence source identity and license must be consistent with the edge's source evidence. Curated-seed records must remain distinguishable from third-party source records.
6. A decision ID may occur only once. A duplicate edge decision is a conflict, not last-write-wins.
7. At most one active decision per edge may be selected for a given ledger revision. Superseded decisions must remain in audit history, not silently overwrite each other.
8. No decision can approve an edge that the source graph marks unresolved, quarantined, or structurally invalid without an explicit separate adjudication pathway.

For each family-membership decision:
1. The exact family and node IDs must exist in the selected graph or in a separately defined reviewed-family registry.
2. Node lemma and POS must match the pinned artifact.
3. Every referenced accepted edge ID must exist and have an independently accepted edge decision. Membership must not turn a pending/rejected edge into an accepted edge.
4. Shared-etymological-base membership requires its own etymological evidence. It must not synthesize a directed edge.
5. Multiple anchor IDs are allowed, but each anchor must resolve to an actual lexical node and be supported by the membership rationale/evidence.
6. Membership decision IDs must be unique and active membership conflicts must be surfaced.

## Cross-record safety invariants

- Edge acceptance never implies family membership.
- Family membership never implies edge acceptance.
- OEWN symmetric derivation relations may support membership/relatedness review, but do not supply edge direction.
- Inflection-only relationships cannot be accepted as derivational edges.
- Pending, rejected, quarantined, and sense-split decisions are never learner-visible by default.
- Learner-facing approval is a separate recorded review with a separate reviewer and timestamp.
- `production_approved` remains false in all research records.
- Missing, stale, mismatched, duplicate, or ambiguous records fail closed.

## Minimum fixture matrix

Build tiny graph fixtures with stable IDs and include:
- exact valid edge and source-row set;
- valid edge with reordered source rows;
- missing edge ID;
- duplicate edge ID in graph;
- one missing source row and one extra source row;
- source/target node mismatch;
- lemma or POS mismatch;
- artifact hash mismatch;
- duplicate decision ID;
- two competing active decisions for one edge;
- family member referencing a pending edge;
- family member referencing a rejected edge;
- family member referencing an accepted edge;
- shared-root membership with and without etymological evidence;
- multi-anchor membership;
- stale anchor and stale node;
- two members in one approved family where only one directed path is accepted;
- production approval attempt.

## Implementation boundary

Do not connect this validator to the production importer or WordCard yet. First implement it as a research-only command that emits a deterministic report and exits non-zero on hard integrity failures. Keep warnings (for example, evidence gaps that require human judgment) separate from hard structural failures. Never convert a warning into approval.

The current graph exporter and schema/test files were inspected on the research branch. No artifact-aware validator is implemented by this note.
