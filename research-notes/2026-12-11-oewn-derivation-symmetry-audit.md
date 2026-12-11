# 2026-12-11: OEWN derivation is symmetric, not directional

## Finding

The current MorphyNet/Open English WordNet (OEWN) cross-source audit correctly preserves the row order found in OEWN, but its terminology overstates what that order means. OEWN's WordNet `derivation` relation represents **derivational relatedness between two word senses**, not a directed base-to-derived relationship. The relation is symmetric. Therefore an exact ordered lemma/POS match is useful corroboration that the two lexical items are related, but it does **not** independently corroborate which item is the base and which is derived.

The W3C RDF/OWL representation of WordNet explicitly describes the `der` relation as reflexive/symmetric and maps it to `derivationallyRelated` with the OWL characteristic `Symmetric` (see the `der` definition, lines 485-493): https://www.w3.org/TR/wordnet-rdf/Overview.html#der

The current OEWN 2025 artifact confirms the practical consequence. For the exact casefolded lemma/POS pair audit:
- 73,540 OEWN derivation relation rows were considered.
- 41,454 unique directed lemma/POS pairs were indexed.
- 5,628 MorphyNet derivation edges matched an exact lemma-and-POS pair in OEWN, representing 5,543 unique MorphyNet pairs.
- 12,090 Linguabase pairs had OEWN derivation evidence.
- 11,836 of those Linguabase pairs had OEWN rows in both endpoint orders; zero were one-direction-only.
- 21,780 matched OEWN rows were recorded in each endpoint order, plus 1,228 self-pair rows.

For example, the OEWN 2025 data contains both `resist (verb) → resistant (adjective)` and `resistant (adjective) → resist (verb)` sense-level records. The `relation_direction` value `source_to_target_as_encoded` describes the order of a stored row; it does not turn the symmetric derivational-relatedness relation into a base-to-derived direction.

## Required interpretation change

The existing T1 label, `T1_exact_directed_oewn_corroboration`, is misleading. It should be replaced in future pipeline output with a direction-neutral label such as:

`T1_exact_lemma_pos_pair_oewn_derivational_relatedness`

Likewise, report text should say **exact lemma-and-POS pair corroboration** or **OEWN derivational-relatedness corroboration**, not exact directed corroboration.

Keep the MorphyNet direction exactly as supplied by MorphyNet. OEWN must not:
- approve or reverse a MorphyNet edge;
- establish which endpoint is the morphological base;
- establish an affix or derivational process;
- convert an undirected family membership into a directed derivation;
- be treated as proof that every sense of the two lemmas is related.

OEWN can still provide valuable independent lexical corroboration at the word-sense-pair level. Its sense IDs, POS, synset context, definitions and examples should be used to help a human reviewer decide whether the relevant senses are genuinely related. Where several sense pairs exist, retain them all for review rather than selecting one automatically.

## What the current run says

From workflow run 48704691507:
- MorphyNet/OEWN exact lemma-and-POS pair matches: 5,628 edges.
- T2 near-match audit: 1,939 edges have a same-order lemma pair with a POS variant; 1,939 have a reverse-order lemma pair with a POS variant. These categories may overlap and must not be summed.
- 121,386 T2 edges have no lemma-pair match in either order.
- 5,628 exact-pair edges have 10,904 OEWN sense-relation records attached.
- 2,777 exact-pair edges have more than one OEWN sense-pair record.
- 1,338 have multiple senses on both endpoints; 1,439 have multiple senses on one endpoint; 2,851 have a single source and target sense.
- All 5,628 exact-pair edges have sense-context records in the current queue.
- No human decisions or production approvals were added.

T2 absence remains **not negative evidence**. A POS near-match remains a review lead, not a match. Neither T1 nor T2 is an approval status.

## Follow-up work

1. Update the audit script, review-queue tiers, near-match wording, tests, and reports so OEWN is described as symmetric, direction-neutral derivational relatedness.
2. Preserve MorphyNet's directed edge and provenance as the candidate derivational direction.
3. Reclassify the 5,628 current T1 records as exact lemma/POS pair corroboration, not directional corroboration.
4. Prioritize sense-pair review using the existing sense-context queue. Do not approve from lemma-level overlap alone.
5. Keep every human decision and production approval pending until the relationship, sense fit, endpoints and learner-facing utility pass the established approval rubric.

## Sources and provenance

- Open English WordNet 2025 release: https://github.com/globalwordnet/english-wordnet/releases/tag/2025-edition
- W3C RDF/OWL Representation of WordNet, `der` relation: https://www.w3.org/TR/wordnet-rdf/Overview.html#der
- MorphyNet source and license details are retained in the current research artifact and graph records.
- Workflow run: https://github.com/Bukoooooo/Boku/actions/runs/48704691507

This is a research interpretation correction only. It does not approve, reject, or change any production word-family relationship.


## Latest pipeline rerun

Workflow run 48704691507 completed successfully and uploaded artifact 16483854435. It reproduced the same core counts:
- 5,628 exact MorphyNet/OEWN lemma-and-POS pair matches.
- 10,904 OEWN sense-relation records attached.
- 2,777 edges with more than one OEWN sense-pair record.
- 0 human decisions and 0 production approvals.

The review-queue output now explicitly records:
- oewn_derivation_is_symmetric = true.
- oewn_cannot_establish_base_to_derived_direction = true.
- cross_source_match_status = exact_lemma_pos_pair_match.

The legacy tier key T1_exact_directed_oewn_corroboration remains for compatibility, but its tier definition now explicitly says it is direction-neutral. Do not interpret the legacy name literally. A later schema migration should rename the tier key after updating all downstream consumers and tests.
