# Classified-affix automated triage spot-check

Date: 2026-12-12

Status: audit of generated automated assessments only. This document does not constitute a human decision or approve/reject any edge.

## Queue snapshot

The successful workflow generated a clean classified-affix review queue of 12,688 edges. Its preliminary automated assessments are:

| Automated assessment | Count |
|---|---:|
| likely valid derivational formation | 8,185 |
| needs sense review | 2,626 |
| pending | 1,863 |
| likely inflectional or non-derivational | 13 |
| likely wrong analysis | 1 |

All **12,688** records remain `human_review_status=pending`. Edge approvals: **0**. Production approvals: **0**.

## High-confidence exclusion candidates

The 13 records placed in the automated `likely_inflectional_or_non_derivational` bucket are:

| Source | Target | Surface label | Automated rationale |
|---|---|---|---|
| forgive | forgiven | `-n` | irregular past participle |
| could | couldn't | `-n't` | negative contraction |
| did | didn't | `-n't` | negative contraction |
| does | doesn't | `-n't` | negative contraction |
| had | hadn't | `-n't` | negative contraction |
| has | hasn't | `-n't` | negative contraction |
| ought | oughtn't | `-n't` | negative contraction |
| shall | shan't | `-n't` | negative contraction |
| should | shouldn't | `-n't` | negative contraction |
| was | wasn't | `-n't` | negative contraction |
| would | wouldn't | `-n't` | negative contraction |
| owe | ought | `-t` | historically an irregular form/lexicalized modal, not a productive suffix |
| shall | shalt | `-t` | archaic second-person singular inflection |

These are strong candidates for a separate inflection/contraction lane, not derivational-family edges. They are not removed or decided by this spot-check. If later human review confirms them, retain the source rows and record an explicit decision with rationale.

## Single likely-wrong-analysis candidate

- Edge: `edge:34ceb089b424a747388b`
- Proposed relationship: `abduce → abduct` with suffix `-t`
- Source row: 224341
- Automated assessment: `likely_wrong_analysis`, high confidence.
- Rationale: the proposed productive `-t` derivation is misleading. The cited etymological account treats `abduct` as probably a back-formation from `abduction`, while comparing it historically with `abduce`. Relatedness does not establish the proposed direction or suffixation.
- Reference: [Online Etymology Dictionary, abduct](https://www.etymonline.com/word/abduct).

This should be reviewed as a direction/analysis issue, not treated as proof that the words are unrelated.

## Interpretation of the larger buckets

- `likely_valid_derivational_formation` is a conservative form/POS triage label. It does not confirm the exact sense, lexicalization, or intended source-to-target direction in every case.
- `needs_sense_review` explicitly requires a contextual decision; polysemous prefixes such as `arch-` are a typical reason.
- `pending` means the rules intentionally declined to infer validity.
- Automated labels must never be copied into the human-decision field or treated as production approval.

## Recommended review order

1. Human-review the 13 likely inflectional/contraction cases and the single direction-analysis anomaly, preserving them in their own decision lane if confirmed.
2. Review the 2,626 sense-sensitive cases in affix-specific batches, beginning with affixes whose senses can be defined narrowly.
3. Review the 8,185 likely-formation cases in bounded samples, checking exact lexical sense, POS, direction, and independent lexical evidence rather than accepting the automated label wholesale.
4. Leave the 1,863 pending cases pending until a defensible rule or source is available.

No decisions, approvals, production data, or source evidence were changed by this spot-check.
