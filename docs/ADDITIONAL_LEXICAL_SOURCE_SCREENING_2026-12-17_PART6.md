# Additional morphology-source screening, part 6 (2026-12-17)

## Morphoneme / umLabeller / CityLex: large segmentation benchmark, blocked as a bulk import

**Front-end repository:** https://github.com/connoryang331/morphoneme  
**Pinned source file inspected:** `data/morphoneme.tsv`, blob `9a5f87c553fe0a13c68edd8bb64df854fcce91df`  
**File rows:** 611,050 data rows (611,049 distinct surface strings)  
**Declared package/code licence:** MIT; this applies to the front-end code, not automatically to embedded third-party datasets.

The repository says the combined TSV contains four main columns for word, umLabeller segmentation, CityLex segmentation, frequency and pronunciation. A direct inspection of the pinned file confirms 611,050 rows and 611,049 unique strings. The CityLex segmentation column is populated on 68,646 rows; the umLabeller column is populated on 605,470 rows. The file includes frequency and pronunciation fields, but no POS or definitions.

### Direct structural audit of the 611,050-row TSV

- 591,317 rows have a surface string consisting only of ASCII letters.
- 3,010 surface strings contain non-ASCII characters.
- 510 contain digits.
- 1,090 contain punctuation outside letters/marks/whitespace/apostrophe/hyphen.
- 3,280 contain whitespace (multiword strings).
- 205,249 have frequency recorded as zero.
- These categories overlap and must not be summed.
- Examples near the start include markup-like strings (`&amp;lit`), wildcard forms (`*band`), path-like tokens (`/dev/null`), numeric strings and affix-like fragments (`@ed`). Thus the row count is not a count of clean English lemmas or WordCards.

### Source and rights analysis

The front-end README identifies two separate upstream sources:

1. **umLabeller / UniMorph.** The `unimorph/umLabeller` README describes a tokenizer subword-compositionality classifier with labels `vocab`, `alien`, `morph`, and `n/a`; it is not itself a word-family lexicon. Its README points to CC BY-SA 3.0. The English UniMorph repository declares Wikipedia as source and CC BY-SA 3.0. UniMorph's English data has inflection paradigms, while `eng.derivations.tsv` is a separate derivational resource. Do not conflate tokenizer segmentation, inflection paradigms and derivational family edges.
2. **CityLex.** CityLex is explicitly multi-source. Its documentation says it combines up to seven sources with varying rights, including UniMorph/UDLexicons, English Lexicon Project morphological segmentations, and optional CELEX material. The ELP segmentation source is CC BY-NC 4.0, while CELEX requires a separate user agreement. CityLex deliberately does not distribute a universal prebuilt database because users must select sources according to their own rights. The `morphoneme.tsv` README does not document which CityLex switches or upstream sources were selected to produce its bundled 68,646 populated CityLex segmentations. Therefore the CityLex column's rights lineage is unresolved and it must be excluded from redistribution until the exact build configuration and source selection are recovered.

The Morphoneme MIT licence is not a licence grant for these upstream data columns. The package README itself says source data are used as-is and that their own licence terms apply. Its parsing script also reduces the umLabeller segmentation to a longest-token root plus preceding/following prefixes/suffixes. That heuristic is not a linguistically validated segmentation and can misclassify multiple roots, compounds and affix-like fragments. Its generated `lemma` field is not a safe morphological lemma authority.

### Recommended Boku use

- Do not ingest the 611,050-row combined file or count its rows as new vocabulary.
- If pursuing it, separate the UniMorph/umLabeller component from CityLex and obtain exact upstream revision, data file, licence and hash for each.
- Use UniMorph inflectional forms as inflection evidence only; use its explicit derivation file as candidate edges requiring POS/sense validation.
- Treat umLabeller tokenizer labels as a tokenizer-compositionality benchmark, not direct morphology truth.
- Exclude CityLex-derived segmentation unless its exact source selection proves all included material is redistributable for Boku's intended use; specifically avoid ELP CC BY-NC and CELEX restricted partitions.
- Do not use the Morphoneme parser's longest-segment heuristic as Boku's segmentation algorithm.

**Assessment:** `combined_dataset_blocked_pending_source_partition_and_rights`; UniMorph subresources may be separately screened; CityLex segmentations excluded pending source manifest. No Boku records imported. No changes to `main` or the live site.

## Sources
- Morphoneme README and code: https://github.com/connoryang331/morphoneme
- UniMorph umLabeller README: https://github.com/unimorph/umLabeller
- UniMorph English repository: https://github.com/unimorph/eng
- UniMorph language/source overview: https://unimorph.github.io/
- CityLex source and licence-selection documentation: https://www.wellformedness.com/citylex/
- CityLex package description: https://pypi.org/project/citylex/
