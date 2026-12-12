# Come-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Historical and modern formations involving `come`, its compounds, inflections, and selected derivatives.  
**Status:** Research-only. No production vocabulary, metadata, family memberships, graph edges, human decisions, approvals, or `main` changes.

## Exact Boku reconciliation

Snapshot: 10,865 vocabulary entries and 11,423 metadata records.

| Spelling | Active vocabulary | POS metadata |
|---|---:|---|
| come | yes | noun, verb |
| came | no | absent |
| coming | no | noun, adjective |
| comer | no | absent |
| comely | no | adjective |
| become | yes | verb |
| became | no | absent |
| becoming | yes | adjective, noun, verb |
| becomingly | no | absent |
| overcome | yes | verb |
| overcame | no | absent |
| overcoming | no | absent |
| overcomer | no | absent |
| income | yes | noun |
| incoming | yes | adjective, noun |
| incomer | no | absent |
| outcome | no | absent |
| outcoming | no | absent |
| newcomer | no | absent |
| comeback | no | absent |
| upcoming | no | absent |
| welcome | yes | adjective, noun, verb |
| welcomed | no | absent |
| welcoming | no | absent |
| unwelcome | no | absent |
| unwelcomely | no | absent |
| miscome | no | absent |
| oncoming | no | absent |
| oncome | no | absent |
| comeuppance | no | absent |

**Result:** 30 spellings checked; 7 active vocabulary entries, all with POS metadata; 2 additional spellings (`coming`, `comely`) have metadata but no active vocabulary row; 21 are absent from both. Metadata-only records must not be mistaken for searchable WordCards.

## Historical and morphological distinctions

### Core verb and irregular forms

- **come** is inherited from Old English `cuman`, through Middle English, from Proto-Germanic `*kwem-`. It is a strong verb.
- **came** is the irregular past tense. It is not a suffixal derivative. The modern form replaced the older Old English past form and is associated with Old Norse influence.
- **come** is also the past participle, so the same spelling serves the base form and participial form. Represent this through inflection/POS/sense data rather than a new derivational word.
- **coming** is the present participle and verbal noun, and can be an adjective. The metadata-only record currently lists noun/adjective; the absence of an active vocabulary row is a data coverage fact, not a reason to auto-import.
- **becoming** is a lexicalized adjective and noun as well as the verb's participle. Boku currently has all three POS tags.

### Historical compounds and prefixal forms

- **become** is an Old English compound of `be- + come`, not a recent productive modern prefix addition. Its inflections include **became** and **become**; **becoming** is also its present participle, so sense and lemma context matter.
- **overcome** is an Old English compound `over- + come`. **Overcame** is its irregular past tense; **overcome** is its past participle; **overcoming** is its present participle/gerund. **Overcomer** is an agent noun candidate, but needs direct lexicographic verification before any inclusion decision.
- **income** is historically “a coming in” and is documented from around 1300. It may reflect a noun use of the Old English verb `incuman`; it is not simply a modern transparent `in- + come` derivation. Its financial sense developed later.
- **incoming** is a participial adjective from `in + come`, with a noun use for an act or thing coming in. It should be represented as a compound/participial formation with its own POS/sense distinctions.
- **outcome** is a noun formed from the verbal phrase `out + come`; the modern result sense is recorded from 1788, with earlier Middle English use in a different sense. **Outcoming** is historically attested as a noun but should not be presumed to be a current equivalent.
- **oncoming** is based on `on + coming`, and **oncome** is an older noun for an onset or beginning. Keep these as separate lexicalized formations.
- **upcoming** is an adjective based on `up +` the present participle of `come`; its modern “forthcoming” sense is later than its earlier senses.

### Compounds with other lexical bases

- **newcomer** combines `new-come` (the participial adjective “just arrived”) with an agent/person suffix. It is not merely `new + comer` if that obscures its historical formation.
- **comeback** is a noun from the verbal phrase `come back`; its “recovery/return” sense is later than the earlier “verbal retort” sense.
- **welcome** is historically a compound from Old English `wilcuma`, “welcome guest,” literally a guest whose coming accords with one's will or wish. Its first element later became assimilated to `well`. The verb derives from the greeting/guest formation, rather than from a simple modern `well + come` parse.
- **unwelcome** is formed with `un- + welcome`, with early 14th-century attestation. **Unwelcomely** and **unwelcomeness** are possible further derivatives but require separate evidence and inclusion review.
- **comely** is not a modern transparent derivative of `come`; despite the spelling, it has a distinct historical development. Do not connect it to the come family based on form alone.
- **comer** may be an agent noun, but its lexical status and exact relationship need direct dictionary evidence.
- **comeuppance** is historically related to the phrase “come up,” but its lexicalized meaning and formation require a dedicated entry-level source before assigning an immediate base.

## Candidate relationship outline

| Candidate | Proposed relation | Handling |
|---|---|---|
| came | irregular past of come | Inflection |
| coming | participle / verbal noun of come | Inflection and lexicalized noun/adjective senses |
| become | historical be- + come compound | Compound |
| becoming | participle/gerund of become; adjective/noun senses | Sense-aware inflection and lexicalization |
| overcome | historical over- + come compound | Compound |
| overcame | irregular past of overcome | Inflection |
| overcoming | participle/gerund of overcome | Inflection and possible lexicalized noun |
| income | historical in + come / Old English incuman noun use | Historical compound; avoid simplistic modern parsing |
| incoming | in + coming participial formation | Compound/participial |
| outcome | out + come, from verbal phrase | Compound phrase lexicalization |
| newcomer | new-come + person/agent ending | Compound-based agent noun |
| comeback | come back verbal phrase | Phrase-derived noun |
| upcoming | up + coming | Compound/participial adjective |
| welcome | Old English wilcuma, “welcome guest” | Historical compound; not modern well + come |
| unwelcome | un- + welcome | Prefixal derivative |
| oncoming | on + coming | Compound/participial adjective |
| oncome | historical noun | Related compound; verify current status |
| comely | no direct modern come derivation | Exclude |
| thank / advent / event / invent / revenue | remote cognates or Latin descendants of related PIE root | Exclude direct come-family edges |

## Data-quality observations

1. All seven active vocabulary entries have POS metadata.
2. `coming` and `comely` have metadata without active vocabulary rows. This is a metadata/vocabulary reconciliation issue only; no automatic row creation.
3. The dataset has `income` and `incoming`, but not `outcome` or `newcomer`, despite their established lexical status. Treat these as candidate coverage gaps, not automatic additions.
4. Strong-verb inflections (`came`, `overcame`) require explicit irregular morphology; suffix-based morphology cannot recover them.
5. The historical welcome compound illustrates why apparent modern segmentation (`well + come`) can be misleading.
6. Latin descendants such as `advent`, `event`, `invent`, and `revenue` are historically cognate through a remote root, not modern English derivatives of `come`.

## Sources consulted

- Etymonline, **come**: https://www.etymonline.com/word/come
- Etymonline, **came**: https://www.etymonline.com/word/came
- Etymonline, **become**: https://www.etymonline.com/word/become
- Etymonline, **overcome**: https://www.etymonline.com/word/overcome
- Etymonline, **income**: https://www.etymonline.com/word/income
- Etymonline, **incoming**: https://www.etymonline.com/word/incoming
- Etymonline, **outcome**: https://www.etymonline.com/word/outcome
- Etymonline, **newcomer**: https://www.etymonline.com/word/newcomer
- Etymonline, **comeback**: https://www.etymonline.com/word/comeback
- Etymonline, **welcome**: https://www.etymonline.com/word/welcome
- Etymonline, **unwelcome**: https://www.etymonline.com/word/unwelcome
- Etymonline, **oncoming**: https://www.etymonline.com/word/oncoming
- Etymonline, **upcoming**: https://www.etymonline.com/word/upcoming
- *Origins: An Etymological Dictionary of Modern English*, entry “come”: https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf

## Review boundary

This is an evidence note only. No candidate is approved for import or graph insertion. Preserve irregular inflection, historical compounds, phrase-derived formations, compounds, and remote cognacy as distinct relationship types. Keep every uncertain immediate base pending human adjudication.
