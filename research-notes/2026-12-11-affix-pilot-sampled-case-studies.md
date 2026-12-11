# Ten-affix pilot: sampled morphological boundary cases

Date: 2026-12-11  
Research branch: `research/word-family-expansion-2026-12-09`  
Sample: generated from workflow run #1066, artifact 16489640671, with seed `boku-affix-pilot-2026-12-11-v1`.

This note examines selected target-centred sample records against independent lexical or etymological references. It is a research interpretation aid, not a human decision ledger. No edge is approved or rejected here.

## 1. unlockable: two distinct structures and meanings

Sample records:
- `lockable → unlockable`, prefix `un-`, source row 39337, review-required.
- `unlock → unlockable`, suffix `-able`, source row 39338, review-required.

Cambridge distinguishes:
- "not able to be locked" (the negative-prefix reading);
- "able to be unlocked" (the verbal-reversal plus `-able` reading).

The morphological analysis by Vikner & Vikner explicitly treats the two readings as different constituent structures: `un + lockable` versus `unlock + able`. Both proposed paths can therefore be meaningful, but they describe different senses and should not be flattened into one undifferentiated relationship.

**Boku implication:** retain sense-specific alternative paths. A WordCard may need sense-linked relationship detail when one spelling has two different morphological analyses. The sample records remain review-required because endpoint lexical validation is incomplete.

Sources:
- [Cambridge Dictionary: unlockable](https://dictionary.cambridge.org/dictionary/english/unlockable)
- [Vikner & Vikner (2008), Hierarchical Morphological Structure and Ambiguity](https://pure.au.dk/portal/en/publications/hierarchical-morphological-structure-and-ambiguity/)

## 2. breathable: shared historical root is not the immediate base

Sample records:
- `breath → breathable`, suffix `-able`, source row 222200, clean lexical-support candidate.
- `breathe → breathable`, suffix `-able`, source row 7786, clean lexical-support candidate.

Etymonline gives the formation as `breathe + -able`. It also explains the historical relationship between `breath` and `breathe`, but that does not make the noun `breath` the immediate base of `breathable`.

**Boku implication:** endpoint attestation and common-root relatedness do not validate the exact source-to-target edge. The `breathe → breathable` candidate has direct etymological support. The `breath → breathable` edge needs a separate explanation before it can be treated as a direct derivation. Do not convert the pair into an automatic shared family decision merely because the words are related.

Source:
- [Etymonline: breathable](https://www.etymonline.com/word/breathable)

## 3. disagreeable: historically borrowed formation versus a tempting English reanalysis

Sample records:
- `agreeable → disagreeable`, prefix `dis-`, source row 8561, clean lexical-support candidate.
- `disagree → disagreeable`, suffix `-able`, source row 206351, clean lexical-support candidate.

Etymonline traces `disagreeable` to Old French `desagreable`, formed from `des-` plus `agreable`. Oxford also identifies the Old French source and relates it to `agreer`. This is strong evidence for the agreeable-side analysis and a warning against assuming that the modern verb `disagree` must be the immediate base simply because the target ends in `-able`.

The present-day meaning is "unpleasant", which is compatible with the negative/oppositional history. The evidence does not by itself settle every possible synchronic reanalysis, so the two MorphyNet edges must remain separate review questions.

**Boku implication:** record historical formation and current productive analysis separately. Do not infer an immediate base from POS shape or suffix appearance alone.

Sources:
- [Etymonline: disagreeable](https://www.etymonline.com/word/disagreeable)
- [Oxford Learner's Dictionaries: disagreeable](https://www.oxfordlearnersdictionaries.com/definition/english/disagreeable)

## 4. disjointed: participial adjective, not a simple `dis-` + `jointed` case

Sample records:
- `jointed → disjointed`, prefix `dis-`, source row 224321, clean lexical-support candidate.
- `disjoin → disjointed`, suffix `-ed`, source row 219977, review-required.
- `disjoint → disjointed`, suffix `-ed`, source row 206075, review-required.

Etymonline describes `disjointed` as a past-participle adjective from the obsolete verb `disjoint`, ultimately from Old French `desjoint` and Latin `disiungere`. Cambridge and Oxford define the modern adjective as incoherent, disconnected, or not well ordered.

This makes the two `-ed` candidates relevant to a lexicalized participial-adjective analysis. It also makes the direct `jointed → disjointed` prefix proposal questionable as an immediate-base claim: the historical formation is not simply a modern English prefix attached to the adjective `jointed`.

**Boku implication:** keep the adjective as a lexical entry if useful, but distinguish its historical/participial formation from productive prefixation and from ordinary inflection. A WordCard may have a form-of or participial relationship without automatically placing every `-ed` form in a derivational family.

Sources:
- [Etymonline: disjointed](https://www.etymonline.com/word/disjointed)
- [Cambridge Dictionary: disjointed](https://dictionary.cambridge.org/dictionary/english/disjointed)
- [Oxford Learner's Dictionaries: disjointed](https://www.oxfordlearnersdictionaries.com/definition/english/disjointed)

## 5. redefinition: preserve competing derivational paths

Sample records:
- `definition → redefinition`, prefix `re-`, source row 28454, clean lexical-support candidate.
- `redefine → redefinition`, suffix `-ition`, source row 213747, clean lexical-support candidate.
- `redefine → redefinition`, suffix `-tion`, source row 213748, clean lexical-support candidate.

Dictionary.com defines `redefinition` as the act, process, or result of defining again or understanding something differently. The sample includes both a noun-to-noun `re-` path and verb-to-noun nominalization paths, plus separate MorphyNet labels for `-ition` and `-tion`.

**Boku implication:** keep the source records distinct and preserve the alternate parent paths. The same target should appear once in the visible member list, but its evidence should retain all reviewed paths. Do not collapse different suffix labels or select one parent merely because another path exists.

Source:
- [Dictionary.com: redefinition](https://www.dictionary.com/browse/redefinition)

## 6. fulfilment: spelling variants are not separate meanings

Sample records:
- `fulfil → fulfilment`, suffix `-ment`, source row 219358, clean lexical-support candidate.
- `fulfill → fulfilment`, suffix `-ment`, source row 16460, clean lexical-support candidate.

The single-`l` and double-`l` spellings correspond to British and American spelling conventions (`fulfil/fulfilment` and `fulfill/fulfillment`). The sample's distinct source nodes should not be mistaken for two unrelated lexical bases or two different meanings.

**Boku implication:** canonical word identity should support spelling variants and language-variety metadata. Keep original source spellings and row provenance, but avoid duplicating a learner-facing WordCard solely because the spelling convention differs.

Source:
- [Government of Canada spelling reference](https://publications.gc.ca/collections/collection_2020/spac-pspc/S2-158-1996-eng.pdf)

## 7. Review implications

These cases demonstrate why the review queue must preserve:
- sense-specific ambiguity (`unlockable`);
- exact immediate-base evidence (`breath` versus `breathe`);
- historical borrowing versus productive English morphology (`disagreeable`);
- lexicalized participial adjectives versus simple inflection (`disjointed`);
- alternate parent paths and allomorph labels (`redefinition`);
- spelling variants and canonical identity (`fulfilment`).

The machine-generated label `lexically_supported_candidate` is not an approval. The sample contains no human decisions, no learner-facing approvals, and no production approvals.
