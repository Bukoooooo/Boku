# Boku WordCard word-family data contract

Date: 2026-12-11
Research branch: research/word-family-expansion-2026-12-09
Related policy: 2026-12-11-word-family-approval-rubric.md

## Purpose

Translate the relationship approval rubric into a practical data and behavior contract for the WordCard system. This is a research specification for the Website Development track to review. It is not an instruction to modify production or main.

## 1. Separate words, family groups, memberships, and relationships

These are four different records.

### Word record

A word record represents a dictionary entry and owns the data needed for its own WordCard, including:
- Stable word ID.
- Canonical display spelling.
- Pronunciation/audio reference.
- Part of speech and supported senses.
- True syllable information.
- Optional learner-facing visual chunks.
- Definition and example data.
- Existing word-level metadata such as favorites or learning progress, where applicable.

A family link must resolve to the canonical word record. It must not be a miniature text-only word that bypasses normal WordCard behavior.

### Family group

A family group is a reviewed set of words that Boku chooses to present together as one lexical family. It needs:
- Stable family ID.
- Optional display anchor or label.
- Group type, such as derivational family or shared-root family.
- Group-level evidence and review status.
- Display eligibility.

A family group is not the same thing as a connected component in an exploratory graph. It must not be generated for learner display by blindly taking transitive closure over all candidate edges.

### Family membership

A family membership connects one canonical word record to one approved family group. It needs:
- Family ID and word ID.
- Membership kind, such as direct derivational member, shared-root member, or lexicalized participial adjective.
- Evidence references and review rationale.
- Human decision and display eligibility.

Membership is many-to-many. A word may legitimately belong to more than one reviewed family group.

### Relationship record

A relationship record represents one evidence-backed claim between two lexical entries. It needs:
- Stable relationship ID.
- Source word ID and target word ID.
- Relationship kind.
- Directionality, which may be directed or symmetric depending on the source relation.
- Morpheme or affix annotation, where supported.
- Source POS and target POS.
- Source dataset, version, and original source row IDs.
- Validation status, review reasons, human decision, and display eligibility.

Keep multiple relationship records when distinct sources or analyses support the same pair. They may be grouped for display, but their evidence must remain recoverable.

## 2. Family panel behavior: group membership, not direct-neighbor-only

The compact family panel on a WordCard should show the approved members of the word's reviewed family group, not only the word's immediate incoming or outgoing edges.

This is required so that every member card shows the same family set. For example, if a user opens Beautifully from the Beautiful card, the Beautifully card should still show the approved Beauty family members. It should not lose the family merely because Beautifully is not the base of every other member.

The panel must:
- Load every approved family group membership for the current word.
- Display the approved members of those group(s), deduplicated for presentation.
- Resolve every displayed item to its canonical WordCard.
- Keep the same group membership set when navigating from one member to another.
- Support a word belonging to more than one family group.
- Exclude unapproved, rejected, or quarantined memberships.

Family-group membership does not claim that every member is directly derived from every other member. It only says that the reviewed words belong in the same learner-facing family group.

## 3. Preserve direct relationship direction separately

Store direct derivation direction explicitly as source/base to derived target.

For a relationship happy → happiness:
- happy has an outgoing derivation relationship to happiness.
- happiness has an incoming base relationship from happy.

A WordCard may offer navigation in both directions, but reverse navigation is not a claim that the derivation runs both ways.

The relationship layer should preserve:
- Direct derivational relationships.
- Symmetric derivational-relatedness relationships, such as the OEWN derivation relation.
- Inflectional relationships.
- Pertainym or other lexical relations where useful for evidence.
- Antonymy and other relations that should not automatically create family membership.

Do not convert a symmetric OEWN relation into a directed base-to-derived edge. Do not convert an undirected Linguabase kin pair into a directed derivation.

## 4. Family group boundaries and multi-parent targets

A family group is a curated membership set, not an arbitrary graph component.

A target may have multiple approved direct parent relationships. Preserve each relationship record, resolve them to the same canonical target word, and show the target only once in the compact family panel. Retain all approved paths for detail and provenance. Never overwrite one parent with another.

Do not merge two family groups merely because they share a target or because an exploratory graph connects them. A word may belong to multiple groups if the evidence supports that membership. Group membership does not merge the other relatives of those groups automatically.

Do not infer family membership from reachability alone. Each membership must be explicitly reviewed and approved.

## 5. Inflections and participial adjectives

Keep inflectional forms distinct from derivational family relationships.

Examples that require separate treatment include:
- Past tense and past participle forms such as adopted or redeveloped.
- Present participles and gerunds such as baking or beginning.
- Plurals and third-person forms ending in s or es.
- Comparatives and superlatives ending in er or est.

A lexicalized participial adjective, such as disorganized or underdeveloped, may deserve its own dictionary entry and reviewed family membership. That does not make every verb-to-ed relationship a derivational edge.

The data model should distinguish an inflectional word form from an independently useful lexical entry. If an inflected form has its own WordCard, it must still resolve to canonical word data and keep its form-of relationship separate from derivational family membership.

## 6. Eligibility filters

A family panel should include only memberships that satisfy all of the following:
- Explicitly approved for family-group display.
- The member resolves to a canonical word record.
- The family group itself is approved for learner display.
- Required provenance and audit fields are present.
- The membership is not rejected or quarantined.

A direct relationship detail should appear only when the relationship record is separately approved for that purpose.

Do not treat candidate, lexically_supported_candidate, review_required, or automated preassessment labels as human approval. Do not map an automated status silently to display eligibility.

## 7. WordCard interaction contract

When a user clicks a family member:
1. Resolve the canonical word ID.
2. Open the same universal WordCard component used for every word.
3. Load that word's own dictionary data.
4. Load its approved family-group memberships and the corresponding approved family members.
5. Load its own approved direct relationship details if the UI exposes them.
6. Preserve normal word behavior: capitalization, pronunciation, favorites, POS, syllables, definitions, and other supported controls.

Do not inherit the previous card's family list as transient state. The clicked word must load its own group memberships from the shared data layer. If both words belong to the same group, they will naturally show the same approved family set.

## 8. Suggested query shape

The exact implementation can vary. The contract is more important than a particular endpoint.

Conceptual operations:
- getWordCard(wordId)
- getApprovedFamilyMemberships(wordId)
- getApprovedFamilyMembers(familyId)
- getApprovedRelationships(wordId)

The family panel should query family memberships and group members. Relationship details should query relationship records separately. Do not use graph traversal as a substitute for reviewed group membership.

The response should return canonical word IDs and bind all display values to canonical word records. The exact JSON schema should be mapped to the current Boku data model rather than copied blindly.

## 9. Minimum quality-assurance tests

### Family consistency
- Open every member of a test family.
- Confirm each member card shows the same approved family member set.
- Confirm the list remains consistent after navigating from one member to another.
- Confirm each item opens its canonical WordCard.

### Group boundaries
- Confirm an unapproved group or membership does not appear.
- Confirm a graph-connected but unreviewed word is not added automatically.
- Confirm membership in one group does not merge the other relatives of a second group.
- Confirm a word may belong to more than one approved group without duplicate visible entries.

### Relationship direction
- Confirm direct derivation direction remains source/base to derived target.
- Confirm reverse navigation does not imply reverse derivation.
- Confirm symmetric OEWN relations remain direction-neutral.
- Confirm Linguabase membership pairs remain undirected.

### Multi-parent behavior
- Use a fixture with two approved parents for one target.
- Confirm the target appears once in the family panel.
- Confirm both parent paths remain in the underlying relationship data.

### Inflection behavior
- Confirm plural, past tense, participle, gerund, comparative, and superlative forms are not automatically imported as derivational family edges.
- Confirm a lexicalized adjective can have its own WordCard without misclassifying its inflectional history.

### Word behavior
- Test audio, capitalization, POS, syllables, favorite control, definition, and all other standard card functions after clicking a family member.
- Confirm the clicked word loads its own family memberships.

### Data integrity and offline mode
- Confirm provenance survives export/import.
- Confirm missing endpoints and invalid IDs fail safely.
- Confirm offline and online behavior show the same approved family groups.

### Safety and licensing
- Confirm uncertain and quarantined memberships are excluded from learner-facing exports.
- Confirm MorphyNet attribution and CC BY-SA 3.0 notices remain attached to adapted data and distributions.

## 10. Acceptance checklist

A release should not be considered family-system complete until:
- Every family member card displays its approved family group.
- Every family link opens the universal WordCard.
- Family groups are reviewed sets, not automatic connected components.
- Direct derivation direction remains separate from group membership.
- Multi-parent relationships are preserved without duplicate visible entries.
- Inflections remain separate from derivational relationships.
- Only approved memberships appear in the default learner-facing UI.
- Offline and online family lists agree.
- A bad membership can be corrected centrally without editing every affected WordCard.

## 11. Handoff note

This contract is intended for the Boku Website Development track. The development team should inspect the current branch's actual word schema, family-link implementation, and WordCard routing, then map these requirements to the existing architecture. Do not create a parallel word store or duplicate WordCard component if the application already has canonical equivalents.

No production code, main, or live deployment was changed by this research note.
