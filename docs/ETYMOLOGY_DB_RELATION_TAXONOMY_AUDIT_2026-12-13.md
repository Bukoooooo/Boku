# Etymology-DB relation-label and direction audit

Snapshot: 2026-12-13  
Upstream commit: `35bf42b83b5911e7778e3ed0d0837dc9d12537f9`  
Verified Parquet SHA-256: `8328d0308f04456b2fc82ec36b49af0abd8067b72af19ec7339422645c4837e1`  
Boku-scoped source rows: 330,467  
Schema failures: 0

## Contract

The adapter preserves the upstream `reltype` string verbatim in `relation.relation_type` and source provenance. It does not map source labels to Boku derivation/inflection classes. Direction policy is deliberately narrow:

- `cognate_of`, `doublet_with`, `etymologically_related_to`: symmetric.
- `group_affix_root`, `group_derived_root`, `group_related_root`: structural nodes, direction `none`, not ordinary lexical edges.
- Every other non-structural relation: preserve source subject-to-object order. This is a data-orientation rule, not a claim that the relation is a modern morphological derivation.

## Observed Boku-scope relation labels

| Upstream label | Rows | Adapter treatment |
|---|---:|---|
| `abbreviation_of` | 28 | Preserve source order |
| `back-formation_from` | 160 | Preserve source order |
| `blend_of` | 6,254 | Preserve source order |
| `borrowed_from` | 16,074 | Preserve source order |
| `calque_of` | 383 | Preserve source order |
| `clipping_of` | 378 | Preserve source order |
| `cognate_of` | 24,791 | Symmetric |
| `compound_of` | 39,141 | Preserve source order |
| `derived_from` | 18,359 | Preserve source order |
| `doublet_with` | 3,218 | Symmetric |
| `etymologically_related_to` | 38,243 | Symmetric |
| `group_affix_root` | 1,497 | Structural node |
| `group_derived_root` | 9,483 | Structural node |
| `group_related_root` | 7,932 | Structural node |
| `has_affix` | 10,547 | Preserve source order |
| `has_confix` | 3,076 | Preserve source order |
| `has_prefix` | 26,101 | Preserve source order |
| `has_prefix_with_root` | 84,491 | Preserve source order; label ambiguity retained |
| `has_root` | 2,925 | Preserve source order |
| `has_suffix` | 26,616 | Preserve source order |
| `inherited_from` | 9,835 | Preserve source order |
| `initialism_of` | 1 | Preserve source order |
| `is_onomatopoeic` | 47 | Preserve source order |
| `learned_borrowing_from` | 57 | Preserve source order |
| `named_after` | 20 | Preserve source order |
| `orthographic_borrowing_from` | 25 | Preserve source order |
| `phono-semantic_matching_of` | 152 | Preserve source order |
| `semantic_loan_of` | 133 | Preserve source order |
| `unadapted_borrowing_from` | 500 | Preserve source order |

The 29 labels in this Boku-scoped preview sum to 330,467 rows. The full Parquet inventory reports 30 observed labels; do not confuse the full-file label count with the Boku-targeted subset.

## Ambiguous root/affix label

Upstream README and parser code disagree about root and suffix-with-root relation naming. The inspected Parquet uses `has_root` and `has_prefix_with_root`; the Boku-scoped snapshot contains no separate `has_suffix_with_root` label. The upstream parser assigns both prefix-root and suffix-root parsing to `has_prefix_with_root`.

The adapter intentionally preserves `has_prefix_with_root` without relabeling it as either prefix-root or suffix-root. A consumer must not infer a suffix relation, split the 84,491 rows, or convert them to a modern derivational edge without source-level review and a corrected upstream mapping.

## Structural group hierarchy

The three `group_*` labels account for 18,912 structural group nodes. Their `group_tag`, `parent_tag` and positional fields are preserved in the source fields. A structural group node is not a lexical edge and is excluded from pairwise edge comparison when it has no related term. Do not flatten group membership into pairwise derivations.

## Scope and review status

The 330,467 normalized assertions include 6,475 rows where both endpoints are Boku targets, 238,093 related-endpoint-only rows and 85,899 subject-endpoint-only rows. There are 9,319 locator/hash-only review items. Upstream says individual parsed relationships have not been validated; all rows remain candidates. The 112 unresolved related IDs among target-to-target English edges remain conflict/insufficient-evidence assertions.

No label is approved for learner-facing display by this audit. Historical etymology, borrowing, cognacy, compounds, abbreviations, word formation and structural grouping remain distinct concepts. No production import or dictionary modification was performed.
