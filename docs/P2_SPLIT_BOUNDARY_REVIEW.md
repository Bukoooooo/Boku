# P2 split-boundary review: one-endpoint attestation and source-integrity pass

**Status:** diagnostic research memo only.  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Input:** workflow artifact from run #871, artifact `16408056031`.  
**Scope:** all 104 P2 cross-cluster proposals with exactly one endpoint attested by OEWN 2025 at the annotated POS.

## What P2 means

P2 is a workload tier, not a relationship-confidence score. In this batch, 94 proposals have exact-POS lexical attestation only for the source endpoint; 4 have it only for the target endpoint; 6 have an endpoint attested at another POS while the opposite endpoint is exact-POS attested. The exact source-row audit found 102 exact six-field MorphyNet row matches and 2 normalized matches. This confirms provenance alignment, not linguistic correctness.

All 104 remain pending. None has exact directed OEWN derivation-pair corroboration in this snapshot. A missing endpoint entry, missing gloss, or absent OEWN pair is not rejection evidence.

## Batch profile

| Diagnostic | Count |
|---|---:|
| Proposals | 104 |
| Source endpoint exact-POS only | 94 |
| Target endpoint exact-POS only | 4 |
| Other-POS endpoint + exact-POS opposite endpoint | 6 |
| Exact MorphyNet source-row matches | 102 |
| Normalized source-row matches | 2 |
| Source-row field mismatches | 0 |
| Unverified source rows | 0 |
| Near-base string triage | 54 |
| Surface-remainder mismatch triage | 44 |
| Surface alignment unresolved | 6 |
| All proposals still pending | 104 |

The string-triage distribution is particularly important: 54 records are marked near-base even though many are technical compounds, coined terms, or forms whose proposed affix is not demonstrably attached to the source lemma. This confirms that edit distance and prefix stripping are only workload hints.

## Review clusters that need different treatment

### 1. Parallel technical formations and lexicalized coinages

Examples include:

- `broadcast#verb → unicast#adjective`
- `broadcast#noun → multicast#adjective`
- `forecast#verb → tricast#noun`
- `singleton#noun → multiton#noun`
- `universe#noun → multivers#noun`
- `universe#noun → metaverse#noun`
- `universe#noun → superverse#noun`
- `teleportation#noun → chronoportation#noun`
- `navigation#noun → astrogation#noun`
- `entertainment#noun → agritainment#noun`
- `entrepreneurial#adjective → technopreneurial#adjective`

These may be analogical formations, compounds, or coinages using a shared constituent. The source lemma should not automatically become the derivational parent merely because it supplies a semantic model or a substring. Verify coinage history and morphological segmentation.

### 2. Specialized combining forms

Examples include `absorbance → immunosorbance`, `anatomy → xenonatomy`, `aesthesia → telesthesia`, `anesthesia → teleanesthia`, `borate → ammonioborite`, `electrode → polytrode`, `electronics → caloritronics/radionics`, `endocrine → synaptocrine`, `genome → toponome`, and `receptor → neutroceptor`.

These need a combining-form model, not a generic prefix-removal test. A technical word may contain a combining form that is not a productive prefix in ordinary English. Verify the actual constituent structure and the source's intended base. Preserve spelling variants such as `teleanesthia` exactly as recorded until independently checked.

### 3. Apparent base mismatch or semantic mismatch

High-risk examples include:

- `forth#adjective → afford#verb`
- `one#noun → bedeen#adverb`
- `animal#noun → vegeto-mineral#adjective`
- `sweat#noun → forswat#adjective`
- `char#verb → ajar#adverb`
- `eat#verb → ort#noun`
- `greet#verb → begrutten#adjective`
- `dismemberment#noun → rememberment#noun`
- `reputation#noun → demirep#noun`
- `worth#adjective → beword#verb`

The supplied endpoint evidence is incomplete for many targets, so these are not rejections. They are cases where the source row, historical form, POS, and lexical identity deserve priority over any spelling-based relationship interpretation.

### 4. Possible layered derivation or POS transition

Examples include `vascularisation#noun → revascularization#noun`, `christianize#verb → de-christianise#verb`, `append#verb → prepend#verb`, `recruit#noun → decruit#verb`, and `security#noun → de-securitize#noun`.

Check whether the relation is direct, whether an intermediate form is required, and whether the source/target POS pairing reflects the actual lexical history. Keep spelling variants and source POS annotations intact. Do not normalize away the original source data.

### 5. Potentially related but not necessarily direct

Examples include `antibody → nanobody`, `minibus → midibus`, `inclusion → transclusion`, `inspection → adspection`, `intelligence → extelligence`, `predict → retrodict`, `prejudice → postjudice`, `prototype → pretotype`, and `recruitment → decruitment`.

Semantic or analogical association may be strong while the direct derivational direction remains uncertain. These need historical and morphological evidence before being assigned to a directed family tree.

## Pipeline improvements indicated by this batch

1. **Separate affixation from combining-form construction.** A source's broad `prefix` label is not sufficient to classify `immuno-`, `xeno-`, `tele-`, `ammonio-`, `calori-`, `synapto-`, `topo-`, and similar technical elements as ordinary prefixes.
2. **Add a coined/analogical formation flag.** Technical and playful coinages often borrow a model word without being directly derived from that whole word.
3. **Add intermediate-form checks.** A target may be formed through an unattested-in-this-graph intermediate or through a different POS. Flag this for research; do not synthesize the missing node or edge.
4. **Keep source integrity separate from linguistic validity.** The 102 exact and 2 normalized row matches show that the proposal queue faithfully reflects the pinned MorphyNet rows. That does not certify the source's analysis.
5. **Do not infer rejection from missing OEWN entries.** Most P2 proposals have only one exact-POS endpoint entry. Rare, technical, and coined terms are expected to be unevenly covered by a general lexical resource.
6. **Use a diagnostic sidecar.** Proposed labels should be hypotheses such as `combining_form_candidate`, `coined_or_analogical_candidate`, `possible_layered_derivation`, `base_or_POS_mismatch_warning`, and `historical_etymology_required`. They must not mutate source edges or decision fields.

## Decision and safety status

- No source rows changed.
- No proposal approved, rejected, or removed.
- No family membership or directed tree changed.
- No human decision ledger changed.
- No production application files or `main` branch changed.

This memo is an evidence-prioritization aid. Every candidate remains available for later review, including cases that look suspicious.
