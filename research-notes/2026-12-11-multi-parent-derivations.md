# Research note: multi-parent derivations and WordCard family boundaries

Date: 2026-12-11
Repository: Bukoooooo/Boku
Branch: research/word-family-expansion-2026-12-09
Scope: analysis only. No production vocabulary, family data, application code, or main branch changed.

## Method

Inspected the archived GitHub Actions artifact `boku-word-family-research` from workflow run `48260082827`, specifically `build/word-family-validation.json`. Counted distinct incoming source words per target across the candidate relationship records. A multi-parent target here means that the same derived target has at least two distinct source words in the source graph. It does not mean those sources are semantically interchangeable or that the target belongs in every source's learner-facing family.

## Results

- Unique target words with at least one incoming relationship: 125,269.
- Targets with multiple distinct source parents: 2,696.
- Relationship records pointing into those multi-parent targets: 5,498.
- Of those incoming relationship records: 1,782 are classed as `lexically_supported_candidate`; 3,716 remain `review_required`.

The 1,782 figure is not approval. It is a candidate status based on lexical cross-reference checks, which the validation report itself warns are not proof of sense, derivational correctness, or learner usefulness.

## Representative multi-parent patterns

### Potentially legitimate convergent derivation: `activation`

Incoming records include:
- `activate → activation`, verb to noun, suffix `-ion`, lexically supported candidate.
- `active → activation`, adjective to noun, suffix `-ation`, review required due to POS evidence.

This illustrates a legitimate design possibility: a derived word can have more than one plausible morphological path. WordCard should be able to retain multiple evidence-backed parents rather than force one canonical parent. Each path still needs its own review.

### Multiple routes through a derivational chain: `unacceptably`

Incoming records include:
- curated seed `accept → unacceptably`, requiring manual review.
- `acceptably → unacceptably`, prefix `un-`, lexically supported candidate.
- `unacceptable → unacceptably`, suffix `-ly`, lexically supported candidate.

The target has multiple derivational analyses and intermediate forms. This does not justify flattening all connected nodes into a single unstructured list. The data model should preserve each directed path and POS transition.

### Bridge and boundary warning: `reenactment`

Incoming records include:
- `enactment → reenactment`, prefix `re-`, lexically supported candidate.
- `reenact → reenactment`, suffix `-ment`, review required.
- `enact → reenactment`, prefix record flagged because the source base does not appear at the target end.

This is a good example for keeping source records while distinguishing direct evidence from questionable or structurally unusual analyses.

### Likely lexical/POS review issue: `absorbency`

Incoming records include:
- `absorb → absorbency`, verb to noun, suffix `-ency`, lexically supported candidate.
- `absorbance → absorbency`, noun to noun, suffix `-y`, lexically supported candidate.
- `absorbent → absorbency`, verb to noun, suffix `-cy`, review required due to POS mismatch/evidence.

The graph's multiple parents may include competing analyses, source annotation oddities, and potentially valid alternate derivations. Do not automatically render every parent as a simple sibling family member.

### Prefix/semantic ambiguity: `archduchess`

Incoming records include:
- `archduke → archduchess`, suffix `-ess`, lexically supported candidate.
- `duchess → archduchess`, prefix `arch-`, lexically supported candidate.
- `duke → archduchess`, prefix `arch-`, review required because the source base does not appear at the target end.

This shows why spelling-shape heuristics cannot replace lexical/morphological analysis. A word may have more than one interpretable formation path.

## Product/data-model recommendations for Boku

1. Store derivations as directed edge records, not only as a list of family words.
2. Permit a target to have multiple incoming parents; never overwrite one parent with another.
3. Keep source word, target word, source POS, target POS, affix/morpheme, derivation type, source dataset, original source row(s), and review status on each edge.
4. Distinguish direct derivations from transitive relatives. A word reached through a two-step path should not be presented as if it were a direct derivative of the selected WordCard headword.
5. WordCard's compact family area should show only reviewed, direct relationships by default. Multi-parent target records should be deduplicated visually but retain all provenance internally.
6. If a target has multiple reviewed derivations, show it once in the family list and preserve the alternative derivation details for an expanded evidence view.
7. Keep review-required, lexically supported candidate, and manually approved as distinct statuses. Do not treat any automated candidate status as approval.
8. Keep inflectional and comparative forms separate from derivational family links, especially where suffixes such as `-s`, `-ed`, or `-ing` are flagged for review.

## Terminology and count reconciliation

The artifact's top-level audit reports 214 curated seed edges and 126,714 individual member review items. The validation report reports 129,735 relationship records and 5,841 candidate groups. The later graph partition quarantines 272 prefix edges and produces 6,061 exploratory clusters. These are different units and processing stages; do not conflate them with the previously reported 188 boundary proposals. The 188 count needs its own source file/checkpoint before being treated as equivalent to any of these totals.

## Next research actions

- Produce a categorized report of all 2,696 multi-parent targets: same-affix competing parents, distinct affix routes, curated-seed overlaps, POS conflicts, and likely inflection/false-positive patterns.
- Inspect high-degree targets and their original MorphyNet row numbers.
- Establish a human approval rubric for direct WordCard family display.
- Keep all work on this research branch. No changes to `main` or the live site.
