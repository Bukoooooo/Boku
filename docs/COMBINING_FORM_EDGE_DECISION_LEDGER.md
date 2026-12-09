# Combining-form edge decision ledger

**Status:** research-only. No production word-family relationship is approved by this layer.

## Purpose

The decision ledger separates three distinct things:

1. A preliminary evidence assessment produced during research.
2. A later human review decision, including reviewer, date, and rationale.
3. Explicit approval of an edge for the research family graph.

Production approval is always false in this pipeline. A reviewed edge cannot enter Boku's production vocabulary or family data through this workflow.

## Current first pass

The ledger now records preliminary assessments for all 135 edges in the clean queue:

### `auto-` batch: 16 edges

- 13 are marked `likely_valid_combining_form_compound`.
- 3 are marked `needs_sense_review`: `genetic -> autogenetic`, `semantic -> autosemantic`, and `fluorescence -> autofluorescence`.
- All 16 remain pending human review and have no edge approval.

The two spellings `auto-suggestion` and `autosuggestion` remain separate source edge records. Automatic/by-itself uses such as `autoinjector` are distinguished from the self-related sense of `auto-`.

### `bio-` batch: 38 edges

- 36 are marked `likely_valid_combining_form_compound` as preliminary research priorities.
- 2 are marked `needs_sense_review`: `genetic -> biogenetic` and `scope -> bioscope`.
- All 38 remain pending human review and have no edge approval.

The preliminary assessments use Oxford's general definition of `bio-` plus target-specific dictionary, scientific, and specialist glossary evidence where located. Some edges may represent layered derivation rather than direct prefixation, including `physicist -> biophysicist` and `systematic -> biosystematic`. Those possibilities are explicitly noted rather than treated as settled morphology.

### `micro-` batch: 26 edges

- 24 are marked `likely_valid_combining_form_compound` as preliminary research priorities.
- 2 are marked `needs_sense_review`: `millimeter -> micromillimeter` and `millimetre -> micromillimetre`.
- All 26 remain pending human review and have no edge approval.

The measurement-prefix uses (`microgram`, `microvolt`, `microradian`, and `microgauss`) are distinguished from the small-scale uses. `micromillimeter` and `micromillimetre` are mathematically interpretable nested-prefix constructions, but are not the conventional unit names at that scale; they remain unresolved pending lexical-attestation review. Several agent/person and adjective forms may be layered through an intermediate `micro-` word plus a suffix, and the notes preserve that uncertainty.

### `neuro-` batch: 32 edges

- 31 are marked `likely_valid_combining_form_compound` as preliminary research priorities.
- 1 is marked `needs_sense_review`: `blastoma -> neuroblastoma`.
- All 32 remain pending human review and have no edge approval.

The held-back `blastoma -> neuroblastoma` edge is a useful example of why a valid-looking prefix match is not enough: specialist medical terminology analyzes `neuroblastoma` as `neuroblast + -oma`, with `neuroblast` itself formed using `neuro-`. The source-target pair is therefore layered and does not represent the immediate derivation. Several other adjective and agent forms may also be layered through an intermediate neuro- word plus a suffix; these are retained as candidates with that uncertainty documented.

### `photo-` batch: 23 edges

- All 23 have a preliminary `likely_valid_combining_form_compound` assessment.
- All 23 remain pending human review and have no edge approval.
- The assessment distinguishes Oxford's two senses: Greek-derived `photo-` meaning connected with light, and the clipped photography-related form.
- Light-related examples include `photocathode`, `photocell`, `photochemistry`, `photoconductivity`, `photoelectron`, `photosensitivity`, `photosynthesis`, and `phototherapy`.
- Photography-related examples include `photoengrave`, `photojournalism`, `photomechanical`, and `photorealistic`.
- Potentially layered forms such as `photoengraver`, `photoengraving`, and `photojournalist` are retained as preliminary family candidates, with the possibility that they pass through an intermediate photo-word plus a suffix. No direct-derivation claim is treated as settled.

### Combined ledger status

- All 135 edges have preliminary evidence assessments.
- Preliminary assessments comprise 127 `likely_valid_combining_form_compound` and 8 `needs_sense_review`.
- No edge remains without an individual preliminary assessment.
- All 135 human decisions remain pending.
- Zero edges are approved, and production approval remains impossible in this research workflow.

Preliminary labels are triage judgements, not final human decisions or proof that every relationship is a direct derivation.

## Human decision values

- `approve_as_direct_combining_form_formation`
- `approve_as_layered_derivation`
- `retain_as_related_not_direct`
- `reject_as_false_analysis`
- `unresolved`
- `pending`

A completed human decision requires a reviewer, date, and explanatory note. An edge approval requires an explicit approve decision. The script rejects stale edge IDs, changed source-row provenance, invalid decisions, and any attempt to mark production data approved.

## CI outputs

The workflow validates `data/research/combining_form_edge_decisions.json` against the current generated review queue and produces:

- `build/word-family-combining-form-decisions.json`
- `build/word-family-combining-form-decisions.md`

Edges without a specific ledger entry default to pending. This means the remaining 23 edges stay visible without requiring placeholder records. If a source edge changes or disappears, a stale ledger ID fails validation instead of being silently discarded.

## Evidence limitations

The generated queue supplies source and target POS, Boku membership, SCOWL attestation, WordNet POS and glosses, and MorphyNet source rows. WordNet glosses support sense comparison but do not establish derivational history. The reviewed `auto-` combining-form classification supplies morpheme-level evidence, not edge-level approval.

This ledger is deliberately separate from the raw MorphyNet graph, the curated combining-form inventory, and all production app data.


## Expanded first-pass batch: 2026-12-09

A second evidence-based preliminary batch adds 44 edge-specific assessments from the remaining clean queue. The entries cover `aero-`, `astro-`, `bio-`, `chemo-`, `crypto-`, `cyto-`, `electro-`, `ferri-`, `ferro-`, and `geo-`. The assessment uses technical glossaries and specialist references where available, alongside the general linguistic distinction between combining forms and ordinary affixes.

The expanded ledger now contains 179 individually assessed edge records:

- 171 are marked `likely_valid_combining_form_compound`.
- 8 remain marked `needs_sense_review` from the earlier batch.
- 140 of the 319 clean queue records still default to pending because they have not yet received an individual preliminary assessment.
- All 179 recorded human decisions remain pending.
- Zero edges are approved, and production approval remains false.

This batch is still triage, not final approval. A plausible semantic compound does not by itself prove that the MorphyNet source-target pair is the immediate derivational route. Human review must still distinguish direct formation from layered derivation, technical specialization, and merely related terms. Source rows remain preserved in the generated queue; the ledger is keyed by the exact edge IDs and the CI validator rejects stale IDs.

The newly assessed items deliberately do not include uncertain or non-transparent cases such as the stadium sense of `astrodome`, possible clipped or coined formations, or ambiguous technical compounds without adequate evidence. These remain pending rather than being forced into a positive or negative decision.

The expanded batch draws on:
- Ingo Plag's treatment of initial and final combining forms and their combinatorial behavior.
- NASA's technical thesaurus for biological and scientific terminology.
- Health Canada's biotechnology glossary and the FAO biotechnology glossary.
- MedlinePlus word-part references for medical combining forms.
- Specialist terminology sources for the biological and astro- domains.



## Second expanded batch: 2026-12-09

A further 76 edge-level preliminary assessments have been added across hydro-, macro-, magneto-, mono-, morpho-, poly-, psycho-, radio-, tele-, thermo-, and zoo-. The batch deliberately separates the water and hydrogen senses of hydro-, distinguishes radioactivity/radio-wave uses from the clipped radio noun, and treats the zoo in zookeeper as a clipped noun for zoological garden rather than the animal-related combining form.

Current ledger coverage:

- 255 of 319 clean queue records have individual preliminary assessments.
- 246 are marked `likely_valid_combining_form_compound`.
- 9 are marked `needs_sense_review`.
- 64 clean queue records remain pending individual preliminary assessment.
- All 255 human decisions remain pending.
- Zero edges are approved; production approval remains false.

Several apparently transparent compounds still require attention to derivational direction. For example, `monomaniacal` may be layered through `monomania`, and `telekinetic` may be layered through `telekinesis`. Those assessments are candidate-level triage only. The `zookeeper` edge is explicitly held for sense review because its `zoo` element is the clipped noun for zoological garden, not the animal-related combining-form sense.



## Complete clean-queue preliminary triage: 2026-12-09

The full clean queue of 319 edge records now has an individual preliminary assessment. A duplicate edge identifier discovered by CI was resolved by consolidating the two biochemistry assessment records into one record and preserving their combined evidence. The ledger now has 319 entries with 319 unique IDs.

Current counts:

- `likely_valid_combining_form_compound`: 299
- `needs_sense_review`: 20
- Pending preliminary assessments in this 319-record clean queue: 0
- Human decisions pending: 319
- Edge approvals: 0
- Production approvals: 0

The 20 sense-review cases are intentionally not marked valid. They include ambiguous lexical senses, rare or historical technical terminology, and cases where surface segmentation is not enough to establish the intended combining-form sense. All 319 records remain review-only; the preliminary assessment does not approve a MorphyNet edge or prove that the source is the immediate derivational base.

The queue itself is unchanged at 319 records. Source row references, source provenance, and original MorphyNet relation metadata remain in the generated queue. The decision ledger only records assessment metadata and exact edge IDs. CI validation is being rerun after duplicate-ID consolidation and final triage.



## Targeted dictionary re-check of sense-review items

A follow-up source check resolved three of the 20 initial sense-review flags:

- `hydro + oxide → hydroxide`: Collins and Etymonline explicitly give the formation as hydro- + oxide.
- `astro + dome → astrodome`: Merriam-Webster and Collins explicitly give astro- + dome and define the technical celestial-navigation sense. The secondary stadium sense does not invalidate the technical compound.
- `cyto + membrane → cytomembrane`: Collins explicitly gives cyto- + membrane and defines the cell-membrane sense.

Updated preliminary totals:

- 302 likely combining-form compound candidates.
- 17 still require sense review.
- All 319 human decisions remain pending.
- Zero edges approved; production approval remains false.

These changes affect only the preliminary assessment and its evidence notes. The MorphyNet source rows and edge records are unchanged.


## Second targeted dictionary pass

A further four cases were resolved using direct etymological or specialist references:

- `auto + fluorescence → autofluorescence`: biomedical literature defines native/self-induced fluorescence; dictionary sources identify auto- + fluorescence.
- `auto + genetic → autogenetic`: Etymonline and Dictionary.com explicitly identify auto- + genetic and the self-generated meaning.
- `auto + semantic → autosemantic`: linguistics references document the self-contained meaning and the auto-/semantic formation.
- `poly + clinic → polyclinic`: Etymonline, Collins, and historical Webster's document the poly- + clinic interpretation, while also noting the historical respelling from policlinic.

Updated preliminary totals for the complete 319-edge queue:

- 306 likely combining-form compound candidates.
- 13 remain under sense review.
- 319 human decisions remain pending; zero approvals; production approval false.

The 13 unresolved records remain unresolved where the lexical sense, source-base identity, historical status, or immediate derivational route is not sufficiently established. In particular, transparent-looking segmentation is not being used as a substitute for lexical evidence.


## Third targeted dictionary and specialist-source pass

Four more cases now have direct support:

- `bio + genetic → biogenetic`: historical scientific lexicography and dictionary data support the bio- + genetic formation and the life-origin meaning.
- `radio + micrometer → radiomicrometer`: Collins and Dictionary.com explicitly give radio- + micrometer; museum and instrument references confirm the radiant-energy instrument.
- `radio + thorium → radiothorium`: Collins explicitly gives radio- + thorium; historical chemistry sources confirm the former name for thorium-228.
- `tele + photography → telephotography`: Collins and Dictionary.com explicitly give tele- + photography, with distance-related photographic meanings.

Current preliminary totals:

- 310 likely combining-form compound candidates.
- 9 remain under sense review.
- All 319 human decisions remain pending.
- Zero edges approved; production approval remains false.

Historical or specialist status is retained as metadata in the rationale rather than being mistaken for invalidity. The nine remaining cases lack sufficiently decisive evidence for their exact source-target relation or require a different morphological analysis.


## Fourth targeted review pass

Two additional source checks resolved further cases:

- `neuro + blastoma → neuroblastoma`: Collins and Dictionary.com explicitly record the origin as neuro- + blastoma. The alternative analysis through neuroblast + -oma is also morphologically informative, but the direct prefix analysis is supported by dictionary etymology.
- `micro + millimetre → micromillimetre`: historical Nature correspondence from 1888 documents the term and its technical meaning. It is retained as historical/nonstandard terminology, not represented as a current preferred SI unit.
- `theo + terrorism → theoterrorism`: academic usage and specialist lexical data support the rare formation theo- + terrorism. It remains a low-frequency or coined term, not a common vocabulary item.

Current preliminary totals:

- 313 likely combining-form compound candidates.
- 6 remain under sense review.
- All 319 human decisions remain pending; zero approvals; production approval false.

The remaining six are not being force-classified: bioscope (bio- + -scope, not clearly source word scope), micromillimeter (US spelling attestation), zookeeper (clipped noun zoo, not the reviewed combining form), monoclinic (Greek root rather than English source clinic), polygene (back-formation history), and radiochlorine (insufficient reliable lexical evidence).
