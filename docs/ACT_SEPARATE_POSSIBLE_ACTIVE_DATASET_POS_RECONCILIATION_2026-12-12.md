# Act / separate / possible active-dataset POS reconciliation

**Date:** 2026-12-12  
**Scope:** All named seed lemmas for the `act`, `separate`, and `possible` families.  
**Method:** Exact case-sensitive lookup of every `expected_lemmas` spelling in `data/research/named_family_audit_seeds.json` against `vocabulary.json`, then POS lookup in `word-metadata.json`.  
**Status:** Read-only reconciliation. No lexical data, POS metadata, graph edges, family memberships, approvals, or production data were changed.

## Results

### Act

<text></text>

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| act | Present | noun, verb |
| action | Present | noun, verb |
| active | Present | adjective, noun |
| actively | Present | adverb |
| activity | Present | noun |
| actor | Present | noun |
| activate | Present | verb |
| activation | Present | noun |

<text></text>
**Coverage: 8/8 present.** All eight active records have POS metadata.

### Separate

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| separate | Present | adjective, noun, verb |
| separately | Present | adverb |
| separation | Present | noun |
| separable | Present | adjective |
| inseparable | Present | adjective |
| inseparably | Present | adverb |
| separability | Present | noun |
| inseparability | Present | noun |

**Coverage: 8/8 present.** All eight active records have POS metadata.

### Possible

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| possible | Present | adjective, noun |
| possibly | Present | adverb |
| possibility | Present | noun |
| impossible | Present | adjective, noun |
| impossibly | Absent | None |
| impossibility | Absent | None |
| possibleness | Absent | None |
| impossibleness | Absent | None |

**Coverage: 4/8 present.** The four absent spellings have no POS metadata entries in the checked snapshot.

## Combined summary

| Family | Expected lemmas | Present | Absent |
|---|---:|---:|---:|
| act | 8 | 8 | 0 |
| separate | 8 | 8 | 0 |
| possible | 8 | 4 | 4 |
| **Total** | **24** | **20** | **4** |

All 20 active records have POS metadata. None of the four absent forms has a metadata-only record.

## Interpretation

1. The `act` and `separate` seed sets are fully represented in active vocabulary, but their lexical/etymological notes still govern how their words should be related. Presence in the same family does not approve direct derivational edges.
2. The `possible` family has four active seed lemmas and four absent forms. *Impossibly*, *impossibility*, *possibleness*, and *impossibleness* remain research candidates, not active Boku dictionary entries.
3. Preserve all recorded POS distinctions, especially multi-POS entries such as *act*, *action*, *active*, *separate*, *possible*, and *impossible*.
4. The family-level human decisions remain pending. No imports, edge approvals, or production changes follow from this coverage check.
