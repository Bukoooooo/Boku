# Boku lineage and notice-condition review assignment matrix

Date: 2026-12-15  
Branch: `research/dataset-integration-2026-12-12`  
Status: **unreviewed intake only**. No item below is cleared, approved or accepted.

## How to use this matrix

- The **12 upstream dependency requirements** need exact source identification, version, partition, provenance evidence and a scoped lineage disposition.
- The **43 review conditions** preserve every condition in the pinned source licence register. They cover licence obligations, attribution, lineage independence, source scope, version, and other rights/editorial cautions. They are not separate upstream datasets.
- If one requirement describes multiple upstream sources, create separate resolved attestations for each exact source scope while retaining the same requirement ID.
- If the exact source/version cannot be proven, keep the item unresolved. Do not infer lineage from similar names or related papers.
- Use pseudonymous reviewer references. Keep row locators, source-record hashes and private evidence references in private review storage.
- A review outcome does not itself clear rights. Rights clearance, linguistic review, audience review and product-owner approval remain separate.

## Inventory summary

- Sources: **8**
- Upstream dependency requirements: **12**
- Source-register review conditions: **43**
- Completed human dispositions: **0**

## catvar

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:catvar:001` | source_license_register | The CatVar README identifies embedded material from WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon, and LDOCE. Their source-specific rights and compatibility with OSL 1.1 are not resolved by CatVar's top-level licence notice. | Requires lineage review |

### Licence, attribution and scope review conditions

| ID | Type | Condition to review | Status |
|---|---|---|---|
| `cond:catvar:001` | attribution_or_license_obligation | Preserve notices and attribution. | Requires rights/editorial review |
| `cond:catvar:002` | attribution_or_license_obligation | OSL 1.1 section 1(c) requires distributed copies and derivative works to remain under OSL 1.1. | Requires rights/editorial review |
| `cond:catvar:003` | attribution_or_license_obligation | OSL 1.1 section 5 treats external network deployment of a derivative work as distribution, which may be relevant to a deployed Boku application; obtain qualified legal review before any such use. | Requires rights/editorial review |
| `cond:catvar:004` | attribution_or_license_obligation | The CatVar README identifies embedded material from WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LCS Verb Lexicon, and LDOCE. Their source-specific rights and compatibility with OSL 1.1 are not resolved by CatVar's top-level licence notice. | Requires rights/editorial review |
| `cond:catvar:005` | lineage_independence_caution | CatVar includes WordNet 1.6-derived components, so overlap with Open English WordNet has shared WordNet lineage and is not independent validation. | Requires rights/editorial review |
| `cond:catvar:006` | rights_or_scope_hold | Keep CatVar excluded from Boku imports and public deployment until both the OSL external-deployment issue and embedded-source rights are resolved. | Requires rights/editorial review |
| `cond:catvar:007` | attribution_or_license_obligation | CatVar 2.1's main database carries source signatures; preserve them as lineage metadata, not as proof of a licence grant or exclusive source attribution. | Requires rights/editorial review |
| `cond:catvar:008` | rights_or_scope_hold | The supplementary catvar2.prep.signed resource is an LCS-only verb-preposition database. The original CatVar paper explicitly keeps it separate because verb-preposition clusters are not typically morphological relations; do not import it as word-family or prefix/suffix evidence. | Requires rights/editorial review |
| `cond:catvar:009` | rights_or_scope_hold | Keep main CatVar and the prep-verb supplement as separate source partitions. Do not conflate their cluster, pair, row or unique-word counts. | Requires rights/editorial review |

## etymology_db

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:etymology_db:001` | source_manifest | Wiktionary | Requires lineage review |

### Licence, attribution and scope review conditions

| ID | Type | Condition to review | Status |
|---|---|---|---|
| `cond:etymology_db:001` | attribution_or_license_obligation | Data requires share-alike compliance and attribution. | Requires rights/editorial review |
| `cond:etymology_db:002` | attribution_or_license_obligation | Code license does not replace the data license. | Requires rights/editorial review |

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
| `cond:fixie:002` | attribution_or_license_obligation | Share adapted versions under CC BY-SA 3.0. | Requires rights/editorial review |
| `cond:fixie:003` | lineage_independence_caution | Do not treat as independent evidence from MorphyNet or Wiktionary-derived derivation sources. | Requires rights/editorial review |
| `cond:fixie:004` | attribution_or_license_obligation | The published dataset excludes MorphoLex-EN-only analyses because MorphoLex is under a non-commercial licence. | Requires rights/editorial review |
| `cond:fixie:005` | rights_or_scope_hold | The structure field labels prefix, root and suffix; the root labels are English base forms, not a complete Latin/Greek etymological root dictionary. | Requires rights/editorial review |

## linguabase

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:linguabase:001` | source_manifest | WordNet, Roget's Thesaurus, NASA Thesaurus, and Library of Congress classifications are identified in the v1.1 README as historical inputs. | Requires lineage review |
| `req:linguabase:002` | source_manifest | The publisher does not map those inputs to individual tables or rows; third-party rights and row-level provenance for word_families and other relation-bearing tables remain unresolved. | Requires lineage review |

### Licence, attribution and scope review conditions

| ID | Type | Condition to review | Status |
|---|---|---|---|
| `cond:linguabase:001` | attribution_or_license_obligation | CC0 1.0 is the publisher's declared licence; preserve dataset attribution and source notes. | Requires rights/editorial review |
| `cond:linguabase:002` | rights_or_scope_hold | The publisher warns that the dataset is not ground truth and contains noisy, low-familiarity, sensitive, and multi-word material. | Requires rights/editorial review |
| `cond:linguabase:003` | provenance_or_scope_caution | The private mirror is not byte-identical to either the pinned v1.0 or v1.1 release; do not label it as either release or assume file-level provenance until the modified files are explained. | Requires rights/editorial review |
| `cond:linguabase:004` | rights_or_scope_hold | The publisher withholds copyrighted literary usage quotes and third-party dictionary entries; preserve those exclusions. | Requires rights/editorial review |
| `cond:linguabase:005` | rights_or_scope_hold | Do not import unreviewed family, sense, or semantic relation edges directly into Boku. | Requires rights/editorial review |
| `cond:linguabase:006` | rights_or_scope_hold | The upstream CC0 1.0 text, section 4(c), expressly disclaims responsibility for clearing rights held by other persons. Treat CC0 as applying to rights the affirmer owns; do not assume it clears third-party source material named in the README. | Requires rights/editorial review |
| `cond:linguabase:007` | provenance_or_scope_caution | The upstream README identifies WordNet, Roget's Thesaurus, NASA Thesaurus, and Library of Congress classifications as historical inputs, but does not provide table-level or row-level source mapping. Keep family/semantic relation exports blocked until those inputs and rights are traced. | Requires rights/editorial review |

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
| `cond:morphoseg:002` | attribution_or_license_obligation | Share adapted versions under CC BY-SA 3.0. | Requires rights/editorial review |
| `cond:morphoseg:003` | rights_or_scope_hold | The processed dataset is derived from Wiktionary entries; some records retain historical or etymological segmentation and surface forms lose sense context. | Requires rights/editorial review |
| `cond:morphoseg:004` | lineage_independence_caution | MorphoSeg and MorphyNet share Wiktionary-derived lineage; treat them as related provenance, not independent validation. | Requires rights/editorial review |
| `cond:morphoseg:005` | rights_or_scope_hold | Keep the historical val-00000-of-00001.parquet file separate from current train/validation/test splits; its upstream identity is separately verified and it is not a configured split. | Requires rights/editorial review |
| `cond:morphoseg:006` | attribution_or_license_obligation | Separate source asset morph_candidates.json is not cleared by the processed dataset's CC BY-SA 3.0 notice or the source-assets repository's MIT metadata. The public source-assets manifest has no per-file rights fields; the exact candidate generator, original inputs, and relation to the v7 build are unproven. Keep this asset excluded from Boku derivations/imports until source-level rights and provenance are documented. | Requires rights/editorial review |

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

### Licence, attribution and scope review conditions

| ID | Type | Condition to review | Status |
|---|---|---|---|
| `cond:open_english_wordnet:001` | rights_or_scope_hold | Attribute both Princeton WordNet and the Open English WordNet team. | Requires rights/editorial review |
| `cond:open_english_wordnet:002` | attribution_or_license_obligation | Preserve the applicable underlying WordNet license notice and the exact OEWN 2025-edition notice for the pinned snapshot. | Requires rights/editorial review |
| `cond:open_english_wordnet:003` | provenance_or_scope_caution | Do not describe the pinned private mirror as OEWN 2026; a 2026 upgrade requires a separate schema, graph-impact, and notice migration review. | Requires rights/editorial review |
| `cond:open_english_wordnet:004` | rights_or_scope_hold | Keep source-derived content research-only until qualified review confirms redistribution treatment. | Requires rights/editorial review |

## unimorph

### Upstream dependency requirements

| ID | Declared by | Dependency description | Status |
|---|---|---|---|
| `req:unimorph:001` | source_manifest | MorphyNet English derivation export for derivation_reformat; UniMorph English inflection and segmentation sources for their respective features | Requires lineage review |

### Licence, attribution and scope review conditions

| ID | Type | Condition to review | Status |
|---|---|---|---|
| `cond:unimorph:001` | attribution_or_license_obligation | Preserve attribution and share-alike obligations. | Requires rights/editorial review |
| `cond:unimorph:002` | provenance_or_scope_caution | Verify provenance of the derivations export separately from the standard inflection file. | Requires rights/editorial review |

## Decision boundary

This matrix is a reviewer worklist generated from the pinned source manifest and source licence register. It is not a legal opinion, a source approval, a linguistic decision, an audience decision, an owner allowlist or production authorization. The automation blocks downstream candidate packaging when any declared upstream requirement is missing or unresolved. All 43 source-register review conditions are carried into source notices and must be addressed before a public notice can be considered reviewed.

The inventory reflects declarations in the pinned registers only. It cannot discover upstream sources that the publishers failed to disclose. Reviewers must investigate the cited papers, repositories, release files and licence notices for additional upstream inputs or obligations.

