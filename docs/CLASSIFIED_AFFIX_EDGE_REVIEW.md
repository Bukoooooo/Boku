# Classified-affix edge review queue

**Status:** generated research queue only. No edge approvals or production changes.

## Purpose

After building the complete MorphyNet affix inventory and applying form-level classifications, the workflow selects directed derivational edges that use a classified affix and have no existing edge-validation warnings. It excludes the separate clean combining-form queue to avoid duplicate review records.

## Selection

An edge is selected only when:

- Its exact `morpheme_type:morpheme` label has a reviewed form-level classification in the affix inventory.
- It is a derivational edge.
- Its existing validation has no review reasons and does not require review.
- It is not approved and is not already present in the clean combining-form queue.

The queue retains endpoint lemma, POS, lexical evidence and WordNet glosses, the exact affix classification and sources, MorphyNet source rows, and full source provenance.

## Safeguards

- A form-level classification does not validate an individual source-target relationship.
- A clean endpoint/edge validation result does not prove direct derivation.
- All selected edges remain pending and unapproved.
- Edges with existing validation warnings are left in their separate review paths.
- The script does not create, delete, or modify source graph relationships.
- No production vocabulary or app files are changed.

The generated JSON and Markdown report are included in the workflow artifact. This queue is intended to prioritize edge-by-edge review of common derivational suffixes and reviewed combining forms, without conflating affix classification with family approval.
