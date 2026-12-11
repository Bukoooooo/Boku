# Curated family-seed edge and POS audit

**Date:** 2026-12-11  
**Input:** workflow #1083, artifact `16509815774`  
**Branch:** `research/word-family-expansion-2026-12-09`

## Purpose

Audit how the existing `word-families.json` groups are represented inside the exploratory directed graph. These groups are useful curated family-membership suggestions, but a group list does not necessarily assert that every member is directly derived from the listed base.

This report does not change the curated file, create approvals, or modify production.

## Current generator behavior

In `scripts/generate_word_families.py`, `curated_edges()` creates one edge from each group's `base` to every other word in that group. Each such edge is assigned:
- `source_pos: unknown`
- `target_pos: unknown`
- `morpheme: ""`
- `type: curated_seed`
- no source rows

The exporter correctly preserves these as `relation_kind: curated_seed`, not `derivation`. However, the edges still participate in exploratory connected-component construction and therefore appear in graph-connectivity and edge-cut diagnostics as unknown-POS placeholder endpoints.

## Artifact-level counts

- Curated seed edges: **214**.
- Curated seed edges with source-word POS metadata: **214 / 214**.
- Curated seed edges with target-word POS metadata: **212 / 214**.
- Both endpoints have exactly one metadata POS: **83 / 214**.
- Source has exactly one POS: **94 / 214**.
- Target has exactly one POS: **183 / 214**.
- Source POS is ambiguous (multiple values): **120 / 214**.
- Target POS is ambiguous or unavailable: **31 / 214**.
- Named-family anchor edge-cut cases involving placeholder curated edges: **119**, across **10** families.
- Unique curated placeholder edges in those cases: **32**.
- Unique placeholder nodes in named-family clusters: **28**.

Families whose cut cases involve these placeholder curated edges: `use` (31), `separate` (25), `act` (13), `help` (12), `care` (10), `employ` (10), `form` (5), `move` (5), `possible` (5), and `govern` (3).

The counts are not evidence that these curated family links are wrong. They show that the graph is using untyped membership assertions as exploratory connectivity edges.

## Why POS metadata does not automatically solve the problem

The candidate groups contain POS metadata for nearly all endpoints, but:
- many bases are legitimately polyfunctional (e.g. a base can be a noun and a verb);
- the group list does not specify which sense or POS of the base forms each member;
- the group list does not record an immediate parent for each word;
- the relationship may be historical, analogical, compound, inflectional, or a multi-step derivation rather than a direct base-to-member edge.

Even the 83 seed pairs for which both endpoints have one metadata POS do not thereby acquire evidence of a direct derivational relationship or direction.

## Recommended data-model treatment

1. Keep curated family membership suggestions in a separate membership-candidate layer.
2. Do not convert every group member into a directed base-to-member derivation edge.
3. If curated groups are used to help discover related components, retain that signal as an explicitly undirected `curated_membership_candidate` relation, excluded from derivational path, edge-direction, and morphological connectivity claims.
4. Resolve POS/sense at the individual word or membership level. A single word may have multiple POS; do not force one POS for the entire family.
5. Build directed derivation edges only from individually supported source-to-target formation evidence, with intermediate forms preserved.
6. Keep the existing curated list as a valuable discovery source until its memberships are independently reviewed. Do not delete it or automatically promote it.

## Practical consequence for current audits

The 119 placeholder cut cases should not be read as 119 MorphyNet data errors. They are diagnostics involving curated seed assertions whose endpoints are deliberately POS-unknown. The 32 unique seed edges should be reviewed as membership candidates, not as 32 malformed derivational edges. The current exporter already labels them `curated_seed`; the remaining improvement is to keep them out of derivational connectivity claims while retaining them as a separate source of family hypotheses.

## Decision state

No curated membership is newly approved. No directed derivation edge is added or removed. The current research output remains review-only, and all 31 named-family decisions remain pending.
