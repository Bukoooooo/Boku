# Produce-family reproductive lexical and POS spot-check

**Date:** 2026-12-12  
**Scope:** *reproductive*, *reproductively*, *reproduction*, *reproductible*, *reproducibility*, *reproducible*, and the alternative spelling *reproduceable*.  
**Boku snapshot:** Exact lookups against `vocabulary.json` and `word-metadata.json` on the research branch.  
**Status:** Research-only. No vocabulary rows, POS metadata, family memberships, graph edges, human decisions, approvals, or production data were changed.

## Findings

| Form | POS | Source-attested formation / history | Boku status |
|---|---|---|---|
| reproduction | noun | Etymonline: noun of action from *reproduce*. Wiktionary: `re- + production`. Preserve both analyses. | Present, noun |
| reproductive | adjective | `reproduce + -ive`; Etymonline traces the suffix to a Latin adjectival ending and the form to 1753. | Absent |
| reproductively | adverb | `reproductive + -ly`. | Absent |
| reproducible | adjective and noun | `reproduce + -ible`; adjective “capable of being reproduced,” with a noun use for something reproducible. | Absent |
| reproducibility | noun | `reproducible + -ity`. | Absent |
| reproductible | adjective | `reproduction + -able` in Etymonline; alternative to *reproduceable*, which is `reproduce + -able`. | Absent |
| reproduceable | adjective | `reproduce + -able`; alternative spelling of *reproducible* / variant beside *reproductible*. | Absent |

## POS and source notes

1. **Reproduction:** Wiktionary gives *re- + production*. Etymonline describes it as a noun of action from *reproduce*. These are compatible at the broader family level but differ in immediate-base framing. Preserve the noun's own historical formation evidence instead of forcing a single parent edge. The English *reproduce* verb itself is explicitly *re- + produce*, probably modeled on French *reproduire*.  
   Sources: [reproduction (Wiktionary)](https://en.wiktionary.org/wiki/reproduction), [reproduction (Etymonline)](https://www.etymonline.com/word/reproduction), [reproduce](https://en.wiktionary.org/wiki/reproduce).

2. **Reproductive:** Etymonline explicitly gives *reproduce + -ive* and labels the result an adjective. It lists *reproductively* as a related form.  
   Source: [reproductive (Etymonline)](https://www.etymonline.com/word/reproductive).

3. **Reproductively:** Wiktionary explicitly gives *reproductive + -ly* and labels the result an adverb.  
   Source: [reproductively](https://en.wiktionary.org/wiki/reproductively).

4. **Reproducible:** Wiktionary explicitly gives *reproduce + -ible*. It lists both adjective and noun uses. *Reproducibility* is then formed from *reproducible + -ity*.  
   Sources: [reproducible](https://en.wiktionary.org/wiki/reproducible), [reproducibility](https://en.wiktionary.org/wiki/reproducibility).

5. **Reproductible / reproduceable:** Etymonline says *reproductible* is from *reproduction + -able*, and compares it with *reproduceable*, which is from *reproduce + -able*. Keep these distinct immediate-base analyses and preserve the spelling variants rather than treating *-ible* and *-able* as interchangeable.  
   Sources: [reproductible (Etymonline)](https://www.etymonline.com/word/reproductible), [reproduceable (Etymonline)](https://www.etymonline.com/word/reproduceable).

## Boku dataset reconciliation

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| reproduction | Present | noun |
| reproduce | Present | verb |
| reproductive | Absent | None |
| reproductively | Absent | None |
| reproductible | Absent | None |
| reproducibility | Absent | None |
| reproducible | Absent | None |
| reproduceable | Absent | None |

Only *reproduction#noun* and *reproduce#verb* are current Boku entries in this check. The other spellings are not searchable Boku dictionary records. Their source attestation does not itself authorize import or family-edge creation.

## Decision boundary

- Preserve both immediate-base analyses for *reproduction*.
- Keep *reproductive → reproductively* as an adjective-to-adverb chain.
- Keep *reproduce → reproducible → reproducibility* as a separate adjective/noun chain with POS changes.
- Keep *reproductible* and *reproduceable* as separate source-attested forms with distinct immediate-base analyses.
- Do not merge the two adjective spellings or their derivational histories without an explicit orthographic-variant policy.
- No human decisions or production edges are approved by this note.
