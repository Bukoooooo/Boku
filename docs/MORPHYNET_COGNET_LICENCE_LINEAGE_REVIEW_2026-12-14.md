# MorphyNet–CogNet licence and provenance boundary review — 2026-12-14

Branch: `research/dataset-integration-2026-12-12`  
Status: evidence clarification only; no legal clearance.

## Executive finding

MorphyNet's published method explicitly uses a cognate database, CogNet, as evidence for cross-lingual derivation enrichment. The MorphyNet paper formalizes the inference using cognate pairs for the source word, target word, and affix, and reports a 3% derivation-enrichment effect for English. CogNet's current upstream repository declares CC BY-NC-SA 4.0.

The exact CogNet release used to build the pinned MorphyNet English derivation file is not identified in the paper or in the six-column English derivation TSV. The TSV does not expose a row-level enrichment/source flag. Consequently, Boku cannot isolate which rows are direct Wiktionary extraction and which may depend on CogNet evidence.

**Disposition remains blocked for importing or publicly deploying MorphyNet English derivation rows until qualified rights review resolves the CogNet dependency, applicable licence scope, and Boku's intended use.** This is a precautionary integration gate, not a legal conclusion that all MorphyNet rows are governed by CogNet terms.

## Evidence and version distinction

### MorphyNet's documented derivation method

The MorphyNet paper describes a pipeline with Wiktionary extraction followed by enrichment. Its derivation-enrichment rule infers a derivation in one language when the source word, target word, and affix correspond to cognates in another language where that derivation is attested. It explicitly identifies CogNet as the cognate database used for this evidence.

The paper reports a 25.6% overall increase in derivations, with English showing the lowest reported enrichment effect at 3% and Spanish the highest at 57%. The 3% figure is a paper-era enrichment effect, **not a published row-level tag, not the fraction of all current English rows known to depend on CogNet, and not a count that can safely be applied to the pinned Boku snapshot**.

### Paper-era versus current snapshot counts

- The paper's 2021 table reports 200,365 English derivational entries.
- The current MorphyNet upstream README reports 225,131 English derivational forms.
- Boku's pinned private snapshot audit also inspected 225,131 English derivation source rows.

The difference between these published counts demonstrates that the paper's 2021 percentage and table cannot be mechanically projected onto the later pinned snapshot. It does not establish that the additional rows are CogNet-enriched or that any particular rows are affected.

### CogNet licence and exact release uncertainty

The current official CogNet repository README describes CogNet v2 as an 8.1-million-pair cognate database and declares CC BY-NC-SA 4.0. MorphyNet's paper cites CogNet (Batsuren et al. 2019, 2021) and says it used an 8.1-million-pair cognate database. The pinned CogNet v2.0 archive is therefore a strong historical candidate for the dependency, but the paper does not identify a release tag, archive hash, or exact build input. Do not upgrade this inference to a proven exact dependency.

MorphyNet's own repository declares CC BY-SA 3.0. That notice is important but does not, by itself, establish that every enriched component is free of third-party restrictions or that CogNet's non-commercial/share-alike conditions can be disregarded.

## Technical isolation limits

The pinned English derivation TSV contains six data fields:
1. source word,
2. target word,
3. source POS,
4. target POS,
5. morpheme,
6. affix type.

There is no documented field for:
- whether the row came directly from Wiktionary extraction or derivation enrichment;
- which CogNet cognate pairs supported an inferred row;
- which CogNet release or record was used;
- the exact source Wiktionary entries for each row.

The paper's 3% English figure cannot be used to label a random 3% of rows, infer which specific rows are affected, or clear the remaining 97%.

## Boku controls

- Keep MorphyNet English derivation data in private research and human-review workflows only.
- Do not import it into `word-families.json`, `vocabulary.json`, public graph exports, or the deployed website until the rights question is resolved.
- Do not claim the 3% English enrichment effect is the proportion of current rows subject to CogNet's licence.
- Do not treat OEWN sense/POS concordance as a licensing signal.
- Preserve separate source lineage and attribution for MorphyNet, Wiktionary, and CogNet.
- Do not merge MorphyNet and UniMorph derivation counts as independent corroboration; the prior pinned audit found their directed pair sets effectively identical.

## Questions requiring qualified review

1. Does the MorphyNet CC BY-SA 3.0 notice cover all CogNet-informed enrichment outputs, or do any inferred rows retain additional CC BY-NC-SA 4.0 conditions?
2. Is the CogNet v2.0 archive the actual build input, or was another CogNet release used?
3. Does Boku's intended public distribution and possible future commercial use comply with all applicable terms?
4. Can the upstream maintainers provide a source-level manifest, row-level enrichment marker, or exact build lineage that safely isolates affected records?
5. If the enriched rows cannot be isolated, should the entire English derivation file remain excluded, or can a separately documented source-only subset be regenerated from Wiktionary?

## Primary sources

- MorphyNet paper, Sections 3.1–3.2 and Table 3: https://aclanthology.org/2021.sigmorphon-1.5/
- MorphyNet upstream repository and current README: https://github.com/kbatsuren/MorphyNet
- MorphyNet English derivation TSV: https://github.com/kbatsuren/MorphyNet/blob/main/eng/eng.derivational.v1.tsv
- CogNet upstream repository and licence notice: https://github.com/kbatsuren/CogNet
- CogNet v2.0 archive in upstream repository: https://github.com/kbatsuren/CogNet/blob/master/CogNet-v2.0.zip

## Final disposition

The source evidence confirms a CogNet dependency in MorphyNet's derivation-enrichment method, but does not identify the exact CogNet release or affected English rows. The 3% figure is an aggregate result from the 2021 paper, not a row-level provenance marker. Keep the current MorphyNet English derivation integration gate at `review_required`; no legal clearance, source isolation, reviewer acceptance, or production import is inferred.
