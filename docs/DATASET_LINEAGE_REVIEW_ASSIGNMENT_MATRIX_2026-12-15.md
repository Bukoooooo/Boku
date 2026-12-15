# Boku lineage and notice-condition review assignment matrix

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Status: **unreviewed intake only**. No item below is cleared, approved or accepted.

## How to use this matrix

- The **12 upstream dependency requirements** need exact source identification, version, partition, provenance evidence and a scoped lineage disposition.
- The **19 review conditions** are licence, attribution, lineage-independence or scope cautions. They are not separate upstream datasets. Review them against the source notice and the intended distribution model.
- If one requirement describes multiple upstream sources, create separate resolved attestations for each exact source scope while retaining the same requirement ID.
- If the exact source/version cannot be proven, keep the item unresolved. Do not infer lineage from similar names or related papers.
- Use pseudonymous reviewer references. Keep row locators, source-record hashes and private evidence references in private review storage.
- A review outcome does not itself clear rights. Rights clearance, linguistic review, audience review and product-owner approval remain separate.

## Inventory summary

- Sources: **8**
- Upstream dependency requirements: **12**
- Licence/attribution/lineage/scope review conditions: **19**
- Completed human dispositions: **0**

## catvar

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:catvar:001` | source_license_register | The CatVar README identifies embedded material from WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon, and LDOCE. Their source-specific rights and compatibility with OSL 1.1 are not resolved by CatVar's top-level licence notice. | Requires lineage review |

### Licence, attribution and scope review conditions

| ID | Type | Condition to review | Status |
|---|---|---|---|
| `cond:catvar:001` | attribution_or_license_obligation | The CatVar README identifies embedded material from WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon, and LDOCE. Their source-specific rights and compatibility with OSL 1.1 are not resolved by CatVar's top-level licence notice. | Requires rights/editorial review |
| `cond:catvar:002` | rights_or_scope_hold | CatVar includes WordNet 1.6-derived components, so overlap with Open English WordNet has shared WordNet lineage and is not independent validation. | Requires rights/editorial review |
| `cond:catvar:003` | rights_or_scope_hold | The supplementary catvar2.prep.signed resource is an LCS-only verb-preposition database. The original CatVar paper explicitly keeps it separate because verb-preposition clusters are not typically morphological relations; do not import it as word-family or prefix/suffix evidence. | Requires rights/editorial review |

## etymology_db

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:etymology_db:001` | source_manifest | Wiktionary | Requires lineage review |

## fixie

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:fixie:001` | source_manifest | MorphyNet English | Requires lineage review |
| `req:fixie:002` | source_manifest | Wiktionary | Requires lineage review |

### Licence, attribution and scope review conditions

| ID | Type | Condition to review | Status |
|---|---|---|---|
| `cond:fixie:001` | attribution_or_license_obligation | Credit Fixie Tools and MorphyNet. | Requires rights/editorial review |
| `cond:fixie:002` | lineage_independence_caution | Do not treat as independent evidence from MorphyNet or Wiktionary-derived derivation sources. | Requires rights/editorial review |
| `cond:fixie:003` | attribution_or_license_obligation | The published dataset excludes MorphoLex-EN-only analyses because MorphoLex is under a non-commercial licence. | Requires rights/editorial review |

## linguabase

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:linguabase:001` | source_manifest | WordNet, Roget's Thesaurus, NASA Thesaurus, and Library of Congress classifications are identified in the v1.1 README as historical inputs. | Requires lineage review |
| `req:linguabase:002` | source_manifest | The publisher does not map those inputs to individual tables or rows; third-party rights and row-level provenance for word_families and other relation-bearing tables remain unresolved. | Requires lineage review |

### Licence, attribution and scope review conditions

| ID | Type | Condition to review | Status |
|---|---|---|---|
| `cond:linguabase:001` | provenance_or_scope_caution | The upstream README identifies WordNet, Roget's Thesaurus, NASA Thesaurus, and Library of Congress classifications as historical inputs, but does not provide table-level or row-level source mapping. Keep family/semantic relation exports blocked until those inputs and rights are traced. | Requires rights/editorial review |

## morphoseg

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:morphoseg:001` | source_manifest | Wiktionary | Requires lineage review |
| `req:morphoseg:002` | source_license_register | Separate source asset morph_candidates.json is not cleared by the processed dataset's CC BY-SA 3.0 notice or the source-assets repository's MIT metadata. The public source-assets manifest has no per-file rights fields; the exact candidate generator, original inputs, and relation to the v7 build are unproven. Keep this asset excluded from Boku derivations/imports until source-level rights and provenance are documented. | Requires lineage review |

### Licence, attribution and scope review conditions

| ID | Type | Condition to review | Status |
|---|---|---|---|
| `cond:morphoseg:001` | attribution_or_license_obligation | Credit the original Zenodo release and processed browndw/morphoseg-en repository. | Requires rights/editorial review |
| `cond:morphoseg:002` | rights_or_scope_hold | The processed dataset is derived from Wiktionary entries; some records retain historical or etymological segmentation and surface forms lose sense context. | Requires rights/editorial review |
| `cond:morphoseg:003` | rights_or_scope_hold | MorphoSeg and MorphyNet share Wiktionary-derived lineage; treat them as related provenance, not independent validation. | Requires rights/editorial review |
| `cond:morphoseg:004` | rights_or_scope_hold | Separate source asset morph_candidates.json is not cleared by the processed dataset's CC BY-SA 3.0 notice or the source-assets repository's MIT metadata. The public source-assets manifest has no per-file rights fields; the exact candidate generator, original inputs, and relation to the v7 build are unproven. Keep this asset excluded from Boku derivations/imports until source-level rights and provenance are documented. | Requires rights/editorial review |

## morphynet

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:morphynet:001` | source_manifest | Wiktionary | Requires lineage review |
| `req:morphynet:002` | source_manifest | CogNet v2.0 (strong historical candidate for MorphyNet derivation enrichment; exact build-input release not proven) | Requires lineage review |

### Licence, attribution and scope review conditions

| ID | Type | Condition to review | Status |
|---|---|---|---|
| `cond:morphynet:001` | attribution_or_license_obligation | Credit MorphyNet and the cited paper; credit underlying Wiktionary as required. | Requires rights/editorial review |
| `cond:morphynet:002` | attribution_or_license_obligation | Share adapted MorphyNet material under CC BY-SA 3.0 where that is the applicable source licence. | Requires rights/editorial review |
| `cond:morphynet:003` | attribution_or_license_obligation | MorphyNet derivation enrichment uses CogNet cognate pairs. CogNet v2.0 declares CC BY-NC-SA 4.0; this creates a potential non-commercial restriction on enriched derivation rows. | Requires rights/editorial review |
| `cond:morphynet:004` | provenance_or_scope_caution | The exact CogNet release used by the MorphyNet build is not proven; the pinned v2.0 archive is a strong historical candidate, not a definitive build input. | Requires rights/editorial review |
| `cond:morphynet:005` | attribution_or_license_obligation | The English derivation file has no documented per-row enrichment/source marker. Do not include it in Boku until the licensing scope and the app's non-commercial status are clarified; commercial use is not cleared. | Requires rights/editorial review |
| `cond:morphynet:006` | rights_or_scope_hold | The MorphyNet inflection file uses a separate inflection-enrichment method; the CogNet dependency described in the paper concerns derivation enrichment. | Requires rights/editorial review |
| `cond:morphynet:007` | attribution_or_license_obligation | MorphyNet's derivation enrichment uses CogNet cognate evidence; CogNet is separately licensed CC BY-NC-SA 4.0. The exact historical CogNet release is not proven, but v2.0 is a strong historical candidate. Do not assume MorphyNet's top-level CC BY-SA 3.0 notice clears the CogNet-enriched component. | Requires rights/editorial review |
| `cond:morphynet:008` | provenance_or_scope_caution | The paper's 3% English enrichment effect is a paper-era aggregate increase, not the share of current English derivation rows known to depend on CogNet. The pinned snapshot has no row-level enrichment marker; do not estimate or label affected rows by multiplying current row counts by 3%. | Requires rights/editorial review |

## open_english_wordnet

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:open_english_wordnet:001` | source_manifest | Princeton WordNet | Requires lineage review |

## unimorph

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:unimorph:001` | source_manifest | MorphyNet English derivation export for derivation_reformat; UniMorph English inflection and segmentation sources for their respective features | Requires lineage review |

## Decision boundary

This matrix is a reviewer worklist generated from the pinned source manifest and source licence register. It is not a legal opinion, a source approval, a linguistic decision, an audience decision, an owner allowlist or production authorization. The automation blocks downstream candidate packaging when any declared upstream requirement is missing or unresolved. The 19 review conditions remain visible in source notices and must be addressed before a public notice can be considered reviewed.

