# P3 Independent Verification: Technical and Boundary Cases (Batch 2)

**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Four P3 proposals previously unresolved or only partly supported. This is independent evidence review, not an approval/rejection pass.

## Findings

| Exact proposal | New evidence | Updated interpretation | Decision |
|---|---|---|---|
| `ductal#adjective → panantigen#adjective` | Wiktionary's exact entry states that *panantigen* is from `para-` + *ductal*, defines it as “above or over a duct,” and classifies it as an adjective: https://en.wiktionary.org/wiki/panantigen | The earlier P3 note incorrectly treated the source relationship as unsupported. The entry explicitly identifies *ductal* as the immediate lexical constituent and `para-` as the prefix. The unusual target spelling is preserved exactly as attested. | Strong direct morphological support for the proposed constituent relationship. Keep the proposal pending until source-row and sense-level review is complete. |
| `epigenomic#adjective → pharmacoepigenome#noun` | Wiktionary explicitly gives *pharmaco-* + *epigenomic* as the etymology of the noun *pharmacoepigenome*: https://en.wiktionary.org/wiki/pharmacoepigenome | The exact source lemma *epigenomic* is named as the constituent, so this is not merely an inferred relation to *epigenome*. Preserve the adjective-to-noun POS transition and the technical genetics sense. A patent and a peer-reviewed review also document *pharmacoepigenome* as a technical term: https://patents.google.com/patent/WO2020154356A1/en ; https://pubmed.ncbi.nlm.nih.gov/28385536/ | Strong direct morphological support; retain the POS change as an explicit feature of the edge. Pending. |
| `translocon#noun → dislocon#noun` | Wiktionary's machine-readable extraction gives the exact etymology `dis-` + *translocon* and defines *dislocon* as a translocon associated with dislocation: https://kaikki.org/dictionary/English/meaning/d/di/dislocon.html. A specialist thesis explains that the term distinguishes the ER-to-cytosol dislocation channel from the translocon involved in protein import: https://elib.uni-stuttgart.de/server/api/core/bitstreams/db4e1e77-49bc-48ef-85da-34a447a524f0/content#page=34. | The direct prefixal analysis is explicitly recorded, and the technical naming rationale independently supports the contrast. The underlying biological entity remains debated in the literature, but that does not invalidate the lexical formation. | Strong direct morphological support for the lexical edge. Preserve the specialized ERAD sense and do not conflate the two biological complexes. Pending. |
| `ductal#adjective → panantigen#adjective` (source spelling note) | The Wiktionary page was last edited 19 August 2024 and is community-edited. The page's entry is internally explicit, but this pass did not locate a specialist medical text independently using *panantigen*. | The morphological analysis is directly stated by the lexical source, but the target appears rare and needs an additional usage attestation before learner-facing inclusion. | Keep as evidence-supported but low-frequency/rare; no automatic inclusion. |

## Important source-quality distinction

- *Panantigen* is not being inferred from the fact that a page lists it among words formed from *ductal*. Its own entry explicitly says `para-` + *ductal*. That is the relevant evidence.
- *Pharmacoepigenome* explicitly names *epigenomic* as its constituent, despite the target being a noun and the source lemma being an adjective. Do not normalize the source to *epigenome*.
- *Dislocon* is not merely an analogical guess. Its lexical etymology explicitly gives `dis-` + *translocon*. Specialist literature explains the contrast in naming and cautions that the exact biological channel remains debated.
- These findings improve relationship evidence; they do not establish that every MorphyNet field or POS assignment is error-free.

## Reconciliation with the prior P3 report

The earlier P3 spot-check described *ductal → panantigen* as unresolved, *epigenomic → pharmacoepigenome* as lacking exact-term support, and *translocon → dislocon* as an unproven direct derivation. This batch supersedes those three specific evidence descriptions. The proposal rows, source POS values, spelling, and human decision states remain unchanged.

## Decision and safety status

- Three previously unresolved/partially supported P3 analyses now have direct lexical formation evidence.
- No proposal was approved or rejected.
- No MorphyNet source row, source annotation, POS value, decision ledger, family edge, learner-facing vocabulary, application file, or `main` branch content was modified.
- Continue to treat all 188 boundary proposals as pending until proposal-level human adjudication.
