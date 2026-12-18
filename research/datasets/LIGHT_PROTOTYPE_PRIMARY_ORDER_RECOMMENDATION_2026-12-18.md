# Light Prototype: Primary Meaning and Display Order Recommendation — 2026-12-18

## Scope

This recommendation combines:
- 47 OEWN 2025 Light senses, unchanged in OEWN 2026;
- historical WordNet 3.0 semantic-concordance tag counts;
- three Webster dictionary entries;
- modern Oxford and Cambridge learner-dictionary evidence;
- the existing Boku Light record and 15-item PR #219 prototype.

This is a research recommendation only. It does not change the live WordCard or the prototype data.

## Recommended default

Preserve the existing Boku adjective meaning as the default visible sense:

**Adjective:** low in physical weight or density.

Reasons:
- It is already the established Boku Light definition and should not be overwritten.
- It is a central modern learner meaning.
- It has the highest historical WordNet tag count among the adjective senses (14).
- Keeping it as the default avoids surprising users while the new POS grouping is being tested.

This is a continuity recommendation, not a claim that the adjective is necessarily more frequent overall than every noun sense.

## Recommended first sense within each POS

| POS | Recommended first sense | Evidence |
|---|---|---|
| Adjective | Low physical weight | Existing Boku definition; modern learner sources; highest adjective tag count (14) |
| Noun | Physical light/radiation/illumination | Highest noun tag count (46); modern learner sources |
| Verb | Provide illumination | Highest verb tag count (12); modern learner sources |
| Adverb | Travel with few burdens (`travel light`) | Only OEWN Light adverb sense; modern Oxford learner support, despite zero historical tags |

For the verb group, keep "ignite/start a fire" close to the top because it is a common modern learner meaning even though the old WordNet tag count for the exact `ignite` sense is only 2. The "begin to smoke" sense has 10 historical tags but is most naturally represented as the phrasal expression `light up`, not as an unqualified primary simple-verb sense.

## Secondary and lower-priority candidates

Keep these available for later enrichment, but do not place them ahead of the common learner meanings without stronger current usage evidence:

- Historical/poetic noun uses: life/existence, day/dawn, prosperity/joy.
- Specialist noun uses: faculty of vision, window aperture/pane, lighthouse, distinguished person.
- Historical/figurative adverb: cheaply.
- Historical/rare verb: become light or bright (supported by Webster International 1907 and Webster Reliable 1911, but absent from OEWN and not prominent in modern learner entries).
- Historical or sensitive adjective uses: unchaste, idle/worthless, giddy/delirious, etc. These need usage/register labels.

## What the 15-item prototype currently represents

The current 15-item fixture is suitable for testing the new POS-selection mechanics, but it is not a complete or final lexicographic entry.

- 9 fixture items have direct OEWN alignment.
- 5 fixture items combine or blur multiple source senses.
- 1 fixture verb has no OEWN match but is separately supported by Webster Reliable 1911.
- When composite groups are expanded, the fixture represents about 21 of the 47 OEWN source senses; 26 source senses are not represented.

Do not respond to the missing 26 by adding all of them immediately. Some are rare, overlapping, specialist, or historical. The next content pass should prioritize modern learner relevance and clear sense boundaries.

## Display guidance for the prototype

1. Keep one Light WordCard.
2. Preserve the current adjective default and original definition.
3. Keep the four POS groups accessible and clickable.
4. Within each POS, place the recommended common sense first.
5. Keep historical, rare, technical, and sensitive senses labelled and lower in the list.
6. Do not merge distinct senses just because their wording overlaps.
7. Keep source mappings and review status separate from display order.

## Frequency caveat

The WordNet 3.0 `tag_cnt` values come from semantic-concordance annotations last updated in 2001. Princeton warns that sense order is not a reliable current-frequency measure. Use these counts only as a historical supporting signal, alongside current learner sources and future contemporary corpus evidence.

Full evidence:
- `LIGHT_WORDNET30_TAG_COUNT_EVIDENCE_2026-12-18.md`
- `LIGHT_MODERN_USAGE_CROSSCHECK_2026-12-18.md`
- `LIGHT_CROSS_SOURCE_ALIGNMENT_2026-12-18.md`

## Status

Recommendation complete for the Light prototype. No production meaning order, POS default, or WordCard behavior was changed.
