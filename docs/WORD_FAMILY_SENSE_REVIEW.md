# Preliminary multiple-parent sense review

**Status:** human-review notes, not final edge decisions.  
**Sources:** pinned MorphyNet English derivational TSV and Princeton WordNet 3.0 synset glosses.  
**Safety:** no edge is automatically approved or rejected; no production data is changed.

## Why this review exists

A spelling-based relationship can look structurally plausible while connecting unrelated meanings. The validator now attaches up to eight WordNet synset glosses per lemma. The directed graph exporter uses these glosses to generate `build/word-family-multiple-parent-sense-review.md`, pairing target senses with each incoming parent path, POS, morpheme, source row, and warning.

WordNet is a sense cross-check, not a derivational dictionary. A missing WordNet entry does not invalidate a candidate, and matching or contrasting glosses do not independently prove a morphological edge. Technical, rare, and domain-specific terms may require specialist dictionaries.

## High-confidence sense-mismatch candidates

### 1. `earless`: the `earl` parent is a likely homographic false link

Target WordNet gloss: “lacking external ears”.

Incoming MorphyNet records:
- `ear#noun -> earless#adjective`, suffix `less`, row 29575. This matches the target sense.
- `earl#noun -> earless#adjective`, suffix `ess`, row 29576.
- `earl#noun -> earless#adjective`, suffix `less`, row 206736.

WordNet defines `earl` as a British peer title, not an ear-related body part. The `earl` edges are strong candidates for rejection from the derivational family after checking a second dictionary/source. Preserve the raw records and record the eventual review decision separately.

### 2. `unionization`: `ionization` is a likely spelling collision

Target WordNet gloss: “act of forming labor unions”.

Incoming MorphyNet records:
- `ionization#noun -> unionization#noun`, prefix `un`, row 27993.
- `union#noun -> unionization#noun`, suffix `ization`, row 27992.
- `unionize#verb -> unionization#noun`, suffix `ation`, row 224396.

WordNet defines `ionization` in terms of forming ions and chemical/electrical processes, while `unionization` concerns labor unions. The `ionization -> unionization` record is a strong candidate for rejection as a false parent. The `union` and `unionize` paths are semantically plausible, with POS and derivational details still requiring review.

## Ambiguous or layered cases

### 3. `unjustly`: likely parallel derivation, not a simple parent-child chain

Incoming records include:
- `just#adverb -> unjustly#adverb`, prefix `un`, row 205791. WordNet's `just` adverb senses do not cleanly match the relevant adjective sense; the edge already has a POS-evidence warning.
- `justly#adverb -> unjustly#adverb`, prefix `un`, row 222951.
- `unjust#adjective -> unjustly#adverb`, suffix `ly`, row 8536.

WordNet defines `unjustly` as “in an unjust manner” and `justly` in terms of moral/social standards or honesty. These forms are semantic opposites, but the most transparent morphological path is `unjust#adjective -> unjustly#adverb`. Treat the `justly -> unjustly` record as an antonymic/parallel-formation candidate, not an automatically accepted parent edge.

### 4. `unacceptably`: multiple paths may be meaningful

Incoming records include:
- `acceptably#adverb -> unacceptably#adverb`, prefix `un`, row 222904.
- `unacceptable#adjective -> unacceptably#adverb`, suffix `ly`, rows 24388 and 220387.
- A curated `accept#verb -> unacceptably#adverb` seed.

WordNet glosses define `acceptably` as “in an acceptable manner” and `unacceptably` as “to an unacceptable degree”. The prefix edge may express a meaningful negative counterpart, while the adjective-to-adverb edge is also a clear derivational path. Keep both as candidates pending sense/usage review; treat the duplicate `-ly` source rows as repeated evidence, not two separate parents.

### 5. `unemployment`: a layered family path

Incoming records include:
- curated `employ -> unemployment`;
- `employ#verb -> unemployment#noun`, prefix `un`, row 205053;
- `employment#noun -> unemployment#noun`, prefix `un`, row 319.

WordNet's `unemployment` sense is the state of not having a job; `employment` includes the state of having a job. The employment path is semantically plausible. The direct `employ` edge may represent a multi-affix derivation (`un-` plus `-ment`) that the source has simplified into one prefix annotation, so preserve it but do not treat the annotation as a complete morphological analysis.

### 6. `unreliability`: two plausible paths and one broad seed

Incoming records include:
- `reliability#noun -> unreliability#noun`, prefix `un`, row 28912;
- `unreliable#adjective -> unreliability#noun`, suffix `ity`, row 222127;
- curated `rely -> unreliability`.

WordNet glosses connect reliability with being dependable and unreliability with not being dependable. Both the negative-prefix path and adjective-to-noun path are semantically plausible. The curated `rely` edge is a broad family connection rather than a direct derivational analysis and should remain separately attributed.

## Decisions for the data model

1. Keep every original source record, even when a human reviewer later rejects its use in a displayed family.
2. Separate `candidate`, `accepted`, `rejected`, and `disputed` edge review states from source validation status.
3. Permit a word to have multiple incoming candidate edges, but require sense and morphology review before showing multiple parents as direct derivations.
4. Represent parallel formations and antonymic relations separately from direct derivation where evidence supports that distinction.
5. Preserve multi-affix analyses as such when the source annotation only captures one affix; do not pretend the annotation explains the full transformation.
6. Use WordNet glosses to prioritize review, never as the sole authority for technical or rare words.

## Next review target

Apply the same sense-first process to the remaining nodes with three or more incoming relationships, then prioritize cross-cluster prefix links whose source base is absent or heavily altered. Do not bulk-reject candidates based on string distance alone.
