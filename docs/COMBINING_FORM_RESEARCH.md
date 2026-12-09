# Combining forms and neoclassical compounds: research checkpoint

**Status:** research only. No candidate is approved and no production word-family edge is changed.  
**Research inventory:** `data/research/combining_forms_candidates.json` (31 candidate morphemes).

## 1. Why this distinction is necessary

The current MorphyNet graph treats many bound elements as `prefix` relationships. That is useful source evidence, but it does not mean every such element behaves like an ordinary English prefix such as `un-` or `re-`.

In linguistic literature, combining forms are bound morphemes that are distinct in principle from bound roots and affixes, although the boundaries can be difficult to draw. Neoclassical compounds may combine two bound elements, a bound element with a free base, or a bound element with a clipped base. Linking vowels, especially `-o-` and `-i-`, may occur between elements. Their productivity and behaviour vary by combining form. See Díaz-Negrillo, *Neoclassical compounds and final combining forms in English* (2016): https://doi.org/10.13092/lo.68.1631.

This matters for the current `magnetologic` bridge: MorphyNet records `logic -> magnetologic` with `magneto` as a prefix, while another edge connects `magnetology -> magnetologic` with `-ic`. Treating `magneto-` as an ordinary prefix and flattening all connectivity can merge the full magnetic and logic families. A separate combining-form / compound relationship layer can preserve both paths without merging both entire families.

## 2. Candidate lexical resources

### LexiRoot morpheme inventory

- Repository: https://github.com/tcyeee/lexiroot
- Source file: `data/sources/morphemes.json`
- Git blob SHA: `d92561d0ea2780da72c6eda7654a73c1c161dec2`
- License: MIT.
- The project documents 4,066 curated morphemes, assembled from `colingoldberg/morphemes`, `WithEnglishWeCan/generated-english-roots-list`, and its own native-stem additions. It retains upstream MIT notices in `THIRD_PARTY_NOTICES.md`.
- The schema currently labels entries as `prefix`, `root`, or `suffix`; it does **not** explicitly identify combining forms. Some entries have incomplete or empty meanings and etymologies.

This is a useful candidate inventory, not an authoritative classification. The 31 selected records are copied into `data/research/combining_forms_candidates.json` with their original source positions, meanings, examples, and source attribution. Their proposed classes are explicitly marked unreviewed. The required MIT notices for LexiRoot and its two upstream sources are preserved in `data/research/COMBINING_FORM_THIRD_PARTY_NOTICES.md`.

### Colin Goldberg's Morphemes dataset

- Repository: https://github.com/colingoldberg/morphemes
- Its documentation describes 2,400+ meaning groupings, containing 3,000+ prefixes, 1,000+ roots/stems, and 800+ suffixes.
- The records can include forms, meanings, examples, origin and etymology, but the documentation notes that some fields are incomplete.
- The repository is MIT licensed.

This is an upstream source already represented in the LexiRoot inventory, so it is not independent corroboration of those same records.

### Fixie / Linxie English Morpheme Segmentation Lexicon

- Dataset: https://ling.fixie.tools/morphology/data
- Contains 8,740 segmented English words and 73 prefixes / 79 suffixes with meanings.
- License: CC BY-SA 3.0.
- Its segmentations derive from MorphyNet, so it is not independent corroboration of MorphyNet edges. It may be useful for comparing affix meanings and surface segmentation, but it should not be counted as a separate source confirming a relationship.

### BAWF morphological database

- Project: https://cgg-projects.github.io/BAWF_V1/
- The page reports 50,326 curated word-family rows and includes Greek/Latin roots, compounds, frequency and GPT-assisted morphological fields.
- The project itself warns that AI can make mistakes.
- The page describes the project as Creative Commons but does not clearly identify a specific license in the material inspected; contribution terms are also described as under development.

Do not import BAWF data into Boku until its exact data license and reuse conditions are confirmed. It can be used as a comparison resource during research, with AI-derived fields treated as suggestions rather than evidence.

## 3. Initial 31-record review inventory

The inventory is deliberately divided into candidate classes rather than labelling every item a combining form:

- **Initial combining-form candidates:** `magneto`, `electro`, `bio`, `neuro`, `photo`, `thermo`, `hydro`, `geo`, `psycho`, `phono`, `chemo`, `crypto`, `astro`, `chrono`, `morpho`, `theo`, `aero`, `ferro`, `ferri`, `cyto`.
- **Ambiguous prefix / combining-form candidates:** `micro`, `macro`, `tele`, `auto`, `poly`, `mono`, `radio`.
- **Final combining-form candidates:** `logy`, `ology`.
- **Bound-root candidate:** `gen`.
- **Free or clipped-base candidate:** `zoo`.

These are review buckets, not final linguistic decisions. A form can behave differently across words and registers. For example, `auto-` may be analysed as a prefix in one formation and as a combining element in another. The inventory preserves the LexiRoot source annotations without rewriting them.

## 4. Initial MorphyNet edge matches

The first comparison matched **7,549 prefix-labelled MorphyNet edge records across 28 of the 31 candidate forms**. These are candidate matches only. The original MorphyNet `prefix` type and morpheme strings remain unchanged; no edge is approved or reclassified.

| Candidate form | Candidate class | Matched edge records |
|---|---|---:|
| `micro` | Ambiguous prefix / combining form | 1,192 |
| `bio` | Initial combining-form candidate | 919 |
| `photo` | Initial combining-form candidate | 626 |
| `neuro` | Initial combining-form candidate | 516 |
| `auto` | Ambiguous prefix / combining form | 506 |
| `mono` | Ambiguous prefix / combining form | 413 |
| `poly` | Ambiguous prefix / combining form | 354 |
| `macro` | Ambiguous prefix / combining form | 343 |
| `electro` | Initial combining-form candidate | 316 |
| `tele` | Ambiguous prefix / combining form | 293 |
| `geo` | Initial combining-form candidate | 266 |
| `radio` | Ambiguous prefix / combining form | 265 |
| `thermo` | Initial combining-form candidate | 232 |
| `hydro` | Initial combining-form candidate | 209 |
| `psycho` | Initial combining-form candidate | 180 |
| `chemo` | Initial combining-form candidate | 150 |
| `cyto` | Initial combining-form candidate | 142 |
| `magneto` | Initial combining-form candidate | 113 |
| `aero` | Initial combining-form candidate | 102 |
| `astro` | Initial combining-form candidate | 75 |
| `morpho` | Initial combining-form candidate | 63 |
| `zoo` | Free / clipped-base candidate | 62 |
| `crypto` | Initial combining-form candidate | 62 |
| `chrono` | Initial combining-form candidate | 62 |
| `ferro` | Initial combining-form candidate | 40 |
| `phono` | Initial combining-form candidate | 26 |
| `theo` | Initial combining-form candidate | 14 |
| `ferri` | Initial combining-form candidate | 8 |

The high counts for forms such as `micro`, `bio`, and `photo` show why this needs a separate classification layer: these elements occur productively across many technical words. They should not all be treated as ordinary prefixes or as proof that every resulting word belongs to one free-base word family. The 7,549 matches are a review queue, not 7,549 approved family relationships.

## 5. Proposed Boku relationship categories

The directed graph should eventually distinguish:

1. **Ordinary prefixation:** productive affixes such as `un-`, `re-`, `dis-`.
2. **Suffixation:** derivational suffixes such as `-ness`, `-ly`, `-ation`.
3. **Bound root / combining form:** bound lexical elements that do not function as ordinary affixes.
4. **Neoclassical compound:** formations using one or more combining forms, sometimes with a linking vowel.
5. **Free-base compound:** a free English word combined with another free or bound element.
6. **Inflection / variant:** number, tense, comparison, and other inflectional or lexical-variant relationships.
7. **Unresolved:** source relationships whose morphological class is not yet established.

The original MorphyNet `type` and `morpheme` fields must always remain intact. Any Boku reclassification belongs in separate fields with its own source, confidence, and review status.

## 6. Family-tree display policy

- Keep the core derivational family separate from a list of related compounds / combining-form formations.
- A compound-like derived word may have multiple parents and may be referenced from more than one family.
- Do not merge entire families just because one shared compound or combining-form word connects them.
- Show the combining form and its meaning as a separate morphological component when supported.
- Keep specialist, rare, or uncertain compounds searchable, but do not present them as ordinary everyday derivatives by default.

## 7. Next implementation step

1. Review each of the 31 candidate morphemes against a linguistic source and source examples.
2. Add a curated classification field: `ordinary_prefix`, `combining_form`, `bound_root`, `free_or_clipped_base`, `suffix_or_final_form`, or `unresolved`.
3. Record initial / final position, linking vowel, origin language, meaning, example evidence, source, confidence, and review notes.
4. Match only reviewed combining forms against MorphyNet prefix-labelled edges.
5. Generate a report showing which large graph components would separate if those edges were represented as compound / combining-form links rather than ordinary derivational family links.
6. Keep every original edge and all production data unchanged until the new relationship layer is reviewed.

No automatic reclassification or production import is authorized by this research checkpoint.


## 8. Additional final combining forms

Six additional final combining forms have been researched separately from the original 31 candidate morphemes. They do not alter the original candidate inventory and are not treated as initial prefixes:

| Final form | Main meaning | Examples |
|---|---|---|
| `-phobia` | Fear, dread, or aversion toward the first element | agoraphobia, hydrophobia, xenophobia |
| `-cide` | A killer/thing that kills, or an act of killing | insecticide, homicide, genocide, regicide |
| `-ectomy` | Surgical excision or removal of an anatomical structure | appendectomy, tonsillectomy, mastectomy |
| `-meter` | Measuring instrument; in prosody, a line with a specified number of measures | barometer, thermometer, pentameter |
| `-gram` | A thing written, drawn, or recorded | telegram, hologram, monogram |
| `-graphy` | An art/science, image-production method, or form/process of writing, drawing, or recording | geography, photography, radiography, calligraphy |

Evidence: Collins [`-phobia`](https://www.collinsdictionary.com/dictionary/english/phobia); Oxford [`-cide`](https://www.oxfordlearnersdictionaries.com/definition/english/cide) and Collins [`-cide`](https://www.collinsdictionary.com/dictionary/english/cide); Oxford [`-ectomy`](https://www.oxfordlearnersdictionaries.co.uk/definition/english/ectomy) and Taber's Medical Dictionary [`-ectomy`](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/769558/0/_ectomy); Taber's [`-meter`](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/757900/0/_meter) and the Oxford entry for [`-meter`](https://classic.net.bible.org/lexicon.php?word=-meter); Oxford [`-gram`](https://www.oxfordlearnersdictionaries.com/us/definition/english/gram); Oxford [`-graphy`](https://www.oxfordlearnersdictionaries.co.uk/definition/english/graphy) and Taber's [`-graphy`](https://www.tabers.com/tabersonline/view/Tabers-Dictionary/767109/0/_graphy).

These six are classified as final combining forms, not ordinary native suffixes. Their first elements may themselves be bound roots or combining forms, and a linking vowel may occur. The records explicitly preserve distinctions among related forms such as `-graph`, `-gram`, and `-graphy`, and between `-cide` agent and action senses. Each has zero initial-prefix matches; no prefix edges are inferred and no word-family edges are created by this classification.
