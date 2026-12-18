# Light Sense Coverage and OEWN Version Audit — 2026-12-18

## Why this audit was opened

The merged Light WordCard test fixture in PR #219 contains 15 provisional paraphrases: 5 noun, 3 verb, 6 adjective, and 1 adverb. Every Open English WordNet source reference currently has `sourceSynsetId: null`. The PR description itself says that exact 2025 synset IDs and sense-by-sense alignment remain pending. These 15 items are therefore a user-interface test fixture, not 15 source-verified OEWN senses.

PR: https://github.com/Bukoooooo/Boku/pull/219

Fixture path: `research/vocabulary-enrichment/light-test-data.js`

## Important release-version distinction

The official Open English WordNet repository now lists a **2026 Edition**, released 11 December 2026, as well as the 2025 Edition released 31 December 2025. The live lemma page at https://en-word.net/view/lemma/light is the current online view and must not be assumed to represent the pinned 2025 data used by the test fixture.

Official release/repository references:
- https://github.com/globalwordnet/english-wordnet/releases
- https://github.com/globalwordnet/english-wordnet

The repository README reports these core-release totals:

| Release | Words | Synsets | Relations |
|---|---:|---:|---:|
| OEWN 2025 | 135,969 | 107,519 | 355,064 |
| OEWN 2026 | 136,018 | 107,535 | 348,517 |

The newer release must be evaluated separately rather than silently replacing the pinned 2025 source.

## Exploratory count from the current live OEWN lemma page

The current live page for `light` displays the following number of senses containing the lemma, grouped by the page's POS sections:

| POS section | Live-page sense entries |
|---|---:|
| Noun | 14 |
| Verb | 7 |
| Adjective (including satellite adjective senses) | 25 |
| Adverb | 1 |
| **Total** | **47** |

Source: https://en-word.net/view/lemma/light

This is an exploratory current-live-page count, not yet the verified count for the pinned OEWN 2025 archive. It is evidence that the 15-item fixture is not intended to represent the complete current OEWN entry.

## Coverage categories visible in the current live entry

The current live page shows a substantially wider semantic range than the 15-item fixture. The following are concise research categories, not approved Boku definitions:

### Noun
- Visible electromagnetic radiation.
- A device/source of illumination.
- A perspective or aspect of a situation.
- Luminosity/brightness.
- An illuminated area.
- Spiritual awareness or divine illumination.
- The visual effect of illumination in art.
- A beloved person described metaphorically as one's light.
- Lighting or a condition of illumination.
- Mental understanding/enlightenment.
- Sparkle, gleam, or animation of expression.
- Public awareness or exposure.
- A visual warning signal.
- A lighter/igniter device.

### Verb
- Introduce illumination.
- Begin smoking.
- Come to rest or settle (the `alight` use).
- Cause something to ignite or burn.
- Fall to someone by assignment or chance.
- Dismount from a horse.
- Start or maintain a fire.

### Adjective
- Low physical weight.
- Pale or low-intensity colour.
- Light military/industrial equipment.
- Small degree, amount, or number.
- Cheerful or free from sadness.
- Illuminated/bright.
- Unstressed vowel or syllable.
- Easily digested / not rich.
- Loose, large-grained soil.
- Sound or colour free from dulling elements.
- Nimble or moving lightly.
- Requiring little effort.
- Low intensity or force.
- Low atomic weight.
- Faint or light-headed.
- Thin or insubstantial.
- Temperate or moderate in consumption.
- Less than a full/legal amount.
- Of little importance.
- Intended as entertainment rather than serious.
- Trivial or silly.
- Designed for easy movement or low weight.
- Low-calorie.
- Easily disturbed sleep.
- A historical/derogatory sexual-behaviour sense that would require careful usage labeling and a decision about whether it belongs in Boku.

### Adverb
- Travelling with few burdens.

## Initial assessment of the 15-item test fixture

The fixture covers several useful central senses, including physical weight, colour, illumination, illumination as a verb, ignition, perspective, and the adverbial travel-light use. However, it omits many distinct senses shown in the current live page.

Some provisional paraphrases may also combine neighbouring but distinct meanings. For example, "source of understanding, knowledge, or guidance" should not be accepted as one OEWN sense without identifying the corresponding synset. Similarly, "small in amount, degree, or intensity" may combine senses that the source separates.

The fixture must remain labelled provisional until every meaning is mapped to the exact pinned source sense. Do not infer synset IDs from definition similarity.

## Required next research actions

1. Extract the exact `light` lemma entries from the pinned OEWN 2025 JSON archive already mirrored in the private Boku datasets.
2. Produce a table with exact synset ID, POS (including adjective satellite distinction), source gloss, examples, and source revision.
3. Compare each of the 15 fixture paraphrases against the 2025 senses: exact match, partial/combined, unsupported, or missing.
4. Separately extract the 2026 `light` entry and produce a 2025-to-2026 delta. Do not change the fixture's source version without an explicit data decision.
5. Reconcile the Webster Complete, International, and Reliable entries with the verified OEWN senses. Treat dictionary evidence as additional independent lexicographic evidence, not as automatic proof of a WordNet synset match.
6. Create a reviewed Boku-friendly paraphrase for each accepted sense, with provenance, usage labels, and human-review state.
7. Keep the live WordCard test fixture and production vocabulary untouched during this research phase.

## Status

- PR #219 fixture structure inspected: complete.
- Fixture counts: 15 provisional paraphrases (5 noun, 3 verb, 6 adjective, 1 adverb).
- Exact OEWN synset IDs in fixture: 0 populated.
- Current live OEWN page exploratory count: 47 entries (14 noun, 7 verb, 25 adjective, 1 adverb).
- Exact pinned OEWN 2025 extraction: pending.
- Exact 2025/2026 comparison: pending.
- Webster Light entry extraction and sense comparison: pending.
- Production import: none.
