# Light: Detailed Webster Entry Map — 2026-12-18

## Source locations
Page-image verification workflow: https://github.com/Bukoooooo/Boku/actions/runs/50314133878
OCR comparison workflow: https://github.com/Bukoooooo/Boku/actions/runs/50313499087


| Dictionary | PDF page(s) | Printed page(s) | Extracted structure |
|---|---:|---:|---|
| Webster's Complete Dictionary (1886) | 850–851 | 772–773 | Text layer locates noun on p. 850; OCR confirms adjective and transitive verb on p. 851; noun column still needs image review |
| Webster's International Dictionary (1907) | 957–958 | 851–852 | OCR confirms adverb and intransitive/archaic verb material on p. 958; noun/adjective columns still need image review |
| Webster's Reliable Dictionary (1911) | 286 | 266 | Compact entry containing noun, adjective, transitive verb, and intransitive verb |

The column-aware extraction workflow is:
https://github.com/Bukoooooo/Boku/actions/runs/50310435870

## 1. Webster's Complete (1886)

### Noun: 12 numbered senses (visually confirmed on PDF p. 850)

1. The physical agent or force by which objects are made visible; the historical theories of light are discussed.
2. A source of illumination, such as the sun, a star, a candle, or a lighthouse.
3. The medium or opening through which light enters, such as a window, pane, or skylight.
4. Life or existence (poetic/historical).
5. A division in a window frame for one pane of glass; also the pane itself.
6. What clarifies the intellect; mental or spiritual illumination, conviction, instruction, knowledge, or information.
7. Day, especially dawn.
8. Open view, public observation, or publicity.
9. A period of prosperity and happiness; joy.
10. In painting, the way light falls on a picture and the illuminated part, contrasted with shade.
11. The point of view or position from which something is considered.
12. A conspicuous or noteworthy person; a model or example.

The entry also includes figurative phrases and compounds. These should be stored as expressions or usage notes rather than automatically split into independent noun senses.

### Adjective: 17 numbered senses (visually confirmed on PDF p. 851)

1. Not dark, obscure, or unclear; bright.
2. White or whitish; moderately coloured or pale.
3. Having little physical weight; not heavy.
4. Not burdensome; easy to lift, bear, or carry.
5. Easy to suffer or perform; not difficult.
6. Easy to digest; not oppressive to the stomach; low in nourishment.
7. Not heavily armed; using light weapons.
8. Unencumbered or free of impediments; active and nimble.
9. Not heavily burdened or deeply laden; not sufficiently ballasted (especially a ship).
10. Slight, trivial, or unimportant.
11. Not dense or gross; small or inconsiderable; not copious or vehement.
12. Not strong or violent; moderate (for example, a light wind).
13. Easily influenced; inconsiderate, unsteady, unsettled, or volatile.
14. Indulging in levity; lacking dignity or solidity; trifling, gay, or airy.
15. Wanton or unchaste.
16. Below legal weight; clipped or diminished (for example, light coin).
17. Loose, sandy, or easily pulverized (for example, light soil).

Some numbered senses may be combined or split differently in a modern learner dictionary. Preserve the original source numbering in provenance, then make Boku's own sense decisions separately.

### Verb

**Transitive**
1. Set fire to, kindle, or inflame.
2. Give light to; illuminate a room or place.
3. Attend or conduct someone with a light; show the way.
4. Archaic: lighten or ease a burden; take something off.

**Intransitive**
1. Come upon or find by chance; happen to find; fall on/upon something.
2. Descend from flight; settle or rest, as a bird or insect.
3. Descend from a horse or carriage; alight, including with down, off, or from.

The 1886 page 851 image confirms the transitive entry (set fire to, give light to, attend with a light), the archaic transitive burden-relief use, and three intransitive senses (come upon by chance; settle/perch after flight; descend/alight). The noun entry on page 850 is also visually confirmed. The explicit "become light or bright" intransitive sense is confirmed separately in Webster Reliable 1911.

## 2. Webster's International (1907)

### Noun distinctions (text-layer candidate; image confirmation pending)

The 1907 text layer indicates many of the 1886 noun senses and further distinguishes:
- the period during which sunlight is visible (day/dawn);
- brightness or gleam of the eyes;
- the power of perception by vision;
- a window or architectural compartment admitting light;
- life/existence;
- publicity or open view;
- mental/spiritual illumination;
- prosperity, happiness, and joy;
- the artistic use of light in a picture;
- point of view;
- a conspicuous person or example;
- a pyrotechnic device that burns with a brilliant coloured or white flame.

These should not all be treated as separate modern everyday meanings. Some are technical, figurative, historical, or narrower examples.

### Adjective distinctions (text-layer candidate; image confirmation pending)

The 1907 text layer indicates the main groups in the 1886 Complete dictionary:
- brightness and pale colour;
- low weight and easy carrying;
- low effort or burden;
- digestibility;
- light armament;
- nimbleness and activity;
- small amount or intensity;
- cheerfulness, levity, or frivolity;
- unchastity and other historical/figurative uses;
- loose soil and other specialist contexts.

### Adverb

The 1907 International entry explicitly includes `Light, adv.`, glossed as lightly and cheaply. The 1886 Complete dictionary also has this separate adverb entry on PDF p. 851 (printed p. 773), so the historical adverb is supported by both editions.

- The "lightly / with little burden" use aligns with the OEWN and modern `travel light` expression.
- The "cheaply / at low cost" use has not been corroborated by the modern learner dictionaries inspected. Treat it as historical/rare pending further evidence.

### Verb

The 1907 page 958 image confirms these uses:
- Intransitive: dismount or descend from a horse/carriage; an obsolete use meaning to feel light or be made happy; descend from flight and settle/perch; fall on/upon; come by chance.
- Transitive, marked obsolete: lighten or ease a burden; take something off.

The separate headword Lighten contains the senses for becoming brighter, illuminating, and making a burden lighter. Do not merge Lighten meanings into the lemma Light. The 1907 scan's noun/adjective columns on pp. 957–958 still need page-image confirmation; the OCR pass read only some columns.

## 3. Webster's Reliable (1911)

The OCR page 286 (printed p. 266) provides a compact confirmation of the main noun, adjective, and verb groups.

Most important additional support:
- Its intransitive verb entry explicitly gives a sense equivalent to **become light or bright**.
- It also lists the intransitive constructions with `on/upon` (settle, rest, come by chance) and `down/from` (descend, alight).

OCR confidence on the page was approximately 90% in the PSM 4 and PSM 6 samples. The page's text-layer geometry is less reliable than the two larger dictionaries, so retain the page image/OCR method in provenance.

## Cross-source implications

### Candidate senses not represented as distinct OEWN Light senses

Potential candidates include:
- day/dawn;
- the brightness of the eyes or faculty of vision;
- an aperture or window compartment admitting light;
- a pane of glass;
- life/existence;
- prosperity, happiness, or joy;
- a pyrotechnic light;
- the adverbial use "cheaply";
- the intransitive verb "become light or bright";
- the adjective use for underweight/clipped coin;
- the adjective use for being easily influenced or volatile.

Some are historical or specialist. The list is a review queue, not an import list.

### Sense support and priority

- The 1886 and 1907 Webster entries provide broad historical coverage and many distinct senses, but some noun/adjective columns are still supported only by text-layer extraction pending visual confirmation.
- The 1911 Reliable entry independently confirms the intransitive "become light or bright" verb; do not attribute this sense to the 1907 International entry.
- Modern learner sources confirm the common everyday meanings but do not promote every historical Webster sense to a current core meaning.
- The 15-item prototype should remain a controlled UI test. It does not represent the full Webster or OEWN inventory.

## Extraction and rights

- Complete and International: fixed-column word-coordinate extraction separates the three main columns sufficiently for manual review. A page-image OCR cross-check is still running; treat the paraphrased sense map as provisional until the scan and text layer agree.
- Reliable: OCR is currently more dependable for page 286 than block-coordinate ordering; PSM 4/6 samples were approximately 90% confidence.
- All source-to-Boku mappings must retain title, edition, PDF page, printed page where known, column, extraction method, and review status.
- These Webster editions have public-domain evidence in the United States and/or source country. A jurisdiction-specific review for Boku's intended deployment territories remains open.

## Status

- Complete 1886 adjective and transitive verb: OCR-confirmed on p. 851.
- Complete 1886 noun, adjective, adverb, and transitive/intransitive verb: visually confirmed on pp. 850–851.
- International 1907 noun/adjective: visually confirmed on p. 957; adverb and intransitive/archaic verb: visually confirmed on p. 958.
- Reliable 1911 noun, adjective, and verb: OCR-confirmed on p. 286.
- Exact automated entry parser: pending.
- Human sense consolidation and current-usage review: pending.
- No source definitions imported into production; no website changes.
