# High-priority affix edge-review pilot plan

Date: 2026-12-11  
Branch: `research/word-family-expansion-2026-12-09`

## Purpose

Define a first human edge-review pilot using the already reviewed affix-form inventory. The pilot prioritizes useful, familiar English patterns while testing the most common sources of false family links.

This is a review plan only. It does not approve any edge. All listed affix records remain pending in the source inventory.

## Pilot affixes

### Prefixes

| Form | Current form classification | Main sense distinction | POS patterns in inventory | Pilot concern |
|---|---|---|---|---|
| `un-` | Multisense prefix | Adjective negation/opposition versus verbal reversal/removal | adjective→adjective; verb→verb | Same letters, different function; inspect the base and target meanings |
| `re-` | Multisense prefix | Again versus back/return | verb→verb; noun→noun | Exclude accidental initial re- and lexicalized forms |
| `pre-` | Temporal prefix | Before, earlier than, in advance | noun→noun; adjective→adjective | Check actual temporal meaning and immediate base |
| `dis-` | Multisense prefix | Negation/opposition, reversal, removal, separation | verb→verb; noun→noun; adjective→adjective | Do not assign one gloss to every edge |

### Suffixes

| Form | Current form classification | Main function | POS patterns in inventory | Pilot concern |
|---|---|---|---|---|
| `-ness` | Derivational suffix | Abstract state/quality noun | adjective→noun | Usually clear, but verify base adjective and sense |
| `-ment` | Derivational suffix | Action/process/result noun | verb→noun | Check immediate verb base and lexicalized results |
| `-able` | Derivational suffix | Capability/suitability adjective | verb→adjective | Spelling changes and alternate bases |
| `-less` | Derivational suffix | Without/lacking adjective | noun→adjective | Confirm semantic privation and base noun |
| `-ful` | Derivational suffix | Full of/characterized by adjective; measure/container noun | noun→adjective; noun→noun | Separate the adjectival and measure/container senses |
| `-tion` | Multisense abstract noun-forming suffix | Action, process, state, condition, result | verb→noun; noun→noun | Stem allomorphy, Latinate bases, and distinction from -ation, -sion, -ion |

## Why these ten forms

The forms are common and pedagogically useful, and their reviewed records already contain explicit sense notes and POS expectations. The set intentionally includes:
- Clearer derivational patterns (`-ness`, `-ment`, `-less`).
- Multisense prefixes (`un-`, `re-`, `dis-`).
- Spelling/allomorphy challenges (`-able`, `-tion`).
- A suffix with two distinct POS/meaning patterns (`-ful`).

This pilot tests the approval process across different morphological behaviors rather than selecting forms only by raw source frequency.

## Edge-review worksheet

For each candidate source→target edge, reviewers should record:

1. Exact source and target forms, plus stable edge ID and all source-row IDs.
2. Source POS and target POS from the source record, not guessed from the spelling.
3. Affix form and the specific sense used in this word.
4. Whether the target is formed from the proposed immediate source, or whether an intermediate form is required.
5. Whether spelling changes/allomorphy are documented and correctly explained.
6. Whether the target meaning matches the proposed derivation.
7. Whether both endpoints have lexical evidence, with source/version.
8. Whether the relationship is derivation, inflection, compound formation, a layered sequence, or unresolved.
9. Whether the word is common and useful enough for the default learner-facing WordCard list.
10. Decision: pending, review required, approved for WordCard, rejected, or quarantined; include reviewer notes.

## Special tests to include

- **Prefix homography:** compare a genuine `un-` negative adjective with a genuine `un-` reversal verb. Confirm the sense is attached to the individual edge, not only the affix label.
- **Lexicalized initial string:** include words that begin with `re` or `dis` but are not synchronically formed by the proposed prefix.
- **Immediate-base test:** include a layered `-able + -ly` example such as `acceptable → acceptably`; do not approve `accept → acceptably` as a direct `-ably` derivation.
- **Spelling-change test:** include a valid `-able` or `-tion` formation with a stem change and require a documented analysis.
- **Suffix sense test:** include `spoonful` and an adjective such as `hopeful`; do not force both into the same meaning.
- **Inflection boundary test:** include a surface ending such as `-ed` or `-ing` and confirm it is routed to the inflection feature rather than derivational family display.

## Sampling and review sequence

1. Generate the candidate edge queue for these ten affixes from the exact same workflow artifact and source revision used by the current validation audit.
2. Group by affix, source POS, target POS, and validation status.
3. Take a stratified sample that includes lexical-support candidates, review-required records, spelling-anomaly flags, and multiple-parent targets.
4. Review every sampled edge independently. Do not approve an entire affix batch based on a few positive examples.
5. Record decisions in the dedicated edge-decision file with provenance intact.
6. Re-run validation and compare the decisions against the rubric before expanding to more affixes.

The previous workflow artifact is a historical checkpoint and may expire. Before executing the sample, confirm that a current reproducible artifact can be generated from the research branch. Do not substitute guessed counts or reconstruct missing source rows from summaries.

## Acceptance criteria for the pilot

- Every decision points to an exact source edge and source-row provenance.
- A valid affix form does not automatically approve its edges.
- Multisense affix meanings are recorded per edge where necessary.
- Layered formations identify the immediate base correctly.
- Inflection, compound formation, and derivation are not mixed.
- Multiple parents are preserved as separate candidate paths.
- No candidate is approved solely by lexical attestation or surface concatenation.
- Only explicitly reviewed and approved edges become WordCard-eligible.

## Execution update

The ten-affix pilot has now been sampled from the complete derivation review queue produced by successful workflow run #1066. The reproducible target-centred sample, current population counts, sampling strata, and provenance are documented in [the sample execution report](2026-12-11-affix-review-sample-execution.md). The sample is a review workload only. No human decisions or approvals have been made.

No application data, `main`, or live deployment was changed.
