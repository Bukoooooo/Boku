# P4 source-base case studies: five concatenated-source anomalies

**Status:** source-data and morphology research only. No source lemma is corrected and no proposal is approved or rejected.  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Input:** run #887, artifact `16426052095`; MorphyNet source SHA-256 `5920edacc1888b14464fc5cd96beea0a721221d56d1dc0e49de22f4c7c537c50`.

## Purpose

These five P4 proposals have suspicious concatenated-looking source strings with POS `unknown`. Independent lexical evidence supports a plausible target decomposition and candidate base in each case. That does **not** validate the malformed source lemma, restore its missing POS, or authorize replacing it with the candidate base. The raw MorphyNet row must remain unchanged pending an upstream-source audit.

## Case studies

| Exact recorded proposal | MorphyNet row | Independent evidence | Candidate-base interpretation |
|---|---:|---|---|
| `afferentbaroafferent#unknown → baroafferent#adjective` | 181953 | [Word.ws](https://word.ws/baroafferent) and [Wiktionary](https://en.wiktionary.org/wiki/baroafferent) define *baroafferent* as “carried by pressure” and analyse it as `baro-` + *afferent*. The [afferent entry](https://en.wiktionary.org/wiki/afferent) identifies *afferent* as an adjective and lists *baroafferent* among derived terms. | The candidate base *afferent* is independently supported. The exact recorded source `afferentbaroafferent` is not a valid substitute for that lemma and has unknown POS. Preserve it as a raw source-data anomaly. |
| `allelictransallelic#unknown → transallelic#adjective` | 171994 | [The Big Dictionary](https://bigdict.org/define/t/transallelic) and [Word.ws](https://word.ws/transallelic) define *transallelic* as “across alleles” and analyse it as `trans-` + *allelic*. [Wiktionary's *allelic* entry](https://en.wiktionary.org/wiki/allelic) gives the adjective sense “of or pertaining to alleles” and lists *transallelic* among derived terms. | The candidate base *allelic* is independently supported as an adjective. The recorded source `allelictransallelic` remains an unknown-POS source string, not a corrected source lemma. |
| `genotypeimmunogenotype#unknown → immunogenotype#noun` | 172143 | [WatkinsX](https://dictionary.watkinsx.com/word/immunogenotype) and [The Big Dictionary](https://bigdict.org/define/i/immunogenotype) define *immunogenotype* as the genotype directing an organism's immunophenotype and analyse it as `immuno-` + *genotype*. | The candidate base *genotype* is supported as the second constituent. The source row's literal string `genotypeimmunogenotype` is not a verified lexical item and must not be silently split or replaced. |
| `boratepolyborate#unknown → polyborate#noun` | 169712 | [Etymology Explorer](https://etymologyexplorer.com/word/English/polyborate) analyses *polyborate* from *poly-* + *borate*. Specialist chemistry literature describes polyborates as borate anions containing multiple linked boron-oxygen units; see the [review of complex borates](https://www.russchemrev.org/RCR4835pdf#page=2) and [the review of hydrated polyborate salts](https://pure.bangor.ac.uk/ws/portalfiles/portal/8375980/Coord_Chem_Rev_2016.pdf#page=2). | The candidate base *borate* is independently supported and the target is a technical chemical term. The raw source `boratepolyborate` is still an unknown-POS source anomaly, not an approved source node. |
| `criticismautocriticism#unknown → autocriticism#noun` | 158397 | [Wiktionary](https://en.wiktionary.org/wiki/autocriticism) and [WatkinsX](https://dictionary.watkinsx.com/word/autocriticism) analyse *autocriticism* as `auto-` + *criticism*, meaning self-criticism. | The candidate base *criticism* is independently supported. The source string `criticismautocriticism` is not an attested lemma in the checked overlay and its POS is unknown. Preserve the literal source row for upstream audit. |

## Findings and guardrails

- All five target decompositions have independent lexical support for the proposed candidate base.
- All five raw source lemmas remain exact as stored in the pinned source file and retain POS `unknown`.
- The source strings must not be automatically split, corrected, normalized, or substituted with the candidate bases.
- These notes do not create directed family edges, approve relationships, or change the human decision ledger.
- Community-edited dictionary entries are useful leads; specialist terminology and the original MorphyNet release should be checked before any final decision.

## Remaining work

This is a five-case subset of the 16 current P4 concatenated-source anomalies. Eleven still need individual source-base investigation. The other current P4 groups remain: 11 generic-prefix source placeholders and 2 proposals with known source lemmas but unresolved target POS/endpoint status. See [the run #887 P3/P4 reconciliation](P3_P4_RUN_887_RECONCILIATION.md) and [the historical P4 source-base reconstruction audit](P4_SOURCE_BASE_RECONSTRUCTION_REVIEW.md).

**Decision status:** all five proposals remain pending; approvals 0, rejections 0.
