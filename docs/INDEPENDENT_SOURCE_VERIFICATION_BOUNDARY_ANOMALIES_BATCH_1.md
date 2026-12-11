# Independent Source Verification: Boundary Anomalies (Batch 1)

Branch: `research/word-family-expansion-2026-12-09`

Scope: public-source checks of the 19 proposals routed as `SOURCE_ANOMALY` in the run #1017 interpretation sidecar. This document records external evidence about the target words and their formations. It does **not** repair the raw MorphyNet rows, infer missing source endpoints, approve edges, or change learner-facing data.

## Method and status meanings

- **Target formation supported**: a consulted reference explicitly describes the target's formation or immediate constituents.
- **Target/meaning supported only**: a reliable reference confirms the term or its meaning, but not a complete morphological analysis.
- **Partial / POS or direction mismatch**: evidence supports a historical or constituent relationship, but not the proposed modern lemma-to-lemma edge or its POS.
- **Not independently checked in this batch**: no adequate external source was retrieved in this pass.
- **Source-row unresolved**: even when target formation is clear, the generic MorphyNet token `prefix` or malformed source string is not a recoverable lexical source lemma. It remains a source-integrity issue.

## Case findings

| Target / proposed endpoint | Independent evidence | Finding |
|---|---|---|
| **asweat** | Wiktionary gives a- + sweat and an adjective sense, with a dated 1834 quotation: https://en.wiktionary.org/wiki/asweat | Target formation supported. The raw source endpoint is still a generic placeholder, so this does not validate a MorphyNet edge from a lexical lemma. |
| **petrodollar** | Etymonline explicitly says formed in English from petro- + dollar (1974); Collins also gives petro- + dollar: https://www.etymonline.com/word/petrodollar ; https://www.collinsdictionary.com/dictionary/english/petrodollars | Target formation supported. This is a combining-form construction, not evidence that the raw placeholder is a lexical source word. |
| **unisex** | No adequate independent source retrieved in this batch. | Source-row unresolved; do not reconstruct the missing endpoint from spelling. |
| **until** (source shown as **till**, proposed noun POS) | Etymonline analyses until as un- + till and traces un- to Old Norse und. A peer-reviewed diachronic study reports till as a preposition/conjunction borrowed from Old Norse and until as a later borrowing/formation: https://www.etymonline.com/word/until ; https://journals.sagepub.com/doi/10.1177/00754242221126698 | Partial / POS mismatch. The relationship is historical and constituent-level; the proposed source POS noun is wrong for the relevant constituent. Do not treat this as a noun-to-word derivation. |
| **revamp** | Etymonline traces revamp to re- + vamp, with the shoe-repair sense of vamp, and notes the re- may be redundant: https://www.etymonline.com/word/revamp | Target formation supported, but the immediate base is vamp, not a recoverable source from the placeholder. |
| **heterodont** | Wiktionary explicitly analyses hetero- + -odont, with -odont a combining form meaning tooth/toothed: https://en.wiktionary.org/wiki/heterodont | Target formation supported. Correct classification is combining-form construction, not a simple lexical-base relation inferred by stripping letters. |
| **around** (raw source string **roundaround**) | Etymonline gives phrase on round and a- + round; Wiktionary gives Middle English a- + round: https://www.etymonline.com/word/around ; https://en.wiktionary.org/wiki/around | Target formation supported, but the raw source string roundaround is not the historical base. Treat the malformed source endpoint as unresolved; do not silently rewrite it to round. |
| **between** (source shown as **twain**, adjective POS) | Wiktionary traces between to Old English betweonum, literally be + twēonum (“the two”), and notes correspondence to be- + twain: https://en.wiktionary.org/wiki/between ; https://en.wiktionary.org/wiki/betweonum | Partial / historical relationship only. The immediate historical constituent is Old English twēonum, not the modern English adjective twain. This is not a direct modern twain → between derivation. |
| **outstrip** | Etymonline gives a cautious analysis, perhaps out- + Middle English strip “move quickly,” or possibly a corruption of outstrike; Wiktionary gives out- + obsolete strip: https://www.etymonline.com/word/outstrip ; https://en.wiktionary.org/wiki/outstrip | Target formation partly supported, with etymological uncertainty. The missing MorphyNet source endpoint cannot be replaced by strip without recovering the original source record. |
| **bering** | Wiktionary gives be- + ring and a dated verb sense “to encircle”: https://en.wiktionary.org/wiki/bering | Target formation supported. Raw source placeholder remains unresolved. Preserve the historical/dialectal register and POS distinctions. |
| **telenursing** | A peer-reviewed nursing technology paper describes telenursing as nursing care delivered remotely and explains tele as connecting to a remote location; NCBI MeSH defines it as delivery of nursing services via remote telecommunications: https://onlinelibrary.wiley.com/doi/full/10.1111/jjns.12039 ; https://www.ncbi.nlm.nih.gov/mesh/D055817 | Target and technical meaning supported. The sources support tele- + nursing as transparent structure, but the raw generic source token is not a recovered lexical source. |
| **unforget** | Wiktionary explicitly gives un- + forget and records an informal verb sense: https://en.wiktionary.org/wiki/unforget | Target formation supported. Raw source placeholder remains unresolved; keep the informal register. |
| **dioxin** | Etymonline gives dioxy- + chemical suffix -in; Oxford gives di- + ox- + -in; IUPAC confirms the chemical term: https://www.etymonline.com/word/dioxin ; https://www.oxfordlearnersdictionaries.com/definition/english/dioxin ; https://goldbook.iupac.org/terms/view/D01750 | Target terminology and chemical formation supported. This is technical nomenclature/combining-form morphology, not evidence for a lexical source lemma represented by the placeholder. |
| **preformative** | Wiktionary gives pre- + formative, modelled after Late Latin praeformativus, and separately flags a misspelling sense: https://en.wiktionary.org/wiki/preformative | Target formation supported for the grammatical term. Keep the grammatical noun/adjective senses separate from the misspelling entry. Placeholder remains unresolved. |
| **forehold** (noun) | Wiktionary gives fore- + hold in the nautical cargo-compartment sense and quotes historical attestations from 1743 onward: https://en.wiktionary.org/wiki/forehold | Target formation supported for this noun sense. Keep distinct from the verb proposal; source placeholder remains unresolved. |
| **forehold** (verb) | Wiktionary separately gives fore- + hold (“maintain; consider”) and a rare verb sense “hold or believe beforehand”: https://en.wiktionary.org/wiki/forehold | Target formation supported for this verb sense. This is a separate sense/POS pathway from the nautical noun; do not merge the two proposals. |
| **megadiverse** | Wiktionary gives mega- + diverse, possibly modelled after biodiverse: https://en.wiktionary.org/wiki/megadiverse | Target formation supported with a stated uncertainty about analogy. Placeholder remains unresolved. |
| **amain** | No adequate independent source retrieved in this batch. | Source-row unresolved; do not infer an a- base or reconstruct a source from the surface form. |
| **befezzed** | Wiktionary gives be- + fezzed, with fezzed from fez + -ed, and a dated 1862 quotation: https://en.wiktionary.org/wiki/befezzed | Target formation supported as a layered formation. The immediate intermediate is fezzed, not fez; raw source placeholder remains unresolved. |

## Batch-level result

- 19/19 anomaly records reviewed against the exact run #1017 sidecar endpoints.
- 14 target formations or constituent analyses received direct external support in this batch (including around, whose source endpoint is malformed); 2 received partial/historical support (until and between); 2 were not independently checked (unisex and amain). The malformed roundaround endpoint is an overlapping source-integrity flag, not an additional case category.
- These are evidence assessments, not approvals. The generic placeholder source rows remain unresolved even where a target's morphology is transparent.
- The till → until and twain → between proposals are not validated as direct modern lexical derivations: both require historical constituent and POS-aware handling.
- The roundaround → around record must not be silently normalized to round → around.
- No raw MorphyNet row, source annotation, human decision ledger, approval/rejection, production family edge, vocabulary record, app file, or `main` branch was changed.

## Next verification pass

1. Audit the literal `prefix` source field against all records in the published English TSV. The first pass found 27 such rows in total and 9 same-target/same-affix counterpart records for 8 distinct targets; see `docs/MORPHYNET_LITERAL_PREFIX_SOURCE_FIELD_AUDIT.md`.
2. Verify the remaining target analyses for `unisex` and `amain` from independent specialist or historical references, while keeping their POS and source-row discrepancies separate.
3. Check whether source records for the technical and combining-form cases preserve intended morphological segmentation separately from lexical derivation.
4. Retrieve the original Wiktionary entry/revision or extraction-code evidence for the counterpart cases before proposing any source-row reconciliation.
5. Keep all cases pending until the proposal-level evidence and original source-row semantics are reconciled.

## Follow-up update: previously unchecked targets

The initial batch marked `unisex` and `amain` as not independently checked. Both have now been checked in `docs/MORPHYNET_PLACEHOLDER_TARGET_FORMATION_VERIFICATION_BATCH_2.md`:
- `unisex`: Wiktionary supports uni- + sex, and MorphyNet has an exact same-target/same-affix/same-POS counterpart row `sex → unisex` (row 206968).
- `amain`: Wiktionary supports a- + main for the adverb, but the counterpart TSV row `main → amain` is tagged as a verb. The POS conflict remains unresolved, and the verb has a separate Spanish etymology.
