# Boku word-family relationship approval rubric

Date: 2026-12-11  
Research branch: `research/word-family-expansion-2026-12-09`

## Purpose

Define a conservative, reproducible process for deciding which source-attested morphological relationships may appear as learner-facing word-family links in Boku.

This rubric is designed for the WordCard system. It does not change production data or the live website. It is a research policy proposal.

## Core principle

A connected graph component is not a word family, and an attested edge is not automatically a learner-facing relationship.

Keep the original directed relationship record intact. Evaluate each edge independently, then evaluate the proposed display group. Never infer that every member of a connected component belongs on every member's WordCard.

## Recommended relationship statuses

Statuses describe the state of an individual relationship, not the entire connected component.

| Status | Meaning | WordCard behavior |
|---|---|---|
| `candidate` | Imported or generated candidate not yet sufficiently checked | Do not display |
| `lexically_supported_candidate` | Endpoints have lexical support, but the relationship itself has not passed review | Do not display by default |
| `review_required` | A material uncertainty or conflict needs human assessment | Do not display |
| `approved_for_wordcard` | Relationship passed the required gates and review policy | Eligible to display |
| `rejected` | Relationship is incorrect, non-derivational for this feature, or unsuitable | Never display as a derivational family link |
| `quarantined_cross_cluster` | Edge joins otherwise distinct exploratory clusters or creates a suspicious bridge | Do not display; retain for investigation |

Do not collapse these statuses into a single numeric confidence score. A high score in one dimension must not compensate for a critical failure in another.

## Evidence dimensions

Review each relationship across the following dimensions.

### 1. Lexical validity of both endpoints

- Confirm that both source and target are real, appropriately spelled lexical items.
- Record the dictionary or corpus evidence and its version.
- A word-list match establishes lexical attestation only. It does not prove the proposed derivation or meaning.
- If either endpoint lacks reliable lexical support, keep the edge in review or reject it, depending on the evidence.
- Avoid treating multiple resources with shared underlying data as fully independent confirmations.

### 2. Morphological validity

- Identify the actual morphological operation: prefixation, suffixation, or another explicitly supported derivational process.
- Confirm that the proposed base and affix plausibly form the target in the relevant spelling and language variety.
- Distinguish derivation from inflection, spelling resemblance, compounding, clipping, and accidental substring overlap.
- Do not infer an affix merely because one word is contained in another.
- Preserve the source's original relationship type and morpheme annotation, even if a reviewer adds a normalized interpretation.

### 3. Part-of-speech compatibility

- Record source POS and target POS separately.
- Check whether the POS transition is plausible for the proposed derivation.
- A POS change can be valid and is often expected; a POS mismatch is a prompt to investigate, not an automatic rejection.
- If POS is unknown, ambiguous, or inconsistent across sources, require review.
- Never overwrite POS data to make a relationship appear compatible.

### 4. Semantic relationship and transparency

- Confirm that the target meaning is genuinely related to the proposed base in the relevant sense.
- Check whether the derivation is transparent enough to be useful to learners.
- Watch for lexicalized meanings, homographs, specialized terminology, and cases where a shared form masks unrelated senses.
- A historically or technically valid relationship may still be too opaque for a beginner-facing family list. Such cases can be retained as research data without being shown by default.

### 5. Source quality and traceability

Every candidate should retain, where available:
- Source dataset and version.
- Original source row or record identifier.
- Source and target forms.
- Source and target POS.
- Morpheme and relationship type.
- Lexical validation evidence and exact validation status.
- Review reasons and reviewer decision.

Do not discard original evidence when normalizing or deduplicating records. If multiple sources or paths support the same target, preserve all paths.

### 6. Learner value and display suitability

- Prefer common, useful, understandable derivatives.
- Avoid overwhelming a learner with rare technical forms, obscure historical forms, or low-value edge cases.
- Keep direct derivations distinct from transitive relatives.
- Do not make a word appear related merely because it shares a large graph component.
- A valid relationship can be retained in the research dataset while being excluded from the default WordCard display.

## Decision gates

Apply gates in order. A failed gate cannot be overridden by a favorable result elsewhere.

1. **Endpoint gate:** both words must be sufficiently established as lexical items, or the relationship remains under review.
2. **Derivation gate:** the proposed relationship must be derivational for this feature, not merely inflectional, orthographic, or graph-connected.
3. **Meaning gate:** the target must have a defensible semantic relationship to the proposed source.
4. **Traceability gate:** the evidence and provenance must be retained well enough to audit the decision.
5. **Display gate:** the relationship must be useful and clear enough for the intended WordCard experience.

If a gate cannot be evaluated, use `review_required`, not approval.

## Automatic processing versus human review

### Safe to automate

- Normalize case and whitespace without changing the original source form.
- Deduplicate identical records while retaining all source-row provenance.
- Detect missing fields, malformed POS labels, and conflicting annotations.
- Flag likely inflectional patterns for separate handling.
- Detect high-degree nodes, multi-parent targets, unusually large components, and cross-cluster bridges.
- Generate review queues and reports.

### Not safe to approve automatically

- Semantic relatedness.
- Whether a form is a genuine derivative rather than a coincidental substring.
- Whether a specialized or lexicalized meaning is appropriate for learners.
- Whether competing parent paths represent valid alternative derivations.
- Whether an edge should be displayed on a learner-facing card.

Automated lexical matches may raise confidence that a word exists, but they must not promote a relationship directly to `approved_for_wordcard`.

## Multi-parent target policy

A target may legitimately have more than one derivational parent.

- Preserve every distinct source-attested path.
- Do not overwrite one parent with another.
- Deduplicate the target word in the visible list, not the underlying relationship evidence.
- Approve each parent-to-target relationship independently.
- On a target's WordCard, show only approved direct relationships by default.
- If multiple approved paths exist, the interface may show the target once and retain alternative derivations in a detail or evidence view.
- Do not infer that all parents of a target are mutually related or that all their other relatives belong in one family.

This is important given the current audit's 2,696 targets with multiple distinct incoming source parents. That count is a review population, not a count of errors.

## Representative case tests

These examples use the existing research findings and illustrate how the rubric should behave. They are not final manual approvals.

### activation

Observed paths:
- `activate → activation`, verb to noun, `-ion`, lexically supported candidate.
- `active → activation`, adjective to noun, `-ation`, review required.

Decision:
- Keep both paths independently.
- The target should not be duplicated in the visible list.
- Review the second path on its own merits; the existence of the first path does not validate or invalidate it.
- Do not display either path until it reaches the approved status.

### unacceptably

Observed paths:
- `acceptably → unacceptably`, prefix `un-`, lexically supported candidate.
- `unacceptable → unacceptably`, suffix `-ly`, lexically supported candidate.
- `accept → unacceptably`, curated seed, manual review.

Decision:
- Preserve the two compositional paths separately.
- Keep the curated direct path under review unless its derivational analysis is independently justified.
- Do not flatten all three paths into one unqualified family relationship.

### reenactment

Observed paths:
- `enactment → reenactment`, prefix `re-`, lexically supported candidate.
- `reenact → reenactment`, suffix `-ment`, review required.
- `enact → reenactment`, prefix-shape review flag.

Decision:
- Review each path separately for morphological structure and meaning.
- A shared target does not make all proposed segmentations equally valid.
- Retain the prefix-shape warning; do not silently normalize it away.

### absorbency

Observed parent candidates include `absorb`, `absorbance`, and `absorbent`, with differing evidence and statuses.

Decision:
- Do not choose one parent based only on graph structure or frequency of incoming records.
- Evaluate each proposed derivation and POS transition separately.
- Preserve multiple valid paths if supported; otherwise keep uncertain paths in review.

### archduchess

Observed paths include candidates involving `archduke`, `duchess`, and `duke`, with a prefix-shape review flag on one path.

Decision:
- Treat the prefix/compound structure as a specific morphological analysis question.
- Do not treat every connected form as an interchangeable parent.
- Require explicit evidence for the exact relationship shown to learners.

### leptogenesis

Observed links:
- `genesis → leptogenesis`, proposed prefix `lepto`.
- `lepton → leptogenesis`, proposed suffix `genesis`.

Both records were review-required in the examined validation data. This is a useful demonstration that a shared target can bridge otherwise distinct graph neighborhoods.

Decision:
- Keep both edges quarantined or under review until the morphology, lexical status, and intended meaning are established.
- Never merge the large gene/genesis and lepton neighborhoods merely because they share this target.
- Do not show the connection as an ordinary learner-facing family link without review.

## WordCard display policy proposal

1. Show only `approved_for_wordcard` direct derivational links in the default family area.
2. Keep inflections and comparative/superlative forms in their own feature group.
3. Do not display review-required or quarantined edges as if they were confirmed facts.
4. A target word appears once in a visible list even if it has multiple approved parents.
5. Opening a family word must load that word's own relationships from the shared relationship graph, not reuse only the original root's local list.
6. Preserve relationship direction internally. A reverse navigation link may be generated for navigation, but it must not be misrepresented as a reverse derivation.
7. Keep the evidence, alternate paths, and review state available for maintenance and future correction.

## Suggested review record

Each reviewed edge should have fields equivalent to:

- `relationship_id`
- `source_word`
- `target_word`
- `source_pos`
- `target_pos`
- `morpheme`
- `relationship_type`
- `source_dataset`
- `source_version`
- `source_rows`
- `lexical_evidence`
- `semantic_evidence`
- `review_status`
- `review_reasons`
- `reviewer_decision`
- `reviewer_notes`
- `display_eligible`

These are conceptual fields; map them to the existing schema rather than creating duplicate or conflicting fields without a migration plan.

## Acceptance criteria for the research pipeline

The pipeline is ready to produce a WordCard candidate export when it can demonstrate that:

- No connected component is automatically treated as a family.
- Every exported display relationship has an explicit approved status.
- Multi-parent targets retain all source paths without duplicate visible words.
- Inflectional relationships are separated from derivational relationships.
- Uncertain edges and cross-cluster bridges are excluded from the default display export.
- Provenance and licensing attribution survive every transformation.
- A report can explain why each displayed relationship was approved.
- A family word opened from a WordCard resolves its own direct relationships.

## Current research data context

The previous validation audit identified 2,696 targets with multiple distinct incoming parents. Of their 5,498 incoming relationship records, 1,782 were marked `lexically_supported_candidate` and 3,716 `review_required`. These are pipeline labels, not human approvals.

The earlier graph audit also demonstrated that connected components can be misleading, including the 538-member exploratory cluster involving gene/genesis and lepton through `leptogenesis`. This rubric therefore treats component membership as a triage aid only.

## Decision

Adopt this rubric as a proposed review policy for the research branch. Do not use the existing automated statuses as final approval, and do not change `main` or the live website as part of this work.

## Sources and licensing

The candidate relationship data examined in this project includes MorphyNet English derivational morphology. Preserve its attribution to Batsuren, Bella & Giunchiglia (2021), *MorphyNet*, SIGMORPHON 2021, and comply with the source's CC BY-SA 3.0 licensing obligations for adapted data. Keep the original license and attribution files with any derived distribution.
