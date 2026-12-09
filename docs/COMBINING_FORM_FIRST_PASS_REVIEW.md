# First-pass reviewed combining-form classifications

**Status:** all 31 candidate forms now have a first-pass lexical classification. Twenty-five are initial forms and six are final or position-sensitive forms; all remain research-only. No MorphyNet edge is approved, reclassified, connected, or removed. The source candidate inventory remains unchanged.

## Why this is a separate layer

Oxford defines a combining form as a form that combines with another word or another combining form to make a new word. Combining forms therefore need not behave like ordinary derivational prefixes. They can participate in neoclassical compounds, combine with free bases, or occur alongside other combining forms. Their position and meaning can be sense-specific.

The reviewed records are stored in `data/research/combining_forms_reviewed.json`. The original 31-record LexiRoot candidate inventory remains untouched and marked unreviewed. These classifications apply to morpheme senses, not every appearance of a letter sequence.

## All 31 candidate classifications

| Form | Reviewed class | Meaning(s) | MorphyNet prefix-labelled matches |
|---|---|---|---:|
| `micro-` | Initial combining form | small; one millionth in measurement contexts | 1,192 |
| `bio-` | Initial combining form | life; living things | 919 |
| `photo-` | Initial combining form, with two distinct senses | light; photography | 626 |
| `neuro-` | Initial combining form | nerves / nervous system | 516 |
| `auto-` | Sense-specific combining form | self; by itself | 506 |
| `electro-` | Initial combining form | electric; electricity | 316 |
| `geo-` | Initial combining form | earth | 266 |
| `macro-` | Initial combining form | large; large-scale | 343 |
| `mono-` | Initial combining form | one; single; alone | 413 |
| `poly-` | Initial combining form | many | 354 |
| `thermo-` | Initial combining form | heat | 232 |
| `hydro-` | Initial combining form | water; hydrogen in chemistry | 209 |
| `psycho-` | Initial combining form | mind | 180 |
| `phono-` | Initial combining form | sound; voice | 26 |
| `chrono-` | Initial combining form | time | 62 |
| `magneto-` | Initial combining form | magnetism | 113 |
| `astro-` | Initial combining form | stars; outer space | 75 |
| `morpho-` | Initial combining form | form; shape; structure | 63 |
| `aero-` | Initial combining form | air; aircraft | 102 |
| `cyto-` | Initial combining form | cell; cells | 142 |
| `tele-` | Sense-specific combining form | distance; television; telephone | 293 |
| `radio-` | Sense-specific combining form | radio waves; broadcasting; radiation | 265 |
| `theo-` | Initial combining form | God; a god | 14 |
| `ferro-` | Technical combining form | iron; ferrous compounds | 40 |
| `ferri-` | Technical combining form | iron; ferric compounds | 8 |
| `chemo-` | Sense-specific combining form | chemicals; chemical reactions | 150 |
| `crypto-` | Sense-specific combining form | hidden; secret | 62 |
| `zoo-` | Sense-specific combining form | animal; living being | 62 |
| `-gen` | Final combining form | producer; producing; generated | 0 prefix matches |
| `-logy` | Final combining form | subject of study; discourse | 0 prefix matches |
| `-ology` | Final combining-form variant | subject of study; discourse | 0 prefix matches |

### `micro-`

Oxford explicitly labels `micro-` a combining form and gives two distinct senses: small-scale and one millionth in measurement units. Its Greek origin is `mikros`. The unit-prefix sense must remain distinct from the general small-scale sense.

### `bio-`

Oxford identifies `bio-` as a combining form connected with living things or human life, from Greek `bios`. Medical terminology resources also list it as a life-related word element. The human-life and broader modern scientific organic-life senses should be kept distinguishable.

### `photo-`

Oxford explicitly labels `photo-` a combining form but distinguishes two histories: the light-related form from Greek `phos, phot-`, and the photography-related clipped form from `photography`. Boku must not merge these senses into one undifferentiated root.

### `neuro-`

Oxford identifies `neuro-` as a combining form connected with nerves, from Greek `neuron`. A related form `neur-` occurs in some vowel-initial combinations. This allomorph should be represented explicitly rather than inferred from naive prefix matching.

### `auto-`

Oxford identifies `auto-` as a combining form in the senses “of or by yourself” and “by itself without a person to operate it”, from Greek `autos`. It also records a car-related sense. That car-related use must be distinguished from the classical self-forming element, because modern `auto` can function as a clipping of `automobile`.

The LexiRoot candidate's example `authentic` is not evidence for the self-related `auto-` element and should be treated as a likely false-positive example. More generally, a source example list is a candidate list, not proof that each word contains the listed morpheme.

## Lexical-validation snapshot for the first five reviewed forms

The validation snapshot below applies only to the original five-form batch (3,759 edges), not to the five newly classified forms. Their edge-level validation will be reported separately after the next generated run.

| Form | Matched edges | No edge-level warning | Endpoint lacks external lexical support | POS evidence needs review | Edge POS unsupported by WordNet |
|---|---:|---:|---:|---:|---:|
| `micro-` | 1,192 | 26 | 1,143 | 412 | 37 |
| `bio-` | 919 | 38 | 867 | 239 | 24 |
| `photo-` | 626 | 23 | 596 | 139 | 25 |
| `neuro-` | 516 | 32 | 481 | 79 | 16 |
| `auto-` | 506 | 16 | 476 | 157 | 17 |
| **Total** | **3,759** | **135** | **3,563** | **1,026** | **119** |

Warning categories overlap, so their counts must not be added together. Only 135 of the 3,759 records have no edge-level warning in this snapshot. Even those are not automatically genuine: lexical attestation and POS compatibility do not prove the exact morphological path. The high number of endpoints lacking external lexical support means the practical next step is endpoint attestation and targeted review of established words, not bulk family import.

## Additional five classifications

### `electro-`

Oxford explicitly labels `electro-` a combining form connected with electricity. Collins corroborates electric/electricity senses and records more specialized electrolytic and electron-related uses. The standalone clipping `electro` is a separate lexical use.

### `geo-`

Oxford explicitly labels `geo-` a combining form meaning of the earth, from Greek `ge`. The sense is well established, but the source word and target still need individual checking.

### `macro-`

Oxford identifies `macro-` as a combining form meaning large or on a large scale, from Greek `makros`. The standalone computing noun `macro` is a clipping and must not be merged automatically with every initial `macro` string.

### `mono-`

Oxford identifies `mono-` as a combining form meaning one or single, from Greek `monos`, and records the related `mon-` variant. The variant and modern clipping uses should remain distinct.

### `poly-`

Oxford identifies `poly-` as a combining form meaning many, from Greek `polus` and `polloi`. Modern standalone clipping uses are separate from this combining-form sense.

## Additional five classifications

### `thermo-`

Oxford identifies `thermo-` as a combining form relating to heat, from Greek `thermos` and `thermē`. Examples include thermometer and thermonuclear. This is a heat-related element, not a blanket label for every word beginning with the letters thermo.

### `hydro-` / `hydr(o)-`

Oxford identifies `hydr(o)-` as a combining form relating to water and also records a chemistry sense meaning combined with hydrogen. It notes the reduced form `hydr-` before vowels. These senses and allomorphic forms must remain distinguishable.

### `psycho-` / `psych-`

Oxford identifies `psycho-` as a combining form connected with the mind, from Greek `psukhē`, and records `psych-` as a related form. The informal standalone noun `psycho` is a separate clipped/slang lexical item.

### `phono-` / `phon-`

Oxford identifies `phono-` as a combining form connected with sound or sounds, from Greek `phōnē`, and records `phon-` as a related form. Collins independently corroborates sound/voice and distinguishes the standalone clipped noun `phono`.

### `chrono-`

Oxford identifies `chrono-` as a combining form relating to time, from Greek `khronos`. The form occurs in words such as chronological, chronology, and chronometer.

## Additional five classifications

### `magneto-`

A Collins entry reproduced by Dictionary.com identifies `magneto-` as a combining form indicating magnetism or magnetic properties. This candidate needs especially strict edge review: the source example list includes lookalikes such as `magnesium` and `manganese`, which are not evidence for this morpheme. The standalone noun `magneto` is a separate clipped word.

### `astro-`

Oxford identifies `astro-` as a combining form relating to stars or outer space, from Greek `astron`. Collins also records a specialist star-shaped structure sense. Those meanings should remain sense-aware.

### `morpho-`

Merriam-Webster's Dictionary of Prefixes, Suffixes, and Combining Forms lists `morph-` or `morpho-` as a combining form meaning form, shape, or structure, from Greek `morphē`. Positional variants such as `-morph` are not interchangeable in every formation.

### `aero-`

Oxford identifies `aero-` as a combining form relating to air or aircraft, from Greek `aēr`. Air/atmosphere and aviation senses should be distinguishable.

### `cyto-`

The APA Dictionary of Psychology identifies `cyto-` as a combining form meaning cells. This is a technical biological/medical element, and its individual words still need lexical and POS checks.

## Additional five classifications

### `tele-`

Oxford identifies `tele-` as a combining form with a classical distance sense, plus modern television and telephone senses. It explicitly treats the latter two as abbreviations, so these should not be collapsed into the original Greek distance element. APA corroborates the distinction.

### `radio-`

Oxford identifies `radio-` as a combining form connected with radio waves/broadcasting and radioactivity. Dictionary.com records related radiation and ray-related technical senses. The standalone noun and verb `radio` are free lexical items, not automatically combining-form uses.

### `theo-` / `the-`

Oxford identifies `theo-` as a combining form connected with God or a god, from Greek `theos`. Collins records `the-` as a related form before vowels. Proper names and opaque formations must not be accepted through string matching alone.

### `ferro-`

Oxford's chemical combining-form entry identifies `ferro-` with iron, especially ferrous compounds and iron-containing alloys, from Latin `ferrum`. This is a technical element.

### `ferri-` / `ferr-`

Dictionary.com identifies `ferri-` as a combining form for iron/ferric and records `ferr-` before vowels. It distinguishes ferri- from ferro-, which commonly denotes ferrous rather than ferric compounds. Keep the oxidation-state distinction explicit.

## Final forms and remaining candidate classifications

### `chemo-` / `chemi-` / `chem-`

Collins identifies `chemo-` as a combining form indicating chemicals or chemical reactions and records `chemi-` and `chem-` as variants. The source inventory's gloss ‘pour out; mix’ is not the modern English sense supported by these dictionary entries. The independent noun `chemo` is a shortening of chemotherapy and must be kept separate.

### `crypto-`

Oxford identifies `crypto-` as a combining form meaning secret, from Greek `kryptos`. Dictionary.com corroborates hidden/secret meanings and distinguishes the independent clipped noun `crypto`.

### `zoo-` / `zo-`

Collins identifies `zoo-` as a combining form meaning animal or living being and records `zo-` as a variant before some vowels. The free noun `zoo` is a clipping of zoological garden, so the two lexical uses must not be merged.

### `-gen`

The candidate label `gen` is best normalized as final `-gen` in this analysis. Dictionary sources identify a final combining form meaning that which produces, producing, or something produced; specialized chemical and botanical meanings also occur. It is not an initial prefix and therefore has no prefix-labelled MorphyNet matches in this pipeline.

### `-logy`

Oxford identifies `-logy` as a final combining form, commonly used with a linking `-o-`, meaning a subject of study. It also records speech/language-characteristic and discourse senses. Do not reduce every example to the literal gloss ‘study of’.

### `-ology`

Oxford also identifies `-ology` as a final combining form. Collins analyses it as linking `-o-` plus `-logy`. Treat these as related final-form analyses, not unrelated roots, and preserve the distinction from the informal standalone noun `ology`.

## What these classifications do and do not establish

- The five morpheme senses have a dictionary-supported combining-form classification.
- Their 3,759 matched MorphyNet edge records remain individually unreviewed.
- An edge may still have an unsupported target word, incorrect POS, wrong sense, malformed base, or an incorrect direct-parent interpretation.
- A compound relation should be stored separately from an ordinary derivational family edge.
- A shared combining form must not connect every word containing it into one giant family.
- The original MorphyNet `type`, `morpheme`, source rows, and evidence remain unchanged.

## Sources

- Oxford Advanced Learner's Dictionary, [combining form](https://www.oxfordlearnersdictionaries.com/definition/english/combining-form).
- Oxford, [micro-](https://www.oxfordlearnersdictionaries.com/definition/english/micro).
- Oxford, [bio-](https://www.oxfordlearnersdictionaries.com/us/definition/english/bio).
- MedlinePlus, [Appendix A: Word Parts and What They Mean](https://medlineplus.gov/appendixa.html).
- Oxford, [photo-](https://www.oxfordlearnersdictionaries.com/definition/english/photo_2).
- Oxford, [neuro-](https://www.oxfordlearnersdictionaries.com/us/definition/english/neuro).
- Dictionary.com, [neuro-](https://www.dictionary.com/browse/neuro), for the related `neur-` form.
- Oxford, [auto-](https://www.oxfordlearnersdictionaries.com/definition/english/auto_2).
- Oxford, [electro-](https://www.oxfordlearnersdictionaries.com/definition/english/electro); Collins, [electro-](https://www.collinsdictionary.com/us/dictionary/english/electro).
- Oxford, [geo-](https://www.oxfordlearnersdictionaries.com/us/definition/english/geo).
- Oxford, [macro-](https://www.oxfordlearnersdictionaries.com/definition/english/macro_2).
- Oxford, [mono-](https://www.oxfordlearnersdictionaries.com/definition/english/mono_3).
- Oxford, [poly-](https://www.oxfordlearnersdictionaries.com/us/definition/english/poly_2).
- Oxford, [thermo-](https://www.oxfordlearnersdictionaries.com/definition/english/thermo).
- Oxford, [hydr(o)-](https://www.oxfordlearnersdictionaries.com/definition/english/hydr-o) and [hydro-](https://www.oxfordlearnersdictionaries.com/definition/american_english/hydro_2).
- Oxford, [psycho-](https://www.oxfordlearnersdictionaries.com/definition/english/psycho_4).
- Oxford, [phono-](https://www.oxfordlearnersdictionaries.com/definition/english/phono); Collins, [phono-](https://www.collinsdictionary.com/dictionary/english/phono).
- Oxford, [chrono-](https://www.oxfordlearnersdictionaries.com/definition/english/chrono).
- Dictionary.com, [magneto-](https://www.dictionary.com/browse/magneto), reproducing Collins.
- Oxford, [astro-](https://www.oxfordlearnersdictionaries.com/definition/english/astro); Collins, [astro-](https://www.collinsdictionary.com/dictionary/english/astro).
- Merriam-Webster, [Dictionary of Prefixes, Suffixes, and Combining Forms](https://www.spellingbee.com/sites/default/files/inline-files/Merriam-Webster%27s%20Dictionary%20of%20Prefixes%2C%20Suffixes%20and%20Combining%20Forms.pdf), entry `morph-` / `morpho-`.
- Oxford, [aero-](https://www.oxfordlearnersdictionaries.com/definition/english/aero); Collins, [aero-](https://www.dictionary.com/browse/aero).
- APA Dictionary of Psychology, [cyto-](https://dictionary.apa.org/cyto-).
- Oxford, [tele-](https://www.oxfordlearnersdictionaries.com/definition/english/tele); APA Dictionary, [tele-](https://dictionary.apa.org/tele-).
- Oxford, [radio-](https://www.oxfordlearnersdictionaries.com/us/definition/english/radio_3); Dictionary.com, [radio-](https://www.dictionary.com/browse/radio).
- Oxford, [theo-](https://www.oxfordlearnersdictionaries.com/us/definition/english/theo_2); Collins, [theo-](https://www.collinsdictionary.com/dictionary/english/theo).
- Oxford combining-form entries, [ferro-](https://classic.net.bible.org/lexicon.php?word=ferro-) and [ferri-](https://classic.net.bible.org/lexicon.php?word=ferri-).
- Dictionary.com, [ferri-](https://www.dictionary.com/browse/ferri).
- Collins, [chemo-](https://www.collinsdictionary.com/dictionary/english/chemo); Dictionary.com, [chemo-](https://www.dictionary.com/browse/chemo).
- Oxford, [crypto-](https://www.oxfordlearnersdictionaries.com/definition/english/crypto_2); Dictionary.com, [crypto-](https://www.dictionary.com/browse/crypto).
- Collins, [zoo-](https://www.collinsdictionary.com/dictionary/english/zoo); Dictionary.com, [zoo-](https://www.dictionary.com/browse/zoo).
- Dictionary.com, [-gen](https://www.dictionary.com/browse/gen); Oxford [-gen](https://classic.net.bible.org/lexicon.php?word=-gen).
- Oxford, [-logy](https://www.oxfordlearnersdictionaries.com/definition/english/logy).
- Oxford, [-ology](https://www.oxfordlearnersdictionaries.com/definition/english/ology_2); Collins, [-ology](https://www.collinsdictionary.com/dictionary/english/ology).

The source URLs support the classification and meaning notes above. They do not independently validate the MorphyNet edges that use these elements.
