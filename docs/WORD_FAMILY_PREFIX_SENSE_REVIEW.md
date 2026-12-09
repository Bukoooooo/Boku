# Quarantined prefix-edge sense review

Date: 2026-12-09

## Scope and policy

This review concerns the 202 MorphyNet prefix-labelled relationships quarantined by the exploratory graph partitioner. The complete machine-generated evidence register is `build/word-family-prefix-sense-review.md` in the research workflow artifact.

The register includes the original MorphyNet source row, source and target POS, affix annotation, source and target WordNet glosses when available, SCOWL/WordNet validation warnings, and the surface-form triage category.

Important limitations:

- WordNet glosses describe senses; they do not establish derivational history.
- Missing WordNet or SCOWL evidence does not prove a form is invalid.
- Surface edit distance is only a queue-prioritization aid.
- A semantically related pair is not necessarily a direct derivational parent-child pair.
- Generic source annotation `prefix` is a morphology placeholder, not an English lexical parent.
- No edge in this review is silently deleted or approved.

## First-pass human review

The following are preliminary classifications based on the source annotations, available WordNet senses, and transparent morphological reasoning. They are not final family-boundary decisions.

| MorphyNet edge | Preliminary interpretation | Review disposition |
|---|---|---|
| `greet -> regret` (`re-`, row 1201) | WordNet senses differ substantially: greeting someone versus sorrow or expressing regret. The apparent shared spelling is not adequate evidence of derivation. | **Probable false connection.** Keep quarantined; seek etymological confirmation before excluding from the evidence archive. |
| `will -> chill` (`ch-`, row 4974) | The senses of *will* and *chill* do not support a prefix-derived relationship. | **Probable false connection.** Keep quarantined. |
| `run -> ember` (`umb-`, row 5482) | WordNet senses of *run* and *ember* are unrelated; no plausible direct prefix construction is apparent. | **Probable false connection.** Keep quarantined. |
| `out -> but` (`be-`, row 332) | The relevant senses of *out* and *but* do not support a derivational relationship. | **Probable false connection.** Keep quarantined. |
| `eat -> fret` (`for-`, row 204727) | The available senses of *eat* and *fret* do not support the proposed relationship. | **Probable false connection.** Keep quarantined. |
| `accelerate -> decelerate` (`de-`, row 11217) | The pair is semantically antonymic and shares a historical Latin root, but *decelerate* is not straightforwardly formed by prefixing *de-* to the complete modern word *accelerate*. | **Parallel/contrasting formation, not a direct parent edge.** Preserve the root-level relationship as a separate research question. |
| `inflate -> deflate` (`de-`, row 2532) | The pair is a clear semantic contrast, but *deflate* is not simply a prefixed derivative of the complete modern word *inflate*. | **Parallel/contrasting formation, not a direct parent edge.** Preserve pending root and etymology review. |
| `explosion -> implosion` (`in-`, row 11239) | The terms describe contrasting outward and inward events. The target is not transparently formed by prefixing *in-* to *explosion*. | **Parallel technical contrast, not a direct parent edge.** Preserve pending etymological review. |
| `accountable -> unaccountably` (`un-`, row 205722) | The target is an adverb meaning “in an unaccountable manner”. It contains both negating `un-` and adverb-forming `-ly`; the immediate adjective base is more likely *unaccountable*. | **Layered derivation.** Retain the source analysis as evidence, but do not display it as a simple one-step parent edge without checking the source's analysis convention. |
| `aesthesia -> anesthesia` (`an-`, row 9014) | The forms are semantically related through the Greek combining form for sensation/perception; spelling and transliteration differ. WordNet glosses contrast awareness with loss of sensation, which is compatible with a related technical formation. | **Plausible spelling-changing/allomorphic relationship.** Retain for specialist etymological confirmation. |
| `network -> internet` (`inter-`, row 7364) | WordNet defines *internet* as a network of networks. This supports a conceptual relationship, but does not by itself establish *network* as the immediate morphological base in the source analysis. | **Potential compound/combining-form relationship.** Keep separate from confirmed direct derivations pending etymological evidence. |

## Placeholder-source records

Sixteen quarantined records use the generic MorphyNet source annotation `prefix`. These are not sixteen ordinary lexical parent words. The graph exporter assigns each one a unique unresolved, non-lexical endpoint so they cannot reconnect unrelated clusters. Their targets, source rows, affixes, and warnings remain available for review.

These records should be investigated as affix-analysis records, not interpreted as relationships from the English noun *prefix*.

## Remaining work

1. Review every remaining edge in the generated 202-edge register, prioritizing cases with WordNet senses on both endpoints.
2. Distinguish direct derivation from layered derivation, compounds, combining forms, parallel formations, and spelling/sense collisions.
3. Consult specialist etymological dictionaries for plausible allomorphs and historical spelling changes.
4. Record each decision with its evidence and confidence; keep unresolved edges unresolved.
5. Only after review, define a separate reviewed relationship layer for learner-facing family paths. Do not turn raw connected components into flat families.

