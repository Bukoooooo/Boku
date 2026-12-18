# Light: Webster Dictionary Candidate Sense Inventory — 2026-12-18

## Scope and method

This review examined the Light entry pages from three historical Webster dictionaries in the private Hugging Face repository. The source PDFs are the exact files listed in the PDF inventory. The page locations were identified through a targeted text-layer search; OCR was also tested on pages without extractable text.

| Source | PDF pages inspected | Printed page reference | Result |
|---|---:|---:|---|
| *Webster's Complete Dictionary of the English Language* (1886) | 850–851 | 772–773 | Noun, adjective, transitive/intransitive verb, and adverb material |
| *Webster's International Dictionary of the English Language*, Vol. I (1907) | 957–958 | 851–852 | Extensive noun/adjective material; explicit adverb and verb entries |
| *Webster's Reliable Dictionary for Home, School and Office* (1911) | 286 | 266 | Compact combined entry covering noun, adjective, transitive verb, and intransitive verb |

The 1911 Reliable entry is especially useful because its compact entry explicitly separates the parts of speech and includes a verb meaning equivalent to "become light or bright."

This is a candidate inventory, not a fully validated entry parser. The historical books use multi-column layouts, abbreviations, and subentries. The lists below paraphrase sense clusters rather than reproduce their definitions.

## Candidate noun meanings

The Webster entries provide evidence for these distinct noun-use clusters:

1. The physical phenomenon or agent that makes objects visible.
2. A source of illumination, such as the sun, a candle, or a lamp.
3. The power or faculty of vision.
4. Daylight, day, or the dawn.
5. The illuminated portion of a picture or artwork.
6. A means of producing or communicating fire/light, such as a match or igniting device.
7. A lighthouse or other navigational light.
8. Mental or spiritual illumination, enlightenment, or knowledge.
9. Something brought into public view; publicity or public awareness.
10. A point of view, aspect, or way of regarding something.
11. A conspicuous or distinguished person.
12. An aperture or opening that admits light.
13. A pane or division of a window.
14. Life or existence (historical/poetic usage in the older entry).
15. Prosperity, happiness, joy, or a favourable period (figurative/historical usage).

### Relation to OEWN 2025

Several clusters align with the 47 verified OEWN senses: physical radiation, a source of illumination, an illuminated part of a picture, mental/spiritual understanding, public awareness, perspective, and a light-producing device.

Potential additional or more finely distinguished Webster uses include day/dawn, the faculty of vision, a window opening or pane, life/existence, a lighthouse, a conspicuous person, and prosperity/joy. These need separate review before being added as Boku senses; some may be historical, figurative, or overly narrow examples rather than independent modern senses.

## Candidate adjective meanings

The Webster entries support or clarify these adjective-use clusters:

1. Not dark; bright or clear.
2. Whitish or pale in colour.
3. Low in physical weight or below a standard weight.
4. Easily carried or not heavily burdened.
5. Small in amount, degree, or intensity.
6. Gentle or moderate in force, pressure, or effect.
7. Easily suffered, performed, or accomplished; requiring little effort.
8. Easily digested or not oppressive to the stomach.
9. Not heavily armed or equipped with lighter weapons.
10. Active, nimble, or light-footed.
11. Cheerful, gay, lively, amusing, or frivolous.
12. Unimportant, slight, or of little consequence.
13. Loose or sandy in soil texture.
14. Giddy, dizzy, or light-headed.
15. Idle, worthless, or not serious.
16. Unchaste or sexually loose (historical and derogatory; usage warning required).

Many overlap with OEWN 2025, including weight, pale colour, brightness, low degree/intensity, digestibility, light equipment, nimbleness, cheerfulness/frivolity, insignificance, loose soil, light-headedness, and the historical derogatory sense. Webster wording helps identify more precise contexts and register labels.

## Candidate verb meanings

The sources distinguish several verb uses:

1. To provide illumination or make something visible.
2. To set fire to or cause something to ignite.
3. To attend or supply something with a light.
4. To become light or bright.
5. To dismount or descend from a horse, carriage, or other conveyance.
6. To descend from flight and settle, perch, or rest, as a bird or insect.
7. To come down suddenly or forcibly; to fall on/upon something.
8. To come upon or encounter something by chance.
9. To be made happy or feel lighter in spirit (historical/poetic use in the 1907 entry).

### Important correction to the prototype assessment

The PR #219 fixture's verb item v-03 ("become bright or begin to shine") has **no corresponding `light` verb sense in OEWN 2025/2026**, but it is supported by *Webster's Reliable Dictionary* (1911), which explicitly lists the intransitive verb as becoming light or bright (PDF page 286; printed page 266).

Therefore:
- Keep the OEWN mapping status as `unsupported` for that one source.
- Add a separate Webster Reliable source mapping.
- Do not delete v-03 merely because it is absent from OEWN.
- Keep the wording provisional until the Complete and International entries are fully aligned and a modern-usage check is done.

The dismount/settle/fall/come-upon uses also align with several OEWN verb senses. The 1907 International entry contains an explicit adverbial form as well.

## Candidate adverb meaning

The 1886 Complete (PDF p. 851, printed p. 773) and 1907 International (PDF p. 958, printed p. 852) entries both include `Light, adv.` with senses equivalent to:

- Lightly or with little weight/burden.
- Cheaply or at low cost.

The first aligns with the OEWN adverb sense "with few burdens." The cheaply/low-cost use is a potential additional sense not represented in the OEWN 2025 Light entry and should be checked against other sources and current usage before Boku adoption.

## Prototype implications

1. The 15-item fixture is a useful interface test, but it does not exhaust the source evidence.
2. The "become light or bright" verb should remain a candidate because Webster Reliable supports it even though OEWN does not.
3. The noun entry contains several potentially distinct historical or figurative senses that should not be flattened into one generic "illumination" definition.
4. The adjective entry offers precise everyday contexts (food, rain, wind, clothing/equipment, movement, effort, mood) that can improve Boku's sense separation.
5. The adverb `light` may deserve a separate low-cost sense in addition to travelling with little baggage.
6. Historical, poetic, technical, and derogatory meanings must carry labels and should not automatically be displayed as common modern meanings.
7. A source mapping should retain the exact title, edition, PDF page, printed page when known, and extraction method.

## Rights and provenance

All three Webster works have source-specific public-domain evidence recorded in:
`docs/DICTIONARY_PDF_SOURCE_REVIEW_2026-12-18.md`.

Public source records:
- 1886 Complete: https://commons.wikimedia.org/wiki/File:Webster%27s_complete_dictionary_of_the_English_language_(IA_websterscomplete00webs).pdf
- 1907 International: https://commons.wikimedia.org/wiki/File:Webster%27s_Unabridged_Dictionary_Volume_I.pdf
- 1911 Reliable: https://www.loc.gov/item/11016985/

The Library of Congress explicitly states that the 1911 Reliable Dictionary is public domain and free to use and reuse. The two older Webster editions are marked public domain in the United States and source country by Wikimedia Commons. Keep the original source citations and edition/page provenance attached to every candidate.

## Status

- Light page locations identified in all three dictionaries.
- Page-level text extracts captured for the relevant pages.
- Webster Reliable's "become light or bright" verb support confirmed.
- Full sense-by-sense segmentation and cross-dictionary alignment remain in progress.
- No definitions imported into production vocabulary; no website or main-branch changes.
