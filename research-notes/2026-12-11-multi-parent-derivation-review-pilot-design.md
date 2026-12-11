# 2026-12-11: Multi-parent derivation review pilot design

## Status

Research-only plan. No source edge is approved, rejected, or added to production by this document. The 2,696 multi-parent target count is a diagnostic population from the archived workflow artifact documented in the multi-parent target profile; it must be regenerated from a current reproducible artifact before any sample is treated as current.

## Purpose

A word with multiple incoming parents may have:
- two valid alternative derivations;
- a layered derivation represented at different stages;
- a valid path plus a malformed or over-broad source annotation;
- an inflectional or participial form mixed into derivational data;
- a homographic or POS-conflicted endpoint;
- a false bridge caused by a placeholder, substring, or shared root.

The review unit is the individual directed edge. The target-level profile is a way to prioritize related edges, not a decision about the target as a whole.

## Review population and historical baseline

The archived profile reports 2,696 targets with multiple distinct incoming source parents. The associated audit reports 5,498 incoming relationship records, of which 1,782 were lexically supported candidates and 3,716 review-required at that historical checkpoint. These are not approvals and must not be reused as current counts without rerunning the pipeline.

Diagnostic flags overlap:
- multiple morphemes;
- multiple source-POS/target-POS transitions;
- mixed derivation record types;
- POS-related review reasons;
- possible inflection/comparative patterns;
- prefix-shape warnings;
- curated-seed involvement.

A target may carry several flags. Do not sum flag counts as though they were disjoint categories.

## Required sampling strata

Build a fresh target-level table and an edge-level detail file. Assign each target to one primary stratum using the precedence below, while retaining every secondary flag.

1. **S1: curated-seed or source-anomaly involvement.** Any incoming edge is curated, has a placeholder endpoint, reconstructed source base, malformed source annotation, or source-row anomaly.
2. **S2: POS or morphology conflict.** Incoming edges disagree on POS transitions, contain unknown POS, or carry POS validation warnings.
3. **S3: likely inflection boundary.** Any incoming edge is flagged for -s, -ed, -ing, -est, -en or other inflection/comparative ambiguity.
4. **S4: competing affix or segmentation.** Distinct incoming paths use different affixes, morpheme types, or immediate-base analyses without higher-priority flags.
5. **S5: same-affix competing parents.** Multiple distinct parents share the same affix and POS transition, requiring semantic/immediate-base review.
6. **S6: lower-risk comparison stratum.** No preceding flags; still sample this stratum to estimate how often apparently regular patterns pass the gates.

If a target qualifies for several strata, assign its primary stratum by the order above and retain all flags. This prevents double-counting while preserving the full risk profile.

## Sampling design

Use a two-stage sample:

- **Target stage:** select targets within each stratum, balancing high-frequency learner words, already-present Boku words, source graph degree, and a random reproducible sample.
- **Edge stage:** review every incoming edge for each selected target. Do not sample one edge from a multi-parent target and infer that its other parents are valid or invalid.

Suggested initial pilot size: 20 targets per populated stratum, or all targets if a stratum contains fewer than 20. This is a process-validation sample, not a statistically precise estimate of the entire graph. Record the random seed and exact artifact SHA so the sample can be reproduced.

Include targeted challenge cases regardless of random selection:
- activation: activate -> activation versus active -> activation;
- unacceptably: acceptably -> unacceptably, unacceptable -> unacceptably, and curated accept -> unacceptably;
- reenactment: enactment -> reenactment, reenact -> reenactment, and the unusual enact -> reenactment record;
- absorbency: absorb -> absorbency, absorbance -> absorbency, absorbent -> absorbency;
- archduchess: archduke -> archduchess, duchess -> archduchess, duke -> archduchess.

These challenge cases test alternate parents, layered morphology, prefix-shape warnings, and POS/sense differences. They are not pre-approved examples.

## Edge-level review worksheet

Each reviewed edge must preserve and record:

- artifact ID, workflow run, source revision, graph edge ID, and every original source row ID;
- exact source and target node IDs, lemmas, and POS;
- raw source relation and morpheme annotation;
- source evidence and lexical evidence with version;
- target sense evidence and relevant dictionary sense identifiers;
- immediate-base judgement: direct, layered/intermediate, shared-root only, unsupported, or unresolved;
- morphology judgement: derivation, inflection, compound/combining form, lexicalized form, or unresolved;
- semantic relation judgement;
- whether the edge is suitable for default WordCard display;
- reviewer decision and concise rationale;
- independent second review for disputed or high-impact cases.

Never rewrite the raw source record to match the reviewer interpretation. Store normalized interpretation in separate decision fields.

## Target-level outcomes

After every edge for a selected target is reviewed, classify the target profile:

- **multiple_valid_paths:** two or more incoming derivation edges independently approved;
- **one_valid_path_with_exclusions:** one or more edges approved and other parents rejected/quarantined;
- **all_paths_pending:** no edge has completed review;
- **no_valid_derivational_path:** all proposed edges rejected for this feature;
- **requires_sense_split:** incoming paths apply to different lexical senses or POS nodes;
- **inflection_layer_required:** apparent extra parents are inflectional forms rather than derivational lemmas.

This target-level outcome is descriptive. It must never replace individual edge decisions.

## WordCard implications

- Deduplicate the target word in a visible list.
- Preserve all approved incoming derivation paths behind the target.
- Do not show every parent as a direct family sibling of every other parent.
- Do not infer that parents are mutually related.
- If multiple approved parents exist, the target card may expose alternative formation paths in a detail view.
- The shared family-group panel remains a separate reviewed membership layer. An approved edge does not automatically merge all relatives of its source and target into one family group.

## Stop conditions

Do not proceed to bulk review or production export if:
- the source artifact and branch SHA cannot be identified;
- source row IDs are missing or mismatched;
- POS or endpoint identity has been silently inferred;
- the sample cannot be reproduced;
- edge-level decisions are being replaced by target-level labels;
- automated lexical support is being treated as human approval.

## Next reproducible task

Regenerate the current validation and multi-parent profile from the research branch, emit a deterministic stratified sample manifest with all incoming edge IDs, and verify the manifest against the exact source graph. Only then begin manual edge review. Keep all decisions pending until a reviewer explicitly records them.


## 2026-12-11 sampling-unit clarification

The pilot sampling contract treats the **target lemma/WordCard spelling** as the sampling unit, not an individual POS-specific graph node. The current sample implementation already groups all POS-specific target nodes under one spelling. If a spelling has multiple target nodes (for example, noun and verb analyses), the sample selects the spelling once and retains every incoming edge to every POS node.

In the next sample revision, target-level anomaly, POS-conflict, inflection, and competing-affix flags will inspect all incoming edges, including non-pilot context edges. The clean/review-required sampling bucket will continue to describe the ten pilot-affix edges only. Non-pilot context edges remain attached and their review-required/non-review-required counts are reported separately. This avoids treating a clean pilot edge as proof that every other incoming analysis for the same WordCard is clean.

The lower-risk comparison stratum is only a no-higher-priority-flag comparison group. It is not a confidence rating or an approval.
