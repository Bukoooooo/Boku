# Official WordCard Part-of-Speech Meanings Standard

**Status:** Official Boku WordCard standard  
**Effective:** 2026-12-19  
**Applies to:** Light and every future word with multiple meanings or multiple parts of speech.

This document establishes the approved reusable mechanism for presenting meanings grouped by part of speech (POS). It records the behavior and visual treatment approved for the WordCard and makes them the default for future vocabulary additions.

## 1. Core rule

A word may have multiple meanings, and those meanings may belong to different parts of speech. Store each meaning as its own record and assign it to the correct POS. The WordCard must present those meanings in separate POS groups.

Do not flatten meanings from different parts of speech into one undifferentiated definition list. Do not assume that every word has every POS.

## 2. Word data requirements

Each meaning record should use the existing canonical WordCard meaning structure:

- `id`: stable, unique identifier for the meaning within the word.
- `partOfSpeech`: the meaning's grammatical category, normalized to lowercase (for example, `noun`, `verb`, `adjective`, or `adverb`).
- `definition`: the meaning itself, written clearly and accurately.
- `examples`: an array containing only authentic, source-supported examples or examples explicitly supplied by the user.
- `usageNotes`, `synonyms`, and `antonyms`: optional supporting data; include only when verified and relevant.
- `verification`: the review/verification state of the meaning.
- `sources`: provenance for the definition and any supporting material.

Keep the original legacy definition in the underlying record when needed for compatibility or preservation. Do not display a duplicate legacy-definition panel alongside the new meaning groups.

## 3. POS selector behavior

- Show only POS categories that actually have meanings for that word.
- Use the approved compact, text-like selector. The text itself is clickable; do not turn the selector into large filled buttons or cards.
- The selected POS uses yellow text and a thin yellow underline.
- Do not use a blue filled highlight, blue panel, or nested selection box.
- Keep the selector compact, with minimal spacing and no unnecessary increase in WordCard height.
- The first available POS group is selected by default.
- Preserve keyboard accessibility and visible focus treatment.
- Selecting a POS changes which meaning group is shown; it must not change the word, its spelling, pronunciation, practice controls, or other WordCard behavior.

The current renderer's preferred display order is adjective, adverb, noun, then verb, followed by any other available categories. Categories absent from a word's data must not be shown.

## 4. Meaning display

- Display meanings belonging to the selected POS only.
- Keep each meaning as readable plain definition text inside the WordCard.
- When a POS has more meanings than the compact initial preview, keep the remaining meanings accessible through the existing expand/show-more interaction. Do not make the WordCard unnecessarily tall by displaying every meaning at once.
- Do not add decorative blue panels, oversized buttons, or nested cards around the definitions.
- Do not display empty meaning entries.

## 5. Examples and authenticity

This is a strict content-quality rule:

- Never invent example sentences.
- Never generate example sentences merely to make a meaning look complete.
- Add an example only when it is authentic and supported by a traceable source, or when the user explicitly supplies it.
- If no acceptable example is available, leave `examples` empty and show no example area.
- Do not invent meanings, usage notes, synonyms, antonyms, or etymologies. Research and verify them before adding them.
- Preserve uncertainty honestly through the verification state. Do not present review-required or unverified content as fully verified.

## 6. Shared implementation requirement

The POS meaning mechanism is part of the official reusable WordCard system, not a Light-only feature.

- Implement and maintain it in the canonical WordCard renderer and shared styles.
- Main WordCards and SecondaryWordCards must use the same interaction model and approved selected-state treatment.
- Secondary cards may retain their approved compact sizing, but must not revert to the old blue selected highlight.
- Browse, history, collections, search results, and other WordCard surfaces must inherit the shared behavior wherever they render the applicable WordCard component.
- Do not create separate one-off POS selectors for individual words or surfaces.
- Future changes must preserve existing spelling, audio, favorites, practice, and card navigation behavior.

## 7. Acceptance checklist for every future word

A word with multiple meanings is ready for integration only when:

1. Each meaning has a stable ID and the correct POS assignment.
2. Only applicable POS categories appear in the selector.
3. The selected POS is indicated by yellow text and a thin yellow underline.
4. Selecting each POS reveals only its own meanings.
5. The first available POS is selected initially.
6. Additional meanings remain accessible without making the card excessively tall.
7. No invented or unsupported examples are present.
8. Source and verification information are retained in the data.
9. No duplicate legacy-definition panel is displayed.
10. The behavior remains consistent in Main and Secondary WordCards.
11. Existing WordCard interactions remain intact.

## 8. Important distinction

This standard approves the **mechanism, interaction, and presentation** for future words. It does not automatically certify the accuracy of any particular word's definitions. Each word's meanings and supporting content must still pass the normal research, source, and review process.

The existing Light entries remain subject to their recorded verification status. Do not treat this standard as retroactive verification of those definitions.
