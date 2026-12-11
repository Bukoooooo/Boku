# Twenty classified-affix boundary cases: evidence review

**Date:** 2026-12-11  
**Input:** workflow #1083 artifact `16509815774`  
**Ledger:** `data/research/classified_affix_edge_decisions.json`

## Reconciliation

The #1083 classified-affix queue contained 12,693 candidate edges and an empty research decision ledger. The generated preassessment had flagged 20 cases as likely inflectional or non-derivational. I reviewed all 20 and added evidence-linked preliminary assessments to the ledger:

- **18** likely inflectional/non-derivational
- **1** needs sense/direction review
- **1** likely wrong morphological analysis
- **20** human decisions pending
- **0** edge approvals
- **0** production approvals

These are preliminary assessments, not human adjudications.

## A. Comparative adjective forms

| Edge | MorphyNet row | Finding |
|---|---:|---|
| `droll → droller` | 40945 | Comparative of *droll*. Cambridge marks *droll* as an adjective taking `-er/-est`; dictionary-derived entries identify *droller* as comparative. |
| `honest → honester` | 38804 | Historical/nonstandard comparative meaning “more honest”; Shakespeare's Words records it as a Shakespearian comparative. |
| `joyful → joyfuller` | 92890 | Comparative form; uncommon but attested in word lists. Keep as a degree form, not a derivational family member. |
| `painful → painfuller` | 92892 | Comparative form, also recorded alongside “more painful.” |
| `saucy → saucier` | 10127 | Oxford and Collins explicitly identify *saucier* as the comparative of *saucy*. |

All five are degree inflections. They may be useful in a grammar/conjugation/comparison layer but should not be treated as derivational family edges.

## B. Past participle, negative contractions, and person forms

| Edge | MorphyNet row | Finding |
|---|---:|---|
| `forgive → forgiven` | 640 | Irregular past participle; Cambridge lists forgive / forgave / forgiven. |
| `could → couldn't` | 1591 | Negative contraction of could + not. |
| `did → didn't` | 1590 | Negative contraction of did + not. |
| `does → doesn't` | 1587 | Negative contraction of does + not. |
| `had → hadn't` | 1589 | Negative contraction of had + not. |
| `has → hasn't` | 1588 | Negative contraction of has + not. |
| `ought → oughtn't` | 1596 | Negative contraction of ought + not. |
| `shall → shan't` | 1594 | Rare negative contraction of shall + not. |
| `should → shouldn't` | 9050 | Negative contraction of should + not. |
| `was → wasn't` | 2693 | Negative contraction of was + not. |
| `would → wouldn't` | 1592 | Negative contraction of would + not. |
| `shall → shalt` | 209165 | Archaic second-person singular form of shall. |

Cambridge Grammar explicitly says `n't` is the contracted form of *not* and is used with be, modal and auxiliary verbs. These records belong in grammar/inflection/contraction data, not the derivational word-family graph. Cambridge also explicitly lists *forgiven* as the past participle of *forgive*. Dictionary.com identifies *shalt* as the archaic second-person singular of *shall*.

## C. Two cases that need a different interpretation

### `hark → hearken`

**Edge:** `edge:c917aca2d6426393b244`, MorphyNet row 12808.

Etymonline traces *hearken* to Old English *heorcnian*, a suffixed form of *heorcian* (the root of *hark*). Historic Dictionary records older dictionaries describing *hark* as contracted from *hearken*. The words are historically connected, but the direction and segmentation in the proposed `hark + -en` edge are not straightforward.

**Preliminary assessment:** `needs_sense_review`, medium confidence. Do not call this an inflection; preserve the historical relationship and adjudicate direction.

Sources:
- https://www.etymonline.com/word/hearken
- https://historicdictionary.com/word/hark

### `abduce → abduct`

**Edge:** `edge:34ceb089b424a747388b`, MorphyNet row 224341.

Etymonline says *abduct* is probably a back-formation from *abduction* and compares it with the earlier verb *abduce*. This supports historical relation, but not the proposed suffixal analysis `abduce + -t`.

**Preliminary assessment:** `likely_wrong_analysis`, high confidence. Retain the historical relationship as a research note, but do not accept `-t` as a productive derivational suffix here.

Source:
- https://www.etymonline.com/word/abduct

## D. Historical form `owe → ought`

**Edge:** `edge:2c99cffab95860d70441`, MorphyNet row 5552.

*Ought* was historically the past tense of Old English *āgan*, the ancestor of *owe*. It became detached from *owe* and developed into a modal auxiliary. This is an irregular historical inflection and lexicalization, not derivation by a suffix `-t`.

Sources:
- https://www.etymonline.com/word/ought
- https://ahdictionary.com/word/search.html?q=ought

## Boku data-model consequence

The 20 cases reinforce the need to keep at least four separate layers:
1. Derivational word families.
2. Inflectional forms (past tense, participles, comparative/superlative).
3. Grammatical contractions and clitic forms.
4. Historical/etymological relatives whose modern direction is not a productive derivation.

The source TSV rows are preserved exactly. The research ledger records only preliminary assessments. All 20 human decisions remain pending and no edge is approved.
