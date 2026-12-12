# Full named-family and curated-family lexical coverage revalidation

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Inputs:** `data/research/named_family_audit_seeds.json`, `word-families.json`, `vocabulary.json`, `word-metadata.json`, and `data/research/word_family_lexical_coverage_audit.json`.  
**Status:** Read-only recomputation and consistency check. No data, metadata, memberships, edges, decisions, approvals, or production records were changed.

## Recomputed coverage

| Measure | Recomputed result |
|---|---:|
| Named seed groups | 31 |
| Named seed memberships | 332 |
| Unique named seed lemmas | 332 |
| Named seed lemmas in active vocabulary | 148 |
| Named seed lemmas absent from active vocabulary | 184 |
| Curated family groups | 40 |
| Unique curated words | 254 |
| Curated words in active vocabulary | 188 |
| Curated words absent from active vocabulary | 66 |
| Union of named and curated words | 483 |
| Union present in active vocabulary | 261 |
| Union absent from active vocabulary | 222 |
| Union words with metadata but no active vocabulary row | 5 |
| Union words present in active vocabulary but missing metadata | 0 |
| Active vocabulary rows | 10,865 |
| Metadata entries (excluding `_sources`) | 11,422 |
| Metadata-only entries across the full metadata file | 557 |
| Active vocabulary words missing any metadata record | 0 |
| Morphology records marked `verified` | 2 |

The 483-word union therefore contains 261 active dictionary entries and 222 absent spellings. All 261 active entries have POS metadata. Of the 222 absent spellings, five have metadata-only records and 217 have no metadata record.

## Per-family active-vocabulary coverage

| Named family | Expected lemmas | Present | Absent |
|---|---:|---:|---:|
| separate | 8 | 8 | 0 |
| necessary | 8 | 4 | 4 |
| beauty | 7 | 3 | 4 |
| act | 8 | 8 | 0 |
| produce | 9 | 8 | 1 |
| connect | 11 | 4 | 7 |
| create | 15 | 6 | 9 |
| different | 13 | 8 | 5 |
| educate | 13 | 4 | 9 |
| nation | 18 | 5 | 13 |
| happy | 6 | 4 | 2 |
| possible | 8 | 4 | 4 |
| value | 13 | 6 | 7 |
| employ | 10 | 5 | 5 |
| decide | 10 | 4 | 6 |
| move | 11 | 4 | 7 |
| form | 20 | 14 | 6 |
| use | 17 | 5 | 12 |
| care | 10 | 5 | 5 |
| help | 11 | 3 | 8 |
| govern | 9 | 4 | 5 |
| organize | 10 | 5 | 5 |
| communicate | 9 | 3 | 6 |
| develop | 10 | 4 | 6 |
| manage | 11 | 3 | 8 |
| play | 9 | 2 | 7 |
| work | 12 | 3 | 9 |
| run | 8 | 3 | 5 |
| read | 10 | 3 | 7 |
| write | 9 | 3 | 6 |
| learn | 9 | 3 | 6 |

## Metadata-only words in the 483-word union

These spellings have POS metadata but no matching active vocabulary row:

| Lemma | Metadata POS |
|---|---|
| differ | verb |
| rely | verb |
| wonderful | adjective |
| knowledge | noun |
| knowledgeable | adjective |

These must not be treated as active dictionary entries merely because metadata exists. Their inclusion and status require a separate decision.

## Audit consistency check

The recomputed 483-word union was compared word-by-word against `data/research/word_family_lexical_coverage_audit.json` for:

- named and curated family membership;
- active vocabulary presence;
- metadata presence;
- exact Boku POS labels.

**Result: 0 differences across all 483 words.** The audit's stored metrics also match the recomputed counts exactly. Its recorded source snapshot commit is `3bdbc99f132cfc13b960ae78ff6600254936c05b`; the present revalidation confirms that the relevant input data and audit output remain mutually consistent on this research branch.

## Interpretation and safeguards

1. The 184 missing named-seed forms and 66 missing curated forms are coverage gaps, not automatic import recommendations.
2. A metadata-only record is not an active dictionary row. The five metadata-only union members remain distinct from active words.
3. The 2 morphology objects marked `verified` do not mean that the remaining lexical family relationships are false; they mean the current metadata file has only two explicitly verified morphology objects.
4. Shared etymological roots, historical borrowing, semantic relation, inflection, participles, compounds, and direct English derivation must remain separate relation types.
5. All 31 named-family human decisions remain pending. No candidate word, POS assignment, family membership, or graph edge is approved by this audit.
