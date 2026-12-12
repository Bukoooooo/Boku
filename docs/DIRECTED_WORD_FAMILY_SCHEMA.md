# Directed word-family graph: proposed data model

**Status:** research design, not production schema.  
**Scope:** derivational relationships and learner-facing word-family trees.  
**Safety:** this document does not change application data or approve any candidate relationship.

## 1. Core decision: store a directed graph, not a flat family list

A word family is not reliably represented by one undirected connected component. The source data records directed derivational relationships, and a word may have more than one supported derivational path. Therefore:

- Store lexical nodes and directed edges separately.
- Preserve every source-to-target relationship, its part of speech, affix, source record, and review decision.
- Allow multiple incoming edges when sources support multiple derivations.
- Treat connected components as exploratory groupings only.
- Assign a family boundary explicitly after review; do not define a family as "everything reachable from one connected component."
- Build the user-facing tree as a view over the graph. The display may select a primary path while showing alternate parents and cross-links.

This structure is technically a directed graph and may be a DAG after accepted edges are checked. Do not assume it is acyclic: detect cycles and send them to review rather than silently removing an edge.

## 2. Separate lexical nodes from spelling strings

A node should represent a lexical item, not just a raw spelling. At minimum, its identity includes a normalized lemma and part of speech. The same spelling with different parts of speech must not be collapsed into one node.

Suggested deterministic key:

`normalized_lemma#pos`

Examples:

- `separate#adjective`
- `separate#verb`
- `separation#noun`
- `necessarily#adverb`

If POS is unknown, use an explicit `unknown` value and keep the node unresolved. Do not silently merge it with a known-POS node. Sense identity can be added later when a source provides reliable sense identifiers; POS alone does not resolve homographs. The current research validator now stores up to eight WordNet synset glosses per lemma, with POS and synset lemmas. These glosses are contextual evidence for human sense review, not proof of derivation or family membership.

Suggested node fields:

| Field | Purpose |
|---|---|
| `node_id` | Stable identifier for the lexical item + POS |
| `lemma` | Display spelling |
| `normalized_lemma` | Matching key, without changing display spelling |
| `pos` | Source-supported part of speech |
| `boku_status` | Existing entry, missing entry, or unknown |
| `lexical_evidence` | SCOWL, WordNet POS and synset glosses, Boku metadata, and future dictionary evidence |
| `sense_status` | Unchecked, sense-checked, ambiguous, or disputed |
| `review_status` | Candidate, accepted, rejected, or needs review |

## 3. Directed relationship records

An edge means that a specific source supports a relationship from one lexical node to another. It does not imply that every member is a direct derivative of the family anchor.

Suggested edge fields:

| Field | Purpose |
|---|---|
| `edge_id` | Stable source-qualified identifier |
| `source_node_id` | Base / source lexical node |
| `target_node_id` | Derived / target lexical node |
| `relation_kind` | Derivation, compounding, conversion, allomorph, or other reviewed relation |
| `morpheme_type` | Prefix, suffix, infix, compound, or unknown |
| `morpheme` | Exact source annotation, e.g. `un`, `ly`, `ation` |
| `source_pos` / `target_pos` | POS used to resolve the endpoint node |
| `source_pos_original` / `target_pos_original` | Exact normalized source annotations, including `unknown` |
| `source_pos_resolution` / `target_pos_resolution` | Whether POS came from the source annotation, a single-POS fallback, or remains ambiguous |
| `source_evidence` | Dataset, version/commit, source row or record ID, license |
| `validation` | Lexical support, POS agreement, shape warnings, and review notes |
| `review_status` | Candidate, accepted, rejected, or disputed |

Do not replace the original source annotation with an inferred affix. If a spelling change means the source base is not visible in the target, retain the source edge as an exception candidate and request stronger evidence. Do not use spelling similarity alone to create a new edge.


### 3.1 Keep morphological edges separate from other kinds of relatedness

A single flat "related words" list is not sufficient. Store the relationship type and the basis for family membership separately. In particular, do not turn every Linguabase relative or every shared historical root into a direct English derivation edge.

| Classification | Example | Boku treatment |
|---|---|---|
| Direct derivation | `observe → observer`, `nation → nationality` | Directed morphological edge with source/target POS, morpheme, evidence, and review status. |
| Conversion | A noun used as a verb without an overt affix | Directed `conversion` edge only when the direction is evidenced. |
| Compounding | `fire + wood → firewood` | Separate `compounding` relation, not affixation. Preserve each constituent. |
| Inflection | `great → greater`, `clean → cleanest`, `bite → biting` | Separate inflection/form layer. Do not place comparative, plural, tense, or participle forms in the derivational family tree. |
| Orthographic or allomorphic variant | British/American spelling variants or documented alternate forms | Store in a separate variant layer; do not present a spelling variant as a new derivational child. |
| Analogical or contrastive formation | A form created by analogy with another word or pattern | Keep as a reviewed formation/evidence note. It is not automatically a derivational family edge. |
| Sibling derivations | `like → unlike` and `likely → unlikely`; `correspond → correspondence` and `correspond → correspondingly` | Link each form to its supported common base. Do not create a direct sibling-to-sibling edge. |
| Shared etymological base | `ecstasy / ecstatic`, `continuum / discontinuous`, `arrive / river` | Family-level `shared_etymological_base` membership only when the historical base is documented. Do not infer a direct English derivation or its direction. |
| Borrowing or cognate relation | English forms descended from related forms in another language | Keep in a separately labelled historical/etymological layer. |
| Onomastic or patronymic relation | `James → Jameson` | Separate proper-name layer. Exclude from ordinary learner vocabulary families by default. |
| Phrase contraction | `could → chud` | Separate phrase-formation/contraction record, not a derivational edge. |
| Semantic relation | Synonym, antonym, hypernym, hyponym, meronym | Store in the separate word-relations database, preferably sense-keyed. Do not mix with morphological family edges. |
| False similarity or homonym trap | `den / density`, `lighter / sunlight` | No family edge. Retain only as an audit/rejection record if useful. |

The existing `family_membership_basis` field is the correct place to express a documented shared etymological base. Such membership must not be expanded into all-to-all pairwise derivation edges. `relation_kind` should describe a direct edge, such as derivation, conversion, compounding, or a reviewed variant relation.

Case-folding is only a candidate-matching aid. Preserve original spelling, capitalization, POS, and sense evidence. The anchor sample contains a capitalized `River` record alongside lowercase `river`, and proper-name pairs such as `James / Jameson`; case-folding must not erase those distinctions.

For WordCard display, the default family area should show accepted direct derivations. Inflections belong in the forms area, compounds and shared-root relatives should be separately labelled, and synonyms/antonyms belong in the separate word-relations area. No review queue or cross-source match is itself an approval.


### 3.2 Relation subtypes exposed by the 55-family source audit

The case studies show that a single generic `derivation` label is not sufficiently informative for research review. The implementation can retain a broad top-level `relation_kind`, but should add a controlled `formation_subtype` (or equivalent) when evidence supports it. Proposed subtypes:

| Formation subtype | Example | Required distinction |
|---|---|---|
| `suffixation` | `happy#adjective → happiness#noun` | Record the immediate base, POS change, and exact suffix. |
| `prefixation` | `happy#adjective → unhappy#adjective` | Record the immediate base and prefix; do not infer from spelling alone. |
| `backformation` | `devaluation#noun → devalue#verb`; possible `prediction#noun → predict#verb` | Direction is opposite to what surface spelling may suggest. Preserve source disagreement. |
| `conversion` | noun/verb uses of `play`, `work`, `read`, or `use` | Require POS-specific nodes and evidence for direction. |
| `agent_noun` | `write#verb → writer#noun`; `run#verb → runner#noun` | Distinguish the agent role from other -er words. |
| `recipient_noun` | `train#verb → trainee#noun` | Distinguish recipient/passive participant from agent noun. |
| `verbal_noun` | `perform#verb → performance#noun`; `train#verb → training#noun` | Do not confuse with inflectional participles or borrowed action nouns. |
| `participial_form` | `write#verb → written`; `develop#verb → underdeveloped` | Keep inflectional form separate from lexicalized participial adjective. |
| `prefix_plus_participle` | `move#verb → unmoved#adjective`; `write#verb → unwritten#adjective` | Preserve both the prefix and participial formation; do not treat as a simple adjective derivation. |
| `compound` | `play + mate → playmate`; `work + man → workman` | Preserve both constituents; not affixation. |
| `blend` | `work + alcoholic → workaholic` | Preserve blend source and analogical model. |
| `loan_translation` | Old English `underwrite`, modeled on Latin `subscribere` | Record the English morphemes and the source-language model separately. |
| `analogical_formation` | `belief` spelling influenced by `believe` | A spelling/formation note is not automatically a direct derivational edge. |
| `complex_suffixation` / `alternative_bracketing` | `learnability` = learn + -ability; `workability` = work + -ability; `playability` = play + -ability or playable + -ity | Preserve source-supported alternative segmentations and the exact immediate base; do not mechanically split every -ability word into -able + -ity. |

Historical borrowing should remain a separately labelled relation layer, not be presented as productive English derivation. Examples include `creation`, `creator`, `education`, `educator`, `connection`, `movement`, `decision`, `possibility`, `information`, and `formation`. A source may show that two English words share a Latin base without showing that one English lemma was formed from the other.

The source audit also repeatedly found that a target's immediate base differs from the family anchor. Examples:

- `readable → readability`, not `read → readability`.
- `connective → connectivity`, not `connect → connectivity`.
- `manageable → manageability`, not `manage → manageability`.
- `education → educational`, not `educate → educational`.
- `unhappy → unhappiness`, not `happy → unhappiness`.
- `successful → unsuccessful`, then `unsuccessful → unsuccessfully`.

Therefore, the edge model should retain the exact immediate base and avoid generating a flattened all-to-anchor family tree. A recurring suffix-boundary issue is **-ability**. Sources do not always analyze these forms as adjective + -ity: Wiktionary explicitly gives *learnability* = learn + -ability and *workability* = work + -ability; *playability* has competing analyses (play + -ability or playable + -ity); *usability* likewise has competing segmentations. The data model should permit a single complex suffix or multiple source-attributed analyses, rather than forcing one universal split. Un- forms may attach to the resulting noun (*unworkability* = un- + workability), which is a different immediate base from the verb.

The subtype proposal is a design recommendation only; it does not change the current graph schema or approve any candidate edges.

## 4. Family boundaries are explicit records

A family is a reviewed collection of lexical nodes and accepted paths, not an automatic connected component.

Suggested family fields:

- `family_id`: stable internal identifier.
- `display_name`: e.g. "separate word family".
- `anchor_node_ids`: one or more reviewed starting forms. These are display anchors, not necessarily linguistic roots. A shared etymological-root family may have multiple English anchors.
- `member_node_ids`: explicit family membership.
- `accepted_edge_ids`: edges permitted to appear in the learner-facing tree. Each edge is accepted individually; shared-root evidence does not create a direct edge between anchors.
- `family_membership_basis`: `derivational_network`, `shared_etymological_base`, or `mixed`.
- `etymological_base`: optional object containing the historical form, language, and source evidence. Required for `shared_etymological_base` and `mixed` families.
- `boundary_status`: exploratory, needs review, reviewed, approved, or rejected.
- `boundary_notes`: why these members belong together and what remains unresolved.
- `source_component_ids`: traceability back to exploratory source groups.

Allow a node to be associated with more than one family only when evidence supports it. Do not force every connected node into exactly one family.

## 5. Example: the necessary / necessity distinction

The current MorphyNet candidate graph provides these directed paths:

- `necessary#adjective -> necessarily#adverb` (`-ly`)
- `necessary#adjective -> unnecessary#adjective` (`un-`)
- `unnecessary#adjective -> unnecessarily#adverb` (`-ly`)
- `necessity#noun -> necessitate#verb` (`-ate`) is present as a MorphyNet candidate edge in this snapshot. Preserve it with its source annotation, but keep it pending: the etymological account traces English `necessitate` through Medieval Latin `necessitatus/necessitare` from Latin `necessitas`, while English `necessity` entered through Old French/Latin. The candidate may represent a Latin formation pathway rather than a direct modern English noun-to-verb derivation.

MorphyNet does **not** provide a direct edge between `necessary` and `necessity` in this snapshot. The current graph therefore keeps these as separate exploratory clusters. Do not invent a direct edge merely because the words look related. External etymological sources support a broader shared historical base through Latin *necesse/necessitas*. If reviewed and approved, model it as a family with multiple English anchors and an explicit `etymological_base`, while keeping the English derivational branches separate. Preserve the MorphyNet `necessity → necessitate` edge as a pending, source-attributed candidate; do not present it as an accepted English derivation without adjudication.

This example also shows why the graph must preserve POS: `necessary` is an adjective, `necessarily` an adverb, `necessity` a noun, and `necessitate` a verb.

## 6. Example: separate family

The current source data provides a substantial directed family around `separate`, including:

- `separate#adjective -> separately#adverb` (`-ly`)
- `separate#adjective -> separateness#noun` (`-ness`)
- `separate#adjective -> separation#noun` (`-ion`)
- `separation#noun -> separative#adjective` (`-ive`)
- `separative#adjective -> separatively#adverb` (`-ly`)

The same spelling can have more than one POS. Preserve the exact POS used by each source edge; do not assume the adjective and verb senses are interchangeable. Curated Boku family links remain separately attributed and require review.

## 7. Graph validation before learner-facing display

1. Every edge endpoint must resolve to a node with a compatible lemma and POS.
2. Every edge must retain at least one source record or be explicitly marked as a curated Boku relationship.
3. Accepted edges must not be inflection-only relationships.
4. Detect cycles. A cycle is a review issue, not permission to discard evidence.
5. Detect nodes with multiple incoming derivational edges and display alternate paths instead of choosing one silently.
6. Use articulation points in the undirected connectivity view as structural hints for possible bridge nodes in large clusters. Anchor groups must retain POS-specific node IDs, because one spelling can represent multiple lexical items. These are review prioritization signals, not evidence that an edge is false.
7. Detect edges whose source and target POS conflict with lexical evidence.
8. Flag unsupported, rare, technical, archaic, proper-name, and questionable forms for dictionary review.
9. Keep spelling-change/allomorph exceptions visible and source-backed.
12. Distinguish quarantined-link topology: cross_cluster_review means endpoint clusters differ; intra_cluster_quarantined_review means both endpoints remain in one cluster through other paths; cluster_assignment_unresolved_review means one or both cluster assignments are missing. Only true cross-cluster links are family-boundary proposals. The other quarantined links remain in their own review queues.
13. Require every approved family member to be reachable from at least one declared anchor by following accepted directed edges. A reviewed boundary must not silently include disconnected members.
14. Exclude placeholder and unresolved non-lexical endpoints from learner-facing families.
15. For shared_etymological_base or mixed families, require cited evidence for the historical form and language. Multiple anchors are allowed; the shared base never creates a direct derivational edge between them.
10. A family can be approved only after its boundary and all displayed edges have been reviewed.
11. Generate the learner-facing tree from accepted family membership and accepted edges only; keep candidate and disputed relationships out of the default display.

## 8. Recommended implementation sequence

1. [x] Add a deterministic graph-export script that converts the existing candidate and validation artifacts into node and edge records without changing their meaning.
2. [x] Add stable node IDs using lemma + POS, preserving unknown-POS nodes separately and retaining candidate POS options for ambiguous nodes.
3. [x] Add explicit family-boundary records as a separate human decision ledger and diagnostic review queue.
4. [x] Add tests for multi-POS spellings, multiple incoming edges, cycles, and source provenance. Missing/ambiguous endpoints are represented explicitly and reported.
5. [x] Generate categorized reports for cross-cluster edges, multiple-parent relationships, large clusters, and multiple Boku anchors. Add articulation and anchor-separating bridge analysis as structural review hints.
6. [ ] Only after this model is validated, design the Boku UI projection and production import format.

The v1 exporter is implemented at `scripts/export_directed_word_family_graph.py`. The boundary triage generator is `scripts/build_family_boundary_review.py`; it prioritizes clusters using size, anchor multiplicity, and POS-aware anchor-balance diagnostics. The graph exporter distinguishes true cross-cluster links from intra-cluster quarantined links and unresolved cluster assignments; all remain evidence-preserving and pending, while only true cross-cluster links enter the boundary proposal queue. The evidence-linked case-study generator is `scripts/build_word_family_boundary_case_studies.py`; it emits selected bridge groups together with POS-aware lexical profiles, incident source edges, provenance, and validation warnings without making any decisions. The full-graph POS/inflection audit is `scripts/audit_word_family_pos_evidence.py`; it queues POS evidence mismatches, multi-POS annotations, and potentially inflectional suffix relationships for review without accepting or rejecting them. The named-family coverage audit is `scripts/audit_named_word_families.py`; it checks curated test forms against graph coverage, POS variants, source-backed edges, and exploratory cluster splits. Its seed list is a diagnostic test fixture, not an approved family list. External etymological notes can support shared historical-root families with multiple English anchors, but do not authorize direct derivational edges between those anchors. These are review-order hints only. Human boundary decisions live in `data/research/family_boundary_decisions.json`. The learner-facing graph projection is `scripts/build_word_family_trees.py`; it emits complete lexical node records for only explicitly approved families and individually accepted edges, preserves multiple parents, requires all members to be reachable from an anchor, excludes placeholders, and blocks cyclic families. Cycle detection is iterative so large families do not depend on Python's recursion limit. The ledger is intentionally empty at introduction, so zero approved learner-facing families is the correct safe output. All steps run only in the research workflow. See `docs/WORD_FAMILY_PIPELINE.md`, `docs/WORD_FAMILY_RESEARCH_LOG.md`, and `docs/WORD_FAMILY_BRIDGE_CASE_STUDY.md` for related research details.

No production JSON, app code, offline assets, curated family data, or `main` branch should be changed during these steps.
