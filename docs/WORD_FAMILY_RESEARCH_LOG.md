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
