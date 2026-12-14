# Boku family review decision process — 2026-12-14

## Scope

This process applies to candidate-to-existing-family links generated from the pinned MorphyNet source and cross-checked with Linguabase and Open English WordNet. It is a research review workflow only. No decision file is imported into production automatically.

The generated template contains one row per candidate/family-base membership, not one row per unique word. A word linked to two existing family groups appears twice and must be reviewed separately for each group.

## Decision values

- \`accept_derivational\`: accept the candidate into the stated family after confirming it is a useful synchronic derivation.
- \`reject_inflection\`: reject because the relation is inflectional or grammatical rather than a derivational family member.
- \`reject_non_derivational\`: reject because the relation is etymological, semantic, orthographic, or otherwise not a suitable derivational family link.
- \`reject_lexical\`: reject because the candidate is not a suitable English lexical item for Boku.
- \`ambiguous\`: retain for further research; explain the ambiguity.
- \`defer\`: do not decide yet; explain what evidence is missing.

## Required fields

Every decided row must include:
- \`review_decision\`
- \`reviewed_by\`: a reviewer identifier or handle
- \`reviewed_at\`: ISO 8601 timestamp

For \`accept_derivational\`:
- \`accepted_family_base\` must exactly equal the reviewed \`family_base\`.
- \`decision_evidence\` must explain the derivational relationship, including POS and affix/orthographic reasoning where relevant.
- If a possible-inflection flag is present, set \`override_inflection_flag=true\` and explain why the form is lexicalized/derivational rather than an inflection.
- If OEWN POS status is \`mismatch\`, explain the mismatch in \`reviewer_notes\`.

For rejection decisions, provide evidence or reviewer notes. For \`ambiguous\` and \`defer\`, reviewer notes are required. Multiword candidates cannot be accepted into the current single-word family groups.

## Evidence interpretation

- MorphyNet provides the relation candidate and source POS/morpheme evidence; its CC BY-SA 3.0 attribution and share-alike obligations remain attached. Its English derivation file also has an unresolved CogNet v2.0 historical dependency (CC BY-NC-SA 4.0); the exact enriched rows are not identified. Human review does not clear redistribution rights, and no accepted row may be publicly redistributed until this dependency is resolved.
- OEWN headword presence is lexical attestation, not proof of the relation.
- OEWN derivation-pair matches are independent relation evidence, but still not automatic acceptance.
- Linguabase core/familiarity metadata is a weak familiarity signal, not a correctness or learner-level label.
- Possible-inflection flags are conservative heuristics. A flagged candidate may be accepted only with an explicit override and explanation; an unflagged candidate still requires manual morphology review.
- OEWN POS status is strict: `match` means every candidate POS observed in the family group is represented in OEWN; `partial_match` means only some are represented; `mismatch` means none are represented. A partial match is not a full match and is excluded from the strict OEWN-confirmed shortlist. The index also records POS values from the exact relation edge(s) that match an OEWN derivation pair (`oewn_derivation_matched_pos_values` and `oewn_derivation_matched_pos_status`). The strict shortlist requires both the full family-group all-POS match and the matched-edge POS match, plus a direct family-base relation match and no common inflection-pattern flag. Both partial and full disagreements remain review signals, not automatic rejection.
- Relation counts are evidence-navigation aids, not independent votes.

## Validation

Run:

\`\`\`bash
python research/datasets/validate_family_review_decisions.py \\
  --decisions path/to/completed-family-review-decisions.csv \\
  --group-index path/to/morphynet-curated-family-review-index.csv
\`\`\`

The validator checks the exact candidate/family pair against the current group index, supported decision values, reviewer identity/timestamp, evidence requirements, inflection overrides, POS mismatch notes, and single-word acceptance. It writes a JSON summary and exits nonzero if any row fails.

## Production boundary

A valid review file is still only a human-reviewed proposal. A separate, explicitly approved change must create any proposed family patch, and a further review must validate it. This tool never modifies \`vocabulary.json\`, \`word-families.json\`, the website, or \`main\`.


## Strict priority worksheet

The build also creates a smaller \`family-review-priority-shortlist.csv\` containing only candidate/family rows with a direct OEWN derivation match on that exact family base, a matching OEWN POS, and no common inflection-pattern flag. The refreshed pinned-source build (run 49275532208, commit 4ed5d0949728e4c4538ed37be2002ce4feed5abd) produced 97 strict shortlist rows across 33 groups. The 76-row figure in an earlier note was not reproduced and is superseded by this refreshed output. The build completed queue generation and definition enrichment, but private publication failed safely because the existing archive path already contained different bytes. A versioned immutable archive path is now being used for the next build. These rows still require human review and the same decision/validator rules as the full worksheet.


The latest artifact also includes up to three candidate definitions, up to two definitions for each exact matched anchor, and up to two family-base definitions from Open English WordNet. These glosses are sense context only and do not replace human review.


The strict worksheet is sorted by Linguabase's publisher familiarity rank (lower rank first), then family base and candidate word. This is only a weak review-ordering signal, not a frequency or CEFR rating. Every one of the 97 rows in the latest successful versioned build has candidate and matched-anchor definitions from OEWN.


The review rows are family-scoped. Each candidate/family row contains the exact MorphyNet source/target edge(s), POS values, morphemes, affix types, anchor words, and family-specific morphology/POS checks. Do not treat another family row for the same candidate as evidence for this group.
