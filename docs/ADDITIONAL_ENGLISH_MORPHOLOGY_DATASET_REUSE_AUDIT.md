# Additional English morphology dataset reuse audit

**Status:** research-only source evaluation. No data imported, no decisions or approvals created, and no production vocabulary or graph changed.

## Findings

### CatVar 2.1

- Publisher page: https://clipdemos.umiacs.umd.edu/catvar/
- Repository: https://github.com/nizarhabash1/catvar
- Licence: Open Software License 1.1 (OSL-1.1).
- Raw repository profile: 82,675 unique words in 51,972 clusters.
- UDer 1.1 harmonized profile: 82,675 lexemes, 24,628 relations, 58,047 families. These are harmonized-network counts, not interchangeable with raw CatVar cluster counts.
- Semantics: clusters of uninflected words and part-of-speech variants. The examples include hunger(V), hunger(N), hungry(AJ), and hungriness(N), and the documentation says the data combines several lexical sources and algorithms, including Porter stemming.
- Provenance includes WordNet 1.6, Brown Corpus, ENGLEX, NOMLEX, LDOCE, LCS databases, and manually supplied pairs. Source signatures are useful for review provenance.
- Boku use: discovery and review prioritization only. Do not treat a cluster as a directed derivation tree, infer immediate parentage, or assume all cluster members are direct derivatives. OSL-1.1 requires a separate licence compatibility review before any redistribution.

### Linxie English morpheme segmentation dataset

- Publisher page: https://ling.fixie.tools/morphology/data
- Zenodo record: https://doi.org/10.5281/zenodo.24264741
- Licence: CC BY-SA 3.0.
- Contents: 8,740 English word segmentations, 73 prefixes, and 79 suffixes with plain-English meanings. It distinguishes surface segmentation from canonical morpheme forms.
- The publisher states that the segmentations derive from MorphyNet. The dataset includes inflectional examples such as teachers and rethinking, not just derivations.
- Boku use: optional segmentation and affix-description hints, subject to attribution/share-alike obligations and row-level validation. It is not independent evidence for a MorphyNet edge and must not be used to inflate cross-source corroboration.

### MorphoLex-en

- Repository: https://github.com/hugomailhot/MorphoLex-en
- Licence file: https://github.com/hugomailhot/MorphoLex-en/blob/master/LICENSE.md
- Licence: CC BY-NC-SA 4.0.
- The 2017 publication describes a database of 68,624 English words with morphological variables. The repository describes it as a roughly 70,000-word lexical database.
- Boku use: do not import into a production or commercial-facing dataset under the current licence. A non-commercial research-only analysis would still need to follow attribution and share-alike terms. Its variables are useful for morphological complexity research, but it is not a directed derivation graph.

### E-CELEX

- UDer catalogue: https://ufal.mff.cuni.cz/universal-derivations
- CELEX2 catalogue: https://catalog.ldc.upenn.edu/LDC96L14
- UDer lists E-CELEX as an English resource with 52,447 lexemes, 9,319 relations, and 43,128 families. Earlier UDer publication tables show slightly different counts because of version/harmonization differences.
- The CELEX source is governed by a CELEX Agreement. A GPL-3.0 label shown in the UDer table is specifically described as applying to scripts, not as a clear redistribution licence for the CELEX-derived data.
- Boku use: do not download/import/redistribute the dataset unless the exact dataset licence and access terms are independently confirmed.

### English Morpho-Semantic Database in UDer

- UDer lists 13,813 lexemes, 7,855 relations, and 5,958 families under CC BY-NC-SA 3.0.
- Boku use: not suitable for a production dataset where commercial use is intended or may later be introduced.

## Repository-level licensing boundary

The current repository root has no `LICENSE` file. `THIRD_PARTY_NOTICES.md` records licences for selected third-party materials, but it does not declare a licence for Boku's own code or dataset. Do not infer an overall Boku licence or compatibility with OSL, CC BY-SA, or other source terms from the repository being public. The project owner should make a separate licensing decision before adopting resources with reciprocal or share-alike obligations. This audit does not add or change a repository licence.

## Source-selection decision

No additional resource is promoted to Boku production. Linguabase v1.1 (CC0) remains a useful low-friction discovery source, while MorphyNet remains the principal typed derivational source. WordNet/OEWN and independent dictionary or etymological evidence should be used for verification. Every source must retain its own lineage so a derivative dataset is not counted as independent corroboration.

## Implementation guardrails

1. Keep family membership, derivational direction, inflection, and etymological kinship as separate relation concepts.
2. Never turn a cluster or undirected membership list into a complete directed graph.
3. Keep source licensing and source-lineage metadata beside every candidate.
4. Keep uncertain, non-commercial, or agreement-restricted resources out of production imports unless their permissions are separately verified.
5. No resource in this audit creates human adjudications, production edges, or approvals.
