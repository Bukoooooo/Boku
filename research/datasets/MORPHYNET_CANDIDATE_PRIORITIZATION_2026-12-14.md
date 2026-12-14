# MorphyNet candidate prioritization — 2026-12-14

## Purpose

Provide a transparent review order for the MorphyNet candidate discovery pool. This is a queue-management aid, not an automated lexical-quality classifier and not an import decision.

## Signals

- **Existing Boku family-link status:** prioritize a word already in Boku vocabulary but not yet in a curated family. These entries may improve the family graph without increasing the vocabulary size.
- **Linguabase core match:** a weak discovery/familiarity signal only. The publisher describes Linguabase as a rich map rather than ground truth; core membership does not establish frequency, learner level, correctness, or derivational validity.
- **Outside-core:** retain for later review rather than discard. Absence from core is not evidence that a word is invalid.
- **Multiword:** separate for manual review because the current word-family UI and lexical candidate model are primarily single-word oriented.
- **Relation count:** retain as an evidence-navigation aid. Multiple rows from MorphyNet are not independent source confirmations.

## Priority bands

1. \`existing_boku_family_link\`: existing vocabulary entries not yet represented in a curated family.
2. \`linguabase_core_discovery\`: new single-word candidates also present in Linguabase core.
3. \`outside_core_discovery\`: new single-word candidates absent from Linguabase core.
4. \`manual_multiword_review\`: multiword candidates needing separate handling.

Within each band, the current implementation sorts by relation-row count descending, then normalized candidate spelling. This is deterministic and transparent, but not a claim that repeated MorphyNet relations are independent or that more relations mean a better learner word.

## Current snapshot results

- 91,580 unique candidate surfaces.
- 4,823 existing Boku vocabulary words awaiting family-link review.
- 22,114 new single-word candidates also in Linguabase core.
- 64,620 new single-word candidates outside Linguabase core.
- 23 multiword candidates for manual review.
- 26,940 total Linguabase-core matches (29.42%), including existing Boku words.

## Review requirements before any import

Every candidate still requires:
- valid English spelling and lexical status;
- learner suitability, register, frequency, and audience screening;
- POS and relation-direction review;
- genuine synchronic derivational relationship rather than inflection, etymological kinship, or accidental string similarity;
- affix/orthographic analysis;
- family coherence and duplicate checks;
- source attribution and CC BY-SA 3.0 share-alike compliance for MorphyNet-derived records.

Linguabase core is CC0 1.0, but its use here does not remove MorphyNet's separate CC BY-SA 3.0 obligations. MorphyNet's 2021 paper also reports 3% English derivation enrichment using CogNet, whose v2.0 release is licensed CC BY-NC-SA 4.0. The exact CogNet-enriched rows are not marked in the six-column English derivation file. Until those rows can be isolated or compatible permission is confirmed, treat the entire MorphyNet English derivation export as distribution-gated; UniMorph's near-identical derivation export is not a clean independent substitute.

## Automation boundary

The ranking script writes a research-only CSV and summary. It does not edit production vocabulary, family groups, website code, or the main branch. No automatic import is enabled.


## Refined anchor-aware policy

The earlier four-band grouping has been superseded by a six-band policy that distinguishes a direct link to one of Boku's curated family words from a link only to a vocabulary entry.

1. \`existing_word_curated_family_link\`: existing Boku word directly linked to a curated family anchor.
2. \`new_word_curated_family_extension\`: new-to-Boku candidate directly linked to a curated family anchor.
3. \`existing_word_vocabulary_relation_review\`: existing Boku word linked only to a vocabulary-only anchor; decide whether a new family root/group is warranted.
4. \`linguabase_core_discovery\`: new candidate found in Linguabase core without a direct curated-family anchor.
5. \`outside_core_discovery\`: new candidate outside core without a direct curated-family anchor.
6. \`manual_multiword_review\`: multiword candidate requiring separate treatment.

Latest snapshot:
- 49 existing Boku words have direct curated-family anchor evidence.
- 1,702 new candidate words directly extend at least one curated family anchor.
- 4,774 existing Boku words are linked only to vocabulary-only anchors.
- 21,658 new candidates are in Linguabase core without a curated-family anchor.
- 63,374 new candidates are outside core without a curated-family anchor.
- 23 multiword candidates remain in manual review.

A candidate may have both curated-family and vocabulary-only anchor types; counts by anchor type can therefore overlap. The six priority-band counts are mutually exclusive and sum to the 91,580 unique candidate surfaces.

The full details and provenance are in \`DATASET_INTEGRATION_FINDINGS_2026-12-14.md\`. No candidate is automatically accepted.


## Possible-inflection flags

The relation-level queue and unique candidate index also carry conservative morphology-review flags for common potentially inflectional patterns (\`-s/-es\`, \`-ed\`, \`-ing\`, adjective \`-er/-est\`). These are flags only: no source row is removed or relabeled. A flagged row needs review before family inclusion, and an unflagged row is not thereby proven derivational. This heuristic is not a comprehensive inflection detector.


## Open English WordNet headword signal

The latest ranking pass also records whether a candidate surface occurs as an Open English WordNet headword. This is lexical attestation only. It does not prove that the MorphyNet edge is derivational, that the sense matches, or that the candidate belongs in the same learner-facing family. OEWN is licensed CC BY 4.0 with underlying Princeton WordNet terms; the private mirror snapshot is pinned for reproducibility, but the upstream OEWN release year/version remains to be pinned.

Current snapshot: 19,489 of 91,580 candidate surfaces match an OEWN headword (21.28%). Of these, 2,476 are outside Linguabase core but are present in OEWN. The remaining 60,898 candidates match neither Linguabase core nor OEWN headwords. These signals must not be treated as independent derivational votes.


## OEWN part-of-speech comparison

The pipeline now records the candidate endpoint POS separately from the relation's source and target POS, then compares it with OEWN's POS buckets. The current snapshot yields 18,698 matches, 764 mismatches, 72,099 candidates with no OEWN headword, and 19 not-comparable cases. A mismatch is a manual-review signal, not an automatic rejection; an absent OEWN headword is not proof that a word is invalid.


## OEWN derivation-link corroboration

Sense-level OEWN derivation links were compared with MorphyNet relation pairs. The current snapshot has 7,804 matching relation rows and 7,158 candidate words with at least one matching relation. Only 99 unique candidates have a matching OEWN derivation edge that is specifically anchored to an existing curated family word (13 existing Boku words and 86 new candidates), across 33 of the 40 family groups.

The ranked output distinguishes any OEWN derivation match from a match on a curated-family anchor:
- \`oewn_derivation_pair_match\`: some relation involving the candidate matched an OEWN derivation link.
- \`oewn_derivation_curated_family_match\`: the matching relation itself is anchored to a curated family word.
- \`oewn_derivation_matched_family_bases\`: the actual Boku family group(s) connected by the matching relation.

This distinction prevents a vocabulary-only edge from being mistaken for corroboration of a specific existing family. OEWN relation matches remain review evidence only, and inflection-risk flags still apply.


## Public-output restriction for CogNet-tainted derivations

The source export policy now separates local research JSONL from public aggregate fingerprints:

- MorphyNet derivations and UniMorph's near-identical derivation reformat remain available for local research and human review.
- Public endpoint and relation-pair fingerprints are withheld for both derivation sources because the CogNet-enriched portion cannot currently be isolated.
- UniMorph inflection remains a separate feature lineage and is not blocked by this CogNet derivation gate.
- These restrictions do not approve any candidate for Boku or resolve the underlying CC BY-NC-SA 4.0 compatibility question.

The policy is regression-tested in [workflow 49262168771](https://github.com/Bukoooooo/Boku/actions/runs/49262168771).
