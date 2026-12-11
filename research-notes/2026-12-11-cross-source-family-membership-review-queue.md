# 2026-12-11: Cross-source family-membership review queue design

## Status and scope

Research design only. This note defines a review unit for proposed WordCard family membership that is distinct from the existing directed derivation-edge review queue. It does not approve any edge, family group, or production record.

## Why a second queue is required

The directed MorphyNet/OEWN queue answers a relationship question: does a particular source support a proposed base-to-derived edge? The family-membership queue answers a different question: should two or more lexical entries appear together in a reviewed learner-facing family?

These questions must not be collapsed:

- OEWN derivation is symmetric and cannot establish base-to-derived direction.
- Linguabase membership pairs are undirected and may describe morphological or etymological kin without identifying the exact relationship.
- A shared historical base can support a family-level grouping while the English words entered the language through separate branches.
- A connected component is exploratory evidence, not a family approval.
- A valid family membership does not imply an all-to-all set of direct derivation edges.

The necessary / necessity bridge is the key test case. Cross-source evidence supports reviewing them in one broader family, but does not justify inventing necessary -> necessity.

## Review unit

The queue should contain one record per proposed family-group membership decision, not one record per source row and not one record per directed edge.

Recommended identity:

membership_proposal_id = family_candidate_id + lexical_node_id

A proposal identifies one lexical node's proposed inclusion in one candidate family group. Pairwise source evidence is attached as evidence, not treated as the proposal identity. This avoids duplicate decisions when several sources or multiple pair rows support the same member.

## Required proposal fields

| Field | Requirement |
|---|---|
| membership_proposal_id | Stable deterministic ID |
| family_candidate_id | Stable candidate group ID; not an approved family ID |
| display_anchor | Human-readable anchor or group name |
| node_id | Exact lexical node identity, including POS |
| lemma / pos | Preserve display lemma and source-supported POS |
| boku_status | Existing entry, missing entry, or unknown |
| membership_basis | derivational_network, shared_etymological_base, mixed, or unresolved |
| source_component_ids | Exploratory component provenance; never treated as approval |
| supporting_pair_evidence | Source-qualified pair records, preserving original row/relation IDs and endpoint order |
| direct_edge_ids | Related directed candidate edges, if any; do not synthesize edges |
| etymology_evidence_ids | Supporting historical evidence references, if any |
| sense_review_status | Pending, supported, ambiguous, or disputed |
| learner_value_status | Pending, useful, low_priority, or unsuitable |
| boundary_review_status | Pending, accepted, rejected, or needs_review |
| reviewer_notes | Human rationale and exclusions |
| production_approved | Always false in research-generated output |

Each attached source-evidence object should preserve source name/version, original record or row ID, original endpoint forms and POS, relation label, source URL/license where applicable, and whether the evidence is directed or undirected.

## Evidence classes

Keep evidence dimensions explicit rather than converting them into a blended confidence score.

1. **Direct English derivation:** a separately reviewed directed edge. It may support membership, but membership remains its own decision.
2. **Symmetric derivational relatedness:** OEWN derivation can support lexical relatedness, but not direction or sense equivalence.
3. **Undirected morphological/etymological kin:** Linguabase can raise a membership proposal, but does not establish the exact relation.
4. **Shared historical base:** external etymology may support a multi-anchor family group. It must not create a modern English direct edge.
5. **Exploratory graph proximity:** component membership or graph reachability is a discovery signal only.
6. **Lexical evidence:** confirms that a form is a lexical item or sense; it does not prove family membership by itself.

## Decision gates

Evaluate each proposed member independently:

1. **Lexical identity:** resolve lemma, POS, and sense. Keep homographic POS nodes separate.
2. **Relationship basis:** identify whether the proposed membership is based on direct derivation, a reviewed derivational network, shared historical root, or another explicit basis.
3. **Evidence traceability:** retain original source rows and all source endpoint annotations. No reconstructed base may overwrite a malformed source record.
4. **Boundary integrity:** check for false bridges, unrelated senses, broad root families that would confuse learners, and members that belong to multiple groups.
5. **Learner utility:** assess commonness, transparency, and whether the member belongs on the default WordCard family panel.
6. **Human decision:** no automated score or source overlap may set an approval status.

A failed or unevaluable gate leaves the proposal pending or sends it to review. Rejected membership does not automatically reject a separate directed edge, and accepted membership does not approve any edge.

## Queue partitions

Produce separate worklists so reviewers can focus without losing the complete audit trail:

- **Cross-cluster bridge proposals:** source-supported pair(s) connect seed forms in distinct exploratory clusters.
- **Within-cluster boundary proposals:** a candidate group may be too broad or include peripheral members.
- **Shared-root multi-anchor proposals:** external etymology supports a historical base with distinct English branches.
- **Lexicalized participle/adjective proposals:** independently attested participial adjectives require a lexical entry and family decision distinct from inflection.
- **Inflection-only exclusions:** surface forms should map to a lemma/form paradigm rather than become separate derivational family members.
- **Source anomaly quarantine:** malformed source endpoints, placeholders, unresolved POS, and reconstructed candidate bases remain visible but cannot be silently normalized into accepted membership.

## Initial named-family pilot priorities

### Priority A: necessary

Candidate learner-facing core to review: necessary, necessarily, unnecessary, necessity, necessitate.

Keep necessitous lower priority because of its narrower/less common use. Do not auto-include necessitously or unnecessariness without independent lexical and learner-value support.

Preserve separate direct paths already present in MorphyNet:
- necessary -> necessarily
- necessary -> unnecessary
- necessity -> necessitate
- necessity -> necessitous

The cross-source necessary ↔ necessity evidence is membership evidence only. Do not invent a direct edge between them.

### Priority B: form

The seed spans five MorphyNet clusters. The form ↔ formative OEWN/Linguabase bridge is a review lead, not permission to merge all five clusters. Keep distinct English branches such as formal, conform, transform, reform, and inform visible as separate candidate paths until the group boundary is reviewed.

### Priority C: develop

Linguabase coverage is broad, but OEWN derivation pairs do not bridge the two MorphyNet clusters. Review member-level evidence and inflection/participle distinctions before proposing a combined learner-facing group. In particular, distinguish redeveloped as a likely inflectional form of redevelop from lexicalized adjective entries such as underdeveloped.

## Source anomaly handling

The 35 MorphyNet source-base anomalies must be represented as quarantined evidence records, not normalized derivation edges. Preserve:

- original MorphyNet row/edge ID;
- raw recorded source lemma and target lemma;
- original POS codes and morpheme annotation;
- reconstructed candidate base as a separate hypothesis;
- lexical/POS evidence for each endpoint;
- anomaly class and reviewer decision.

The reconstructed base is a search hint only. It must never replace the source's recorded source lemma or establish a direct derivation.

## WordCard display contract

The WordCard family panel should query approved family-group memberships for the current lexical node, then display the approved members of those same group(s). It should not query only direct incoming/outgoing edges. Clicking a family member opens that member's canonical WordCard, which loads its own approved memberships.

Display relationship labels accurately where the UI distinguishes them, for example direct derivative versus shared-root relative. Never imply that every displayed member is a direct derivative of the currently open word.

No pending, rejected, quarantined, or unapproved proposal may appear in the production family panel.

## Acceptance criteria for a future implementation

- A member decision is stable and independently reviewable.
- Multiple source rows can support one proposal without duplicating the member decision.
- Original source records remain recoverable and unchanged.
- Directed edges and undirected family membership are stored separately.
- A member can belong to multiple approved groups when evidence supports it.
- Inflectional forms do not silently become derivational family members.
- Human approval is explicit and auditable.
- Tests prove that accepting family membership does not create direct edges and that opening any approved member WordCard returns the same approved group membership set.

## Current disposition

This is a proposed review-queue contract. No human decisions or production approvals are added by this note. The existing 31 named-family seeds remain diagnostic inputs, and their expected_lemmas field still needs a future schema split into lexical entries, inflectional forms, and lexicalized participial adjectives.
