# Linguabase word-family source assessment

## Decision

**Admit Linguabase as a high-priority, review-only family-membership candidate source. Do not import its relatives as directed derivational edges or approved learner-facing families.**

Linguabase provides a much broader English family-membership layer than the current MorphyNet-backed directed graph. Its word_families table contains morphological and etymological relatives, but does not distinguish relation type, direction, or part of speech. It is therefore useful for candidate coverage and cross-source comparison, not as a replacement for the evidence-preserving directed edge graph.

## Source identity and license

- Dataset: https://huggingface.co/datasets/linguabase/linguabase
- Maintainer: IDEA.org
- Version: v1.1, November 2026
- Pinned dataset revision for reproducible acquisition: 5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e
- License: CC0 1.0 Universal, as declared by the dataset.
- Table documentation: https://huggingface.co/datasets/linguabase/linguabase/blob/main/word_families/README.md
- Dataset card: https://huggingface.co/datasets/linguabase/linguabase

## Relevant table

The word_families table has two columns:

- word: headword, joined to Linguabase's vocabulary table.
- relatives: a list of morphological and etymological kin. In TSV files it is pipe-delimited; in Parquet it is a list of strings.

The source describes these relatives as inflections, derivations, and etymological kin. These categories are combined in one list. No POS labels, directed source-target relation, affix label, or individual derivational path is supplied.

Published v1.1 row counts:

| Tier | Rows | Published compressed TSV size | Intended use |
|---|---:|---:|---|
| core | 357,949 | 8 MB | First-pass candidate coverage |
| full | 1,448,456 | 34 MB | Supplemental long-tail coverage |

The core tier is not simply a subset of full. It comes from an additionally cleaned source with string-similarity filtering. The dataset reports that an etymology audit removed 288,054 false-cognate pairs. The full tier remains a broader merged candidate set and can contain look-alikes that the audit did not catch.

The relatives list is not pruned to the selected tier. A core headword may therefore list relatives outside the 400K core vocabulary. Any future import must join relatives against the matching vocabulary table and retain the original raw list separately.

## Required treatment in Boku

1. Preserve each source row as a family-membership record, with source revision, tier, row number, headword, and original relatives list.
2. Represent each relationship as **undirected, relation-type-unspecified candidate membership**. Do not guess which word is the root or which word derives from another.
3. Keep inflectional, derivational, and etymological relationships distinct in Boku's own reviewed data. Linguabase does not distinguish them in this table.
4. Do not use string similarity to manufacture missing links.
5. Cross-check candidate pairs against MorphyNet, CatVar, WordNet/POS evidence, and named-family etymology evidence where available.
6. Keep unsupported, contradictory, ambiguous-POS, multi-word, capitalization-variant, and low-familiarity records in separate review queues.
7. Do not approve any family or edge automatically. The existing family decision ledger remains the only route to learner-facing trees.

## Planned acquisition

Download only the files needed for the first audit, pinned to the revision above:

- word_families/word_families.core.tsv.gz
- word_families/word_families.full.tsv.gz
- vocabulary/vocabulary.full.tsv.gz

The full vocabulary table supplies the source's is_mwe flag and word-tier information. Record SHA-256 hashes for every downloaded file. Keep raw source files separate from normalized Boku candidate data.

The first audit should measure:

- unique headwords and unique relative strings;
- total headword-relative memberships and duplicate pair counts;
- single-word versus multi-word members;
- capitalization variants and punctuation/affix-only entries;
- overlap with Boku's existing vocabulary and 138,401-node candidate graph;
- overlap with MorphyNet directed edges;
- pairs found only in Linguabase;
- pairs that conflict with known POS, inflection, or etymological evidence.

No source rows should be silently discarded. Filtering should create review classifications and separate exports while retaining the raw records.

## Other source leads

- **CatVar 2.1:** 63,146 clusters and 109,807 words; groups uninflected lexemes and POS variants. The source declares Open Software License 1.1. Keep its records and license separate from CC0 data and complete a license review before any redistribution.
- **UniMorph English:** 115,523 forms across 22,765 paradigms in the currently listed English resource. It is primarily an inflectional resource, so use it for a separate inflection layer, not to infer derivational family membership.
- **BAWF:** potentially useful broader family and root coverage, but the public project page's general Creative Commons wording does not identify a precise license version for the downloadable data. Do not ingest until the exact data license is verified.

## Current status

- Source assessment: complete.
- Raw Linguabase data: not yet downloaded or imported.
- Boku candidate edges/families approved from this source: zero.
- Production application and main: unchanged.
