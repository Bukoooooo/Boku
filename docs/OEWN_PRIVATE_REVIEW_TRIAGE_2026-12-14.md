# OEWN private review queue: aggregate triage

Generated from the private Hugging Face review packet. This public report contains aggregate counts only, with no lexical forms, record IDs, definitions, or row samples.

## Queue summary

| Measure | Count |
|---|---:|
| Total rows | 2201 |
| Removed | 1407 |
| Added | 794 |
| Sense-level | 1955 |
| Synset-level | 246 |
| All pending review | true |

## Prioritized private reviewer packet

- Total items: 81
- new_derivation_candidate: 58
- relation_schema_exception: 4
- unmatched_exemplifies_source_sense: 19
- All decisions blank and pending: true

## Relation schema review flags

- similar|unexpected_pos_pair|v->v: 4
Rules are conservative review heuristics based on common OEWN relation signatures; flagged rows require source-level inspection and are not declared invalid.

## Derivation links vs curated families

- added_pairs: 8
- pairs_matching_existing_curated_family: 0
- pairs_not_matching_existing_curated_family: 29
- pairs_with_boku_anchor: 29
- removed_pairs: 21
- unique_derivation_pairs: 29

Deduplicates reciprocal derivation edges by unordered sense-ID pair; checks synset member forms against existing word-families.json groups, anchored by Boku terms. Aggregate only; not an approval decision.

## Exemplifies target migration audit

- source_senses_with_old_and_new_targets: 512
- identical_target_synset_sets: 512
- partially_overlapping_target_synset_sets: 0
- disjoint_target_synset_sets: 0
- old_only_source_senses: 9
- new_only_source_senses: 10
- old_source_sense_count: 521
- new_source_sense_count: 522
- interpretation: Matching uses the 2025 removed target sense's associated synset ID against the 2026 added target synset ID; counts are source-sense-level, not a judgment that a relation is semantically correct.

## Inverse-pair consistency

**hypernym_hyponym**
- added|both_inverse_directions_present: 58
- added|unique_semantic_pairs: 58
- removed|both_inverse_directions_present: 35
- removed|unique_semantic_pairs: 35
**entails_inverse**
- added|both_inverse_directions_present: 1
- added|unique_semantic_pairs: 1
- removed|both_inverse_directions_present: 1
- removed|unique_semantic_pairs: 1
**exemplifies_inverse**
- added|one_direction_only: 623
- added|unique_semantic_pairs: 623
- removed|both_inverse_directions_present: 622
- removed|unique_semantic_pairs: 622
**domain_topic_inverse**
- added|both_inverse_directions_present: 5
- added|unique_semantic_pairs: 5
**symmetric_relations**
- also|added|both_directions_present: 7
- also|added|unique_pairs: 7
- also|removed|both_directions_present: 3
- also|removed|unique_pairs: 3
- derivation|added|both_directions_present: 8
- derivation|added|unique_pairs: 8
- derivation|removed|both_directions_present: 21
- derivation|removed|unique_pairs: 21
- similar|added|both_directions_present: 2
- similar|added|unique_pairs: 2
- similar|removed|both_directions_present: 14
- similar|removed|unique_pairs: 14

## Symmetric relation pair consistency

- also|added|both_directions_present: 7
- also|added|unique_pairs: 7
- also|removed|both_directions_present: 3
- also|removed|unique_pairs: 3
- derivation|added|both_directions_present: 8
- derivation|added|unique_pairs: 8
- derivation|removed|both_directions_present: 21
- derivation|removed|unique_pairs: 21
- similar|added|both_directions_present: 2
- similar|added|unique_pairs: 2
- similar|removed|both_directions_present: 14
- similar|removed|unique_pairs: 14

## Counts by relation

- agent: 4
- also: 20
- derivation: 58
- domain_topic: 5
- entails: 2
- event: 11
- exemplifies: 1245
- has_domain_topic: 5
- hypernym: 93
- hyponym: 93
- is_entailed_by: 2
- is_exemplified_by: 622
- pertainym: 4
- result: 1
- similar: 32
- undergoer: 4

## Relation and change direction

- agent|added: 1
- agent|removed: 3
- also|added: 14
- also|removed: 6
- derivation|added: 16
- derivation|removed: 42
- domain_topic|added: 5
- entails|added: 1
- entails|removed: 1
- event|added: 4
- event|removed: 7
- exemplifies|added: 623
- exemplifies|removed: 622
- has_domain_topic|added: 5
- hypernym|added: 58
- hypernym|removed: 35
- hyponym|added: 58
- hyponym|removed: 35
- is_entailed_by|added: 1
- is_entailed_by|removed: 1
- is_exemplified_by|removed: 622
- pertainym|added: 2
- pertainym|removed: 2
- result|removed: 1
- similar|added: 4
- similar|removed: 28
- undergoer|added: 2
- undergoer|removed: 2

## Relation and POS pair

- agent|v->n: 4
- also|a->a: 14
- also|v->v: 6
- derivation|a->n: 1
- derivation|a->v: 1
- derivation|n->a: 1
- derivation|n->v: 27
- derivation|v->a: 1
- derivation|v->n: 27
- domain_topic|n->n: 4
- domain_topic|r->n: 1
- entails|v->v: 2
- event|v->n: 11
- exemplifies|a->n: 122
- exemplifies|n->n: 812
- exemplifies|r->n: 10
- exemplifies|s->n: 3
- exemplifies|v->n: 298
- has_domain_topic|n->n: 4
- has_domain_topic|n->r: 1
- hypernym|n->n: 78
- hypernym|v->v: 15
- hyponym|n->n: 78
- hyponym|v->v: 15
- is_entailed_by|v->v: 2
- is_exemplified_by|n->a: 59
- is_exemplified_by|n->n: 406
- is_exemplified_by|n->r: 5
- is_exemplified_by|n->s: 3
- is_exemplified_by|n->v: 149
- pertainym|a->n: 4
- result|v->n: 1
- similar|a->a: 14
- similar|a->s: 7
- similar|s->a: 7
- similar|v->v: 4
- undergoer|v->n: 4

## Relation and endpoint-type pair

- agent|sense->sense: 4
- also|sense->sense: 6
- also|synset->synset: 14
- derivation|sense->sense: 58
- domain_topic|synset->synset: 5
- entails|synset->synset: 2
- event|sense->sense: 11
- exemplifies|sense->sense: 622
- exemplifies|sense->synset: 623
- has_domain_topic|synset->synset: 5
- hypernym|synset->synset: 93
- hyponym|synset->synset: 93
- is_entailed_by|synset->synset: 2
- is_exemplified_by|sense->sense: 622
- pertainym|sense->sense: 4
- result|sense->sense: 1
- similar|synset->synset: 32
- undergoer|sense->sense: 4

## Coverage and data quality

- rows_with_boku_term: 2201
- affected_term_memberships: 2393
- rows_with_multiple_boku_terms: 146
- exemplifies_rows: 1245

All individual review decisions remain unchanged. This report does not approve, reject, or import any relation.

## Private reviewer materials and validation

The prioritized packet is stored only in the private Hugging Face dataset repository:

- [Private prioritized review packet](https://huggingface.co/datasets/Gwizdo/Boku-Datasets/blob/research-oewn-relation-review-2026-12-14/review-queues/oewn-priority-review-2026-12-14-v2.json)
- [Private reviewer decision guide](https://huggingface.co/datasets/Gwizdo/Boku-Datasets/blob/research-oewn-relation-review-2026-12-14/review-guides/oewn-relation-review-guide-2026-12-14.md)

The packet contains 81 items: 58 derivation rows, 4 relation-schema exceptions, and 19 unmatched exemplifies source-sense items. All decisions are blank and pending. The previous unversioned priority file is superseded; use the v2 packet linked above.

A decision validator now checks allowed outcomes, rationale, and evidence requirements for accepted items. Current validation: 81 pending, 0 issues. It publishes aggregate-only results and never prints raw rows or reviewer names.

- Validator workflow: https://github.com/Bukoooooo/Boku/actions/runs/49249425165
- Validator artifact: https://github.com/Bukoooooo/Boku/actions/runs/49249425165/artifacts/16733187100
- Latest triage workflow: https://github.com/Bukoooooo/Boku/actions/runs/49249341116
- Latest triage artifact: https://github.com/Bukoooooo/Boku/actions/runs/49249341116/artifacts/16733180213
- Unit tests: 11 passed in the latest triage run.

The private packet is not included in public GitHub artifacts. The validator workflow can be run again after private reviewer decisions are entered.
