# Happy curated-family lexical/POS audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Six seed spellings, exact Boku vocabulary/POS reconciliation, and source-backed immediate-base review.  
**Status:** Research-only. No production vocabulary, POS metadata, graph edges, approvals, or `main` changes.

## Exact Boku reconciliation

| Lemma | Boku status | POS |
|---|---|---|
| `happy` | Active | adjective |
| `happily` | Active | adverb |
| `happiness` | Active | noun |
| `unhappy` | Active | adjective |
| `unhappily` | Absent | No active POS metadata |
| `unhappiness` | Absent | No active POS metadata |

The active records for the first four forms have POS metadata. The two absent forms remain research candidates only; do not create WordCards or graph edges from external attestation alone.

## Etymology and immediate-base findings

1. **`happy`** is historically formed from `hap` ("chance, fortune") plus adjective-forming `-y`, with an epenthetic/euphonic `p` in the historical form. Its earlier sense was closer to lucky or fortunate; the modern emotional sense developed later. This is not a derivation from a pre-existing adjective meaning "joyful."
2. **`happily`** is the regular English adverb `happy + -ly`. Its older meanings included "by chance" and "luckily"; later senses developed around pleasant circumstances and contentment.
3. **`happiness`** is the abstract noun `happy + -ness`. Its earliest recorded sense was "good fortune"; the familiar subjective state sense developed subsequently.
4. **`unhappy`** is historically analyzed as `un- + happy`, although some etymological accounts note possible influence from Middle English `unhap` ("misfortune") plus `-y`. Retain the source's uncertainty rather than treating the prefix analysis as the only possible historical account.
5. **`unhappily`** has competing immediate-base analyses: `un- + happily` or `unhappy + -ly`. Both are supported in the historical account. Do not force one path without a defined sense- or chronology-specific policy.
6. **`unhappiness`** is `unhappy + -ness`. Its earlier sense was "misfortune"; the sense "mental misery" is later.

## Provisional relation map

- `hap → happy` (historical English formation; adjective suffix `-y`).
- `happy → happily` (English adverb derivation).
- `happy → happiness` (English abstract-noun derivation).
- `happy → unhappy` (negative prefixation, with historical `unhap` caveat).
- `unhappy → unhappiness` (English abstract-noun derivation).
- `unhappily`: preserve the two competing analyses, `un- + happily` and `unhappy + -ly`.

These are research conclusions, not approved graph edges. Inflectional forms `happier` and `happiest` are comparative/superlative inflections and must not be mixed into derivational edges.

## Further candidates

`happify` and `enhappy` are historically attested verbs; they are outside the six-form seed and need separate relevance and active-dataset checks before any inclusion decision. Compound forms such as `happy-go-lucky` should remain distinct from suffixal derivation.

## Sources

- Etymonline, [happy](https://www.etymonline.com/word/happy): `hap + -y` history and semantic development.
- Etymonline, [happily](https://www.etymonline.com/word/happily): `happy + -ly` and historical senses.
- Etymonline, [happiness](https://www.etymonline.com/word/happiness): `happy + -ness` and historical senses.
- Etymonline, [unhappy](https://www.etymonline.com/word/unhappy): `un- + happy` and historical senses.
- Etymonline, [unhappily](https://www.etymonline.com/word/unhappily): competing immediate-base analyses.
- Etymonline, [unhappiness](https://www.etymonline.com/word/unhappiness): `unhappy + -ness` and historical senses.

## Decision boundary

No words were imported, no POS metadata was changed, and no graph edge or family membership was approved. The report explicitly preserves the competing analysis for `unhappily` and the historical `unhap` caveat for `unhappy`.
