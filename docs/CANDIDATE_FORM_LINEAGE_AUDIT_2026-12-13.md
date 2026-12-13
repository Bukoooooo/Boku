# Candidate-form lineage and overlap audit

**Snapshot:** 2026-12-13  
**Branch:** `research/dataset-integration-2026-12-12`  
**Inputs:** general normalization artifact from run [49042582108](https://github.com/Bukoooooo/Boku/actions/runs/49042582108), Etymology-DB preview from run [49042466253](https://github.com/Bukoooooo/Boku/actions/runs/49042466253).  
**Method:** exact set operations over SHA-256 hashes of normalized endpoint forms. No lexical forms are written to the report.

## Verified results

| General source/kind | Unique forms | Shared with Etymology-DB | General-only |
|---|---:|---:|---:|
| MorphyNet derivation | 85,977 | 82,102 | 3,875 |
| UniMorph derivation | 85,977 | 82,102 | 3,875 |
| Linguabase core family candidates | 71,493 | 21,393 | 50,100 |
| CatVar family candidates | 8,030 | 4,385 | 3,645 |
| UniMorph inflection | 11,220 | 745 | 10,475 |

The MorphyNet and UniMorph derivation endpoint-hash sets are **exactly identical**: 85,977 hashes in each, with a symmetric difference of zero. This independently confirms that the two derivation exports in this private snapshot are a reformat/near-copy at the endpoint-form coverage level. They must count as one lineage group for coverage and must not be treated as independent corroboration.

Pairwise overlap among general-source sets:

| Pair | Shared forms |
|---|---:|
| MorphyNet / UniMorph derivation | 85,977 |
| MorphyNet derivation / Linguabase family | 16,330 |
| UniMorph derivation / Linguabase family | 16,330 |
| Linguabase family / CatVar family | 6,378 |
| MorphyNet derivation / CatVar family | 5,145 |
| Linguabase family / UniMorph inflection | 8,828 |
| MorphyNet derivation / UniMorph inflection | 1,206 |
| CatVar family / UniMorph inflection | 1,447 |

## Interpretation

1. **Do not sum source counts.** The same endpoint form appears across multiple sources and relation classes. Unique set union is the correct form-coverage metric.
2. **Do not infer relation equivalence.** A shared endpoint form does not prove that two datasets assert the same base/derived pair, direction, sense, part of speech, or meaning.
3. **Collapse lineage, not evidence records.** Preserve both MorphyNet and UniMorph assertions with their own provenance, but count their common derivational lineage once when estimating independent support.
4. **Keep Etymology-DB distinct.** Its relation inventory includes borrowing, cognacy, compounds, historical etymology, and structural affix/root nodes. Its 82,102-form overlap with derivational sources is a form-level intersection only.
5. **Do not convert the 210,989 combined hash union into a promised vocabulary expansion.** The union includes multiword forms, historical forms, broad-family candidates, and unreviewed endpoints. Headword suitability, relation typing, POS, licensing, and audience review remain separate gates.

## Reproduction

Run:

```bash
python research/datasets/audit_candidate_form_overlap.py \
  --general path/to/general/candidate-form-hashes.json \
  --etymology path/to/etymology/candidate-form-hashes.json \
  --output candidate-form-lineage-audit.json
```

The script exports aggregate counts and hashes only. It deliberately does not export source forms or approve/import candidate words.

## Next gate

The next meaningful analysis is relation-pair reconciliation, not another endpoint-form count. It requires candidate assertion records or a purpose-built hash-only relation-pair artifact containing normalized subject/object hashes, relation type, direction, POS, source ID, and lineage group. The current preview artifacts do not contain those pair-level records, so no pair-equivalence or relation-level corroboration claim is made here.
