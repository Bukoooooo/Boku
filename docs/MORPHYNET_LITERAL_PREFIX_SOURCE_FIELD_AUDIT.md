# MorphyNet Literal `prefix` Source-Field Audit

Branch: `research/word-family-expansion-2026-12-09`

## Purpose

This audit checks whether the literal source lemma `prefix` in MorphyNet English derivational records is a real lexical source or a malformed placeholder. It also checks whether another record in the same published TSV supplies a same-target, same-affix lexical source.

This is a source-data investigation only. It does not rewrite MorphyNet, select one record as authoritative, or approve any family edge.

## Primary source and schema

- MorphyNet English derivational TSV: https://github.com/kbatsuren/MorphyNet/blob/main/eng/eng.derivational.v1.tsv
- Raw TSV: https://raw.githubusercontent.com/kbatsuren/MorphyNet/main/eng/eng.derivational.v1.tsv
- MorphyNet README: https://github.com/kbatsuren/MorphyNet/blob/main/README.md
- Batsuren, Bella & Giunchiglia (2021), Sections 3.1-3.2 and Table 2: https://aclanthology.org/2021.sigmorphon-1.5/

MorphyNet documents six derivational fields: language, source word, target word, source POS, target POS, morpheme, and type. Its paper describes extraction from Wiktionary morphology templates, and its enrichment process as cross-lingual inference based on cognate source words, target words, and affixes. Thus `source_lemma=prefix` is not a documented sentinel value. The public TSV uses the literal string as a source-word field.

## Dataset-wide count

A fresh scan of the public English TSV returned 225,131 non-empty records:

- 27 rows have literal `prefix` in the source-word column.
- Those rows cover 26 distinct target words.
- 16 rows have `morpheme_type=prefix` and target words unrelated to the lexical noun *prefix*; these are the same 16 placeholder-source records represented in the Boku boundary audit (including two separate POS rows for *forehold*).
- The other 11 rows have suffix-type morphemes and targets such as *prefixal*, *prefixless*, *prefixlike*, *prefixable*, *prefixation*, *prefixhood*, *prefixoid*, *prefixer*, *prefixed*, *prefixt*, and *pseudoprefix*. Those are not automatically errors: in these rows, *prefix* can be the genuine lexical source word.

This distinction matters. A blanket rule that rejects every row with source lemma `prefix` would wrongly reject legitimate derivatives of the noun *prefix*.

## Same-target, same-affix counterpart records

The following counterpart rows were found in the same public TSV. Row numbers are 1-based physical TSV line numbers.

| Placeholder row | Literal row | Candidate lexical counterpart row | Assessment |
|---:|---|---:|---|
| 195100 | `prefix → asweat`, N→J, `a` | 208748: `sweat → asweat`, V→J, `a` | Exact target and affix match; source POS differs. Candidate source is *sweat*, but preserve the source POS discrepancy. |
| 22085 | `prefix → petrodollar`, N→N, `petro` | 210174: `dollar → petrodollar`, N→N, `petro` | Exact target, affix, and POS match. |
| 6664 | `prefix → unisex`, N→J, `uni` | 206968: `sex → unisex`, N→J, `uni` | Exact target, affix, and POS match. |
| 5234 | `prefix → revamp`, N→V, `re` | 208922: `vamp → revamp`, N→V, `re` | Exact target, affix, and POS match. |
| 5583 | `prefix → outstrip`, N→V, `out` | 206170: `strip → outstrip`, N→V, `out` | Exact target, affix, and POS match. |
| 82215 | `prefix → forehold`, N→N, `fore` | 209830: `hold → forehold`, N→N, `fore` | Exact target, affix, and POS match for the noun record. |
| 82216 | `prefix → forehold`, N→V, `fore` | 209830: `hold → forehold`, N→N, `fore` | Same target and affix, but target POS differs. Do not use the noun counterpart to silently repair the verb record. |
| 107025 | `prefix → megadiverse`, N→J, `mega` | 208141: `diverse → megadiverse`, J→J, `mega` | Exact target and affix match; source POS differs. Candidate source is *diverse*, but preserve the source POS discrepancy. |
| 14802 | `prefix → amain`, N→R, `a` | 208176: `main → amain`, N→V, `a` | Same target and affix, but target POS differs. This is not a safe duplicate replacement. |

**Count:** 9 counterpart records for 8 distinct targets. Of these, 5 records match target, affix, and both POS fields exactly (*petrodollar, unisex, revamp, outstrip,* and *forehold* noun). Two have source-POS disagreement (*asweat, megadiverse*), and two have target-POS disagreement (*amain* and *forehold* verb). The exact-pair count is a mechanical record comparison, not proof that the candidate source is the intended Wiktionary analysis.

## Other anomalous endpoints in the original 19-case review

The same target scan found these additional rows:

| Target | Existing row(s) | Observation |
|---|---|---|
| *around* | 2790: `roundaround → around`; 219302: `round → around` | A same-target, same-affix lexical-source record exists. The malformed `roundaround` row must remain preserved as a separate source anomaly. |
| *until* | 2095: `till → until`; 220546: `til → until` | A second source spelling exists, with different target POS coding. Do not choose between *till* and *til* without checking the historical source entry and annotation. |
| *between* | 799: `twain → between` | No same-target alternative source row was found in this target scan. Historical constituent analysis remains necessary. |

For the remaining generic-placeholder targets (*heterodont, bering, telenursing, unforget, dioxin, preformative,* and *befezzed*), no same-target, same-affix non-placeholder source row was found in this TSV scan.

## Interpretation

1. **The literal string is in the published source data.** It is not merely a Boku parser display artifact.
2. **It is not a documented missing-value marker.** The MorphyNet schema describes a source word, and its paper explains extraction from Wiktionary morphology templates.
3. **Some rows are likely malformed or mis-extracted source records.** The same-target, same-affix counterpart records make that a strong diagnostic hypothesis for several cases.
4. **Do not globally replace `prefix`.** Some rows genuinely use the lexical noun *prefix* as their source word in suffixation.
5. **Do not automatically replace individual rows either.** POS discrepancies and possible duplicate derivation pathways must be reviewed against original Wiktionary entries or source-generation code.
6. **Source provenance still matters.** The public TSV gives the row values but not the precise extraction event or Wiktionary revision for each row. A same-file counterpart is corroborating dataset evidence, not independent primary-source confirmation.

## Reproducible checks

The scan used the published raw TSV, split into tab-separated fields, and selected:
- rows where field 1 (source word) equals literal `prefix`;
- all rows for each of the 19 anomaly target lemmas;
- counterpart candidates with the same target lemma, morpheme, and morpheme type, and a non-`prefix` source word.

The row numbers above are 1-based physical line numbers in the public TSV fetched for this audit. The public repository currently exposes the TSV on its `main` branch. Re-run the audit against the exact source snapshot SHA used by Boku before applying any changes to a derived dataset.

## Decision status and safety boundary

- No source record has been deleted, rewritten, or normalized.
- No placeholder source has been replaced in the research graph.
- No human approval or rejection has been created.
- No production family edge or learner-facing vocabulary has been changed.
- All affected Boku proposals remain pending and must retain the original raw TSV row alongside any candidate interpretation.
- `main` and production application files were not changed by this audit.
