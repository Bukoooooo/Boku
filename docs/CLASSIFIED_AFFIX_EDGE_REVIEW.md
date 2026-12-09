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


## First automated triage results

The first clean queue contains 6,799 edges across 31 suffix/final-combining-form labels. The conservative POS-aware rules produced:

- 5,392 likely derivational formation candidates.
- 991 requiring sense or immediate-base review.
- 412 left pending because no conservative rule matched.
- 4 flagged as likely inflectional/non-derivational, all from the adjective-to-adjective `-er` comparative pattern.

All 6,799 human decisions remain pending. Zero edges are approved. These are automated preliminary classifications based on reviewed affix functions and POS transitions, not manual validation of every target meaning or derivational path. The source rows and lexical evidence remain available for the next human review stage.


## Expanded queue after common-prefix classifications

The affix inventory now has 93 form-level classifications across 59 prefix labels and 34 suffix labels. The clean classified-affix queue has expanded to 8,857 edge records:

- 6,799 suffix/final-combining-form edges.
- 2,058 ordinary-prefix edges.

Updated conservative automated triage:

- 6,759 likely derivational formation candidates.
- 1,201 sense-review cases.
- 893 pending because no conservative POS/function rule matched.
- 4 likely inflectional/non-derivational comparative-`-er` cases.

Within the 2,058 prefix edges specifically, 1,367 are likely candidates, 210 need sense review, and 481 remain pending. All 8,857 human decisions remain pending and zero edges are approved. The queue and triage passed CI in run `48295466555`.


## Expanded inventory after second suffix batch and scientific-prefix additions

The complete affix inventory now contains 186 reviewed form labels: 109 prefix labels and 77 suffix labels. There are 1,576 unclassified labels still pending future research.

The clean classified-affix queue now contains 10,205 edge records:

- 7,787 suffix/final-combining-form edges.
- 2,418 ordinary-prefix/initial-combining-form edges.

The latest conservative triage snapshot reports:

- 7,153 likely derivational formation candidates.
- 1,694 sense-review cases.
- 1,353 pending because no conservative rule matched.
- 5 likely inflectional/non-derivational cases.

All 10,205 human decisions remain pending. Zero edges are approved. The queue, form overlays, and generic decision compiler passed CI in run `48297349009`.


## Medical/scientific combining-form expansion

The form inventory now contains 216 reviewed labels: 139 prefix labels and 77 suffix labels. The latest batch added 30 medical/scientific combining forms including `sero-`, `histo-`, `pharmaco-`, `vaso-`, `lipo-`, `patho-`, `onco-`, `hemo-`, `hepato-`, and `milli-`. The clean classified-affix queue now contains 10,251 edges.

Updated automated triage: 7,153 likely derivational candidates, 1,694 sense-review cases, 1,399 pending, and 5 likely inflectional/non-derivational. All 10,251 human decisions remain pending; zero edges are approved. CI passed in run `48298154077`.


## Latest numerical and technical expansion

The affix inventory now contains 269 reviewed labels: 190 prefix labels and 79 suffix labels. The clean classified-affix queue contains 10,555 edge records, with 7,909 suffix/final-combining-form edges and 2,646 prefix/initial-combining-form edges.

The current conservative triage snapshot is 7,184 likely derivational candidates, 1,847 sense-review cases, 1,519 pending, and 5 likely inflectional/non-derivational. All 10,555 human decisions remain pending and zero edges are approved. The full workflow passed in run `48299328858`.


## Geographic and free-compound-element expansion

The latest overlay contains 281 reviewed affix labels: 199 prefix labels and 82 suffix labels. The clean classified-affix queue now contains 10,644 edges (7,974 suffix/final-combining-form and 2,670 prefix/initial-combining-form edges).

Current automated triage: 7,184 likely derivational candidates, 1,847 sense-review cases, 1,608 pending, and 5 likely inflectional/non-derivational. The new geographic, historical, and free-compound-element labels are deliberately left pending where no conservative edge rule exists. All human decisions remain pending; zero edges approved. CI passed in run `48300010321`.


## Sixth suffix and fifth prefix batch validated

The reviewed inventory now covers 316 labels: 229 prefix labels and 87 suffix labels. The clean classified-affix queue contains 10,693 edges, with 7,987 suffix/final-combining-form edges and 2,706 prefix/initial-combining-form edges.

Automated triage currently reports 7,184 likely derivational candidates, 1,924 sense-review cases, 1,580 pending, and 5 likely inflectional/non-derivational. The new `-an`, `-ie`, `-s`, `-wide`, `-free`, `-wear`, `-gate`, and `-most` suffix classifications are distinguished by function, including inflectional and compound-forming patterns. All human decisions remain pending; zero edges are approved. CI passed in run `48300743092`.
