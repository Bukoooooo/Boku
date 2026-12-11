# 2026-12-11: Named-family cross-source bridges and immediate-base audit

## Scope

This audit compares the 31 named-family seed groups with:
- The exploratory MorphyNet directed derivation graph.
- Open English WordNet 2025 sense relations.
- Linguabase undirected family-membership pairs.

It is a diagnostic audit only. It does not approve family membership or relationship direction.

## Aggregate coverage

The named-family audit contains 31 groups and 332 expected forms:
- 328 expected forms occur in the MorphyNet candidate graph.
- 4 expected forms are absent from that graph.
- 3 named families span multiple exploratory MorphyNet clusters.
- The split families are necessary (2 clusters), form (5 clusters), and develop (2 clusters).

Across all 332 expected forms, there are 1,766 possible unique within-family word pairs:
- 1,414 pairs occur in the Linguabase pair audit.
- 127 unique OEWN derivation pairs occur among expected forms.
- 122 of those OEWN derivation pairs also occur in the Linguabase pair audit.
- Among the Linguabase pairs, 40 have OEWN pertainym evidence and 92 have other OEWN relation evidence. These relation categories can overlap and must not be summed as independent pair counts.

Linguabase pair membership is undirected and describes morphological or etymological kin without specifying the exact relationship. OEWN derivation is symmetric and provides derivational-relatedness evidence, not base-to-derived direction. Neither source should be converted into a directed MorphyNet edge.

## Important cross-cluster bridges

Only two OEWN derivation pairs among the named-family seeds bridge otherwise separate MorphyNet clusters:
- necessary ↔ necessity
- form ↔ formative

Both pairs also occur in Linguabase. These are useful cross-source family-group proposals, but they do not establish derivation direction.

### Necessary family

The MorphyNet graph separates the necessary seed into two clusters. The cross-source pair audit provides:
- necessary ↔ necessity: 2 Linguabase membership rows and 4 OEWN derivation sense-relation rows, with 2 rows in each stored endpoint order.
- necessity ↔ necessitate: 2 Linguabase membership rows and 4 OEWN derivation sense-relation rows.
- necessity ↔ necessitous: 2 Linguabase membership rows and 2 OEWN derivation sense-relation rows.
- necessary ↔ necessarily: 2 Linguabase membership rows and 2 OEWN pertainym rows.
- necessary ↔ unnecessary: 2 Linguabase membership rows and 2 OEWN other-relation rows, including antonymy evidence.

MorphyNet separately proposes direct relationships including necessary → necessarily, necessary → unnecessary, necessity → necessitate, and necessity → necessitous.

This is a coherent candidate family group, not one directed chain. A reasonable learner-facing core to review is necessary, necessarily, unnecessary, necessity, and necessitate. The research-branch vocabulary snapshot lacks necessitate, so it is a useful vocabulary-coverage candidate to recheck against the current development branch. Necessitous is less common and has a narrower sense, so it should receive a lower learner-priority review. Do not automatically include rare forms such as unnecessariness or necessitously without independent lexical and learner-value support.

### Form family

The form seed contains 20 expected forms spread across 5 MorphyNet clusters. Linguabase contains 109 of the 190 possible pairs. OEWN provides 9 derivation pairs among the seed forms, but only form ↔ formative bridges separate clusters.

This supports reviewing family-group membership across some clusters, but it does not justify merging all five clusters automatically. Words such as conform, formal, inform, formative, and transformation may share a broader root family while their direct English derivation paths differ.

### Develop family

The develop seed spans 2 MorphyNet clusters. Linguabase contains 43 of the 45 possible pairs among its expected forms, but the OEWN derivation pairs do not bridge the two clusters.

Linguabase therefore provides broad family-group evidence, not a direct relationship classification. The group includes forms such as develop, redevelop, redevelopment, undeveloped, and underdeveloped. Their direct derivation and inflectional histories still need separate review.

## Four expected forms absent from the MorphyNet candidate graph

The named-family seed currently stores all expected forms in a field called expected_lemmas. That field mixes lexical entries with inflected or participial forms and should be split in a future seed-schema revision.

- disorganized: present as an adjective in OEWN 2025 and in mainstream dictionary evidence, but absent from the MorphyNet candidate graph. It should be considered as a lexicalized participial adjective and a candidate family-group member, not silently fabricated as a directed edge.
- underdeveloped: present as an adjective in OEWN 2025 and in mainstream dictionary evidence, but absent from the MorphyNet candidate graph. Review its lexical entry and family membership separately.
- redeveloped: dictionary evidence identifies it as the past simple and past participle of redevelop. Treat it first as an inflectional form of redevelop, unless a distinct adjective sense is supported as its own lexical entry.
- mismanaged: dictionary evidence identifies an adjective/participle use, but it is absent from the OEWN 2025 lexical-entry file and MorphyNet graph. Review whether Boku should store a separate lexicalized adjective entry, an inflectional form, or both sense records.

The seed schema should distinguish expected lexical entries, expected inflectional forms, and expected lexicalized participial adjectives. Missing from MorphyNet does not mean invalid as a word.

## Immediate-base errors in the re- candidates

The high-priority re- pilot contains examples where the source proposes a direct English base relationship that is not supported by etymology:

- member → remember: remember comes through Old French remembrer and Latin rememorari, from re- plus memorari. It is not derived from the English noun member. This is a strong reject or quarantine candidate for the proposed direct edge.
- solution → resolution: both words share the Latin root solvere, but resolution is not formed by adding English re- to the English noun solution. Treat this as a shared-root or etymological relation, not a direct solution → resolution derivation.
- cognition → recognition: both words trace to Latin cognoscere, but recognition is not formed by adding English re- to the English noun cognition. Treat the pair as shared-root evidence, not a direct English derivation.

All three endpoints are lexically supported in the current validation data. This demonstrates that lexical support for both endpoints does not validate the proposed immediate base, affix segmentation, or meaning. Human relationship review remains essential.

Sources for these etymology checks:
- https://www.etymonline.com/word/remember
- https://www.etymonline.com/word/recognition
- https://www.etymonline.com/word/resolution

## Implications for the WordCard family model

The compact WordCard family panel should be driven by approved family-group membership, not only by direct incoming or outgoing relationship edges.

A family group is a reviewed set of words. It may include:
- Directly derived lexical entries.
- Words connected through a shared root or symmetric derivational-relatedness evidence.
- Lexicalized participial adjectives that have their own dictionary entries.

It must not include every node reachable through an unreviewed graph component. It must also keep inflectional forms separate from derivational family relationships.

Store family-group membership separately from relationship records:
- Family membership determines which approved group members appear on each member's WordCard.
- Relationship records preserve direct direction, symmetric relatedness, inflection, and other relation types.
- Group membership does not imply that every pair of members is directly derived from one another.

This model ensures that opening any member of a family shows the same approved family set, while preserving the linguistic distinctions needed for accurate explanations and future relationship details.

## Linguabase caution

The Linguabase pair audit contains 4,251,838 source membership rows and 3,884,862 unique undirected pairs. Of those pairs:
- 2,449,912 have at least one multiword endpoint.
- 2,632 have an affix-like endpoint.
- 31,157 have active MorphyNet pair corroboration.
- 30 have only quarantined MorphyNet pair matches.
- 3,853,675 have no MorphyNet pair match.

No human or production approvals were created.

This source is valuable for proposing family-group membership and vocabulary coverage, but it is not a clean direct-derivation graph. Multiword phrases, affix-like endpoints, and unspecified kin relationships must be filtered or reviewed before learner-facing use.

## Recommended next research steps

1. Add a named-family cross-source bridge queue that joins all expected family pairs to Linguabase and OEWN evidence, including pairs that do not already exist as MorphyNet edges.
2. Preserve OEWN derivation as symmetric relatedness and Linguabase as undirected kin.
3. Keep MorphyNet direct derivation claims directed and subject to immediate-base and sense review.
4. Split named-family seed expectations into lexical entries, inflectional forms, and lexicalized participial adjectives.
5. Revise the WordCard data contract so approved family-group membership drives the family panel and direct relationship edges remain a separate layer.
6. Keep all group memberships and relationships pending until the established approval rubric is satisfied.

## Provenance

- MorphyNet English derivational morphology v1, CC BY-SA 3.0.
- Open English WordNet 2025, CC BY 4.0 plus the underlying Princeton WordNet 3.1 license notice.
- Linguabase source rows and source IDs retained in the workflow artifacts.
- Workflow artifact: https://github.com/Bukoooooo/Boku/actions/runs/48704691507

This report creates no human decisions, family approvals, or production memberships.


## MorphyNet source-base anomalies and boundary-proposal audit

A separate source-row audit identifies 35 MorphyNet source-base anomalies:
- 19 records where the recorded source lemma appears to concatenate a candidate base with the target lemma.
- 16 records using a generic source placeholder labelled prefix rather than a lexical base.
- 30 reconstructed candidate bases have an OEWN lexical entry.
- 5 reconstructed candidate bases have no OEWN lexical entry.
- 0 of the malformed recorded source-lemma strings are themselves attested as OEWN lexical entries.
- 19 records have both original POS codes unknown.
- All 35 decisions remain pending; 0 approvals.

Examples include:
- roundaround → around, prefix a, candidate base round.
- wayunderway → underway, prefix under, candidate base way.
- electronantielectron → antielectron, prefix anti, candidate base electron.
- criticismautocriticism → autocriticism, prefix auto, candidate base criticism.
- metabolicphotometabolic → photometabolic, prefix photo, candidate base metabolic.
- Generic placeholder rows include prefix → unisex, prefix uni, candidate base sex, and prefix → outstrip, prefix out, candidate base strip.

The candidate base reconstructed by removing a prefix from a target is only a hypothesis. It must not replace the malformed source lemma automatically. Keep the raw TSV row, source row ID, recorded source lemma, reconstructed candidate base, and POS evidence side by side for human review. Some apparent prefixes are combining forms or technical bound forms rather than ordinary English prefixes.

The 188 component-boundary proposals also remain entirely unapproved:
- 146 source components have split-boundary dossiers.
- 188 boundary proposals are pending.
- 150 proposals match exact MorphyNet source rows, 4 use normalized matches, 18 require POS enrichment review, and 16 have unresolved placeholder endpoints.
- 0 proposals have an exact OEWN derivation-pair match.
- The component priority tiers contain 30 P1 proposals with both endpoints exact-POS attested, 104 P2 proposals with one endpoint exact-POS attested, 14 P3 proposals with neither endpoint exact-POS attested, and 40 P4 proposals with an unresolved endpoint or POS.
- No human decisions or production approvals have been created.

Even the P1 proposals are only review priorities. Exact lexical attestation of both endpoints does not establish that the proposed affix or immediate-base relationship is correct. Several proposals are obvious near-base or root-overlap traps, including bush → rebuke, inflate → deflate, and interpolate → extrapolate. These must not be accepted from string-shape triage alone.

The 188 proposals are useful as a bounded review queue, but none should enter the WordCard family panel without the endpoint, relationship, sense, and learner-utility gates in the approval rubric.
