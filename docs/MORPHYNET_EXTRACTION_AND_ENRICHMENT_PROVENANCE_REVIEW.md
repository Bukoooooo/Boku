# MorphyNet Extraction and Enrichment Provenance Review

**Date:** 2026-12-11  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** research protocol and source-method clarification only. No source row, proposal decision, family edge, or learner-facing record is changed.

## Purpose

The current boundary review has strong row-level fidelity checks against the pinned English TSV, but source-row fidelity is not the same as recovering the original Wiktionary evidence or the method that produced a row. This memo records what the primary MorphyNet paper says about those stages and how that changes the next audit.

## Primary-source findings

The 2021 MorphyNet paper describes a four-stage pipeline: Wiktionary filtering, extraction, enrichment, and resource generation. Its derivation extraction rules parse morphology-template usages from Wiktionary etymology sections. The paper's example for *accusation* is the explicit template `{{suffix|en|accuse|ation}}`, yielding the immediate-base relation *accuse → accusation*. Extraction rules are hand-crafted and target recurring patterns in Wiktionary source markdown and rendered HTML.

Crucially, derivational enrichment is a separate process. It can infer a derivational relation in one language when corresponding source word, target word, and affix are cognate with a relation explicitly present in another language. The paper gives a Portuguese example inferred from an English cognate relation. It reports a 25.6% increase in derivations across MorphyNet overall, with the smallest language-level increase being English at 3% and the largest Spanish at 57%.

The paper's derivation-enrichment formula is specific: if a derivation is absent in language A, but corresponding source words, target words, and affixes are cognate with an explicitly attested derivation in language B, infer the A-language derivation. CogNet supplies cognate evidence. The paper reports a 25.6% total increase in derivations, with English the lowest at 3% and Spanish the highest at 57%. The paper also describes MorphyNet's derivational record as including the immediate source word and affix. These fields are meaningful source annotations, not arbitrary segmentation hints.

The paper's manual evaluation used 1,000 randomly selected records per language in five languages, split evenly between inflectional and derivational entries. Experts checked source-target pairs, morphemes, inflectional features, and derivational POS. Overall precision was 98.9%; the per-language range was 98.2%–99.5%, with English at 99.5%. This is strong sample-level evidence for the resource as a whole, but it is not a certificate for any individual row or for the particular anomaly subset under review.

Sources:
- Batsuren, Bella & Giunchiglia (2021), *MorphyNet: a Large Multilingual Database of Derivational and Inflectional Morphology*, Sections 3.1–3.2 and 4: https://aclanthology.org/2021.sigmorphon-1.5/
- Public MorphyNet repository and published English TSV: https://github.com/kbatsuren/MorphyNet
- MorphyNet paper's cited extraction-tool repository: https://github.com/kbatsuren/WiktConv

### Version boundary and provenance gap

The 3% English figure is a **reported increase in derivation count from the 2021 paper's snapshot**, not a claim that 3% of rows in today's pinned TSV are enriched. The paper's Table 3 reports 200,365 English derivational entries. The MorphyNet repository README at Boku's pinned revision `378144f64df58c78db5245af19d16a511ccecf3a` reports 225,131 English derivational forms. The English TSV was subsequently changed in commit `f6cecb96a8bda785542f1c620462f0f4ca45ba86` (2021-08-25, message “coverage upgrade on English derivations”), with 50,394 additions and 11,542 deletions. The paper's 3% enrichment figure must not be multiplied by the later 225,131-row count to estimate enriched rows.

The pinned English TSV contains 225,131 data rows (blob SHA `fb0955d1a7b02f03e3e289555137d692ad972127`). Its six columns are source lemma, target lemma, source POS, target POS, morpheme, and relation type; the language is implicit in the file path. It does not expose a row-level `direct_extraction` versus `cross_lingual_enrichment` origin flag, a Wiktionary page revision, or the CogNet evidence pair used for an inferred row. Consequently, the exact number and identities of enriched rows in the later English TSV cannot be reconstructed from the TSV alone. The extraction-tool URL cited by the paper (`https://github.com/kbatsuren/WiktConv`) is currently inaccessible through the GitHub API and web retrieval; the pinned MorphyNet repository itself contains the data but not the extractor source at that revision.

For Boku, preserve this as a dataset-level provenance limitation. Do not label an individual row as enriched or directly extracted without row-level evidence. The 2021 English 3% figure is useful context only, not a row classifier.

## Implications for Boku's anomaly audit

1. **Do not assume every English TSV row has a one-to-one English Wiktionary morphology-template citation.** A row may originate in direct extraction or in cross-lingual derivational enrichment. The paper reports that English derivation enrichment is comparatively small (3%), but it is not zero.
2. **Do not treat the paper's 98.9% overall manual precision (99.5% for English) as a guarantee for an individual row.** The evaluation sampled 500 derivational entries per language in five languages; it was not a targeted audit of Boku's placeholder/concatenation anomalies.
3. **Keep source-row verification and linguistic verification separate.** Matching the pinned TSV proves that Boku preserved the published row. It does not identify the underlying Wiktionary revision, extraction template, enrichment path, sense, or immediate-base evidence.
4. **Do not replace literal `prefix` or concatenated-looking source strings with stripped candidate bases.** Target morphology can be independently clear while the original source row remains malformed or untraceable.
5. **A valid candidate relationship may need a different relation class.** Combining forms, technical coinages, blends, clipping, historical forms, and analogy must not be flattened into ordinary prefixation.

## Recommended next audit: row-level origin tracing

For each affected MorphyNet row, seek the following evidence in this order:

1. Confirm the exact six-field row and physical line number against the pinned TSV SHA-256 already recorded in Boku's source audit.
2. Determine whether the row is directly extractable from an English Wiktionary etymology morphology template, including the exact page revision and template arguments.
3. If no direct English template is present, test whether the row is consistent with the paper's cross-lingual enrichment mechanism. Record the cognate source relation, cognate target relation, and affix correspondence separately; do not infer them from surface resemblance.
4. Inspect the extractor/enrichment implementation and release history where accessible. The paper points to WiktConv as the extraction tool; the repository's current accessibility and version correspondence still need confirmation.
5. Assign an origin status such as `DIRECT_WIKTIONARY_EXTRACTION`, `CROSS_LINGUAL_ENRICHMENT_CANDIDATE`, `SOURCE_ROW_ANOMALY`, or `ORIGIN_UNRESOLVED`. These are provenance labels only, not linguistic decisions.
6. Keep raw source values and POS codes immutable. Any candidate reconstruction belongs in a separate overlay with its own evidence and review state.

## Priority application

The following counts and examples refer to the historical #887, 188-proposal checkpoint, not the expanded #1083 batch:

- The 16 P4 unknown-POS concatenation records should be audited for direct-template versus enrichment origin before any candidate source string is reconstructed.
- The 11 P4 literal-`prefix` records need the same origin tracing. The existing audit already shows that a blanket replacement would damage legitimate suffix-type records and that some same-target counterparts have POS mismatches.
- The five exact-match counterpart records (petrodollar, unisex, revamp, outstrip, and forehold noun) are strong same-file corroboration, but they are not independent source provenance and do not by themselves authorize source-row repair.
- The two `twain` proposals remain historical constituent/POS problems, not simple source-string repair cases.

## Current status and safeguards

- Historical #887 proposal partition: P1 30, P2 115, P3 14, P4 29 (188 total).
- Expanded #1083 proposal population: 195 total; 19 placeholder-endpoint cases; source-row audit reports 0 substantive field mismatches and 0 unverified proposals. The expanded batch is described in `docs/POST_RUN_1083_AUDIT_AND_NEW_BOUNDARY_PROPOSALS.md`.
- The #1017 sidecar's 188/188 note-link result is a historical checkpoint. The later #1138 run linked 194/195 proposals; the sole unmatched `could → chud` note has now been aligned to the review-layer POS overlay while preserving raw MorphyNet POS codes `V/U`, and is queued for verification in workflow #1144.
- The structured preassessment file contains 71 provisional records. They are research interpretations only; all human decisions remain pending, with approvals 0, rejections 0, and production approvals 0.
- No raw TSV rows, source POS fields, source annotations, decision ledger entries, family edges, production vocabulary, application files, or `main` content are changed by this memo.
- The extraction-tool code and per-row origin provenance have **not** yet been verified in this pass. Do not mark any row as direct extraction or cross-lingual enrichment without that evidence. The paper's exact derivational enrichment mechanism is documented above; it is distinct from its separate inflection-enrichment mechanism.
