# OpenGloss 522 priority candidate batch

Date: 2026-12-20
Target branch: development/vocabulary-expansion-pilot-2026-12-20
Status: STAGED FOR EDITORIAL REVIEW. NOT PRODUCTION VOCABULARY.

The accompanying review artifact is the 522-row file Boku_OpenGloss_522_Priority_Review_Candidates.csv supplied in this project conversation. It contains the complete candidate headwords, candidate parts of speech, original source-definition candidates, OEWN POS-match flag, priority tier, relationship-evidence counts, related Boku headwords, review status, and source attribution.

## Important import rule

Do not append these records directly to vocabulary.json or word-families.json as approved WordCards. The export itself marks every record UNREVIEWED_NOT_APPROVED. OpenGloss is synthetic lexical content, and the first available gloss is not necessarily the best learner-facing sense. The batch includes technical, domain-specific, and mismatched senses. Each headword, POS, definition, and family relation must be reviewed independently.

## Source and licence

- OpenGloss v1.3, Michael J. Bommarito II, CC BY 4.0.
- MorphyNet derivational corroboration: Batsuren et al., SIGMORPHON 2021, CC BY-SA 3.0.
- Open English WordNet lexical/POS cross-check: CC BY 4.0, with Princeton WordNet attribution.

## Next processing steps

1. Deduplicate all 522 headwords against the target branch vocabulary and family database.
2. Select the correct general-English sense for each headword, retaining source glosses for audit.
3. Normalize POS to the Boku WordCard schema.
4. Exclude invalid, duplicate, inflection-only, or unsuitable entries.
5. Keep derivational relationships as evidence-backed proposals until reviewed.
6. Export accepted entries to a separate import file for testing. Do not merge into main or deploy without explicit approval.
