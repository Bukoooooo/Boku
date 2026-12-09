# MorphyNet Pilot Audit

Date: 2026-12-09
Branch: `research/word-family-expansion-2026-12-09`
Source file: `eng/eng.derivational.v1.tsv`
Source URL: https://github.com/kbatsuren/MorphyNet/blob/main/eng/eng.derivational.v1.tsv
License: CC BY-SA 3.0 (see MorphyNet README and https://creativecommons.org/licenses/by-sa/3.0/)

## Dataset format verified

The English derivational TSV contains 225,131 records. Each row has six tab-separated fields:

1. source word
2. target word
3. source POS
4. target POS
5. morpheme
6. affix type (prefix or suffix)

The README's examples confirm that the records are directed relations, e.g. `slow -> slowly` (J -> R, suffix `ly`) and `describe -> misdescribe` (V -> V, prefix `mis`). The English data is derived from English Wiktionary.

## Pilot comparison against Boku

Boku's current research-branch baseline contains 9,614 vocabulary entries and 40 family groups. We filtered MorphyNet rows touching selected test forms from the separate, necessity, and beauty families.

Selected forms:
- necessity, necessary, necessarily, necessitate, unnecessary
- separate, separately, separation, separateness, separable, inseparable
- beauty, beautiful, beautifully, beautify, beautification, beautician

The pilot found 98 MorphyNet rows touching at least one selected form. This is a targeted slice, not a count of unique family members and not a proposed import count.

## Useful relations confirmed in the pilot

| Source | Target | POS | Morpheme |
|---|---|---|---|
| necessary | necessarily | adjective -> adverb | -ly |
| necessary | unnecessary | adjective -> adjective | un- |
| necessity | necessitate | noun -> verb | -ate |
| separate | separation | adjective -> noun | -ion |
| separate | separately | adjective -> adverb | -ly |
| separate | separable | adjective -> adjective | -able |
| separable | inseparable | adjective -> adjective | in- |
| separate | separateness | adjective -> noun | -ness |
| beauty | beautiful | noun -> adjective | -ful |
| beauty | beautify | noun -> verb | -fy |
| beautify | beautification | verb -> noun | -ification |
| beautiful | beautifully | adjective -> adverb | -ly |

These records demonstrate that MorphyNet can provide the directed edge, POS change, and affix information needed for Boku's family tree.

## Important quality findings

The same pilot also contains questionable or low-priority forms, including `separase`, `separateth`, `beautifuller`, `beautyhood`, `unbeauty`, and technical compounds such as `bioseparation` and `immunoseparation`.

This means MorphyNet must not be imported as a blind list. It is a large candidate relation source, not a finished learner-facing dictionary. Some forms may be archaic, technical, rare, malformed, or context-dependent. A source relation alone does not guarantee that a form deserves a main dictionary entry.

## Coverage observations

- The pilot contains useful missing relations for Boku, including `necessary -> unnecessary` and `necessity -> necessitate`.
- Some family forms already exist in Boku's family data but are absent from its vocabulary. Examples in this pilot include `beautify` and `beautification`.
- Some forms already exist in Boku's vocabulary but are not linked in the corresponding family group. Examples include `necessary`, `necessarily`, and `unnecessary`.
- Do not infer a complete family solely by taking every node connected through a broad or technical edge. Keep edge provenance and relation type.

## Pilot decision

**Proceed with MorphyNet as a primary source of candidate derivational edges, with a quality-control layer. Do not import all 225,131 rows directly into the app.**

The next technical step is a reproducible candidate pipeline that:
1. Parses the TSV and validates its six columns.
2. Normalizes matching keys without changing display forms.
3. Deduplicates edges while retaining source provenance.
4. Separates derivational edges from inflectional paradigms.
5. Matches candidate words against Boku vocabulary and family data.
6. Flags rare, technical, archaic, proper-name, and suspicious forms for review.
7. Produces candidate family graphs and a validation report.
8. Leaves the production JSON and UI untouched until the pilot passes review.

## Attribution requirement

If MorphyNet-derived data is redistributed, include attribution to Batsuren, Bella, and Giunchiglia and the MorphyNet project, link the CC BY-SA 3.0 license, identify modifications, and distribute adapted database material under the applicable share-alike terms. Confirm the exact legal treatment of a combined database before merging sources with different licenses.
