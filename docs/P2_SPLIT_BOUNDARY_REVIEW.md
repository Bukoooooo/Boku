# P2 split-boundary review: one-endpoint attestation and source-integrity pass

**Status:** diagnostic research memo only.  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Input:** latest verified workflow #887, run ID `48585987610`, artifact `16426052095`, head commit `5f0fd7c16b2cdd0e494b9a66257637a02088a2ad`.  
**Scope:** all 115 proposals in the latest OEWN 2025 overlay with exactly one endpoint attested at the annotated POS. This replaces the earlier 104-proposal profile from run #871.

## What P2 means

P2 is a workload tier, not a relationship-confidence score. In run #887, 96 proposals have exact-POS attestation at the source and no target attestation; 7 have exact-POS attestation at the target and no source attestation; 6 have one endpoint exact-POS attested and the opposite endpoint attested at another POS; and 6 have one endpoint exact-POS attested while the opposite endpoint is an unresolved placeholder. The overall 188-row source audit found 150 exact six-field MorphyNet row matches, 4 normalized matches, 18 POS-enrichment review cases, 16 placeholder-endpoint cases, zero field mismatches, and zero unverified proposals. This confirms provenance alignment, not linguistic correctness.

All 115 P2 proposals remain pending. None has exact directed OEWN derivation-pair corroboration in this snapshot. A missing endpoint entry, missing gloss, or absent OEWN pair is not rejection evidence.

## Batch profile

Latest OEWN 2025 overlay from run #887:

| Diagnostic | Count |
|---|---:|
| All cross-cluster proposals | 188 |
| Both endpoints attested at exact POS | 30 |
| Exactly one endpoint attested at exact POS (P2) | 115 |
| P3: both endpoints have concrete lemmas and explicit POS but neither exact-POS attested | 14 |
| P4: at least one endpoint has unresolved lemma/POS or a placeholder | 29 |
| P2 source exact-POS, target not attested | 96 |
| P2 target exact-POS, source not attested | 7 |
| P2 opposite endpoint attested at another POS | 6 |
| P2 opposite endpoint unresolved placeholder | 6 |
| Direct OEWN derivation-pair matches across all proposals | 0 |
| Pending human decisions across all proposals | 188 |
| Approved proposals across all proposals | 0 |

Overall source-row audit from the same artifact:

| Diagnostic | Count |
|---|---:|
| Exact six-field MorphyNet source-row matches | 150 |
| Normalized source-row matches | 4 |
| POS-enrichment review | 18 |
| Placeholder-endpoint unresolved | 16 |
| Source-row field mismatches | 0 |
| Unverified proposals | 0 |

P2 triage distribution in run #887:

| Diagnostic | Count |
|---|---:|
| Near-base variant review | 53 |
| Surface-remainder mismatch review | 49 |
| Surface alignment unresolved | 7 |
| Unresolved endpoint review | 6 |

The current P3/P4 inventory and exact endpoint statuses are documented in [the run #887 P3/P4 reconciliation](P3_P4_RUN_887_RECONCILIATION.md). The string-triage distribution remains a workload hint only. Near-base strings can be technical compounds, coined terms, or forms whose proposed affix is not demonstrably attached to the source lemma. Edit distance and prefix stripping are not derivational evidence.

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
4. **Keep source integrity separate from linguistic validity.** The 150 exact and 4 normalized row matches in run #887 show that the proposal queue faithfully reflects the pinned MorphyNet rows. That does not certify the source's analysis.
5. **Do not infer rejection from missing OEWN entries.** Most P2 proposals have only one exact-POS endpoint entry. Rare, technical, and coined terms are expected to be unevenly covered by a general lexical resource.
6. **Use a diagnostic sidecar.** Proposed labels should be hypotheses such as `combining_form_candidate`, `coined_or_analogical_candidate`, `possible_layered_derivation`, `base_or_POS_mismatch_warning`, and `historical_etymology_required`. They must not mutate source edges or decision fields.

## Independent etymology spot-check coverage

The separate P2 independent etymology report now documents all 115 proposals in the P2 tier. These are research notes, not approvals or accept/reject decisions.

## Decision and safety status

- No source rows changed.
- No proposal approved, rejected, or removed.
- No family membership or directed tree changed.
- No human decision ledger changed.
- No production application files or `main` branch changed.

This memo is an evidence-prioritization aid. Every candidate remains available for later review, including cases that look suspicious.
