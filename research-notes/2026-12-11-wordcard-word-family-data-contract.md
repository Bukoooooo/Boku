# Boku WordCard word-family data contract

Date: 2026-12-11  
Research branch: `research/word-family-expansion-2026-12-09`  
Related policy: `2026-12-11-word-family-approval-rubric.md`

## Purpose

Translate the relationship approval rubric into a practical data and behavior contract for the WordCard system. This is a research specification for the Website Development track to review. It is not an instruction to modify production or `main`.

## 1. Separate words from relationships

A word and a relationship are different records.

### Word record

A word record represents a dictionary entry and should own the data needed for its own WordCard, including:
- Stable word ID.
- Canonical display spelling.
- Pronunciation/audio reference.
- Part of speech, potentially multiple senses or POS values where supported.
- True syllable information.
- Optional learner-facing visual chunks.
- Definition and example data.
- Existing word-level metadata such as favorites or learning progress, where applicable.

A family link must resolve to the canonical word record. It must not be a miniature text-only word that bypasses normal WordCard behavior.

### Relationship record

A relationship record represents one directed, evidence-backed morphological claim:
- Stable relationship ID.
- Source word ID.
- Target word ID.
- Relationship type.
- Morpheme or affix annotation.
- Source POS and target POS, where available.
- Source dataset and version.
- Original source row IDs.
- Validation status.
- Review reasons and reviewer decision.
- Display eligibility.

Keep multiple relationship records when distinct sources or analyses support the same source-target pair. They may be grouped for display, but their evidence must remain recoverable.

## 2. Direction and navigation

Store derivation direction explicitly as source/base to derived target.

For a relationship `happy → happiness`:
- `happy` has an outgoing derived-word relationship to `happiness`.
- `happiness` has an incoming base-word relationship from `happy`.

A WordCard may offer navigation in both directions, but reverse navigation is not a claim that the derivation runs both ways.

Recommended query behavior:
- On a base word card, retrieve approved outgoing direct relationships.
- On a derived word card, retrieve approved incoming direct relationships.
- If the product wants to show both bases and derivatives together, label or group the two directions clearly.
- Do not retrieve every node in the same connected component.

## 3. Direct links versus transitive relatives

Default family display should be direct-only.

Example:
- `care → careful`
- `careful → carefully`

On the `care` card, `carefully` should not automatically appear as a direct derivative merely because it is reachable through `careful`.
On the `carefully` card, `careful` may appear as its direct base if that edge is approved.
A separate expanded graph exploration feature could show indirect relatives, but it must label them as indirect and must not silently mix them with direct family links.

## 4. Multi-parent targets and deduplication

A target can have multiple approved parent relationships.

Example:
- `parent-A → target`
- `parent-B → target`

Data behavior:
- Preserve both relationship records.
- Resolve both to the same canonical target word record.
- Show the target word once in a visible related-word list.
- Retain the set of approved paths for detail, provenance, or future explanatory UI.
- Never choose a single parent by overwriting the other.
- Do not merge the two parents' other relatives into a single family.

Deduplication is a presentation concern, not a data deletion operation.

## 5. Eligibility filter

The default WordCard relationship query should include only records that satisfy all of the following:
- Explicitly approved for WordCard display.
- Derivational relationship type supported by the product.
- Both endpoints resolve to canonical word records.
- Not marked rejected or quarantined.
- Not classified as inflectional or comparative/superlative.
- Required provenance and audit fields are present.

Do not treat `candidate`, `lexically_supported_candidate`, or `review_required` as approved.

If the existing schema does not yet contain `approved_for_wordcard`, do not silently map an existing automated status to it. Add a reviewed decision through a controlled migration or approval layer.

## 6. WordCard interaction contract

When a user clicks a related word:
1. Resolve the canonical word ID.
2. Open the same universal WordCard component used for every other word.
3. Load that word's own dictionary data and own direct relationship records.
4. Preserve normal word behavior: capitalization, pronunciation, favorites, POS, syllables, definitions, and other supported controls.
5. Do not inherit the previous card's family list or display state as if it belonged to the clicked word.

The related-word item should behave as navigation to a real dictionary entry, not as a special family-only object.

## 7. Suggested API/query shape

The exact implementation can vary. The contract is more important than a particular endpoint.

Conceptual request:
```text
getWordCard(wordId)
getApprovedRelationships(wordId, direction = "both", directOnly = true)
```

Conceptual response:
```json
{
  "word": {
    "id": "word-id",
    "spelling": "happiness",
    "pronunciation": null,
    "partOfSpeech": ["noun"]
  },
  "relationships": {
    "bases": [
      {
        "wordId": "happy-id",
        "spelling": "happy",
        "relationshipIds": ["relationship-id"],
        "morpheme": "-ness"
      }
    ],
    "derived": []
  }
}
```

This is illustrative only. Do not copy it as a literal production schema without checking the current Boku data model. In particular, pronunciation, POS, and morpheme values must come from the canonical records and approved source evidence, not be invented.

## 8. Minimum quality-assurance tests

### Canonical entry behavior
- Open a word from search.
- Open the same word from a family link.
- Confirm both routes render the same canonical WordCard and the same word-level features.

### Relationship direction
- Open a base word and confirm approved outgoing derivatives appear.
- Open a derived word and confirm its approved base appears.
- Confirm the UI does not label the reverse navigation as reverse derivation.

### Multi-parent behavior
- Use a fixture with two approved parents for one target.
- Confirm the target appears once in the visible list.
- Confirm both parent paths remain available in the underlying data or evidence view.
- Confirm one parent is not overwritten by the other.

### Direct versus transitive behavior
- Use a three-node chain A → B → C.
- Confirm C is not shown as a direct derivative of A by default.
- Confirm B is shown as a direct derivative of A and A as a direct base of B.

### Approval filtering
- Create fixtures with candidate, lexically supported candidate, review required, approved, rejected, and quarantined statuses.
- Confirm only approved relationships appear in the default family UI.
- Confirm changing an automated validation label cannot silently make a relationship display-eligible.

### Word behavior
- Click a related word and test audio, capitalization, POS, syllables, favorite control, definition, and all other standard card functions.
- Confirm the clicked word loads its own family relationships, not the previous card's relationships.

### Data integrity
- Confirm duplicate visible targets do not cause relationship records to be deleted.
- Confirm provenance survives export/import.
- Confirm missing endpoints and invalid IDs fail safely without broken clickable cards.
- Confirm offline mode uses the same approved relationship data and does not produce a different family list.

### Safety and licensing
- Confirm uncertain and quarantined relationships are excluded from the learner-facing export.
- Confirm MorphyNet attribution and CC BY-SA 3.0 notices remain attached to adapted data and distributions.

## 9. Acceptance checklist for a WordCard release

A release should not be considered family-system complete until:
- Every related-word click opens the universal WordCard.
- Every word card can retrieve its own incoming and outgoing approved direct relationships.
- Multi-parent targets are represented without data loss or duplicate visible entries.
- Indirect graph relatives are not mixed into direct family lists.
- Only manually approved relationships appear in the default learner-facing UI.
- Inflections remain separate from derivational families.
- Offline and online behavior agree.
- The maintenance workflow can identify and correct a bad relationship without editing every affected word card individually.

## 10. Handoff note

This contract is intended for the Boku Website Development track. The development team should first inspect the current branch's actual word schema, family-link implementation, and WordCard routing. Then map these requirements to the existing architecture. Do not create a parallel word store or duplicate WordCard component if the current application already has canonical equivalents.

No production code, `main`, or live deployment was changed by this research note.
