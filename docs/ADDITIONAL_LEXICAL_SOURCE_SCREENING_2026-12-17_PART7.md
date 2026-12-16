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

The 225,131-row file exactly matches the 225,131-row MorphyNet English derivation export after a transparent column normalization: UniMorph POS tags `ADJ`/`ADV` map to MorphyNet `J`/`R`; leading/trailing hyphens encode suffix/prefix and are removed from the affix string; and the resulting six fields (source, target, source POS, target POS, affix, affix type) match **all 225,131 rows**, with zero unmatched rows on either side. The 222,942 unique source-target pairs also match exactly. This establishes that the UniMorph derivation file is a reformat of the pinned MorphyNet derivation export, not an independent dataset and not an additional 225k relations. Never add the two row counts or treat them as independent corroboration.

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

There is one count that needs reconciliation before quoting exact derivation overlap: the direct raw TSV count above yields 222,941 unique source-target pairs, while the existing Boku report states 222,638 directed pairs in its normalized comparison. The 303-pair difference may reflect normalization or eligibility filters, but that has not been proven in this pass. Preserve both as differently scoped observations and rerun the comparison against the pinned MorphyNet artifact before using an exact overlap percentage or declaring all raw pairs identical.
