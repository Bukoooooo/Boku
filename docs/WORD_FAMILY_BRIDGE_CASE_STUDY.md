# Case study: a shared derived term can bridge two word families

**Status:** exploratory example from MorphyNet, not an approved family decision.  
**Cluster:** `cluster:2293:0`  
**Size:** 236 lexical members, 246 directed relationships.  
**Boku base candidates:** `electromagnetic`, `logic`, `logical`, `logically`, `magnetic`.

## Why this cluster matters

The undirected connected component combines a magnetic/electromagnetic branch with a logic/logical branch. The directed graph shows that at least one word has incoming relationships from both sides. That is not necessarily a bad edge: it may be a genuine cross-family derivative or compound-like formation. But it should not force the entire magnetic and logic families into one learner-facing family tree.

## The key bridge: `magnetologic`

The source graph contains two directed relationships into `magnetologic#adjective`:

| Source | Target | MorphyNet relation | Source row |
|---|---|---|---:|
| `logic#adjective` | `magnetologic#adjective` | prefix `magneto` | 25932 |
| `magnetology#noun` | `magnetologic#adjective` | suffix `ic` | 224068 |

The graph's anchor-separation audit identifies `magnetologic#adjective` as an articulation node. Removing it separates the Boku anchor lemmas into distinct groups, including the magnetic/electromagnetic anchors and the logic/logical anchors.

**Interpretation:** this is a strong example of why the graph must allow multiple parents and why a shared derived form must not automatically merge every reachable word into one family. The `magneto-` element may be better treated as a combining form rather than an ordinary productive prefix, but that classification needs lexical evidence and review.

## Other multi-parent bridges in the same cluster

The review report also identifies:

- `electromagnetic#adjective`, with incoming paths from `magnetic` and `electromagnet`.
- `ferromagnetic#adjective` and `ferrimagnetic#adjective`, each with multiple incoming source paths.
- `ferromagnetism#noun`, `paramagnetism#noun`, and `magnetization#noun`, which also separate anchor groups in the structural audit.

These are not automatically wrong. They are candidates for a distinct combining-form / compound relationship layer.

## Data-model decision

1. Keep each source edge and its original row.
2. Preserve all parents on a derived node.
3. Allow a derived node to appear as a shared member or cross-link in more than one reviewed family.
4. Distinguish ordinary prefixation from combining forms such as `magneto-`, `electro-`, `bio-`, `neuro-`, and `photo-` only when supported by an explicit classification source or curated review.
5. Do not use a shared compound-like term as permission to merge both full families.
6. In Boku, show the core family tree first and shared compounds / combining-form relatives separately.

## Next research task

Build a source-backed inventory of English combining forms and compound-forming elements. Then classify candidate MorphyNet prefix edges as ordinary prefixes, combining forms, or unresolved. This classification must be reviewable and must not delete or rewrite the original source annotation.
