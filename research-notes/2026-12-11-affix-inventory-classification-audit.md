# Affix inventory classification audit: form classes are not edge approvals

Date: 2026-12-11  
Branch: `research/word-family-expansion-2026-12-09`

## Scope

Inspected the existing research inventories:
- `data/research/derivational_prefixes_reviewed.json`
- `data/research/derivational_suffixes_reviewed.json`
- `data/research/combining_forms_reviewed.json`
- `data/research/classified_affix_edge_decisions.json`

This audit summarizes the form-level classifications already present. It does not approve any MorphyNet relationship edge, alter the source graph, or change production data.

## Main finding

The research branch already contains substantial manual affix-form research, but the form classifications and the individual relationship decisions are deliberately separate.

- Prefix inventory: 353 reviewed form records.
- Suffix inventory: 235 reviewed form records.
- Combining-form inventory: 37 records.
- Every one of the 353 prefix records has `edge_review_status: pending`, `edge_approved: false`, and `production_approved: false`.
- Every one of the 235 suffix records has `edge_review_status: pending`, `edge_approved: false`, and `production_approved: false`.
- The central `classified_affix_edge_decisions.json` currently has an empty `entries` array and defaults missing entries to pending.

**Conclusion:** the team has reviewed many affix forms and their senses, but it has not yet approved the individual source-to-target relationships using those forms. This is the correct separation to preserve.

## Prefix form inventory

The 353 prefix-side records divide by their current reviewed class labels as follows. These buckets are a descriptive grouping of the labels, not a new linguistic classification.

| Current form class bucket | Records |
|---|---:|
| Prefix | 99 |
| Combining form | 232 |
| Free/compound element | 19 |
| Libfix, splinter, blend, or clipping | 1 |
| Other/unclear | 2 |
| **Total** | **353** |

Examples:
- Prefixes: `anti-`, `pre-`, `re-`, `un-`, `sub-`, `trans-`.
- Combining forms: `micro-`, `bio-`, `photo-`, `neuro-`, `cardio-`, `hydro-`.
- Free/compound elements: `after`, `self`, `cross`, `back`.
- A shared spelling can represent different categories or senses. For example, a form may be a bound combining element in one word and a free clipping or ordinary word in another.

The 232 combining-form bucket is not an error. It shows that the MorphyNet prefix-side label inventory contains many scientific, medical, cultural, quantitative, and other bound elements that should not all be taught as ordinary productive English prefixes.

## Suffix form inventory

The 235 suffix-side records divide by their current classification labels as follows:

| Current form class bucket | Records |
|---|---:|
| Suffix | 150 |
| Combining form | 27 |
| Free/compound element | 21 |
| Libfix, splinter, blend, or clipping | 11 |
| Inflectional or mixed inflectional | 10 |
| Other/unclear | 16 |
| **Total** | **235** |

Examples:
- Common derivational suffixes include `-able`, `-er`, `-ful`, `-less`, `-ment`, `-ness`, and `-tion`.
- Combining elements include `-cide`, `-genesis`, `-meter/-metry`, `-phobia`, and `-scope`.
- Free/compound elements include `-craft`, `-ware`, `-work`, and `-worthy`.
- Libfixes or splinters include `-aholic`, `-athon`, `-cast`, and `-preneur`.
- Inflectional or mixed endings include `-ed`, `-en`, `-est`, `-ing`, `-s`, and `-th`.

The suffix inventory explicitly distinguishes layered formations. For example, `-ably` is classified as the sequence `-able + -ly`, with a warning that the immediate base is normally the adjective (acceptable → acceptably), not the unsuffixed verb (accept → acceptably). This is exactly the type of issue that can create false direct links if an edge is approved from surface spelling alone.

## Combining-form inventory

The separate 37-record combining-form file contains:
- 20 records labelled `combining_form`.
- 6 labelled `sense_specific_combining_form`.
- 2 labelled `technical_combining_form`.
- 8 labelled `final_combining_form`.
- 1 labelled `final_combining_form_variant`.

Its methodology correctly states that a dictionary-supported form classification does not validate every source edge using that form. For example, the file records that `micro-` has distinct small-scale and measurement senses, and that `photo-` has light-related and photography-related senses. A string match to either form does not identify which sense is active in a particular target.

## Why form-level review cannot approve an edge

A form-level review answers: “Does this string function as a prefix, suffix, combining form, compound element, or another kind of element in a documented sense?”

An edge-level review answers a different question: “Does this specific source word form this specific target word through this specific operation, with the claimed POS transition and meaning?”

For example:
- Knowing that `un-` is a negative prefix does not prove that every word beginning with `un` was formed by attaching it.
- Knowing that `micro-` is a combining form does not prove that every MorphyNet record labelled `micro` uses the same sense or has a valid source base.
- Knowing that `-ing` can form gerunds or participles does not make those forms derivational family members.
- Knowing that `-preneur` is a productive splinter does not prove that every candidate target is a standard lexical item or learner-worthy.

The existing pending status on all records must remain meaningful. Do not convert form-class confidence into edge approval.

## Recommended product separation

For Boku's learning interface, keep these as distinct concepts:

1. **Prefixes and suffixes:** common, productive, learner-facing derivational affixes, with meaning, POS behavior, spelling notes, and examples.
2. **Combining forms and roots:** Greek/Latin and modern scientific/technical elements, with their own senses, variants, and usage domain.
3. **Compound elements:** free words and bound second/first elements used to form compounds.
4. **Inflection:** grammatical endings and paradigms, separate from derivational families.
5. **Word-family links:** individual approved source-to-target relationships, reviewed independently from the affix inventory.

A form may appear in more than one category when it has distinct senses or uses, but each sense and each relationship must be labelled clearly. Do not force one global classification onto a homonymous or polysemous form.

## Recommended next processing step

Create an edge-review queue grouped by affix ID, but do not approve edges in bulk merely because the affix form has been reviewed.

For each affix group:
1. Preserve all source rows and edge IDs.
2. Partition examples by source POS, target POS, and proposed immediate base.
3. Separate clear derivation from inflection, layered morphology, compound formation, and uncertain segmentation.
4. Select a small representative sample for human review before expanding to the full queue.
5. Record edge decisions independently in the edge-decision file.
6. Keep all unreviewed edges pending and exclude them from the WordCard export.

Prioritize common learner-facing affixes such as `un-`, `re-`, `pre-`, `dis-`, `-ness`, `-ment`, `-able`, `-less`, `-ful`, and `-tion`, but use frequency only to order review, never as proof.

## Decision

The existing affix research is useful and should be retained. It is not a production-ready word-family approval set. The next meaningful unit of review is the individual directed edge, not the affix label or the connected component.

No app files, `main`, or live deployment were changed.
