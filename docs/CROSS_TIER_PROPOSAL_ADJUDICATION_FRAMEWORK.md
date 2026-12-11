# Cross-tier word-family proposal adjudication framework

**Status:** research protocol only. This document creates no accept/reject decisions.  
**Current source snapshot:** MorphyNet English derivational TSV pinned at commit `378144f64df58c78db5245af19d16a511ccecf3a`, SHA-256 `5920edacc1888b14464fc5cd96beea0a721221d56d1dc0e49de22f4c7c537c50`.  
**Original protocol baseline:** workflow #887, artifact `16426052095`, 188 cross-cluster boundary proposals.  
**Latest reconciled proposal batch:** workflow #1083, artifact `16509815774`, 195 proposals; see `docs/POST_RUN_1083_AUDIT_AND_NEW_BOUNDARY_PROPOSALS.md`. The tier counts below are explicitly retained as the historical #887 baseline.  
**Branch:** `research/word-family-expansion-2026-12-09`.

## Purpose and limits

This protocol turns existing source-integrity audits, endpoint-attestation tiers, POS/sense evidence, and individual research notes into a consistent human-review process. It does not adjudicate any proposal, modify the source graph, create family membership, or authorize learner-facing output.

Important distinctions:

- Source-row fidelity asks whether a candidate accurately preserves its source record.
- Lexical attestation asks whether an endpoint is documented as a word at a particular POS/sense.
- Morphological analysis asks how a target was actually formed.
- Edge adjudication asks whether the exact directed source-to-target relation is supported.
- Family-boundary review asks which accepted edges and members belong in a learner-facing family.

Success at one layer does not imply success at the next. In particular, a perfect source-row match, dictionary entry, plausible affix segmentation, or shared etymological root is not by itself proof of a direct derivational edge.

## 1. Relationship interpretation classes

Each proposal should receive one primary *research interpretation* and any applicable secondary flags. The controlled primary-class vocabulary contains 13 classes. These are hypotheses for routing, not approval states.

| Code | Interpretation | What would support it | What must not be inferred |
|---|---|---|---|
| `DIRECT_AFFIXATION` | Target formed from the whole source lemma by a productive or lexicalized prefix/suffix | Reliable etymology or formation account explicitly identifies the source lemma as base and the affix | A matching prefix/suffix string alone |
| `LAYERED_DERIVATION` | Target is formed through one or more intermediate lexical forms or POS changes | Attested intermediate chain with evidence for each step | A direct edge that skips an unverified intermediate |
| `COMBINING_FORM` | Target uses a technical, classical, or specialized combining form | Specialist dictionary, terminology source, or explicit morphological account identifying the constituent | Treating every initial element as an ordinary English prefix |
| `COMPOUND_OR_BLEND` | Target combines whole or clipped constituents, including blends and portmanteaux | Source documents the constituents and coinage/formation | A clipped constituent as proof that the whole source word is a direct parent |
| `CLIPPING_OR_BACKFORMATION` | Target or source reflects shortening, reanalysis, or back-formation | Historical dictionary or documented coinage history | Assuming direction from modern spelling order |
| `ANALOGICAL_OR_CONTRASTIVE` | Target is modelled on, contrasts with, or substitutes an element in another word | Coinage account or historical evidence identifies the model relation | Converting antonymy or semantic contrast into direct derivation |
| `HISTORICAL_FORMATION` | Relationship runs through an older form, phrase, dialect, inflected form, or sound change | Historical dictionaries and dated forms establish the pathway | Presenting it as transparent productive modern morphology |
| `SHARED_ETYMOLOGICAL_BASE` | Words descend from or are built around a shared older root, without a direct English parent-child edge | Reliable etymological sources identify the shared base and language/history | Inventing a synthetic English edge between the words |
| `INFLECTION_OR_VARIANT` | Difference is grammatical inflection, number, comparison, spelling, or lexical variant rather than derivation | Lexical/grammatical sources identify the relevant paradigm or variant | Importing it into a derivational tree |
| `SENSE_OR_POS_MISMATCH` | Source and target senses or POS do not support the proposed analysis | Sense-level dictionary evidence and source POS audit | Treating lemma-level gloss similarity as proof |
| `SOURCE_ANOMALY` | Raw source endpoint is a placeholder, concatenated string, unresolved node, or other source-integrity issue | Exact raw source row and pinned source file | Splitting, correcting, or replacing the source string without provenance |
| `UNRELATED_OR_FALSE` | Available positive evidence indicates the proposed source and target are unrelated or that the candidate edge is a false analysis | Independently documented, incompatible formation histories or an attested different base for the target | Treating a missing dictionary match or lack of evidence as proof of unrelatedness |
| `UNRESOLVED` | Available evidence does not establish a defensible formation or direction | Explicitly record the missing evidence and next source needed | Filling gaps with spelling similarity, guesswork, or automated confidence |

A proposal may need multiple flags. For example, a technical coinage can be both `COMBINING_FORM` and `ANALOGICAL_OR_CONTRASTIVE`; a historical participial formation can be both `HISTORICAL_FORMATION` and `LAYERED_DERIVATION`. Do not force mixed formations into one oversimplified class.

## 2. Evidence levels

Record evidence strength separately from interpretation class. The levels describe what the evidence establishes, not a numeric probability.

| Level | Evidence achieved | Minimum record |
|---|---|---|
| `E0_UNRESOLVED` | No reliable evidence beyond the candidate source record | State the exact unknown and next source needed |
| `E1_LEXICAL_ATTESTATION` | One or both words are documented | Dictionary/source, lemma, POS, sense, date/version |
| `E2_FORMATION_ANALYSIS` | Internal structure or constituent segmentation is documented | Exact morphemes/constituents and source wording summarized in original prose |
| `E3_DIRECTIONAL_RELATION` | Evidence explicitly supports the proposed source as the target's base/model in the claimed direction | Exact source-to-target formation statement or documented historical chain |
| `E4_INDEPENDENT_CORROBORATION` | Directional analysis is corroborated by an independent reliable source or primary coinage record | Sources, independence rationale, conflicting evidence |

Do not award E3 merely because a source explains the target's components. A source may establish that a word contains `tele-` or `bio-` without establishing that the complete source lemma in MorphyNet is its immediate base. Do not treat two websites that reproduce the same dictionary entry as independent corroboration.

## 3. Evidence source priority

Use the strongest source appropriate to the word and formation:

1. Historical dictionaries and scholarly etymological dictionaries for older forms, sound changes, back-formations, and historical direction.
2. Specialist scientific/technical dictionaries and peer-reviewed terminology literature for medical, scientific, and technical formations.
3. Original coinage statements, patents, publications, dated primary texts, or statements by the term's originator for recent coinages.
4. Reputable general dictionaries for lexical identity, POS, sense, and ordinary derivation.
5. Open lexical datasets such as OEWN for lexical/POS/sense context and structured corroboration, not as sole etymological authority.
6. Community-edited etymology resources as discovery leads or supplementary evidence, not sole support for a consequential edge.

Preserve exact URLs, access/version date, quoted formation analysis only when short and necessary, and source independence. A source that merely defines a word does not necessarily explain its etymology.

## 4. Required review record per proposal

A decision-ready dossier should contain:

- Stable proposal ID and exact source-row ID.
- Exact raw source lemma, target lemma, POS codes, relation label, affix/morpheme field, source file, commit, and row hash where available.
- Any lexical overlay or POS resolution stored separately from original TSV fields.
- Source and target lexical attestations, including POS, sense, dialect/register, and date when relevant.
- Primary interpretation class and secondary flags.
- Proposed segmentation, with every intermediate form explicitly named.
- Evidence level and source list, including source type and independence.
- Evidence supporting the proposed direction.
- Evidence against the proposed direction or alternative formation hypotheses.
- Exact unresolved questions and next research action.
- Separate provisional recommendation: `candidate_for_acceptance_review`, `candidate_for_non_derivational_relation`, `candidate_for_rejection_review`, or `insufficient_evidence`.
- Human decision field left unchanged until an authorized reviewer records an actual decision.

The provisional recommendation is a queue destination, not an approval or rejection. It must never populate `human_decision`, `approved`, `rejected`, or production family fields.

## 5. Human review gates

### Gate A: source identity and provenance

Verify the exact raw source row against the pinned TSV. Preserve raw strings and raw POS codes. Resolve overlay POS separately. If an endpoint is a placeholder or concatenated anomaly, route to source-resolution research before linguistic adjudication.

### Gate B: lexical identity and sense

Confirm that each endpoint is a real lexical item in the intended language, variety, register, POS, and sense. Missing OEWN/WordNet coverage is an evidence gap, not a rejection.

### Gate C: formation and direction

Determine whether the target is directly formed from the complete source lemma, from an intermediate, from a clipped constituent, from a shared root, or by analogy. Establish direction with historical or coinage evidence. Record alternatives and contrary evidence.

### Gate D: relation-type separation

If the relationship is valid but not ordinary derivation, retain it under an appropriate distinct relation type where the data model supports it. Examples include compounding, blending, shared etymological base, inflection, spelling variant, or analogical formation. Do not force every valid lexical relationship into a derivational tree.

### Gate E: family-boundary review

Only after individual edges have human decisions should family membership be considered. A family may have multiple anchors and shared descendants. Shared roots do not create direct English edges. Connected components do not define learner-facing families.

### Gate F: learner-facing compilation

The compiler may emit only explicitly approved family boundaries and individually accepted directed edges. Preserve alternate parents and cross-links. Block cycles, unresolved endpoints, unsupported POS nodes, and unapproved edges rather than silently repairing them.

## 6. Review priority for the historical #887 baseline batch (188 proposals)

The original run #887 workload tiers were:

| Tier | Count | What the tier establishes | Review priority |
|---|---:|---|---|
| P1 | 30 | Both endpoints attested at exact annotated POS | Formation direction, sense, and directness |
| P2 | 115 | Exactly one endpoint attested at exact annotated POS | Resolve missing endpoint evidence, then formation/direction |
| P3 | 14 | Neither endpoint attested at exact POS, but both are concrete lemmas with explicit POS | Specialist lexical evidence and exact sense/POS |
| P4 | 29 | At least one endpoint or source annotation unresolved | Source identity and endpoint repair research first |

These are workload tiers, not confidence rankings. P1 does not mean likely valid; P4 does not mean likely invalid.

Existing individual research coverage:
- P1: 30/30 individual etymology notes.
- P2: 115/115 individual etymology notes.
- P3: 14/14 individual etymology notes.
- P4: 29/29 individual source-resolution/diagnostic case studies.
- Historical #887 baseline: 188/188 had a research or diagnostic record. This is not adjudication coverage and does not describe the expanded #1083 batch.

The P1 and P2 notes already identify multiple formation classes, including direct coined affixation, layered derivation, combining-form construction, clipping/blending, historical formation, shared-root relation, analogy, and unresolved cases. The next pass should normalize those observations into a structured review sidecar while retaining each source note and citation. P3/P4 should remain endpoint/source-resolution-first until lexical identity and POS are sufficiently grounded.

## 7. Batch-level controls and reporting

Every future batch report must state separately:

- Number of proposals with source rows verified.
- Number with lexical attestations at exact POS.
- Number with a documented formation analysis.
- Number with evidence for the exact direction.
- Number with independent corroboration.
- Number routed to non-derivational relation review.
- Number unresolved for source identity, POS, sense, or historical direction.
- Number of actual human approvals/rejections, taken only from the human decision ledger.

Never collapse these into a single “completed” or “accuracy” percentage. In particular, `188/188 documented` in the #887 baseline must not be described as `188/188 verified` or `188/188 approved`.

## 8. Current safety baseline

Latest reconciled safety baseline:

- Workflow #1083 contains 195 proposals: 30 with both endpoints attested by OEWN at the proposed POS, 117 with exactly one endpoint attested, and 48 with neither endpoint attested. Nineteen proposals contain placeholder endpoints. These are lexical-attestation counts, not validity rankings.
- All 195 proposals remain pending human decisions; 0 approved, 0 rejected, and 0 production approvals.
- The #1083 source-row audit reports 0 field mismatches and 0 unverified proposals. The 188-case #887 tier table above is retained only as the historical baseline.
- A later structured-preassessment file contains 71 provisional records: 3 E0, 33 E2, 32 E3, and 3 E4 after evidence-level calibration. These are research classifications, not human adjudications.
- The 7 proposals added between #887 and #1083 have individual research notes; see `docs/POST_RUN_1083_AUDIT_AND_NEW_BOUNDARY_PROPOSALS.md`.
- Lexical-attestation tiers, source-anomaly flags, and preassessment classes are different dimensions; do not add them as if they were mutually exclusive buckets.
- No raw MorphyNet source row, human decision, approved family edge, learner-facing vocabulary, production app file, or `main` branch is changed by this protocol.

## 9. Next implementation task

Create a read-only, deterministic classification sidecar from the existing proposal and evidence reports. It should:

1. Preserve the original proposal ID, source row, raw source/target strings, raw POS, and exact source annotation.
2. Add interpretation class(es), evidence level, supporting source IDs, contrary evidence, unresolved questions, and suggested review gate.
3. Keep diagnostic hypotheses separate from human decision fields.
4. Reject any attempt to populate or mutate approval/rejection fields.
5. Include tests proving source-row immutability and decision-ledger immutability.
6. Produce counts by interpretation class and evidence level only when the underlying proposal-level records are actually classified. Do not infer counts from examples or tier totals.

**No approvals or rejections are made by this framework.**
