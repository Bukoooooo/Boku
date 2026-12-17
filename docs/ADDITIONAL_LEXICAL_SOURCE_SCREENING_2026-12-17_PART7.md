# Additional morphology-source screening, part 7 (2026-12-17)

## UniMorph English repository: direct file-count and duplication audit

**Repository:** https://github.com/unimorph/eng  
**README blob:** `197564dd6bb45b2bcdad08428446ad2a5db6138d`  
**Derivations blob:** `16f721ea85638b32cde27b20ead61365df38d078`  
**Segmentations blob:** `b1db231a4427de06992cbf590abc6326188dfc5b`  
**Repository README declaration:** English; source Wikipedia; CC BY-SA 3.0.

A direct content inspection found:

### `eng.derivations.tsv`
- 225,131 headerless data rows.
- 222,942 unique source-target word pairs.
- 2,189 repeated source-target pair rows.
- Four columns: source form, target form, POS transition, and affix string.
- POS transition values include a substantial set with unknown `U` tags (including U:N, U:U, U:ADJ, U:V and other variants).
- Some pairs require semantic/etymological review rather than automatic morphological acceptance; for example, the first row is `moon` → `month` tagged N:N with `-th`.

The raw UniMorph file has 225,131 data rows and 222,942 unique source-target pairs. This pass did not establish an exact row-for-row match against the MorphyNet artifact. Boku's existing scoped feature-readiness report records 222,638 shared directed pairs and says MorphyNet has one additional pair, while this raw-file count is 304 pairs higher than that reported shared-pair count. The counts therefore describe different or incompletely reconciled comparison scopes. The older report's statement that every UniMorph pair occurs in MorphyNet must not be generalized to this raw snapshot until the pinned payloads and normalization/filtering steps are rerun side by side. The upstream history and matching 225,131-row counts support a shared-lineage warning, but not an exact overlap claim in this pass. Do not add the two source row counts or treat them as independent corroboration.

### `eng.segmentations`
- 649,594 data rows in the inspected file.
- Four tab-separated columns: lemma, surface form, UniMorph feature bundle, and segmentation.
- It includes repeated forms across POS/feature bundles and many rows with `-` (no segmentation), so 649,594 is a paradigm/form-row count, not unique vocabulary.
- This local file count differs greatly from the UniMorph website's currently displayed English count of 115,523 forms and 22,765 paradigms. The website count and repository file may reflect different snapshots, definitions or generated artefacts; pin and reconcile before use.

### Boku recommendation
- Keep UniMorph's inflectional forms as a possible inflection cross-check, not new WordCards.
- Keep `eng.derivations.tsv` out of accepted family links until its overlap with MorphyNet is quantified and unknown-POS / questionable edges are triaged.
- Record the README's CC BY-SA 3.0 declaration and preserve attribution/share-alike obligations if data are adapted or redistributed.
- Do not infer independent provenance from the UniMorph project name: the derivational row count strongly suggests a duplicate or closely related representation of MorphyNet's already-audited English relationship pool.

**Assessment:** `inflection_file_candidate_pending_snapshot_reconciliation; derivations_duplicate_lineage_suspected; no_import`. No data were imported. No changes to `main` or the live site.

## Sources
- UniMorph English repository: https://github.com/unimorph/eng
- UniMorph current language statistics: https://unimorph.github.io/
- UniMorph project overview: https://unimorph.github.io/software/


### Reconciliation with Boku's existing pinned audit

The existing source manifest pins the same UniMorph English file blobs inspected here (derivations blob `16f721ea85638b32cde27b20ead61365df38d078`; segmentations blob `b1db231a4427de06992cbf590abc6326188dfc5b`) at repository commit `66e0e9e8e2dcd196da081a25a48e5c1fe3d8b49b`. Boku's existing feature-readiness report records 33,496 in-scope UniMorph segmentation rows, including two malformed field-count rows, after target-scope filtering. That is not inconsistent with the raw file's 649,594 rows, but the scope filter must remain explicit.

The unresolved discrepancy is now stated explicitly: the raw UniMorph TSV contains 222,942 unique source-target pairs, while the existing Boku report describes 222,638 shared directed pairs and one additional MorphyNet pair. The raw-vs-shared difference is 304 pairs, not 303. No explanation (normalization, filtering, snapshot drift, or another cause) has been demonstrated. Preserve these as separate observations and rerun the comparison against the exact pinned MorphyNet and UniMorph payloads before publishing an overlap percentage or claiming complete pair containment.
