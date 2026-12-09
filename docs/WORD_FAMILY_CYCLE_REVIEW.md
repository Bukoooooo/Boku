# Directed word-family cycle review

**Status:** preliminary manual triage, not final lexical adjudication.  
**Source:** pinned MorphyNet English derivational TSV.  
**Purpose:** inspect reciprocal directed loops detected in the research graph.  
**Safety:** no source edge is deleted and no production family is changed.

The first full directed-graph export detected six edges participating in three reciprocal loops. These loops are useful validation cases: a directed morphology graph must retain source evidence while preventing cycles from being mistaken for a simple one-way derivational tree.

## 1. `data` ↔ `datum`

| Direction | POS | Morpheme | MorphyNet row |
|---|---|---|---:|
| `data -> datum` | noun -> noun | `um` | 220699 |
| `datum -> data` | noun -> noun | `a` | 221775 |

**Triage:** likely number/lexical-variant relationship rather than ordinary derivation. The pair is commonly used as plural/singular forms in formal usage, though `data` is also widely used as a mass noun. Do not display this as a normal derivational branch. Preserve it for an inflection/number-variant review path.

## 2. `aortography` ↔ `aortographic`

| Direction | POS | Morpheme | MorphyNet row |
|---|---|---|---:|
| `aortography -> aortographic` | noun -> adjective | `ic` | 112547 |
| `aortographic -> aortography` | adjective -> noun | `y` | 224132 |

**Triage:** unresolved. The suffixes and POS changes are plausible, but the reciprocal edges create a cycle and the candidate forms need specialist lexical/sense confirmation. Keep both source records visible. Do not choose a direction based on spelling alone.

## 3. `thinning` ↔ `thinner`

| Direction | POS | Morpheme | MorphyNet row | Existing validation warning |
|---|---|---|---:|---|
| `thinning -> thinner` | noun -> noun | `er` | 223836 | POS evidence needs review |
| `thinner -> thinning` | noun -> noun | `ing` | 223456 | POS evidence and possible inflection/comparison |

**Triage:** likely an inflectional/comparative or participial/gerund relationship rather than a derivational family edge. The current validator already flags the `-ing` edge for manual review. Keep the records in the research output, but exclude them from an approved derivational tree unless a lexical source establishes a distinct derivational sense.

## Implementation implications

- A cycle is a review signal, not permission to discard source evidence.
- The graph exporter records the cycle edge IDs and keeps every directed relationship.
- The family-tree UI should not recursively render a cycle as an infinite nested tree. It should display the reviewed primary path and show reciprocal/cross-links separately.
- Inflection, number variants, and derivation should be represented as distinct relationship types.
- No cycle edge is approved automatically.

## Next review work

1. Confirm the lexical status and intended senses of the two aortography forms.
2. Add an explicit inflection/number-variant relationship layer for pairs such as `data` / `datum`.
3. Keep `thinning` / `thinner` out of the derivational import until their POS and sense records are checked.
4. Add a graph test that confirms cycles remain detectable and preserved after export.
