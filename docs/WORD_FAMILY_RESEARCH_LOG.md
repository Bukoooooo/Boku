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
