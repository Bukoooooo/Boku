# Word-family research log

## 2026-12-09: Generator v1
- Inspected the Boku vocabulary, metadata, and curated family schema on the research branch.
- Selected MorphyNet English derivational TSV as the first large-scale relationship source. Upstream reports 225,131 English derivational instances and CC BY-SA 3.0.
- Kept inflectional morphology out of the family graph.
- Added a standard-library-only generator that writes separate review artifacts and never edits live application data.
- Existing curated family membership remains a distinct seed relationship type.
- New forms are source-attested candidates, not automatically accepted dictionary entries.
- POS evidence is retained from source/target annotations and supplemented only by existing Boku metadata.
- Next: run against a pinned source snapshot, add lexical validation (Open English WordNet or compatible headword lists), inspect false merges, then review licensing before importing.


## 2026-12-09: Prefix validation correction and graph audit v1

- Reviewed the 272 edges quarantined by the first graph partition.
- Found a false-positive pattern: the validator required a prefix-derived target to end with the source base. This incorrectly flagged forms where the base remains inside a target that also adds a suffix, such as `account -> unaccountable`.
- Changed the screen to flag only when the source base is not present anywhere in the target. This is still only a surface-form diagnostic; it does not prove a relation is correct or incorrect.
- Added regression coverage for `account -> unaccountable` (base retained), `accelerate -> decelerate` (non-contiguous base, keep for review), and a generic placeholder edge `prefix -> petrodollar` (quarantine).
- Corrected full CI run: https://github.com/Bukoooooo/Boku/actions/runs/48263277305.
- Latest artifact ID: `16264011056`.
- Updated graph counts: 6,027 exploratory clusters, 146 split source components, 202 quarantined cross-cluster edges, 136 clusters over 100 members, and 1,779 clusters with multiple Boku base candidates.
- 70 previously quarantined edges are now retained in graph connectivity because their source base occurs within the target. All 202 remaining quarantined edges are preserved as cross-cluster review links; none are deleted.
- No production files or the `main` branch were modified.
- Next: review the 202 remaining links and define a directed, evidence-preserving morphology graph. Connected components must remain an organizational aid, not the definition of a word family.


## 2026-12-09: Directed graph schema design

- Added `docs/DIRECTED_WORD_FAMILY_SCHEMA.md` as a research-only proposed data model.
- Chose a directed evidence-preserving graph rather than a flat connected-component family list.
- Nodes are lexical items keyed by normalized lemma + POS so identical spellings with different grammatical roles are not collapsed.
- Edges preserve source/target direction, POS, affix, dataset/version, source row, validation warnings, and review status.
- Family boundaries are explicit reviewed records, separate from exploratory connected components.
- Multiple parents and alternate derivational paths are allowed. Cycles are detected and reviewed, not silently deleted.
- The `necessary` / `necessity` example remains deliberately unresolved across two exploratory clusters: MorphyNet supplies `necessary -> necessarily`, `necessary -> unnecessary`, `unnecessary -> unnecessarily`, and `necessity -> necessitate`, but no direct edge connecting `necessary` with `necessity`.
- Next: implement a deterministic review-only graph exporter and test multi-POS nodes, multiple incoming edges, cycle detection, missing endpoints, and source provenance.
