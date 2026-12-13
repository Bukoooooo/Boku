# Open English WordNet and Taboo Wordnet source-chain review

Date: 2026-12-14  
Boku source: Open English WordNet, reviewed commit `dc343f2683279ecbb13fab4e2fd778d7b162d287`  
Taboo Wordnet source revision inspected: `401daaee5277b89b9fec296e73e3013007e6e006`

## Summary

The reviewed Open English WordNet (OEWN) source tree identifies Princeton WordNet as an upstream component and CC BY 4.0 as the licence for OEWN's own development. Its README also cites Taboo Wordnet as incorporated material, and the official 2022 release notes identify new links and terms from Taboo Wordnet.

A direct inspection of the Taboo Wordnet source repository found a source-specific CC BY 4.0 declaration embedded in the generated WN-LMF XML metadata and in the generation script. The repository has no root `LICENSE` or `LICENSE.md` at the inspected first-release commit. This is stronger evidence than a missing licence declaration, but the original J-Lex permission chain and the precise effect on Boku's English-only extraction remain review questions.

This report does not find that the data are unlicensed or incompatible. It records the source-specific declaration and the limits of what it proves.

## 1. OEWN source and licence at Boku's pinned revision

At OEWN commit `dc343f2683279ecbb13fab4e2fd778d7b162d287`:

- `README.md` describes OEWN as a fork of Princeton WordNet.
- `README.md` identifies Taboo Wordnet (Bond and Choo, 2021) among material incorporated into the resource.
- `LICENSE.md` says the resource is derived from Princeton WordNet under the WordNet License and further developed under CC BY 4.0. It requires attribution to both Princeton WordNet and the OEWN team.
- `WNDB_License.txt` carries the OEWN/Princeton notice, including the WordNet 3.1 / Copyright 2011 Princeton notice and OEWN 2023 copyright statement.

The pinned OEWN licence file does not separately name Taboo Wordnet or reproduce a separate Taboo notice. The README citation and the separate Taboo source declaration should therefore be retained in Boku's provenance record.

## 2. Taboo Wordnet source-specific declaration

The Taboo Wordnet repository is `bond-lab/taboown`. Its first-release commit is:

- Commit: `401daaee5277b89b9fec296e73e3013007e6e006`
- Date: 2021-01-19
- Message: `first version of taboown release`

At that commit:

- `README.md` describes a collection of potentially offensive terms linked to wordnets and points to `data/taboown-dmn.xml`.
- The XML file's `Lexicon` metadata declares the licence URL `https://creativecommons.org/licenses/by/4.0/`, identifies the resource as Taboo Wordnet Domains, and gives the citation Merrick Choo Yeu Herng and Francis Bond (2021), Taboo Wordnet, GWC 2021.
- The generator `scripts/domains2lmf.py` explicitly writes the same CC BY 4.0 licence URL into the generated XML.
- The repository has no root `LICENSE`, `LICENSE.md` or `LICENSE.txt` at the inspected commit.

The XML metadata is an explicit resource-level licence declaration. The absence of a separate root licence file should not be misreported as an absence of any licence declaration.

## 3. Underlying J-Lex provenance and permission boundary

The Taboo Wordnet paper describes a Japanese lexical resource based on J-Lex. It says the original list was provided by researchers who were unable to release it themselves but offered it to the authors for incorporation into Japanese Wordnet. The paper describes the new Japanese extension and says the resulting resource would be made available through the `bond-lab/taboown` repository.

This establishes a documented research provenance narrative and is consistent with the repository's CC BY 4.0 XML metadata. It does not independently establish the complete rights chain for every original J-Lex input or the scope of the contributors' authority to license all material. That question should be assessed from the paper, the resource declaration and any available permission records, not inferred solely from the absence of a root licence file.

## 4. Relevance to Boku's English-only OEWN data

The OEWN 2022 release notes say that release included new links and terms from Taboo Wordnet. The Boku source snapshot is a later OEWN revision, but this review did not compare the private Boku lexical payload against the Taboo Wordnet files or establish which Taboo-derived links survive in Boku's English-only subset.

Therefore:

- Keep OEWN's Princeton WordNet and OEWN CC BY 4.0 notices.
- Record Taboo Wordnet as an identified upstream component with its own CC BY 4.0 resource-level declaration.
- Preserve the Taboo Wordnet citation: Francis Bond and Merrick Yeu Herng Choo (2021), *Taboo Wordnet*, Proceedings of the 11th Global Wordnet Conference, DOI `10.18653/v1/2021.gwc-1.5`.
- Do not assume that every Taboo Wordnet row is present in Boku's English-only extraction.
- Do not omit the source from provenance solely because the underlying terms are Japanese; the release notes describe both links and terms being incorporated.
- Obtain a source-level mapping or confirm the precise scope of inherited Taboo-derived material before any broader distribution claim.

## 5. Disposition

| Question | Current finding | Status |
|---|---|---|
| Does OEWN identify Princeton WordNet? | Yes, in README and LICENSE.md; separate Princeton notice is supplied. | Documented |
| Does OEWN identify Taboo Wordnet? | Yes, in README; 2022 release notes also identify new links and terms from it. | Documented |
| Does Taboo Wordnet declare a licence? | Yes, CC BY 4.0 in the XML resource metadata and generator. | Documented declaration |
| Is there a separate root Taboo licence file? | No, not at the inspected first-release commit. | Not present; not proof of no licence |
| Is the original J-Lex permission chain fully documented? | No. | Review pending |
| Are Taboo-derived records isolated in Boku's English-only OEWN subset? | Not established in this review. | Review pending |

No source rights status is upgraded by this report. OEWN remains a separate CC BY 4.0 source partition with the applicable Princeton notice. The Taboo Wordnet declaration is recorded as upstream provenance, not a new independent Boku data partition. No production data, graph assertions or website content were changed.
