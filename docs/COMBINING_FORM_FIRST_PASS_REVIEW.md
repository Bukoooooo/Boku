# First-pass reviewed combining-form classifications

**Status:** five morpheme senses reviewed for lexical class only. No MorphyNet edge is approved, reclassified, connected, or removed. The source candidate inventory remains unchanged.

## Why this is a separate layer

Oxford defines a combining form as a form that combines with another word or another combining form to make a new word. Combining forms therefore need not behave like ordinary derivational prefixes. They can participate in neoclassical compounds, combine with free bases, or occur alongside other combining forms. Their position and meaning can be sense-specific.

The reviewed records are stored in `data/research/combining_forms_reviewed.json`. The original 31-record LexiRoot candidate inventory remains untouched and marked unreviewed. These classifications apply to morpheme senses, not every appearance of a letter sequence.

## First five classifications

| Form | Reviewed class | Meaning(s) | MorphyNet prefix-labelled matches |
|---|---|---|---:|
| `micro-` | Initial combining form | small; one millionth in measurement contexts | 1,192 |
| `bio-` | Initial combining form | life; living things | 919 |
| `photo-` | Initial combining form, with two distinct senses | light; photography | 626 |
| `neuro-` | Initial combining form | nerves / nervous system | 516 |
| `auto-` | Sense-specific combining form | self; by itself | 506 |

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

## Lexical-validation snapshot for the 3,759 matched edges

| Form | Matched edges | No edge-level warning | Endpoint lacks external lexical support | POS evidence needs review | Edge POS unsupported by WordNet |
|---|---:|---:|---:|---:|---:|
| `micro-` | 1,192 | 26 | 1,143 | 412 | 37 |
| `bio-` | 919 | 38 | 867 | 239 | 24 |
| `photo-` | 626 | 23 | 596 | 139 | 25 |
| `neuro-` | 516 | 32 | 481 | 79 | 16 |
| `auto-` | 506 | 16 | 476 | 157 | 17 |
| **Total** | **3,759** | **135** | **3,563** | **1,026** | **119** |

Warning categories overlap, so their counts must not be added together. Only 135 of the 3,759 records have no edge-level warning in this snapshot. Even those are not automatically genuine: lexical attestation and POS compatibility do not prove the exact morphological path. The high number of endpoints lacking external lexical support means the practical next step is endpoint attestation and targeted review of established words, not bulk family import.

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

The source URLs support the classification and meaning notes above. They do not independently validate the MorphyNet edges that use these elements.
