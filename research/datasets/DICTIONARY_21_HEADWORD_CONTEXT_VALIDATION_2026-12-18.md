# 21-Headword Dictionary Context Validation — 2026-12-18

## Purpose

A follow-up validation extracted the top-scoring line-start contexts for a stratified 21-word sample from Boku's vocabulary. The goal was to test whether the simple candidate-line method identifies actual dictionary entries.

- Sample: 4 non-function words from each of five Boku second-field buckets, plus `light`.
- Words: `aaron`, `aba`, `abandoned`, `able`, `abortion`, `delhi`, `engineering`, `experiment`, `facing`, `fuck`, `lining`, `pervert`, `pleasant`, `power`, `proper`, `yell`, `yours`, `zombie`, `zone`, `zoom`, `light`.
- Workflow: https://github.com/Bukoooooo/Boku/actions/runs/50307781215
- Artifact: `boku-dictionary-entry-context-validation`

## Automated candidate counts

| Measure | Complete 1886 | International 1907 |
|---|---:|---:|
| Sample words | 21 | 21 |
| Words with at least one line-start candidate | 17 | 15 |

These counts are not precision or confirmed dictionary coverage.

## Human spot-check findings

The top-scoring contexts were manually inspected. The majority of the first-ranked contexts were not clean headword entries. Common failure patterns:

1. A sampled word begins an ordinary definition or example sentence, not a headword.
2. A line-start match occurs in a neighbouring column, while the POS and numbered-sense signals come from a different entry.
3. Text extraction interleaves multiple columns, so a candidate context can contain unrelated headwords and definitions.
4. Common words can produce dozens or hundreds of candidates. For example, `able`, `power`, and `light` produced very large candidate counts.
5. The Complete 1886 candidate for `light` ranked PDF page 592, which is not the Light entry. The actual Light entry is on PDF pages 850–852.
6. The International 1907 candidate for `light` ranked PDF page 957, which does contain the Light entry, but its linearized context still interleaves other columns.

A few contexts did correspond to real entries (for example, the `Yell` entry in Complete and `Abortion` in both dictionaries). However, the sample is too small and the layout too interleaved to calculate a defensible precision percentage.

## Decision

**Do not use the current line-start candidate method for bulk extraction.**

The 500-headword aggregate counts remain useful only as indicators that the PDFs contain POS, numbered-sense, and etymology markers. They are not validated headword coverage.

## Required parser improvement

The next extraction stage must reconstruct the page layout before matching headwords:

- use PDF block coordinates and bounding boxes;
- cluster text blocks into columns, then sort within each column from top to bottom;
- keep POS labels, numbered senses, and sub-senses within the same column/entry;
- use headword typography, indentation, font size, punctuation, and phonetic/etymological patterns where available;
- validate on known Light pages before testing additional words;
- repeat a stratified sample after the column-aware parser is implemented.

The known Light pages are useful test fixtures:
- Complete 1886: PDF pp. 850–851 (p. 851 adjective/transitive OCR-confirmed; p. 850 noun remains text-layer-only pending image review).
- International 1907: PDF pp. 957–958 (p. 958 adverb/intransitive verb OCR-confirmed; p. 957 noun remains text-layer-only pending image review).
- Reliable 1911: PDF p. 286 (OCR-confirmed).

## Status

- 21-word context packet generated: complete.
- Human spot-check: complete.
- Current simple line-start parser: rejected for bulk extraction due to false positives.
- Column-aware layout parser: pending.
- No vocabulary import, no production changes.
