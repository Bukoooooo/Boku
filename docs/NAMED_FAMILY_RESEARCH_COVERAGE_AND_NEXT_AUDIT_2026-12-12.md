# Named-family research coverage and next audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Status:** Research coverage index only. No graph edges, seed memberships, POS assignments, human decisions, approvals, or production data were changed.

## Coverage status

The 31 named-family seed groups now have an associated case-study or boundary-research note. The 40 curated `word-families.json` groups are a different set: 16 anchors overlap with the 31 named seeds, leaving 24 curated-only families. All 24 curated-only families now have source-led case-study coverage: differ and inform are covered in the existing form-family notes; entrepreneur, hope, kind, perform, and predict are covered in [curated-family extension case studies](CURATED_FAMILY_EXTENSION_CASE_STUDIES_2026-12-12.md); rely, responsible, succeed, vary, and wonder are covered in [the second extension batch](CURATED_FAMILY_EXTENSION_CASE_STUDIES_2_2026-12-12.md). The final six (believe, explain, know, science, strong, train) are covered in [the fourth extension batch](CURATED_FAMILY_EXTENSION_CASE_STUDIES_4_2026-12-12.md). This means each group has received an initial source-led historical/morphological review; it does **not** mean every individual lemma, POS, sense, immediate base, or graph edge has been fully validated.

The primary ledger remains `data/research/named_family_external_evidence.json`. It contains 31 evidence-note groups. Every `human_decision` remains `pending`. The notes distinguish English derivation, inflection/participial forms, historical borrowing, shared etymological roots, compounds, blends, and semantic/lexical relatedness.

A separate direct audit of the active Boku vocabulary found **148 of 332** expected named-family lemmas present and **184 absent**. Of the 184 missing forms, 28 occur in curated `word-families.json` membership groups and 156 occur in neither the active vocabulary nor those curated groups. All 148 present forms have POS metadata, but only two have morphology metadata marked verified (*beautiful*, *beautifully*). Across all 11,422 metadata records, those are the only two with a verified morphology object. Separately, `word-metadata.json` contains 557 metadata-only entries absent from active vocabulary, while no active vocabulary word lacks a metadata record. The earlier exploratory graph audit reported **328/332** named-family forms present in the research graph; this is a different coverage measure because the graph includes source-derived candidates that are not active dictionary entries. A separate scan of all 40 curated family groups found **66 of 254 unique curated words** absent from the active vocabulary, five of which still have POS metadata. The full lists are in the [Boku lexical/POS coverage audit](BOKU_NAMED_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md). A machine-readable joined snapshot of 483 unique named-seed and curated-family words is available at `data/research/word_family_lexical_coverage_audit.json`; it records active vocabulary presence, POS metadata, morphology verification status, family memberships, and pending review status. The five curated words with metadata but no vocabulary row are isolated in [the metadata-only curated-word review queue](BOKU_METADATA_ONLY_CURATED_WORD_REVIEW_QUEUE_2026-12-12.md). See the [lexical/POS coverage audit](BOKU_NAMED_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md). See [Boku named-family lexical and POS coverage audit](BOKU_NAMED_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md). This is a coverage diagnostic, not an import recommendation.

## Case-study index

| Seed family | Research note |
|---|---|
| separate | [Separate family boundary case study](SEPARATE_FAMILY_BOUNDARY_CASE_STUDY_2026-12-12.md) |
| necessary | [Named-family boundary follow-up](NAMED_FAMILY_BOUNDARY_FOLLOWUP_2026-12-12.md) |
| beauty | [Beauty and happy morphology case studies](WORD_FAMILY_MORPHOLOGY_CASE_STUDIES_2026-12-12.md) |
| happy | [Beauty and happy morphology case studies](WORD_FAMILY_MORPHOLOGY_CASE_STUDIES_2026-12-12.md) |
| act | [Act / produce / connect case studies](ACT_PRODUCE_CONNECT_FAMILY_CASE_STUDIES_2026-12-12.md) |
| produce | [Act / produce / connect case studies](ACT_PRODUCE_CONNECT_FAMILY_CASE_STUDIES_2026-12-12.md) |
| connect | [Act / produce / connect case studies](ACT_PRODUCE_CONNECT_FAMILY_CASE_STUDIES_2026-12-12.md) |
| create | [Create / creation / creative case study](CREATE_CREATION_CREATIVE_FAMILY_CASE_STUDY_2026-12-12.md) |
| different | [Differ / different / differentiate case study](DIFFER_DIFFERENT_DIFFERENTIATE_FAMILY_CASE_STUDY_2026-12-12.md) |
| educate | [Educate / education case study](EDUCATE_EDUCATION_FAMILY_CASE_STUDY_2026-12-12.md) |
| nation | [Nation / national / international case study](NATION_NATIONAL_INTERNATIONAL_FAMILY_CASE_STUDY_2026-12-12.md) |
| possible | [Possible / possibility / impossible case study](POSSIBLE_POSSIBILITY_IMPOSSIBLE_FAMILY_CASE_STUDY_2026-12-12.md) |
| value | [Value / valuable / evaluate case study](VALUE_VALUABLE_EVALUATE_FAMILY_CASE_STUDY_2026-12-12.md) |
| employ | [Employ / employment / employee case study](EMPLOY_EMPLOYMENT_EMPLOYEE_FAMILY_CASE_STUDY_2026-12-12.md) |
| decide | [Decide / decision / decisive case study](DECIDE_DECISION_DECISIVE_FAMILY_CASE_STUDY_2026-12-12.md) |
| move | [Move / movement / movable case study](MOVE_MOVEMENT_MOVABLE_FAMILY_CASE_STUDY_2026-12-12.md) |
| form | [Form / formal / formation case study](FORM_FORMAL_FORMATION_FAMILY_CASE_STUDY_2026-12-12.md) |
| use | [Use / useful / useless case study](USE_USEFUL_USELESS_FAMILY_CASE_STUDY_2026-12-12.md) |
| care | [Care / careful / careless case study](CARE_CAREFUL_CARELESS_FAMILY_CASE_STUDY_2026-12-12.md) |
| help | [Help / helpful / helpless case study](HELP_HELPFUL_HELPLESS_FAMILY_CASE_STUDY_2026-12-12.md) |
| govern | [Govern / government / governance case study](GOVERN_GOVERNMENT_GOVERNANCE_FAMILY_CASE_STUDY_2026-12-12.md) |
| organize | [Organize / organization / reorganize case study](ORGANIZE_ORGANIZATION_REORGANIZE_FAMILY_CASE_STUDY_2026-12-12.md) |
| communicate | [Communicate / communication case study](COMMUNICATE_COMMUNICATION_FAMILY_CASE_STUDY_2026-12-12.md) |
| develop | [Develop / development / redevelop case study](DEVELOP_DEVELOPMENT_REDEVELOP_FAMILY_CASE_STUDY_2026-12-12.md) |
| manage | [Manage / management / manager case study](MANAGE_MANAGEMENT_MANAGER_FAMILY_CASE_STUDY_2026-12-12.md) |
| play | [Play / playful / replay case study](PLAY_PLAYFUL_REPLAY_FAMILY_CASE_STUDY_2026-12-12.md) |
| work | [Work / worker / workable case study](WORK_WORKER_WORKABLE_FAMILY_CASE_STUDY_2026-12-12.md) |
| run | [Run / runner / rerun case study](RUN_RUNNER_RERUN_FAMILY_CASE_STUDY_2026-12-12.md) |
| read | [Read / readable / reread case study](READ_READABLE_READER_FAMILY_CASE_STUDY_2026-12-12.md) |
| write | [Write / writer / rewrite case study](WRITE_WRITER_REWRITE_FAMILY_CASE_STUDY_2026-12-12.md) |
| learn | [Learn / learner / learning case study](LEARN_LEARNER_LEARNING_FAMILY_CASE_STUDY_2026-12-12.md) |

## Cross-family rules reinforced by the research

1. **Do not infer direct English derivation from shared Latin roots.** Borrowings such as *creation*, *creator*, *education*, *educator*, *connection*, *movement*, *decision*, *possibility*, *information*, and *formation* may share historical roots with English verbs/adjectives without being formed from those modern English lemmas.
2. **Record the immediate base, not just the family root.** Examples include *readable → readability*, *connective → connectivity*, *manageable → manageability*, *educational → educationally*, and *valuable → valuably*.
3. **Separate borrowing from productive modern morphology.** Some entries have both historical borrowing and later synchronic reanalysis; preserve both with source and date rather than overwriting the historical path.
4. **Treat participles as typed forms.** Examples include *uneducated*, *unwritten*, *unmoved*, *undeveloped*, *underdeveloped*, *undecided*, and *unconnected*. Do not silently promote every participle to a new derivational lemma.
5. **Preserve competing analyses.** Examples include *unhappily* (un- + happily or unhappy + -ly), *invaluable* (two different sense histories), *beautification* (competing immediate-base analyses), *reorganization* (French borrowing or native formation), and *disconnect* (possibly a back-formation from disconnection).
6. **Keep compounds and blends distinct.** Examples include *playmate*, *workman*, *workaholic*, *caretaker*, *caregiver*, and *handwritten*.
7. **Preserve POS and sense.** Identical spellings such as *care* noun/verb, *use* noun/verb, *play* noun/verb, *work* noun/verb, *read* noun/verb, and *recreate* with distinct senses must not collapse into one node without sense-aware modeling.

## Next validation queue

See [Curated family relation-type review](CURATED_FAMILY_RELATION_TYPE_REVIEW_2026-12-12.md) for a synthesis of how the 40 flat curated groups mix direct derivation, inflection, borrowing, compounds, blends, and technical forms, with a proposed layered WordCard presentation.

The next phase should move beyond broad family narratives and validate individual seed lemmas against exact lexical rows, POS, sense, and source evidence. It must also prioritize the 184 missing Boku vocabulary forms without assuming that every missing form belongs in the active dictionary. Priority items currently marked for additional direct lexical/POS checks include:

- **necessary:** *necessitous*, *necessitously*, and *unnecessariness*; preserve the correction that shared Latin *necessitas* does not establish an English *necessity → necessitate* edge.
- **beauty / happy:** settle the immediate base for *beautification* only if a source supports it; retain both analyses of *unhappily*.
- **create:** distinguish both senses of *recreate/recreation* and keep *procreate* direction unresolved where sources disagree.
- **different:** verify exact lexical/POS rows for *differently* and lexicalized participial adjectives.
- **educate:** check exact source/POS rows for *educationally* and *re-education*.
- **nation:** check *multinationally*, *nationalistic*, *internationalist*, and *denationalization* immediate-base/POS records.
- **value:** verify *valuably* and *evaluator*; retain the two sense-specific histories of *invaluable*.
- **employ:** verify *employable*, *employability*, and *reemployment* at the lexical-row level.
- **decide:** verify *decisional* and the exact POS/senses of adverbial and nominal derivatives.
- **move:** verify *movability* and the immediate bases for *immovably* and related abstract nouns.
- **form:** verify *formality*, *formalization*, *transformative*, and any remaining prefixal family items against exact sources.
- **use:** verify *usability*, *unusable*, *reusability*, *disuse*, and *reuse* with POS/sense distinctions.
- **care / help:** verify remaining adverbial and abstract-noun derivatives against direct lexical rows.
- **govern / organize:** verify *governmentally*, *ungovernability*, *organizationally*, and the competing *reorganization* analyses.
- **communicate:** verify *communicatively*, *telecommunicate*, and *telecommunicator*; do not infer them from telecommunication.
- **develop / manage:** verify *developmentally*, *managerially*, and exact POS/senses of participial adjectives.
- **play / work:** verify *playfully*, *playfulness*, *playability*, *workability*, *workwoman*, and *workless*.
- **run / read / write / learn:** verify *runny* and *underrun* sense records, *readably*, *unread*, *underwriting*, and *learnability/learnedness*.
- **connect / produce:** retain *reconnection* as re- + connection; verify any remaining *connectable* and reproductive adjective spellings against the Boku lexical dataset.

This queue is a research priority list, not an approval list. The primary evidence ledger's 31 human decisions remain pending until explicit human adjudication.


## 2026-12-12 targeted lexical/POS follow-up completion

The priority-form checks listed above have since been completed in the following research notes: necessary; beauty/happy/create/differ/differ/educate; produce reproductive derivatives; form; connect/produce; read/write/run; act/separate/possible dataset reconciliation; participial POS/sense reconciliation; and the nation-family follow-up for *multinationally*, *nationalistic*, *internationalist*, and *denationalization*. See `LEXICAL_POS_VALIDATION_PROGRESS_2026-12-12.md` for the report index and exact Boku presence/POS results. These targeted batches do not constitute exhaustive source validation of every one of the 483 spellings, and all 31 primary evidence-ledger human decisions remain pending.
