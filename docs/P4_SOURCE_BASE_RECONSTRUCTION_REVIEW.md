# P4 source-base reconstruction: historical audit and run #887 reconciliation

**Date:** 2026-12-10; reconciled 2026-12-11  
**Historical input:** run #871, 40 P4 proposals.  
**Current input:** run #887, artifact `16426052095`, workflow run `48585987610`.  
**Status:** Diagnostic and external-evidence review only. No source row or human decision is modified.

> **Current run #887 reconciliation:** The former 40-case P4 tier is now partitioned across current P2 and P4. Current run #887 contains 29 P4 proposals: 16 unknown-POS source-lemma/target concatenation patterns, 11 generic-prefix source placeholders, and 2 other source rows with unresolved target POS/endpoint status (`twain → between` and `twain → atween`). Eleven cases from the older P4 audit now fall in P2 because one endpoint is attested at the exact annotated POS: 3 concatenation-pattern rows (`electronantielectron → antielectron`, `showforeshow → foreshow`, `stayforestay → forestay`), 5 generic-prefix placeholders (`amain`, `dioxin`, `outstrip`, `revamp`, `unisex`), and 3 other source rows (`even → anent`, `till → until`, `two → betwixen`). Thus the old 40-case inventory is still useful source-base evidence, but it must not be treated as the current P4 tier. The current P3/P4 partition is P3 14 + P4 29 = 43; see [the run #887 reconciliation](P3_P4_RUN_887_RECONCILIATION.md).

The source-base reconstruction audit still contains 35 anomaly candidates in total: 19 concatenation-pattern records with raw source/target POS codes `U/U`, and 16 generic-prefix placeholder rows whose literal source lemma is `prefix` with POS `N`. Thirty of the 35 candidate remainders are OEWN-attested, but this is lexical-existence evidence only, not proof of the original relationship. The 19 concatenation-pattern rows retain their exact raw source strings and `U/U` annotations; 3 of these now fall in P2 and 16 remain in P4. The source audit in run #887 reports 150 exact six-field row matches, 4 normalized matches, 18 POS-enrichment reviews, 16 generic-placeholder source rows, zero field mismatches, and zero unverified proposals.

## Source provenance

The audit uses the pinned MorphyNet source file at commit 378144f64df58c78db5245af19d16a511ccecf3a. The verified TSV SHA-256 is:

5920edacc1888b14464fc5cd96beea0a721221d56d1dc0e49de22f4c7c537c50

The unusual source lemmas and generic token prefix occur in the raw pinned source rows. They are not strings introduced by the Boku report renderer.

## P4 coverage

The 40 P4 proposals separate into three source-row groups:

- **19** possible source-lemma/target concatenation patterns. Eighteen are POS-enrichment review rows and one is an exact source-row match (roundaround → around). Both MorphyNet POS codes are U in all 19.
- **16** rows whose literal source lemma is the generic token prefix.
- **5** other exact source rows requiring individual historical/POS review.

For the 35 reconstruction candidates, stripping the recorded prefix from the target yields a candidate base. **30 of those 35 candidate remainders are attested in OEWN 2025.** This is lexical-existence evidence only, not proof of the relationship. Two concatenation candidates absent from OEWN, nuclide and penguinlike, are independently supported by the Wiktionary etymologies for [radionuclide](https://en.wiktionary.org/wiki/radionuclide) and [unpenguinlike](https://en.wiktionary.org/wiki/unpenguinlike).

## 19 possible source-lemma/target concatenation patterns

In each row, the recorded source lemma exactly equals the candidate base followed by the complete target. The candidate base is also the target remainder after removing the recorded prefix.

| MorphyNet row | Recorded source lemma | Target | Prefix | Candidate base | OEWN POS for candidate |
|---:|---|---|---|---|---|
| 181953 | afferentbaroafferent | baroafferent | baro | afferent | adjective, noun |
| 171994 | allelictransallelic | transallelic | trans | allelic | adjective |
| 2790 | roundaround | around | a | round | adjective, adverb, noun, verb |
| 172143 | genotypeimmunogenotype | immunogenotype | immuno | genotype | noun |
| 6242 | wayunderway | underway | under | way | adverb, noun |
| 169712 | boratepolyborate | polyborate | poly | borate | noun |
| 89733 | clapbeclap | beclap | be | clap | noun, verb |
| 158397 | criticismautocriticism | autocriticism | auto | criticism | noun |
| 179279 | regulatorymyoregulatory | myoregulatory | myo | regulatory | adjective |
| 13545 | electronantielectron | antielectron | anti | electron | noun |
| 202479 | eruptiveaneruptive | aneruptive | an | eruptive | adjective |
| 125847 | finalsuperfinal | superfinal | super | final | adjective, noun |
| 65873 | meanbemean | bemean | be | mean | adjective, noun, verb |
| 168150 | metabolicphotometabolic | photometabolic | photo | metabolic | adjective |
| 1858 | midamid | amid | a | mid | adjective |
| 9157 | nuclideradionuclide | radionuclide | radio | nuclide | not attested |
| 184587 | penguinlikeunpenguinlike | unpenguinlike | un | penguinlike | not attested |
| 35516 | showforeshow | foreshow | fore | show | noun, verb |
| 16689 | stayforestay | forestay | fore | stay | noun, verb |

The first three examples are independently documented as [baro- + afferent](https://en.wiktionary.org/wiki/baroafferent), [immuno- + genotype](https://en.wiktionary.org/wiki/genotype), and [auto- + criticism](https://en.wiktionary.org/wiki/autocriticism). Other examples with explicit target etymologies include [around](https://en.wiktionary.org/wiki/around), [underway](https://en.wiktionary.org/wiki/underway), [polyborate](https://en.wiktionary.org/wiki/polyborate), [transallelic](https://en.wiktionary.org/wiki/transallelic), [photometabolic](https://en.wiktionary.org/wiki/photometabolic), [forestay](https://en.wiktionary.org/wiki/forestay), [radionuclide](https://en.wiktionary.org/wiki/radionuclide), and [unpenguinlike](https://en.wiktionary.org/wiki/unpenguinlike). These pages support the candidate base or formation but do not automatically validate the original MorphyNet source row.

## 16 generic prefix source placeholders

| MorphyNet row | Target | Prefix | Candidate remainder | OEWN POS for remainder |
|---:|---|---|---|---|
| 195100 | asweat | a | sweat | noun, verb |
| 22085 | petrodollar | petro | dollar | noun |
| 6664 | unisex | uni | sex | noun, verb |
| 5234 | revamp | re | vamp | noun, verb |
| 5162 | heterodont | hetero | dont | not attested |
| 5583 | outstrip | out | strip | noun, verb |
| 144408 | bering | be | ring | noun, verb |
| 105943 | telenursing | tele | nursing | noun |
| 148254 | unforget | un | forget | verb |
| 13916 | dioxin | di | oxin | not attested |
| 102758 | preformative | pre | formative | noun, adjective |
| 82216 | forehold | fore | hold | noun, verb |
| 107025 | megadiverse | mega | diverse | adjective |
| 14802 | amain | a | main | noun, adjective |
| 168483 | befezzed | be | fezzed | not attested |
| 82215 | forehold | fore | hold | noun, verb |

Thirteen direct remainders are OEWN-attested. The three unattested remainders do not mean the target is invalid; their documented morphology is different:

- [heterodont](https://en.wiktionary.org/wiki/heterodont) is hetero- + the combining form -odont. The simple remainder dont loses the combining-form boundary.
- [dioxin](https://en.wiktionary.org/wiki/dioxin) is di- + oxygen + -in, not di- + oxin.
- [befezzed](https://en.wiktionary.org/wiki/befezzed) is be- + fezzed, where fezzed is fez + -ed. This is a layered formation.

Other direct-prefix examples among these placeholders include [asweat](https://en.wiktionary.org/wiki/asweat), [petrodollar](https://en.wiktionary.org/wiki/petrodollar), [telenursing](https://en.wiktionary.org/wiki/telenursing), [bering](https://en.wiktionary.org/wiki/bering), [forehold](https://en.wiktionary.org/wiki/forehold), and [megadiverse](https://en.wiktionary.org/wiki/megadiverse). The candidate remainder for amain is sense-specific: [amain](https://en.wiktionary.org/wiki/amain) is a- + main in the older sense “force, power, strength”.

## Five other exact source rows

| MorphyNet row | Proposed pair | Independent etymology note |
|---:|---|---|
| 799 | twain → between | [between](https://en.wiktionary.org/wiki/between) records be- + twain; historical source POS needs review. |
| 2095 | till → until | [until](https://en.wiktionary.org/wiki/until) records the historical un- + till analysis; retain its historical sense and POS. |
| 2644 | even → anent | [anent](https://en.wiktionary.org/wiki/anent) traces to Old English on efn, equivalent to on + even. |
| 38805 | twain → atween | [atween](https://en.wiktionary.org/wiki/atween) records a- + twain; archaic/historical form. |
| 88619 | two → betwixen | [betwixen](https://en.wiktionary.org/wiki/betwixen) is a layered historical form built from be- and a form related to two, with an additional ending. |

## Decision boundary

The candidate base is a reconstruction hint, not a correction. OEWN attestation supports lexical existence only; absence from OEWN is not rejection evidence. Wiktionary is a secondary, community-edited source and should be corroborated for final decisions. All 40 proposals remain pending; no source row, family membership, human decision, or production approval is changed.
