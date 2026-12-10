# P4 source-base case studies: ten concatenated-source anomalies

**Status:** source-data and morphology research only. No source lemma is corrected and no proposal is approved or rejected.  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Input:** run #887, artifact `16426052095`; MorphyNet source SHA-256 `5920edacc1888b14464fc5cd96beea0a721221d56d1dc0e49de22f4c7c537c50`.

## Purpose

These ten P4 proposals have suspicious concatenated-looking source strings with POS `unknown`. Independent lexical evidence supports a plausible target decomposition and candidate base in each case. That does **not** validate the malformed source lemma, restore its missing POS, or authorize replacing it with the candidate base. The raw MorphyNet row must remain unchanged pending an upstream-source audit.

## Case studies

| Exact recorded proposal | MorphyNet row | Independent evidence | Candidate-base interpretation |
|---|---:|---|---|
| `afferentbaroafferent#unknown → baroafferent#adjective` | 181953 | [Word.ws](https://word.ws/baroafferent) and [Wiktionary](https://en.wiktionary.org/wiki/baroafferent) define *baroafferent* as “carried by pressure” and analyse it as `baro-` + *afferent*. The [afferent entry](https://en.wiktionary.org/wiki/afferent) identifies *afferent* as an adjective and lists *baroafferent* among derived terms. | The candidate base *afferent* is independently supported. The exact recorded source `afferentbaroafferent` is not a valid substitute for that lemma and has unknown POS. Preserve it as a raw source-data anomaly. |
| `allelictransallelic#unknown → transallelic#adjective` | 171994 | [The Big Dictionary](https://bigdict.org/define/t/transallelic) and [Word.ws](https://word.ws/transallelic) define *transallelic* as “across alleles” and analyse it as `trans-` + *allelic*. [Wiktionary's *allelic* entry](https://en.wiktionary.org/wiki/allelic) gives the adjective sense “of or pertaining to alleles” and lists *transallelic* among derived terms. | The candidate base *allelic* is independently supported as an adjective. The recorded source `allelictransallelic` remains an unknown-POS source string, not a corrected source lemma. |
| `genotypeimmunogenotype#unknown → immunogenotype#noun` | 172143 | [WatkinsX](https://dictionary.watkinsx.com/word/immunogenotype) and [The Big Dictionary](https://bigdict.org/define/i/immunogenotype) define *immunogenotype* as the genotype directing an organism's immunophenotype and analyse it as `immuno-` + *genotype*. | The candidate base *genotype* is supported as the second constituent. The source row's literal string `genotypeimmunogenotype` is not a verified lexical item and must not be silently split or replaced. |
| `boratepolyborate#unknown → polyborate#noun` | 169712 | [Etymology Explorer](https://etymologyexplorer.com/word/English/polyborate) analyses *polyborate* from *poly-* + *borate*. Specialist chemistry literature describes polyborates as borate anions containing multiple linked boron-oxygen units; see the [review of complex borates](https://www.russchemrev.org/RCR4835pdf#page=2) and [the review of hydrated polyborate salts](https://pure.bangor.ac.uk/ws/portalfiles/portal/8375980/Coord_Chem_Rev_2016.pdf#page=2). | The candidate base *borate* is independently supported and the target is a technical chemical term. The raw source `boratepolyborate` is still an unknown-POS source anomaly, not an approved source node. |
| `criticismautocriticism#unknown → autocriticism#noun` | 158397 | [Wiktionary](https://en.wiktionary.org/wiki/autocriticism) and [WatkinsX](https://dictionary.watkinsx.com/word/autocriticism) analyse *autocriticism* as `auto-` + *criticism*, meaning self-criticism. | The candidate base *criticism* is independently supported. The source string `criticismautocriticism` is not an attested lemma in the checked overlay and its POS is unknown. Preserve the literal source row for upstream audit. |

## Five additional case studies

| Exact recorded proposal | MorphyNet row | Independent evidence | Candidate-base interpretation |
|---|---:|---|---|
| `eruptiveaneruptive#unknown → aneruptive#adjective` | 202479 | [Word.ws](https://word.ws/aneruptive) defines *aneruptive* as “not accompanied by eruptions” and analyses it as `an-` + *eruptive*. [Wiktionary](https://en.wiktionary.org/wiki/eruptive) lists *aneruptive* among derivatives of *eruptive*. | The candidate base *eruptive* is independently supported. The literal source `eruptiveaneruptive` remains an unknown-POS concatenated source string; preserve it unchanged. |
| `finalsuperfinal#unknown → superfinal#noun` | 125847 | [Wiktionary](https://en.wiktionary.org/wiki/superfinal) explicitly analyses *superfinal* as `super-` + *final*, a sports noun for a deciding match. | The candidate base *final* is independently supported. The exact source row `finalsuperfinal` is still malformed/unknown-POS and must not be replaced with *final* automatically. |
| `meanbemean#unknown → bemean#verb` | 65873 | [Wiktionary](https://en.wiktionary.org/wiki/bemean) gives two distinct formations: Middle English *bemenen* from `be-` + *mean* (“signify”), and a later `be-` + *mean* (“base, lowly”) formation. [Dictionary.com](https://www.dictionary.com/browse/bemean) confirms the latter “make mean; demean” sense. | The candidate base *mean* is plausible, but the target has two etymologies and the source POS is unknown. The precise source sense/POS cannot be reconstructed from the concatenated string alone. Preserve the raw source and both possible historical paths; do not auto-select one. |
| `metabolicphotometabolic#unknown → photometabolic#adjective` | 168150 | The [European Commission CORDIS project](https://cordis.europa.eu/project/id/786350/results) uses *photometabolic* in the title “Photometabolic Self-Replication” and describes light-driven protometabolism. The form is transparently built with scientific `photo-` + *metabolic*. | The candidate base *metabolic* is supported by the term's technical structure and usage. The literal source `metabolicphotometabolic` remains an unknown-POS source anomaly; no source lemma correction is authorized. |
| `regulatorymyoregulatory#unknown → myoregulatory#adjective` | 179279 | [The Big Dictionary](https://bigdict.org/define/m/myoregulation) defines *myoregulation* as regulation of muscle activity and lists *myoregulatory* as a related term. [Wiktionary's category of myo-prefixed terms](https://en.wiktionary.org/wiki/Category:English_terms_prefixed_with_myo-) includes *myoregulatory*. | The candidate base *regulatory* is a plausible constituent after scientific combining form `myo-`, but the dictionary evidence also permits a layered relation through *myoregulation*. The source string `regulatorymyoregulatory` remains an unknown-POS anomaly, not an attested lexical source. |

## Findings and guardrails

- All five target decompositions have independent lexical support for the proposed candidate base.
- All five raw source lemmas remain exact as stored in the pinned source file and retain POS `unknown`.
- The source strings must not be automatically split, corrected, normalized, or substituted with the candidate bases.
- These notes do not create directed family edges, approve relationships, or change the human decision ledger.
- Community-edited dictionary entries are useful leads; specialist terminology and the original MorphyNet release should be checked before any final decision.

## Remaining work

This is a ten-case subset of the 16 current P4 concatenated-source anomalies. Six still need individual source-base investigation. The other current P4 groups remain: 11 generic-prefix source placeholders and 2 proposals with known source lemmas but unresolved target POS/endpoint status. See [the run #887 P3/P4 reconciliation](P3_P4_RUN_887_RECONCILIATION.md) and [the historical P4 source-base reconstruction audit](P4_SOURCE_BASE_RECONSTRUCTION_REVIEW.md).

**Decision status:** all five proposals remain pending; approvals 0, rejections 0.
