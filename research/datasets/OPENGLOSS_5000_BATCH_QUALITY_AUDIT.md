# OpenGloss 5,000-candidate batch: quality and provenance audit

Date: 2026-12-18  
Research branch: `research/dataset-integration-2026-12-12`  
Workflow run: [50205663445](https://github.com/Bukoooooo/Boku/actions/runs/50205663445)  
Batch artifact: `boku-opengloss-review-candidates-5000`

## Scope and result

The workflow generated 5,000 unique single-word candidate headwords from the pinned OpenGloss v1.3 source. Every exported record has at least one extracted definition, at least one supported part of speech, at least one relationship-evidence record, and the status `unreviewed_candidate_not_approved`. The export is a research artifact only. No production vocabulary or family data was changed.

The full available pool is 118,683 new single-word candidates with both an extractable definition and supported POS. The batch is not a list of 5,000 verified words or approved definitions.

## Definition-screen results

The latest aggregate screen compared OpenGloss definitions with OEWN glosses for exact headword and matching POS:

- 44,215 candidates had an exact OEWN POS match.
- 18,641 had best informative-token Jaccard overlap >= 0.25.
- 18,162 had overlap from 0.10 to < 0.25.
- 7,412 had overlap < 0.10 or no comparable gloss tokens.
- 74,244 had no exact OEWN POS match.

This is weak triage only. The highest score is selected across all available definitions and matching-POS glosses, so it does not establish sense alignment. OEWN absence is not evidence that a candidate is invalid.

## Sample audit of the exported 5,000

A local structural and text-pattern scan found:

- 5,000 unique headwords, no missing definitions, no missing POS, no multiword headwords.
- All 5,000 carry the required unapproved review status.
- 23 records contain at least one phrase matched by a deliberately broad warning scan for terms such as “not applicable”, “unknown”, or “placeholder”. Most are legitimate definitions that happen to use those words, so this is not a count of errors.
- Clear review examples include a bare `Not applicable` definition for `helpfully`, POS-disclaimer text embedded as a definition for `subscriber` and `penetrating`, and a “generic placeholder name” gloss for `jacking`.

These examples confirm that the batch needs definition-level screening. A string being non-empty is not sufficient evidence of a usable dictionary definition. The next exporter revision should flag, not silently delete, placeholder-only definitions, POS-disclaimer text, etymology-only text, and mixed valid/invalid definition lists. It should preserve the original source text for reviewer inspection.

## Morphology evidence interpretation

The aggregate audit reports separate exact-direction and reverse-direction typed matches. In the current definition screen, 496 candidates had exact-direction POS-matched derivation evidence to a Boku vocabulary word and 42 to a curated family word; reverse-direction counts were 2,579 and 84 respectively among candidates with exact OEWN POS. The exporter also retains weaker OpenGloss-only typed edges and undirected pair overlap separately.

MorphyNet's derivational schema is directional: source word -> target word, with source POS and target POS. The English derivation file is a per-language six-field TSV (source word, target word, source POS, target POS, morpheme, type/affix-position field); the implementation's use of the first four fields is consistent with the published schema. POS symbols include N, V, J, and R. Keep exact and reversed direction separate. MorphyNet is evidence, not automatic approval of a Boku learner-facing family link.

## Provenance correction required

The candidate manifest records the MorphyNet repository and pinned private mirror revision, but should also explicitly record MorphyNet's **CC BY-SA 3.0** licence and the resource citation/attribution. The OpenGloss and OEWN licence entries do not replace MorphyNet's separate terms. Keep the MorphyNet licence separate from the eight-dataset `source_license_register.json`, whose scope is intentionally limited to those eight mirrored collections.

## Next quality gates

1. Add auditable definition-quality flags to each candidate record and aggregate counts to the manifest.
2. Review inflection/lemma exclusion and POS-specific edge cases before increasing batch size.
3. Preserve exact-direction, reverse-direction, undirected corroboration, and OpenGloss-only evidence as distinct labels.
4. Add complete MorphyNet attribution and CC BY-SA 3.0 to candidate artifact provenance.
5. Keep all exports research-only until human review approves headwords, definitions, POS, and family links independently.

## References

- MorphyNet repository and data schema: https://github.com/kbatsuren/MorphyNet
- MorphyNet paper: https://aclanthology.org/2021.sigmorphon-1.5/
- OpenGloss v1.3 source: https://huggingface.co/datasets/mjbommar/opengloss-v1.3-dictionary
- Open English WordNet: https://github.com/globalwordnet/english-wordnet


## Exporter quality-control update

The research-branch exporter now adds a non-destructive `definition_quality` object to every candidate. It preserves all source definitions and flags obvious patterns:

- placeholder or missing-definition text;
- part-of-speech disclaimer text;
- etymology-led text that needs review;
- mixed lists containing both flagged and unflagged definitions;
- records where every definition is flagged.

The manifest now reports record-level flag counts and explains that an unflagged record is not thereby validated. MorphyNet provenance now includes its upstream repository, CC BY-SA 3.0 licence, paper citation, and paper URL. Unit tests were added for these flags, and the regex patterns were checked against representative positive and negative examples.


## Follow-up correction: pattern precision and verification status

The first committed definition-flag implementation had two defects found during source inspection: regex word-boundary escapes were over-escaped, and the POS-disclaimer pattern could misclassify a positive statement such as “This word is a noun.” Both were corrected. The current pattern flags negative POS disclaimer wording without treating that positive POS statement as a disclaimer. A separate non-destructive phrase flag now catches embedded wording such as “generic placeholder name,” not only definitions consisting solely of “placeholder.”

Regression tests were added for embedded placeholder wording and the positive POS statement. Representative regex cases were executed locally and produced the expected outcomes. This is a targeted pattern check, **not** a full Python test-suite or workflow pass.

Commits:
- Exporter pattern correction: `de0362c99d353c5f92e1fbf70129859d0e0490ac`
- Regression tests: `630c36dd572fd74c2eae7ab0780438fbab0a2269`

No GitHub Actions push run is currently associated with the latest test commit. The repository connector available in this session can inspect and rerun existing runs, but does not expose a workflow-dispatch action. The updated exporter must still be run through the validated GitHub Actions workflow before a new candidate artifact can be considered verified.


## Retrospective pattern scan of the existing 5,000-record artifact

The previously generated artifact was scanned locally using the corrected pattern rules. This scan does **not** regenerate the artifact or verify the updated exporter workflow. It gives an estimate of how many records the new non-destructive flags would send to review:

- 8 of 5,000 records matched at least one warning pattern.
- 1 record had a placeholder-only definition (helpfully).
- 4 records contained placeholder wording within a definition (jacking, tokenization, vars, lx).
- 2 records contained POS-disclaimer wording (articulatory, interjection).
- 1 record had an etymology-led definition (programmer).

These are review flags, not confirmed errors. A legitimate technical definition may mention a placeholder, and an etymology-led definition may be useful as supplementary information. The flag is deliberately non-destructive and leaves source text intact. The old artifact itself does not contain the new definition_quality field; these counts are a retrospective scan only.


## Verified regenerated batch: workflow run #54

Date: 2026-12-18  
Workflow: https://github.com/Bukoooooo/Boku/actions/runs/50226659341  
Artifact: `boku-opengloss-review-candidates-5000` (artifact ID `17196457008`)  
Validated source commit: `c595596891d316a4702de2af60a74270c3081052`

The validated workflow completed successfully, including all parser, reconciliation, definition-screen, and candidate-export tests. The refreshed artifact was downloaded and inspected locally.

Structural checks:
- Exactly 5,000 records and 5,000 unique normalized headwords.
- No missing definitions or supported POS.
- All 5,000 records retain `unreviewed_candidate_not_approved`.
- Every record has relationship evidence; none is approved for production.
- Priority tiers: 0 = 43, 1 = 507, 2 = 69, 3 = 3,076, 4 = 240, 5 = 1,065.
- Definition-screen labels: higher token overlap = 2,617; moderate = 1,150; no exact OEWN POS match = 796; weak/no token overlap = 437.

The refreshed non-destructive definition flags matched 8 records:
- `helpfully`: one placeholder-only definition (“Not applicable”).
- `articulatory` and `interjection`: POS-disclaimer wording.
- `jacking`, `tokenization`, `vars`, and `lx`: embedded placeholder wording. These are warnings, not necessarily invalid definitions.
- `programmer`: an etymology-led definition needing review.

Evidence labels across the batch: OpenGloss typed-edge only = 5,605; OpenGloss/MorphyNet undirected pair overlap = 4,136; reverse-direction typed POS matches = 3,278; exact-direction typed POS matches = 606. These are relationship-evidence rows, not counts of unique words or approved links. Keep the evidence categories distinct.

The prior “not yet verified” notes above describe the state at the time they were written. They are superseded for this batch by the successful run #54 and the local structural inspection documented here. The artifact remains a research-only candidate batch, not a production-ready vocabulary import.


## Verified regenerated batch: workflow run #57, with lexical-quality screening

Date: 2026-12-18  
Workflow: https://github.com/Bukoooooo/Boku/actions/runs/50228429474  
Artifact: `boku-opengloss-review-candidates-5000` (artifact ID `17196204086`)  
Validated source commit: `bffd4605147534303e6ee6281307b5fe2d5357ce`

The complete validated workflow passed all 18 steps, including extraction/filtering tests, OEWN schema inspection and cross-check, definition-quality tests and screen, candidate-export tests, export, and artifact uploads. The refreshed artifact was downloaded and inspected locally.

Structural checks:
- Exactly 5,000 records and 5,000 unique normalized headwords.
- No missing definitions, supported POS, or relationship-evidence records.
- All 5,000 records retain `unreviewed_candidate_not_approved`.
- Manifest status is `research_only_unreviewed_not_for_production_import`.
- Priority tiers remain: 0 = 43, 1 = 507, 2 = 69, 3 = 3,076, 4 = 240, 5 = 1,065.
- Definition-screen labels: higher token overlap = 2,617; moderate = 1,150; no exact OEWN POS match = 796; weak/no token overlap = 437.

New lexical-quality screening:
- 41 of 5,000 records carry at least one non-destructive lexical review flag.
- 37 short headwords (normalized length of three characters or fewer) carry `short_headword_review`.
- 4 records with six or more distinct POS labels carry `unusually_broad_pos_set_review`.
- These records are retained in the batch. The flags request review; they do not establish that a headword or POS is invalid.

Definition-quality flags remain present and preserve source definitions:
- 8 records have mixed flagged and unflagged definitions.
- 4 records contain placeholder wording within a definition.
- 2 contain POS-disclaimer wording.
- 1 contains a placeholder-only or missing-definition pattern.
- 1 has an etymology-led definition warning.
These are overlapping warning categories, not confirmed error counts. The records are not silently removed or rewritten.

The manifest includes separate OpenGloss, OEWN, and MorphyNet provenance. MorphyNet is identified with its CC BY-SA 3.0 licence and Batsuren et al. attribution. Relationship evidence remains evidence for human review, not an approved family link.

This run supersedes the earlier “not yet verified” notes for the regenerated artifact and verifies the lexical-quality fields and manifest. It does not validate every word, definition, POS, or relationship, and it does not authorize production import.

## Verified 25,000-candidate export with relationship-evidence separation: workflow run #61

Date: 2026-12-18  
Workflow: https://github.com/Bukoooooo/Boku/actions/runs/50233681403  
Artifact: `boku-opengloss-review-candidates-25000` (artifact ID `17198793709`)  
Validated source commit: `1b39dcfb4c2bcf192c69e0476f4ec5d100223dac`

The validated workflow completed successfully, including extraction/filtering tests, OEWN schema inspection and cross-check, definition-quality tests and screen, candidate-export tests, export, and artifact uploads. The artifact ZIP was downloaded and inspected locally. It contains two JSONL files and a manifest.

The 25,000 requested records were partitioned by whether they have extracted relationship evidence:

- `boku-opengloss-review-candidates.jsonl`: 16,988 unique records. Every record has non-empty relationship evidence to an existing Boku vocabulary word or curated family word.
- `boku-opengloss-standalone-candidates.jsonl`: 8,012 unique records. Every record has an empty relationship-evidence list. These are standalone vocabulary candidates, not family-linked candidates.
- No normalized headwords overlap between the two files; together they contain 25,000 unique records.
- All 25,000 records have definitions, supported POS, and `review_status: unreviewed_candidate_not_approved`. No record is approved for production.

The linked batch priority tiers are: 0 = 43, 1 = 507, 2 = 69, 3 = 3,076, 4 = 240, 5 = 13,053. The standalone file contains the 8,012 tier-6 records, which were selected through dictionary/gloss screening rather than extracted family or derivational evidence.

Quality flags are retained separately for the two files. The linked batch has 287 records with lexical-quality flags (262 short-headword flags and 27 broad-POS flags; categories can overlap) and 31 records with definition-text warning flags. The standalone batch has 109 records with lexical-quality flags (108 short-headword flags and 2 broad-POS flags; categories can overlap) and 7 records with definition-text warning flags. These are non-destructive review flags, not confirmed errors; original source definitions are preserved.

The manifest records the available source pools, file partition, requested batch size, source revisions, licences, and attribution. It reports 16,988 available relationship-evidence candidates and 101,695 standalone candidates in the broader filtered pool; only the 8,012 standalone records needed to complete the 25,000-record requested export were included in this artifact.

This split corrects the earlier run #58 presentation, where 8,012 records without relationship evidence were mixed into the same candidate file as evidence-backed records. Do not describe all 25,000 as family-linked: the evidence-backed set is 16,988, while 8,012 are standalone. The workflow and artifact remain research-only. Relationship evidence is not approval of a Boku family link, and no production vocabulary or family data was changed.

### Evidence-strength breakdown of the run #61 linked file

A further local inspection grouped the 16,988 linked candidate records by their strongest available relationship evidence. This is a record-level count, not an edge count:

- 3,695 have at least one direction- and endpoint-POS-matched MorphyNet relation (exact or reverse direction).
- 1,053 have an OpenGloss/MorphyNet undirected pair overlap but no direction- and endpoint-POS-matched relation.
- 12,240 have OpenGloss typed-edge evidence only, with no matching MorphyNet pair or typed relation.

These categories are mutually exclusive under the strongest-evidence grouping above and sum to 16,988. The 3,695 strict typed records still require human review; exact and reverse directions remain different, and neither is an automatically approved family link. The 1,053 undirected overlaps corroborate a lexical pair but do not establish direction or endpoint POS. The 12,240 OpenGloss-only records rely on a single synthetic dataset's typed relationship assertions and should be treated as lower-confidence candidates. Do not describe the entire 16,988 as independently corroborated by MorphyNet.


## Verified evidence-strength fields in exported records: workflow run #63

Date: 2026-12-18  
Workflow: https://github.com/Bukoooooo/Boku/actions/runs/50240033718  
Artifact: `boku-opengloss-review-candidates-25000` (artifact ID `17200769218`)  
Validated source commit: `68e5bb4a5c09c0738297394d9ff5913c2c4657cd`

The full validated workflow passed all steps, including extraction/filtering, OEWN schema inspection and cross-check, definition-quality tests and screen, candidate-export tests, export, and artifact uploads. The ZIP was downloaded and inspected locally. It contains the two JSONL candidate files and the manifest.

The new `relationship_evidence_assessment` object is present in every record and retains both a machine-readable `strength` label and an explanatory interpretation, alongside boolean indicators for the underlying evidence types.

Local structural verification:
- Linked file: 16,988 unique records; every record has non-empty relationship evidence and `review_status: unreviewed_candidate_not_approved`.
- Standalone file: 8,012 unique records; every record has an empty relationship-evidence list and `review_status: unreviewed_candidate_not_approved`.
- No normalized headwords overlap between the files.
- All 25,000 records have definitions and supported POS.
- The manifest's evidence-strength counts match the record-level labels exactly.

Mutually exclusive strongest-evidence labels in the linked file:
- `morphynet_direction_and_endpoint_pos_match`: 3,695 records.
- `morphynet_undirected_pair_overlap_only`: 1,053 records.
- `opengloss_typed_edge_only`: 12,240 records.

All 8,012 standalone records carry `no_relationship_evidence`. The manifest records 16,988 relationship-evidence candidates and 101,695 standalone candidates in the broader filtered pool; 8,012 standalone records are exported separately to complete the requested 25,000-record batch.

The underlying per-edge relationship evidence remains intact, including exact versus reverse direction. The new strongest-evidence label does not approve a relationship. The strict MorphyNet category is corroboration at the direction and endpoint-POS level, not a substitute for human lexical review. MorphyNet and UniMorph share upstream lineage, so this should not be overstated as wholly independent confirmation.

The artifact remains research-only. No production vocabulary, family links, or live application data were changed.
