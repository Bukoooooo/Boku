# Lexical/POS validation progress

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Purpose:** Durable handoff index for the move from broad named-family case studies to exact spelling, POS, sense, and immediate-base checks.  
**Status:** Research-only. No production vocabulary, POS metadata, graph edges, approvals, or `main` changes.

## Completed targeted spot-check batches

| Batch | Research note |
|---|---|
| Employ / decide / move | `EMPLOY_DECIDE_MOVE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Employable / employability / reemployment | `EMPLOY_FAMILY_EMPLOYABLE_EMPLOYABILITY_REEMPLOYMENT_SPOT_CHECK_2026-12-12.md` |
| Decide: decisional / decisively / decisiveness | `DECIDE_FAMILY_DECISIONAL_ADVERB_NOUN_DERIVATIVES_SPOT_CHECK_2026-12-12.md` |
| Decide / move remaining lexical/POS gaps | `DECIDE_MOVE_REMAINING_LEXICAL_POS_GAPS_SPOT_CHECK_2026-12-12.md` |
| Govern / organize | `GOVERN_ORGANIZE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Learn | `LEARN_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Play / work | `PLAY_WORK_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Use | `USE_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Care / help | `CARE_HELP_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Nation | `NATION_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |

| Nation-family follow-up | `NATION_FAMILY_MULTINATIONAL_NATIONALISTIC_INTERNATIONALIST_DENATIONALIZATION_SPOT_CHECK_2026-12-12.md` |
| Value | `VALUE_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Value adverb/agent forms | `VALUE_FAMILY_VALUABLY_EVALUATOR_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Communicate / develop / manage | `COMMUNICATE_DEVELOP_MANAGE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Connect / produce | `CONNECT_PRODUCE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Produce reproductive derivatives | `PRODUCE_REPRODUCTIVE_DERIVATIVES_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Read / write / run | `READ_WRITE_RUN_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Form | `FORM_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Beauty / happy / create / differ / educate | `BEAUTY_HAPPY_CREATE_DIFFER_EDUCATE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Necessary | `NECESSARY_FAMILY_LEXICAL_SPOT_CHECK_2026-12-12.md` |
| Separate curated derivatives | `SEPARATE_CURATED_DERIVATIVES_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Possible remaining derivatives | `POSSIBLE_FAMILY_REMAINING_DERIVATIVES_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` |
| Entrepreneur curated family | `ENTREPRENEUR_FAMILY_CURATED_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Hope curated family | `HOPE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Kind curated family | `KIND_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Perform curated family | `PERFORM_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Inform curated family | `INFORM_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Predict curated family | `PREDICT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Responsible curated family | `RESPONSIBLE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Succeed curated family | `SUCCEED_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Vary curated family | `VARY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Wonder curated family | `WONDER_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Science / strong / train families | `SCIENCE_STRONG_TRAIN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Friend / comfort curated families | `FRIEND_COMFORT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Accept / apply curated families | `ACCEPT_APPLY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |
| Appear / believe / explain / rely families | `APPEAR_BELIEVE_EXPLAIN_RELY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` |

The reports above address the high-priority examples in `NAMED_FAMILY_RESEARCH_COVERAGE_AND_NEXT_AUDIT_2026-12-12.md`. They are targeted checks, not a claim that every member of every named family has been exhaustively reviewed.

## Active-dataset reconciliation

`LEXICAL_POS_SPOT_CHECK_BOKU_DATASET_RECONCILIATION_2026-12-12.md` reconciles 65 unique spellings from the employ/decide/move, govern/organize, learn, play/work, and use notes against the exact active vocabulary and POS metadata snapshot:

- 14 present in active vocabulary, all 14 with POS metadata.
- 51 absent from active vocabulary, with no POS metadata entry in that snapshot.

Additional family reports separately reconcile their checked spellings against the same active dataset. A source-attested form absent from Boku remains a research candidate, not a current dictionary item. Do not create a searchable WordCard target or graph edge for an absent form without a separate inclusion and human-review decision.

## Follow-up queue

The next pass should widen each spot-check from the listed priority examples to the remaining individual lemmas in the 31 named-family evidence ledger. Prioritize:

1. **Full row-level coverage:** completed for all 332 named-seed lemmas and 254 curated-group words (483 unique spellings) in `FULL_NAMED_AND_CURATED_LEXICAL_COVERAGE_REVALIDATION_2026-12-12.md`; zero differences from the machine audit.
2. **Remaining produce derivatives:** completed in `PRODUCE_REPRODUCTIVE_DERIVATIVES_LEXICAL_POS_SPOT_CHECK_2026-12-12.md`. The note verifies all five spellings separately, records the competing immediate-base analyses for *reproductive*, and preserves the distinct *reproductible* / *reproduceable* spellings. Exact Boku lookup found only `reproduction#noun` active among the five; the other four are absent from active vocabulary and POS metadata.
3. **Necessary family:** extend beyond the current *necessitous*, *necessitously*, and *unnecessariness* review to all remaining family members, retaining the correction that shared Latin *necessitas* does not establish a modern English *necessity → necessitate* edge.
4. **Act / separate / possible:** exact active-vocabulary/POS reconciliation is complete in `ACT_SEPARATE_POSSIBLE_ACTIVE_DATASET_POS_RECONCILIATION_2026-12-12.md` (20/24 present; all active rows have POS metadata).
5. **Sense-aware participles:** targeted check for *educated, differentiated, unread, underwritten,* and *recreated* completed in `PARTICIPIAL_FORMS_POS_SENSE_RECONCILIATION_2026-12-12.md`. Expand to remaining participial candidates in later passes; note Boku currently records `differentiated` as adjective only, while the external entry also has the verb-form POS.
6. **Coverage audit integrity:** completed for the current 483-word union across all 31 named groups and 40 curated groups; stored audit metrics and every row-level membership/status/POS field match the recomputation exactly.

## Non-negotiable review rules

- Keep every human decision pending until explicit human adjudication.
- Do not modify `main`.
- Do not import words merely because an external dictionary attests them.
- Do not infer derivational edges from spelling similarity, common Latin roots, semantic relatedness, or flat family membership.
- Preserve immediate bases, POS, senses, pronunciation differences, borrowing history, and competing analyses.
- Keep derivation, inflection, borrowing, compounds, and blends as distinct relation types.


## Word-level morphology annotation coverage

`BOKU_WORD_MORPHOLOGY_ANNOTATION_COVERAGE_AND_VALIDATION_CONTRACT_2026-12-12.md` audits the existing `word-metadata.json` morphology field. Exactly two records currently carry morphology annotations: `beautiful` and `beautifully`, both marked verified. Their zero-based half-open offsets were checked against the exact spellings. The note distinguishes visual spelling chunks, morphological segmentation, directed derivation, family membership, and inflection; it proposes a validation contract and test cases before any broader annotation. No automatic annotation or metadata migration was performed.


## Produce-family reproductive derivatives follow-up

`PRODUCE_REPRODUCTIVE_DERIVATIVES_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` completes the remaining five-form produce-family queue item. It records `reproductive` (adjective, with a specialized noun use and competing source analyses), `reproductively` (adverb, based on `reproductive`), `reproduction` (noun of action from `reproduce`), `reproductible` (rare adjective analyzed from `reproduction`), and `reproducibility` (noun from `reproducible`). Exact active-file lookup found `reproduction#noun` and `reproduce#verb` present; the other checked forms are absent. No inclusion or relation decisions were approved.


## Decide / move remaining lexical/POS gaps

`DECIDE_MOVE_REMAINING_LEXICAL_POS_GAPS_SPOT_CHECK_2026-12-12.md` resolves three previously open lexical checks: *decisional* is an adjective based on *decision*; *indecisively* is an adverb based on *indecisive*; and *remover* is a noun based on *remove*. Exact Boku lookup finds all three absent from active vocabulary and POS metadata; *decision#noun* and *remove#verb* are present, while *indecisive* is absent. The candidates remain pending and are not searchable WordCard entries.


## Separate-family curated derivative follow-up

`SEPARATE_CURATED_DERIVATIVES_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` checks twelve curated forms beyond the original eight-lemma seed. All twelve are present in active Boku vocabulary with POS metadata. The note distinguishes the `separate → separatist → separatistic` branch from `separation → separationist/separationism`, preserves *separatrix* and *separative* as historical borrowings, and keeps *separability*'s immediate segmentation provisional.


## Possible-family remaining derivatives

`POSSIBLE_FAMILY_REMAINING_DERIVATIVES_LEXICAL_POS_SPOT_CHECK_2026-12-12.md` verifies *impossibly*, *impossibility*, *possibleness*, and *impossibleness*. All four are absent from active Boku vocabulary and POS metadata. It preserves the French/Latin borrowing uncertainty for *impossibility* and *possibleness*, while recording the English suffixal analyses for *impossibly* and *impossibleness*. Existing *possible#adjective/noun*, *impossible#adjective/noun*, and *possibility#noun* are active.


## Entrepreneur curated-family follow-up

`ENTREPRENEUR_FAMILY_CURATED_LEXICAL_POS_AUDIT_2026-12-12.md` verifies the five curated forms: *entrepreneur* (noun), *entrepreneurial* (adjective), *entrepreneurialism* (noun), *entrepreneurship* (noun), and *entrepreneurially* (adverb). All five are active in Boku with POS metadata. It records the immediate-base chains through *entrepreneurial* and distinguishes *entrepreneurship* as a separate *-ship* branch. The externally attested variant *entrepreneurism* is absent from Boku and is not automatically added to curated membership.


## Hope curated-family follow-up

`HOPE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` verifies the five curated forms and two related abstract nouns. It finds *hope* active as noun/verb, *hopefully* active as adverb, and *hopeless* active as adjective. *Hopeful* and *hopelessly* are absent, as are *hopefulness* and *hopelessness*. Crucially, *hopeful* is the noun-derived adjective intermediate for *hopefully*, not a direct derivation from the verb sense of *hope*.


## Kind curated-family follow-up

`KIND_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` verifies the four curated forms and three related derivatives. It preserves the distinction between *kind* as adjective versus noun, and *kindly* as adjective versus adverb. Exact Boku lookup finds *kind*, *kindly*, and *kindness* active with POS metadata; *unkind*, *kindliness*, *unkindly*, and *unkindness* are absent. The report records the selectionally correct order `un- + kind → unkind → unkindness` and keeps *kindliness* distinct from *kindness*.


## Perform curated-family follow-up

`PERFORM_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` verifies the four curated forms and five related candidates. Exact Boku lookup finds *perform#verb* and *performance#noun* active, while *performer* and *performing* are absent. It preserves *performing* as an inflectional/gerund form rather than conflating it with the derived noun *performance*, and records the immediate-base chain for *performability* through *performable*.


## Inform curated-family follow-up

`INFORM_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks the six curated forms and related forms. It preserves the Latin/Old French borrowing history of *inform*, the historical formation of *information* and *informative*, the *information → misinformation* and *informed → uninformed* paths, and participial/inflectional distinctions. Exact Boku lookup finds *inform*, *information*, and *informed* active with POS metadata; *uninformed* and *misinformation* are absent. Related forms are reconciled separately. No words, metadata, edges, approvals, production data, or `main` changes.


## Predict curated-family follow-up

`PREDICT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks the six curated forms and related derivatives. It preserves the key chronology that *prediction* predates the English verb *predict*, the possible back-formation history of *predict*, and the layered chains through *predictable* and *unpredictable*. Exact Boku lookup finds *predict*, *prediction*, *predictable*, and *unpredictable* active; *predictably* and *unpredictably* are absent. No words, metadata, edges, approvals, production data, or `main` changes.


## Responsible curated-family follow-up

`RESPONSIBLE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks the five curated forms plus *irresponsibility*. It preserves the French/Latin history of *responsible*, the distinct immediate bases for *responsibility* and *irresponsibility*, and the assimilated negative prefix *ir-*. Exact Boku lookup finds *responsible*, *responsibility*, and *irresponsible* active; *responsibly*, *irresponsibly*, and *irresponsibility* are absent. No words, metadata, edges, approvals, production data, or `main` changes.


## Succeed curated-family follow-up

`SUCCEED_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` verifies the seven curated forms and related lexical/inflectional forms. It preserves the Latin *succedere / successus* relationship, distinguishes borrowed *successor*, *succession*, and *successive* from direct English suffixal derivation, and maps *successful → successfully* and *unsuccessful → unsuccessfully*. Exact Boku lookup finds six of seven curated forms active; *unsuccessfully* is absent. Related *succession* is active as a noun; *successive*, *successively*, *successlessness*, and *succeeded* are absent; *succeeding* is active as adjective/verb. No words, metadata, edges, approvals, production data, or `main` changes.


## Vary curated-family follow-up

`VARY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` verifies all seven curated forms and related words. It preserves the common Latin *varius / variare* history without flattening borrowed words into direct English derivatives, distinguishes *variety*, *various*, *variation*, *variance*, and *variant*, and confirms *variability* is based on *variable*. Exact Boku lookup finds six of seven curated forms active; *various* is absent. No words, metadata, edges, approvals, production data, or `main` changes.


## Wonder curated-family follow-up

`WONDER_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` verifies the four curated forms and related variants. It preserves the noun/verb distinction for *wonder*, the historical *wonder + -ful* formation, *wonderment* from the verb plus *-ment*, and the mixed/uncertain history of *wondrous*. Exact Boku lookup finds only *wonder* active; *wonderful* has adjective metadata but no active vocabulary row, while *wonderfully* and *wonderment* are absent from both. No words, metadata, edges, approvals, production data, or `main` changes.


## Science / strong / train family follow-up

`SCIENCE_STRONG_TRAIN_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` adds three family audits beyond the 31 named-seed ledger. It preserves *science/scientific* as French/Latin borrowings, records competing immediate-base analyses for *scientist*, treats *strength* as a same-root historical noun related to *strong* and *strengthen* as *strength + -en*, and distinguishes *trainer* (agent) from *trainee* (recipient). Exact Boku reconciliation confirms all active rows in the check have POS metadata; absent forms remain research-only. No words, metadata, memberships, edges, approvals, production data, or `main` changes.


## Friend / comfort curated-family follow-up

`FRIEND_COMFORT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` verifies ten curated forms across two families. It preserves *friendly* as an adjective formed with adjectival *-ly*, distinguishes *friendliness* and *unfriendly* as layered formations, and treats *comfortable* as an Anglo-French borrowing rather than a fresh English *comfort + -able* coinage. Exact Boku lookup finds seven of ten curated forms active, all with POS metadata; *friendliness*, *unfriendly*, and *uncomfortably* are absent. No words, metadata, edges, approvals, production data, or `main` changes.


## Accept / apply curated-family follow-up

`ACCEPT_APPLY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` verifies ten curated forms across two families. It preserves the borrowed French/Latin formations of *accept*, *acceptable*, *acceptance*, *apply*, *application*, and *applicant*, and records the clear layered paths *un- + acceptable* and *in- + applicable*. Exact Boku lookup finds eight of ten curated forms active, all with POS metadata; *unacceptably* and *inapplicable* are absent. No words, metadata, edges, approvals, production data, or `main` changes.


## Appear / believe / explain / rely family follow-up

`APPEAR_BELIEVE_EXPLAIN_RELY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` audits four additional curated groups. It preserves *appearance* and *explanation* as borrowed learned formations, *belief* as a historically independent noun whose spelling was influenced by *believe*, and the *reliable → reliably / reliability* and *reliable → unreliable → unreliability* chains. Exact Boku reconciliation finds all active rows with POS metadata; *rely* has verb metadata but no active vocabulary row. No words, metadata, memberships, edges, approvals, production data, or `main` changes.


## Know curated-family follow-up

`KNOW_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` audits the five curated forms and related derivatives. It preserves the inherited Old English history of *know*, the uncertain second element of *knowledge*, the modern *knowledge + -able* analysis of *knowledgeable*, and the layered *un- + knowable* and *unknowing* pathways. Exact Boku reconciliation finds *know* and *known* active; *knowledge* (noun) and *knowledgeable* (adjective) have metadata only; *unknowingly* is absent. *Known* is primarily a participial/inflectional form and is not counted as a new derivation. No words, metadata, memberships, edges, approvals, production data, or `main` changes.


## Govern curated-family follow-up

`GOVERN_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` audits the five curated forms and related derivatives. It preserves *govern* as a French/Latin borrowing, treats *government* and *governor* as historical French/Latin borrowings rather than assumed modern English suffix formations, and confirms *governmental = government + -al*. It separates participial *governing* and *governed* from derivation, and records *governance*, *governable*, *misgovern*, and *ungoverned* as related but distinct formations. All five curated spellings are active Boku vocabulary rows with POS metadata. No words, metadata, memberships, edges, approvals, production data, or `main` changes.


## Write curated-family follow-up

`WRITE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` audits the six curated forms and related inflections/derivatives. It preserves the inherited Old English history of *write*, distinguishes *writer* as a historical agent noun and *writing* as a lexicalized verbal noun from inflectional forms, and records *rewrite = re- + write*. Exact Boku reconciliation finds *write*, *writer*, *writing*, and *written* active with POS metadata; *rewrite* and *rewriting* are absent. Inflectional forms and absence observations are not import or graph-edge recommendations. No words, metadata, memberships, edges, approvals, production data, or `main` changes.


## Read curated-family follow-up

`READ_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` audits the six curated forms and related derivatives/inflections. It distinguishes the verb and noun uses of *read*, the historical agent noun *reader*, and lexicalized noun *reading* from inflectional verb forms. It confirms *readable = read + -able*, *unreadable = un- + readable*, *readability = readable + -ity*, *reread = re- + read*, and *misread = mis- + read*. Exact Boku reconciliation finds *read*, *reader*, and *reading* active with POS metadata; *readable*, *unreadable*, and *reread* are absent. No words, metadata, memberships, edges, approvals, production data, or `main` changes.


## Separate curated-family follow-up

`SEPARATE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` audits all eight curated forms. It preserves Latin/Old French borrowing pathways for *separate*, *separation*, *separable*, *inseparable*, and *inseparability*, while identifying English *-ly* and *-ity* formations where supported. Exact Boku reconciliation finds all eight curated spellings active with POS metadata. Related participles and the *separatist/separatism* lexical group are documented separately. No words, metadata, memberships, edges, approvals, production data, or `main` changes.


## Necessary curated-family follow-up

`NECESSARY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` audits all eight curated forms and related derivatives/inflections. It preserves French/Latin borrowing pathways for *necessary*, *necessity*, *necessitate*, and *necessitous*, while identifying the transparent English formations *necessarily = necessary + -ly*, *unnecessary = un- + necessary*, and *unnecessariness = unnecessary + -ness*. Exact Boku reconciliation finds *necessary*, *necessarily*, *unnecessary*, and *necessity* active with POS metadata; the other four curated forms are absent. No words, metadata, memberships, edges, approvals, production data, or `main` changes.


## Act curated-family audit

`ACT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks all eight act-seed spellings against the exact active vocabulary and POS metadata. All eight are present with POS metadata. The note preserves the historical Latin/French borrowing paths of `action`, `active`, `activity`, and `actor`, rather than turning shared Latin ancestry into modern English suffix edges. It identifies the transparent English paths `active → actively` and `active → activate → activation`, and flags the active `action` gloss for future sense-coverage review. No production data, approvals, or `main` changes.


## Happy curated-family audit

`HAPPY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks all six seed spellings against exact Boku vocabulary and POS metadata. Four forms (`happy`, `happily`, `happiness`, `unhappy`) are active with POS metadata; `unhappily` and `unhappiness` are absent. Research preserves the historical `hap + -y` origin of `happy`, distinguishes derivation from inflection, and records competing immediate-base analyses for `unhappily` plus the historical `unhap` caveat for `unhappy`. No production data or `main` changes.


## Beauty curated-family audit

`BEAUTY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks all seven seed spellings against exact Boku vocabulary/POS metadata and reviews the two existing verified morphology annotations. `beauty`, `beautiful`, and `beautifully` are active with POS metadata; the other four seed forms are absent. The note confirms suffix offsets for `-ful` and `-ly`, distinguishes the immediate base `beautiful → beautifully`, and preserves competing analyses for `beautification`. No production data or `main` changes.


## Different curated-family audit

`DIFFERENT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks all thirteen seed spellings. Eight have matching active vocabulary rows; the `differ` verb POS metadata exists without an active vocabulary row, while four other forms are absent from both. Research distinguishes historical Old French/Latin/Medieval Latin borrowings from transparent English derivatives such as `different → differently`, `differentiate → differentiation/differentiator`, and `differential → differentially`. The orphan `differ#verb` metadata entry is flagged for separate data-integrity review. No production data or `main` changes.


## Create curated-family audit

`CREATE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks all fifteen seed spellings. Six are active with POS metadata; nine are absent. Research distinguishes the borrowed `create`/`creation`/`creator` history from English derivations such as `create → creative → creatively` and `creative → creativity`. It separately records the older "refresh/leisure" history of `recreation` and the distinct `re-create` "create anew" verb, and flags active `recreational` as missing its immediate base `recreation` in Boku. No production data or `main` changes.


## Educate curated-family audit

`EDUCATE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks all thirteen seed spellings. Four (`educate`, `education`, `educational`, `educator`) are active with POS metadata; nine are absent. The report distinguishes French/Latin borrowings from later English derivatives, identifies `education → educational → educationally`, and preserves the participial base in `uneducated`. It also records the English `mis-` and `re-` verb branches without approving graph edges. No production data or `main` changes.


## Nation curated-family audit

`NATION_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks fifteen seed spellings. Six are active with POS metadata; nine are absent. The report records the Old French/Latin borrowing history of `nation`, the `national → nationalist → nationalism` branch, Bentham's documented `inter- + national` coinage of `international`, and the `nationalize → nationalization` / `denationalize → denationalization` branches. It preserves noun/adjective distinctions and French influence. No production data or `main` changes.


## Connect curated-family audit

`CONNECT_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks fifteen unique forms (the seed repeated `connectivity`). Six are active with POS metadata; nine are absent. The report distinguishes Latin/Old French borrowings (`connect`, `connection`) from English formations (`connective → connectivity`, `reconnect`, `interconnect`, and negative forms), and keeps participial forms separate from derivation. No production data or `main` changes.


## Value curated-family audit

`VALUE_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks fourteen unique spellings. Four are active with POS metadata; ten are absent. The report distinguishes the Old French borrowing `value`, French-derived `valuation`, the later possible back-formation `devalue` from `devaluation`, and the two historical senses of `invaluable`. It flags hyphenated/closed spelling normalization and the fact that active `devaluation` does not require an active `devalue` base. No production data or `main` changes.


## Employ curated-family audit

`EMPLOY_CURATED_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks fifteen forms. Six are active with POS metadata, including `employment`, `employee`, `employer`, `employed`, `unemployed`, and `unemployment`; the core verb `employ` is absent. The report distinguishes the Old French/Latin borrowing from English derivatives, flags the missing base for a separate data-integrity check, and preserves the difference between unemployment and underemployment. No production data or `main` changes.


## Move-family lexical/POS audit

`MOVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` reconciles twenty move-family spellings against the exact active dataset: *move, movement, moved, moving, remove, removal,* and *removed* are active with POS metadata; the other thirteen checked forms are absent from both active vocabulary and metadata. The report preserves the Old French/Latin borrowing histories of *movement*, *movable*, and *remove*; records the distinct modern formations *movability*, *removable*, *immovable → immovably/immovability*, *unmovable → unmovably*, and *removal → removalist*; and leaves *remover* pending direct lexical/POS verification. No words, metadata, memberships, edges, approvals, production data, or `main` changes.


## Form-family lexical/POS audit

`FORM_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` reconciles thirty spellings against the exact active dataset. Twenty are active with POS metadata; ten are absent from both active vocabulary and metadata. The report preserves French/Latin borrowing histories for the core `form` family and separates those from productive English derivatives, participial forms, and the distinct spellings `reformation` / `re-formation`. It flags `formalization` and `transformative` for further direct lexical-source checks. No production data or `main` changes.


## Communicate-family lexical/POS audit

`COMMUNICATE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks twenty forms against exact active vocabulary/POS metadata. Three (`communicate`, `communication`, `communicative`) are active and all have POS metadata; seventeen are absent from both vocabulary and metadata. The report preserves the French/Latin borrowing history of `communication`, `communicative`, `communicable`, and `telecommunication`; records `communicatively` and `communicativeness` as English derivatives of `communicative`; distinguishes `communicant` from `communicator`; and leaves `communicator`'s competing analyses plus `telecommunicator` and several prefixal candidates unresolved. No production data or `main` changes.


## Manage-family lexical/POS audit

`MANAGE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks twenty-one forms against exact active vocabulary/POS metadata. Three (`manage`, `management`, `managerial`) are active and all have POS metadata; eighteen are absent from both vocabulary and metadata. The audit documents the layered chains `manage → manager → managerial → managerially/managerialism` and `manage → manageable → manageability/unmanageable`, keeps `mismanagement` based on `management`, and flags the active `managerial` row whose immediate base `manager` is absent from Boku. No production data or `main` changes.


## Develop-family lexical/POS audit

`DEVELOP_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks seventeen unique spellings against exact active vocabulary/POS metadata. Six (`develop`, `development`, `developer`, `developed`, `developing`, `developmental`) are active and all have POS metadata; eleven are absent from both vocabulary and metadata. The audit preserves the layered `develop → development → developmental → developmentally` chain, separates the noun `redevelopment` from the verb `redevelop`, and distinguishes `undeveloped` from `underdeveloped`. No production data or `main` changes.


## Play-family lexical/POS audit

`PLAY_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks fourteen spellings against exact active vocabulary/POS metadata. Four (`play`, `player`, `playing`, `played`) are active with POS metadata; ten are absent from both vocabulary and metadata. The report preserves noun/verb distinctions, the separate bases for `playful` and `playable`, the competing `playability` analyses, and the compound status of `playmate`. No production data or `main` changes.


## Work-family lexical/POS audit

`WORK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks twenty-six spellings against exact active vocabulary/POS metadata. Five (`work`, `worker`, `workplace`, `working`, `workshop`) are active and all five have POS metadata; twenty-one are absent from both vocabulary and metadata. The report distinguishes noun/verb bases, `workability`'s direct `work + -ability` analysis, `unworkability`'s `un- + workability` analysis, compounds, blends, and participial forms. No production data or `main` changes.


## Think curated-family follow-up

`THINK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` audits 25 spellings across the think/thought family. Exact Boku reconciliation finds four active forms (`think`, `thought`, `thinking`, `thoughtful`), all with POS metadata; 21 checked spellings are absent from both active vocabulary and metadata. The report distinguishes the irregular `thought` form and noun, layered thought-based adjective branches, prefixal `rethink` / `overthink`, participial forms, compounds, and the remote historical relationship to `thank` without creating a direct modern derivation edge. No production data or `main` changes.


## Come-family lexical/POS follow-up

`COME_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks 30 spellings. Seven are active in Boku and all seven have POS metadata; `coming` and `comely` have metadata only, with no active vocabulary rows; 21 are absent from both. The report distinguishes irregular `came/overcame`, participles, historical compounds (`become`, `overcome`, `income`, `outcome`), phrase-derived `comeback`, the historical `welcome` compound, and unrelated-looking `comely`. No production data or `main` changes.


## Make-family lexical/POS follow-up

`MAKE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks 23 lexical spellings/variants. Five are active (`make`, `made`, `making`, `maker`, `makeup`), all with POS metadata; 18 are absent from both active vocabulary and metadata. The audit distinguishes irregular inflections, agentive `maker`, prefixal `remake/unmake`, phrase-derived `makeup/makeover`, lexicalized compounds (`makeshift`, `makeweight`, `homemade`, `handmade`), and orthographic variants. No production data or `main` changes.


## Take-family lexical/POS follow-up

`TAKE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks 41 spellings. Six are active in Boku (`take`, `taken`, `mistake`, `undertake`, `undertaking`, `intake`), all with POS metadata. `forsake` has verb metadata only, without an active vocabulary row. The report distinguishes irregular strong-verb inflections, historical prefixal formations, the back-formation history of `partake`, phrase-derived compounds such as `takeover` and `takeaway`, and the separate history of `forsake`. No production data or `main` changes.


## Get-family lexical/POS follow-up

`GET_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks 32 spellings/expressions. Four active vocabulary entries were found (`get`, `forget`, plus the unrelated controls `target` and `together`), all with POS metadata; 28 checked forms are absent from both vocabulary and metadata. The report distinguishes Old English cognate compounds `beget` and `forget` from modern productive prefixation, maps irregular `got/gotten` and `begot/begotten` patterns, separates derivational `forgetful` branches, and treats phrasal verbs and phrase-derived nouns separately. No production data or `main` changes.


## Give-family lexical/POS follow-up

`GIVE_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks 29 spellings/variants. Seven are active (`give`, `given`, `giving`, `giver`, `forgive`, `forgiveness`, `gift`), all with POS metadata; 22 are absent from both active vocabulary and metadata. The report preserves irregular inflections, the inherited `forgive` compound, the participial base of `forgiveness`, the specialized `misgive → misgiving` branch, and the historical gift relationship plus noun-to-verb conversion. No production data or `main` changes.


## Stand / understand / withstand family audit

`STAND_UNDERSTAND_WITHSTAND_LEXICAL_POS_AUDIT_2026-12-12.md` checks 44 unique spellings against the active dataset: 10 active entries, all with POS metadata; 34 absent. `withstand` is a metadata-only verb record, not an active vocabulary row. The audit distinguishes irregular inflection, inherited compounds, `mis-` derivation, lexicalized `outstanding`, the disputed etymology of `standard`, and borrowed `stance` as an ultimate cognate rather than a modern English derivative. No data or graph changes were made.


## Hold / behold / withhold / uphold family audit

`HOLD_BEHOLD_WITHHOLD_UPHOLD_LEXICAL_POS_AUDIT_2026-12-12.md` checks 49 unique spellings: five active vocabulary rows, four family entries plus the unrelated control `threshold`; all five have POS metadata. Forty-four forms are absent from active vocabulary. `uphold` is metadata-only (verb). The audit separates irregular inflections, inherited/prefixal compounds, agent nouns, the historical path from `upholdester` to `upholster`, and the false family resemblance in `threshold`. No data or graph changes were made.


## Break-family lexical and POS audit

`BREAK_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks 48 unique spellings: eight active vocabulary rows (seven break-family forms plus the related `brake` control), all with POS metadata; 40 are absent. It separates strong-verb inflections, agent/abstract/adjectival derivatives, phrase-derived `breakfast`, compounds, and historical cognate `brake`. No metadata-only forms or data/graph changes were found.


## Build-family lexical and POS audit

`BUILD_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks 39 unique spellings against the exact active dataset: six active entries (`build`, `builder`, `building`, `built`, `rebuild`, `buildup`), all with POS metadata; 33 are absent and none are metadata-only. The audit distinguishes irregular `built`, agentive `builder`, verbal/noun `building`, prefixed `rebuild`, phrase-derived `buildup`, archaic `builded`, and unverified compounds/derivatives. No production data or `main` changes.


## Send-family lexical and POS audit

`SEND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks 45 unique spellings/expressions: three active entries (`send`, `sending`, `sent`), all with POS metadata; 42 absent; and one metadata-only control (`foresee`). The audit distinguishes the irregular `sent`, noun/verb `sending`, agent noun `sender`, recipient noun `sendee`, prefixed `resend`, phrase-derived `send-off` / `send-up`, and the historical nominal formation `godsend`. It flags homographic `resent` and unrelated controls. No production data or `main` changes.


## Keep-family lexical and POS audit

`KEEP_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` checks 47 unique spellings/expressions: four active entries (`keep`, `keeping`, `keeper`, `housekeeper`), all with POS metadata; 43 absent; no metadata-only candidates. The audit distinguishes irregular `kept`, agent noun `keeper`, compounds `housekeeper` / `bookkeeper`, the unusual `keepsake`, back-formation history in `housekeeping`, and phrasal/phrase-derived forms. No production data or `main` changes.

| Use-family derivational branch POS follow-up | `USE_FAMILY_DERIVATIONAL_BRANCH_POS_FOLLOWUP_2026-12-12.md` |

| Necessary-family missing derivatives POS follow-up | `NECESSARY_FAMILY_MISSING_DERIVATIVES_POS_FOLLOWUP_2026-12-12.md` |

| Beauty-family missing derivatives POS follow-up | `BEAUTY_FAMILY_MISSING_DERIVATIVES_POS_FOLLOWUP_2026-12-12.md` |


## Create-family recreate / recreation / procreate follow-up

`CREATE_RECREATE_PROCREATE_SENSE_DIRECTION_FOLLOWUP_2026-12-12.md` separates the two *recreate* verb senses and the leisure versus re-creation noun senses. It confirms `recreational = recreation + -al` from the leisure/refreshment noun, while preserving the unresolved back-formation/Latin-origin alternatives for *procreate*. *Procreative* is supported as *procreate + -ive*. No lexical/POS metadata, family memberships, graph edges, approvals, or production data changed.


## Depend curated-family lexical/POS audit

`DEPEND_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` reconciles all seven curated spellings: every form is active in Boku and has POS metadata. It preserves the borrowing history of *dependent* and *dependence*, the English formations *dependable = depend + -able*, *independent = in- + dependent*, *independence = independent + -ence*, and *independently = independent + -ly*. It distinguishes *dependence* from *dependency*, documents dependent/dependant spelling and POS variation, and leaves all human decisions pending. No production data or graph edges changed.


## Happy / run / read coverage and POS audit

`HAPPY_RUN_READ_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md` reconciles all 24 expected lemmas: 10 are active in Boku with POS metadata and 14 are absent. It documents layered derivations, POS and sense distinctions, irregular inflection, and unresolved alternatives such as the immediate base of *unhappily*. Supporting Oxford/Cambridge and etymological evidence was added to the evidence ledger. No missing words were imported and no human decisions or edges were approved.


## Organize-family lexical/POS coverage audit

`ORGANIZE_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md` reconciles all ten expected forms: five active in Boku with POS metadata and five absent. It records Oxford POS evidence, separates organized#adjective from verb inflection, and preserves historical borrowing/alternative pathways for organization, reorganization, and disorganization. No missing words were imported and no edges were approved.


## Connect-family lexical/POS coverage audit

`CONNECT_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md` reconciles all eleven expected forms: four active with POS metadata and seven absent. It records Oxford/Longman POS evidence, layered immediate bases, and the unresolved direction between *disconnect* and *disconnection*. No missing entries were imported and no graph edges were approved.


## Educate-family lexical/POS coverage audit

`EDUCATE_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md` reconciles all thirteen expected forms: four active in Boku with POS metadata and nine absent. It adds Oxford POS evidence and preserves Latin/French borrowing history, layered suffixal bases, participial *uneducated*, and noun-based *miseducation/reeducation*. No missing entries were imported and no graph edges were approved.


## Produce-family lexical/POS coverage audit

`PRODUCE_FAMILY_LEXICAL_POS_COVERAGE_AUDIT_2026-12-12.md` reconciles nine expected forms: eight active in Boku with POS metadata and one absent (*reproducible*). It records Oxford/Longman POS evidence, preserves Latin/French borrowing history, and distinguishes the noun-based *re- + production* path from the alternative historical account. The spellings *reproducible*, *reproduceable*, and *reproductible* remain distinct. No missing word was imported and no graph edge was approved.


## Possible-family Oxford/Cambridge POS and sense corroboration

`POSSIBLE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_CORROBORATION_2026-12-12.md` adds independent Oxford and Cambridge confirmation of adjective, adverb, and noun uses across *possible*, *possibly*, *possibility*, *impossible*, *the impossible*, and *impossibility*. Exact Boku reconciliation confirms four core forms active with POS metadata and four additional seed forms absent. The note distinguishes the abstract noun *impossibility* from the substantivized phrase *the impossible*, preserves borrowing history, and treats dictionary word-family groupings as lexical association rather than proof of direct derivation. No words, metadata, memberships, graph edges, or approvals changed.


## Nation-family Oxford POS and layered-derivation follow-up

`NATION_FAMILY_OXFORD_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md` adds Oxford POS verification for nationalistic, internationalist (noun/adjective), internationalism, internationalize, internationalization, multinational (adjective/noun), denationalize, and denationalization. Exact Boku reconciliation remains five active forms with POS metadata and thirteen absent forms among the 18 seed spellings. The report preserves layered intermediate bases, French borrowing for denationalize, dual-POS entries, and British -isation variants. No words, metadata, family membership, graph edges, or approvals changed.


## Use-family Oxford POS and layered-derivation follow-up

`USE_FAMILY_OXFORD_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md` adds Oxford/Cambridge POS evidence for useful/usefully/usefulness, useless/uselessly/uselessness, usable/unusable, and usability. Exact Boku reconciliation remains five active seed forms with POS metadata and twelve absent forms. The report preserves adjective-based adverbs and abstract nouns, usable's historical borrowing/reanalysis, unusable's intermediate base, and competing usability segmentations. No words, metadata, family membership, graph edges, or approvals changed.


## Create-family Oxford POS and creative-branch follow-up

`CREATE_FAMILY_OXFORD_POS_AND_CREATIVE_BRANCH_FOLLOWUP_2026-12-12.md` adds Oxford/Cambridge POS evidence for creative, creatively, creativity, creation, and uncreative. Exact Boku reconciliation remains six active forms with POS metadata and nine absent forms among the 15 seed spellings. The report preserves creative-based adverb/noun branches, creation/creator borrowing histories, the layered uncreative branch, and recreate/recreation sense distinctions. No words, metadata, memberships, graph edges, or approvals changed.


## Help-family Oxford POS and layered-derivation follow-up

`HELP_FAMILY_OXFORD_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md` adds Oxford POS corroboration for helpfully, helpfulness, helplessly, unhelpfully, and helpless, plus dictionary corroboration for related abstract nouns and agent forms. Exact Boku reconciliation remains three active forms with POS metadata and eight absent forms. The report distinguishes helpful from helpless, keeps each adverb/noun attached to its immediate adjective base, and preserves unhelpful → unhelpfully/unhelpfulness layering. No words, metadata, memberships, graph edges, or approvals changed.


## Entrepreneur-family lexical/POS audit

`ENTREPRENEUR_FAMILY_LEXICAL_POS_AUDIT_2026-12-12.md` reconciles all five curated forms: all are active in Boku with matching POS metadata. Oxford/Cambridge corroborate noun/adjective/adverb distinctions. The report preserves the French-borrowed entrepreneur anchor, entrepreneur + -ial, entrepreneur + -ship, entrepreneurial + -ly, and entrepreneurial + -ism pathways. It distinguishes entrepreneurship from entrepreneurialism and keeps all proposed graph edges pending human review. No vocabulary, metadata, family membership, edge approval, or production data changed.


## Hope, kind, and rely Oxford/Cambridge follow-ups

Three follow-ups add dictionary POS corroboration and refine the immediate-base analysis. Hope: 3/5 curated forms active; *hopeful* and *hopelessly* absent, while Oxford/Cambridge confirm the noun/adjective/adverb distinctions and the related abstract nouns. Kind: 3/4 curated forms active; *unkind* absent, and *kindly* is both adjective and adverb with distinct historical pathways. Rely: 1/6 curated forms active; *rely* is metadata-only, while *reliable* is the only active form. Oxford additionally lists *reliance* and *reliant* as related forms, retained only as future review candidates. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Wonder-family Oxford/Cambridge POS follow-up

`WONDER_FAMILY_OXFORD_CAMBRIDGE_POS_AND_IMMEDIATE_BASE_FOLLOWUP_2026-12-12.md` confirms wonder's noun/verb uses, wonderful as adjective, wonderfully as adverb, and wonderment as noun. It preserves the noun-based adjective branch and verb-based nominalization. Boku's active dataset has wonder; wonderful is metadata-only; wonderfully and wonderment are absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Believe-family Oxford/Cambridge POS follow-up

`BELIEVE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_DERIVATION_FOLLOWUP_2026-12-12.md` adds Oxford/Cambridge POS corroboration for the verb/noun/adjective/adverb distinctions and preserves the distinct history of belief versus believe. Two of five curated forms are active in Boku; the three derived forms remain absent. Oxford's additional related forms are review-only candidates. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Value-family Oxford/Cambridge POS follow-up

`VALUE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_HISTORICAL_PATH_FOLLOWUP_2026-12-12.md` corroborates POS for the value/evaluate branches and preserves the historical borrowing/back-formation cautions. Six of thirteen named-family forms are active in Boku with POS metadata; seven remain absent. Invaluable and valueless remain semantically distinct. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Friend-family Oxford/Cambridge POS follow-up

`FRIEND_FAMILY_OXFORD_CAMBRIDGE_POS_AND_COMPOUND_BOUNDARY_FOLLOWUP_2026-12-12.md` confirms friend (noun), friendly (adjective plus separate sports-match noun), friendliness (noun), and unfriendly (adjective). It distinguishes the lexical adjective friendly from the productive compound-forming suffix -friendly. Three of five curated forms are active in Boku; the remaining two are absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Care-family Oxford/Cambridge POS follow-up

`CARE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md` corroborates the noun/verb base, positive and negative adjective/adverb branches, and carelessness as a noun. Four of six named-family forms are active in Boku; carelessly and carelessness are absent. The related form caring is active with adjective/noun/verb metadata outside the seed; carer is absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Science-family Oxford/Cambridge POS follow-up

`SCIENCE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_HISTORICAL_FORMATION_FOLLOWUP_2026-12-12.md` corroborates science (noun), scientist (noun), scientific (adjective), and scientifically (adverb). It preserves scientist's Latin-based coinage and scientific's French/Medieval Latin path rather than forcing modern suffix parses. Three of four curated forms are active; scientifically is absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Know-family Oxford/Cambridge POS follow-up

`KNOW_FAMILY_OXFORD_CAMBRIDGE_POS_AND_PARTICIPLE_BOUNDARY_FOLLOWUP_2026-12-12.md` confirms the POS distinctions for know, known, knowledge, knowledgeable, unknowing, and unknowingly. It preserves known as an inflectional participle plus lexicalized adjective, and knowledge's opaque historical formation. Two of five spellings are active, but known is inflectional; knowledge and knowledgeable are metadata-only. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Perform-family Oxford/Cambridge POS follow-up

`PERFORM_FAMILY_OXFORD_CAMBRIDGE_POS_AND_INFLECTION_BOUNDARY_FOLLOWUP_2026-12-12.md` confirms perform as a verb, performance and performer as nouns, and performing as a participial/gerund form. It preserves derivation versus inflection. Two of four curated forms are active; performer and performing are absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Inform-family Oxford/Cambridge POS follow-up

`INFORM_FAMILY_OXFORD_CAMBRIDGE_POS_AND_HISTORICAL_BRANCH_FOLLOWUP_2026-12-12.md` corroborates POS for the core inform forms and preserves the historical French/Latin borrowing paths. Three of six curated forms are active; informative, uninformed, and misinformation are absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Responsible-family Oxford/Cambridge POS follow-up

`RESPONSIBLE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_DERIVATION_FOLLOWUP_2026-12-12.md` corroborates the adjective, noun, and adverb categories and preserves the assimilated ir- and layered -ly/-ity branches. Three of five curated forms are active; responsibly and irresponsibly are absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Predict-family Oxford/Cambridge POS follow-up

`PREDICT_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_ADVERB_FOLLOWUP_2026-12-12.md` confirms the verb/noun/adjective/adverb categories and preserves the historical borrowing/back-formation ambiguity between prediction and predict. Four of six curated forms are active; the two adverbs are absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Act-family Oxford/Cambridge POS and sense-coverage follow-up

`ACT_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_COVERAGE_FOLLOWUP_2026-12-12.md` corroborates the main POS categories and preserves borrowing versus derivation distinctions. It flags the Boku action gloss as potentially too narrow compared with Oxford's broad process-of-doing sense. No gloss, vocabulary, metadata, memberships, or edges changed.


## Vary-family Oxford/Cambridge POS follow-up

`VARY_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_BOUNDARY_FOLLOWUP_2026-12-12.md` corroborates the vary-family POS and distinguishes various from varied, preserving the Latin-based origin of various. Six of seven curated forms are active; various is absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Succeed-family Oxford/Cambridge POS follow-up

`SUCCEED_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SEMANTIC_BOUNDARY_FOLLOWUP_2026-12-12.md` corroborates the verb/noun/adjective/adverb categories and distinguishes the success/achievement branch from succession/sequence forms. Six of seven curated forms are active, including successor in the separate succession/sequence branch; unsuccessfully is absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Train-family Oxford/Cambridge POS follow-up

`TRAIN_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_BOUNDARY_FOLLOWUP_2026-12-12.md` confirms the verb/noun distinctions for train, trainer/trainee as agent and recipient nouns, training as a verbal noun, and trained as participle/adjective. Four of five curated forms are active; trainee is absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Explain-family Oxford/Cambridge POS follow-up

`EXPLAIN_FAMILY_OXFORD_CAMBRIDGE_POS_AND_INFLECTION_BOUNDARY_FOLLOWUP_2026-12-12.md` corroborates explain, explanation, explanatory, and explained while preserving the Latin/French borrowing paths and classifying explained as inflectional. Three of four curated spellings are active; explained is absent but not a derivational import candidate. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Appear-family Oxford/Cambridge POS follow-up

`APPEAR_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SENSE_BOUNDARY_FOLLOWUP_2026-12-12.md` corroborates appear/disappear as verbs and appearance/disappearance as nouns, and records reappear/reappearance as review-only related forms. All four curated forms are active with matching POS metadata. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Accept/apply and employ Oxford/Cambridge POS follow-up

`ACCEPT_APPLY_AND_EMPLOY_OXFORD_CAMBRIDGE_POS_FOLLOWUP_2026-12-12.md` corroborates the POS categories and preserves the historical applicant/application/applicable paths, the acceptability/unacceptably layers, and employer/employee roles. Four of five accept and apply forms are active; employ has six of fifteen forms active but lacks the core verb. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Comfort-family Oxford/Cambridge POS follow-up

`COMFORT_FAMILY_OXFORD_CAMBRIDGE_POS_AND_LAYERED_ADVERB_FOLLOWUP_2026-12-12.md` confirms the noun/verb anchor, adjective forms, and layered adverbs, preserving comfortable's historical borrowing and uncomfortably's attachment to uncomfortable. Four of five curated forms are active; uncomfortably is absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Depend-family Oxford/Cambridge POS follow-up

`DEPEND_FAMILY_OXFORD_CAMBRIDGE_POS_AND_REGIONAL_SPELLING_FOLLOWUP_2026-12-12.md` corroborates all seven curated POS entries and records the British dependant versus North American dependent noun spelling, plus the dependence/dependency distinction. All seven curated forms are active. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Separate-family Oxford POS follow-up

`SEPARATE_FAMILY_OXFORD_POS_AND_BORROWING_PATH_FOLLOWUP_2026-12-12.md` corroborates the POS categories for all ten active forms and preserves the Latin/Old French paths for separation, separable, and inseparable. All ten spellings are active with POS metadata, but all graph edges remain pending human review. No vocabulary, metadata, memberships, or edges changed.


## Read-family Oxford/Cambridge POS follow-up

`READ_FAMILY_OXFORD_CAMBRIDGE_POS_AND_IRREGULAR_INFLECTION_FOLLOWUP_2026-12-12.md` corroborates the POS categories and preserves read's /riːd/ versus /rɛd/ inflectional pronunciation, reading's gerund/noun uses, and unread's multiple senses. Three of ten direct family forms are active; seven remain absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Write-family Oxford/Cambridge POS follow-up

`WRITE_FAMILY_OXFORD_CAMBRIDGE_POS_AND_SPELLING_VARIANT_FOLLOWUP_2026-12-12.md` corroborates the core POS categories and preserves written as inflectional, rewrite as verb/noun, and writable/writeable as a spelling variant pair. Four of five curated forms are active; rewrite is absent. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Run-family Oxford/Cambridge POS follow-up

`RUN_FAMILY_OXFORD_CAMBRIDGE_POS_AND_IRREGULAR_PARADIGM_FOLLOWUP_2026-12-12.md` corroborates run's noun/verb uses, runner, running's multiple POS, rerun/overrun noun and verb uses, and outrun's verb paradigm. It preserves irregular inflection and compound boundaries. No vocabulary, metadata, memberships, edges, approvals, or production data changed.


## Generated named-family graph gaps and participle boundary review

`NAMED_FAMILY_GRAPH_GAPS_AND_PARTICIPLE_BOUNDARIES_2026-12-12.md` records the completed run #1291 named-family audit: 328 of 332 expected spellings were found in the exploratory graph; the four absent spellings are `disorganized`, `underdeveloped`, `redeveloped`, and `mismanaged`. Exact Boku coverage lookup confirms all four are absent from active vocabulary and POS metadata. Oxford/Cambridge evidence distinguishes the lexical adjectives `disorganized` and `underdeveloped` from the inflectional participles `redeveloped` and `mismanaged`. The note also records the three multi-cluster named families (`necessary`, `form`, `develop`) without recommending automatic cluster merges. No words, metadata, memberships, edges, or approvals changed.
