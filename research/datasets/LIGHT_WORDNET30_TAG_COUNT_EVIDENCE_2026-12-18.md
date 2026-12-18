# Light: WordNet 3.0 Historical Sense-Tag Counts — 2026-12-18

## Result

Matched the 47 exact OEWN 2025 Light sense keys against the `tag_cnt` field in Princeton WordNet 3.0's `dict/index.sense` file.

| Status | Count |
|---|---:|
| OEWN Light senses | 47 |
| Positive semantic-concordance tag count | 28 |
| Present with zero tags | 18 |
| Absent from WordNet 3.0 `index.sense` | 1 |

By part of speech:

| POS | Senses | Positive tag counts | Zero tag counts | Absent |
|---|---:|---:|---:|---:|
| Noun | 14 | 12 | 2 | 0 |
| Adjective/satellite | 25 | 12 | 13 | 0 |
| Verb | 7 | 4 | 2 | 1 |
| Adverb | 1 | 0 | 1 | 0 |

## Highest historical tag counts by POS

### Noun

| Sense key | OEWN synset | Tag count | Paraphrased sense |
|---|---|---:|---|
| `light%1:19:00::` | `11494354-n` | 46 | Physical light/radiation |
| `light%1:06:00::` | `03670692-n` | 23 | A source/device of illumination |
| `light%1:09:01::` | `06220526-n` | 13 | Point of view/perspective |
| `light%1:07:01::` | `05025269-n` | 10 | Brightness/luminosity |
| `light%1:15:00::` | `08663763-n` | 7 | A geographic/visible-light sense |

### Adjective

| Sense key | OEWN synset | Tag count | Paraphrased sense |
|---|---|---:|---|
| `light%3:00:01::` | `01189951-a` | 14 | Low physical weight |
| `light%3:00:05::` | `00409737-a` | 9 | Pale in colour |
| `light%3:00:04::` | `01196589-a` | 4 | Lightly armed/equipped |
| `light%3:00:02::` | `01193859-a` | 3 | Cheerful |
| `light%3:00:03::` | `01194536-a` | 3 | Small in amount/degree |
| `light%3:00:06::` | `00270855-a` | 3 | Bright/not dark |

### Verb

| Sense key | OEWN synset | Tag count | Paraphrased sense |
|---|---|---:|---|
| `light%2:30:00::` | `00292635-v` | 12 | Introduce light into |
| `light%2:34:00::` | `01202519-v` | 10 | Begin to smoke (often in the phrasal use `light up`) |
| `light%2:38:00::` | `01982714-v` | 3 | Come to rest, settle, or perch |
| `light%2:43:00::` | `02765572-v` | 2 | Cause to start burning; ignite |

The remaining verb senses for dismounting and falling/coming by chance have zero tags. One OEWN 2025 verb sense, `light%2:30:01::` / `00589392-v` ("start or maintain a fire in"), is absent from the WordNet 3.0 sense index. This is not evidence that it is invalid; it is a later OEWN source sense without a matching WordNet 3.0 count.

### Adverb

The only OEWN Light adverb sense, `light%4:02:00::` / `00392845-r` ("with few burdens"), has zero semantic-concordance tags. Contemporary Oxford learner evidence nevertheless supports the expression `travel light`.

## Interpretation for Boku

The historical counts support these as the leading tagged senses within their POS groups:

- **Noun:** physical light/radiation.
- **Adjective:** low physical weight.
- **Verb:** introduce light into.
- **Adverb:** no positive tag count; use current learner evidence for the travel-light expression.

The verb count also highlights `light up` in the "begin to smoke" sense. This is a useful candidate for a later expression/phrasal-verb layer, but it should not automatically be flattened into the simple verb `light`.

These counts do not justify treating every zero-count sense as rare or unused. A zero means that the sense was not tagged in the historical semantic-concordance material represented in WordNet 3.0. An absent key means that the sense key is not in the WordNet 3.0 sense index.

## Important limitations

Princeton's documentation defines `tag_cnt` as the number of times a sense is tagged in semantic-concordance texts. It also states:
- the combined tagged data used for WordNet 3.0 sense ordering were last updated in 2001;
- zero indicates a sense was not semantically tagged;
- sense ordering should not be treated as an accurate indicator of current frequency; the FAQ advises that sense numbers/order be considered random for research purposes.

Official documentation:
- Sense index format and `tag_cnt`: https://wordnet.princeton.edu/documentation/senseidx5wn
- `cntlist` provenance and 2001 update note: https://wordnet.princeton.edu/documentation/cntlist5wn
- WordNet FAQ on sense ordering: https://wordnet.princeton.edu/frequently-asked-questions

Therefore, these counts are **historical supporting evidence only**, not contemporary corpus frequencies and not a standalone primary-meaning algorithm. Combine them with current learner dictionaries, contemporary corpus evidence, labels, and editorial review.

## Reproducibility

- OEWN source: 2025 Edition, commit `dc343f2683279ecbb13fab4e2fd778d7b162d287`.
- OEWN private mirror revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`.
- Princeton WordNet source archive: https://wordnetcode.princeton.edu/3.0/WNdb-3.0.tar.gz
- Archive SHA-256: `658b1ba191f5f98c2e9bae3e25c186013158f30ef779f191d2a44e5d25046dc8`.
- Count file: `dict/index.sense`, 206,941 lines.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/50309562985

## Status

Historical tag-count extraction complete and corrected. No production primary flags were changed; no senses were imported.
