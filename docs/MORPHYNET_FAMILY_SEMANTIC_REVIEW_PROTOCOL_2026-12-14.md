# MorphyNet Family Candidate Semantic Review Protocol

Date: 2026-12-14  
Branch: `research/dataset-integration-2026-12-12`  
Scope: the 93-row strict shortlist with no candidate-side sense-POS conflict flag.

## Purpose and status

This protocol defines the next human-review pass. The 93 rows are **not approved family links**. A clean sense-POS comparison means only that the candidate-side OEWN sense POS did not trigger the specific conflict/mixed/unmapped flags used by the preceding audit. It does not establish that the senses are equivalent, that the proposed direction is correct, or that the relation is derivational.

No vocabulary additions, family links, production changes, or licence approvals are authorized by this protocol.

## Required decision sequence

Review each proposed relation independently. Do not infer that one accepted relation validates other members of the same spelling cluster or family group.

1. **Confirm the lexical items.** Check the exact lemma, part of speech, spelling variant, and relevant sense for the proposed base, anchor, and candidate. Do not silently merge homographs, regional variants, archaic forms, or distinct lemmas.
2. **Establish the morphological operation.** Identify the actual operation: prefixation, suffixation, conversion/zero derivation, compounding, back-formation, or another explicitly described process. If the operation cannot be stated with evidence, hold or reject.
3. **Separate derivation from inflection.** Number, tense, person, case, degree, participial form, and other grammatical inflections are not new derivational family members. If the relation is only inflectional, reject it as a family link under the current Boku policy.
4. **Check direction.** State which item is the morphological base and which is derived. Do not assume the source-to-target order in a dataset is the linguistic direction. If multiple analyses are plausible, hold.
5. **Check semantic continuity.** Compare the relevant definitions and usage, not just shared roots, spelling, or broad topical similarity. The candidate should have a defensible meaning relationship to the proposed base under the stated derivational process. Unrelated homographs and accidental lookalikes fail.
6. **Check part-of-speech compatibility.** The base and derived item may legitimately have different POS, but the change must be plausible for the identified process. A matching POS label alone is not evidence of derivation.
7. **Check independent evidence and provenance.** Record which source supports the form, relation, sense, and direction separately. MorphyNet and UniMorph derivation exports are not independent corroboration where their directed pairs are identical. OEWN headword presence or glosses are context, not proof of a derivational edge. The review enrichment now retains the OEWN synset ID and member sense key where supplied, but it still gathers multiple lemma senses and does not automatically select the semantically correct sense. Reviewers must inspect the linked synset and sense context rather than treating a gloss match as validation.
8. **Check Boku family suitability.** Confirm that the relationship is useful and appropriately narrow for a learner-facing word family. Avoid broad semantic associations, mere synonymy, and chains whose intermediate derivation is unsupported.

## Decision labels

- `accept`: all required linguistic checks pass, with a cited evidence trail and no unresolved ambiguity.
- `hold`: potentially valid, but sense, direction, morphology, provenance, or evidence remains uncertain.
- `reject_inflection`: the proposed link is grammatical inflection rather than derivation.
- `reject_semantic`: the meanings/senses do not support the proposed family relationship.
- `reject_morphology`: no defensible derivational operation or direction is established.
- `reject_identity_or_variant`: duplicate lemma, spelling variant, or identity relation rather than a new derivational member.
- `reject_insufficient_evidence`: evidence is too weak to support inclusion.
- `needs_rights_review`: linguistic review may be positive, but rights/provenance must be resolved before any product use.

A reviewer must not use `accept` to bypass the separate source-rights gate. If rights are unresolved, the record remains ineligible for product import.

## Minimum evidence to record

For every decision, record:
- proposed base, anchor and candidate identifiers from the private worksheet;
- selected sense or sense-key for each relevant item, where available;
- base POS and candidate POS;
- relation label and direction;
- affix or morphological operation, including zero derivation where applicable;
- concise semantic rationale grounded in the selected senses;
- source name and locator for each claim (lexical form, sense, relation, direction);
- decision label, reviewer, date, and any unresolved concern.

Do not copy private source definitions or row-level worksheets into public GitHub artifacts. Public summaries must remain aggregate-only.

## Automatic hold / reject triggers

Hold rather than accept when:
- multiple candidate senses produce different POS or meaning analyses;
- OEWN definitions are missing, too broad, or not clearly the relevant sense;
- relation endpoints or direction are incomplete;
- an affix label is ambiguous or does not match the proposed form;
- the apparent relationship could be inflection, compounding, clipping, borrowing, or a spelling coincidence;
- the only apparent corroboration is a duplicated MorphyNet/UniMorph edge;
- provenance or distribution rights are unresolved.

Reject the family link when the evidence establishes inflection only, unrelated homography, spelling resemblance without derivation, synonymy without derivation, or a semantic mismatch.

## Current review boundary

The previous shortlist impact audit found 97 strict shortlist rows: 93 without the specific sense-POS conflict flag and 4 held for candidate-side POS conflict. This protocol applies only to the 93-row no-conflict worksheet. It does not resolve the four held cases or the larger 922-row sense-POS review queue.

## Release gate

No relation may be promoted to Boku's production vocabulary or family database until all of the following are independently satisfied:

- human linguistic decision is `accept`;
- source provenance and licensing/distribution review is cleared for the exact data and transformation;
- attribution and notice requirements are met;
- duplicate, direction, and schema validations pass;
- product-owner approval is recorded.

Passing automated tests or appearing in a no-conflict worksheet is never a substitute for these gates.
