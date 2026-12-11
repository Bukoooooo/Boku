# Post-run audit: workflow #1083 and newly surfaced boundary proposals

**Date:** 2026-12-11  
**Workflow:** Word-family generator and validator #1083  
**Run ID:** 48756297163  
**Source commit:** 299043b7b8cb9b09808a3a47daf2075166b174d2  
**Artifact:** 16509815774  
**Branch:** `research/word-family-expansion-2026-12-09`

## Scope and reproducibility

The workflow completed successfully. Its 492,308,130-byte artifact was downloaded and inspected. The job's tests, syntax checks, source downloads, candidate generation, lexical audits, graph audits, boundary proposal generation, sidecar generation, and final review-queue stages completed successfully. This confirms pipeline execution, not linguistic approval of generated relationships.

## Key findings

### Boundary proposal population changed

The current run contains **195** boundary proposals, not the 188 in the previous run #887 checkpoint.

- 30 proposals have both endpoints attested by Open English WordNet 2025 at the proposed POS.
- 117 have exactly one endpoint attested at the proposed POS.
- 48 have neither endpoint attested at the proposed POS.
- 19 proposals contain placeholder endpoints.
- 0 exact directed OEWN derivation-pair matches.
- 195 remain pending; 0 approved; 0 rejected; 0 production approvals.

The interpretation sidecar links existing research notes to 188 proposals. **Seven current proposals have no linked individual research note** and must be added to the evidence queue before coverage can be called complete:

| Proposal ID | Exact proposed relation | Initial research route |
|---|---|---|
| `edge:62426844b20e731eed34` | `shall#verb → chell#unknown` | Historical dialect contraction; target POS unresolved |
| `edge:835470affbcb72e2525f` | `perturbative#adjective → nonpertubative#adjective` | Prefixal negative form candidate, but target spelling differs from standard `nonperturbative`; verify exact spelling/history |
| `edge:9645949b4e11b9d5ae71` | `nim#verb → withername#noun` | Unresolved; do not infer relation from the shared string |
| `edge:b0d569a54810be7e8cbf` | `enclave#noun → exclave#noun` | Historical analogical/contrastive formation; strong dictionary evidence for substitution of `ex-` for `en-` |
| `edge:b8456bc9fb87b222fd39` | `logia#noun → eulogy#noun` | Greek constituent/borrowing issue; `eulogy` is borrowed via Latin/Greek and contains `-logia`, not demonstrably derived from English noun `logia` |
| `edge:ebb87fb75f95eba9799f` | `could#verb → chud#verb` | Historical dialect contraction from `ch-` + `could`; not ordinary derivation |
| `edge:f2824fcf9be20221ba83` | `acridine#noun → nitracrine#noun` | Specialist chemical naming; PubChem identifies nitracrine as a member/derivative of acridines, but this does not establish a direct English derivational edge |

### Independent source leads for the seven

- `shall → chell`: Wiktionary-derived page records *chell* as an obsolete West Country contraction from `ch-` + `shall`, itself from `ich` or `che` + `shall`: https://lightproxy.net/p/https/en.wiktionary.org/wiki/chell. Etymonline records the history of *shall*: https://www.etymonline.com/word/shall.
- `perturbative → nonpertubative`: Wiktionary records *perturbative* from `perturb + -ative` and lists both `nonpertubative` and `nonperturbative` among derived forms: https://en.wiktionary.org/wiki/perturbative. A Wiktionary-derived entry describes the exact spelling `nonpertubative` as `non- + perturbative`: https://word.ws/nonpertubative. Exact spelling and source history still need review; do not silently correct the source token.
- `nim → withername`: historical sources now establish a real etymological connection, but not the simple modern English verb-to-noun derivation implied by the row. Historic Dictionary reproduces Webster 1913's analysis of *withernam* as Old English `wiþernām`, with `wither` “against” + `nam` “a seizure,” from `niman` “to take”: https://historicdictionary.com/word/withernam. Wiktionary-derived Kaikki records the historical pathway through Old English `wiþernām` and Old Norse `viðrnam`, segmented as `wither- + nim`: https://kaikki.org/dictionary/English/meaning/w/wi/withername.html. Etymonline independently attests *nim* as the archaic verb “take/seize”: https://www.etymonline.com/word/nim. The proposal's source POS is V and target POS N, while the historical target is a lexicalized noun formed from an older nominal/stem element. Route as `HISTORICAL_FORMATION` / `SHARED_ETYMOLOGICAL_BASE` with a source/target POS-history warning; do not approve a direct contemporary English derivation edge.
- `enclave → exclave`: Webster's 1913 definition explicitly says *exclave* was formed from *enclave* by substituting `ex-` for `en-`: https://historicdictionary.com/word/exclave. Collins independently describes the word as `ex-` + `-clave`, on the model of *enclave*: https://www.collinsdictionary.com/dictionary/english/exclave.
- `logia → eulogy`: Etymonline traces *eulogy* through Latin *eulogium* to Greek *eulogia*, from `eu` + `-logia`; this is constituent history, not evidence that English *eulogy* derives from the standalone English noun *logia*: https://www.etymonline.com/word/eulogy.
- `could → chud`: Wiktionary-derived page records *chud* as an obsolete West Country contraction from `ch-` + `could`, from `ich` + `could`: https://wiki.rus.family/content/wiktionary_en_all_nopic_2025-07/chud. This is a historical contraction, not a productive derivational family edge.
- `acridine → nitracrine`: PubChem identifies nitracrine as a member of acridines and provides its chemical identity, but does not establish the claimed English morphological derivation: https://pubchem.ncbi.nlm.nih.gov/summary/summary.cgi?cid=20628. Specialist nomenclature/history is still required.

These are preliminary evidence routes, not formal E3/E4 awards or human decisions. The sidecar deliberately leaves all 195 at E0.

### Graph and lexical review results

- Exploratory graph: 6,936 clusters; 153 source components split; 209 quarantined prefix edges.
- POS audit: 145,309 nodes and 135,682 directed edges; 13,370 nodes and 56,134 edges flagged for review. The flagged set is a queue, not an error count.
- Named-family audit: 31 named families and 332 expected lemmas; 328 found, 4 absent. Three named families span multiple exploratory clusters.
- Missing expected forms: `disorganized` (organize), `underdeveloped` and `redeveloped` (develop), and `mismanaged` (manage). These are vocabulary/coverage gaps to investigate, not automatic family additions.
- Named-family anchor connectivity audit: 715 anchor pairs examined; 214 disconnected in the exported induced graph; 465 pairs had a cut of at most three edges. 206 one-edge cuts, 181 two-edge cuts, and 78 three-edge cuts. 119 cut cases involve placeholder endpoints. Connectivity and edge cuts are structural diagnostics, not proof of valid derivation.
- Quarantined-edge alternate-path audit: 14 edges reviewed; 6 had alternative directed paths (8 paths total), 8 had none. An alternate path does not validate the quarantined edge.
- Learner-facing approved graph remains empty: 0 approved families, 0 accepted edges. The empty output is correct while the human decision ledger is empty.

## Decision and safety state

All outputs are review-only. The artifact reports zero human adjudications and zero production edges created by the sidecar. No production vocabulary, metadata, app runtime, curated family data, or `main` branch changes were made by this audit. Keep the research branch separate.

## Next research priority

1. Add individual source notes for the seven newly surfaced proposals, retaining exact source spellings and POS.
2. Verify whether these seven are genuinely new relative to the #887 proposal set and identify the proposal-generation reason for each.
3. Reconcile the current 195-proposal partition against the historical 188-proposal checkpoint.
4. Continue targeted evidence work on the three multi-cluster named families and the four missing expected forms.
5. Keep all decisions pending until direct formation/direction evidence and human review are recorded.


## Why the proposal count increased from 188 to 195

The run-to-run comparison of the two archived artifacts confirms the seven are genuinely new proposal IDs, with no removals or replacements: #887 had 188 IDs; #1083 has all 188 plus these seven.

This is consistent with the canonical Boku vocabulary snapshot changing between the two source commits:

- `vocabulary.json` blob at the #887 input commit: `acb0213eaab82d2b19bbb50cd181eb8af1fd64ae` (1,048,235 characters).
- `vocabulary.json` blob at the #1083 input commit: `24748b12af356bd3e65ab2fd35c411a7eadcfecb` (1,161,761 characters).
- The candidate generator uses `vocabulary.json` as its anchor input. Candidate audit counts rise from 9,181 to 10,299 nodes marked `in_boku_vocabulary`; selected connected groups rise from 5,841 to 6,743.
- The graph audit consequently rises from 146 to 153 split source components and from 188 to 195 cross-cluster boundary proposals.

Thus the seven additional proposals are a coverage consequence of the updated canonical vocabulary anchoring more MorphyNet components, not seven new MorphyNet source rows or an accidental duplication. The exact same seven IDs appear as the seven additional split components. The generator/source data remain pinned to the same MorphyNet source snapshot. This is a diagnostic explanation from the paired artifacts and pinned input commits, not evidence that any new edge is linguistically valid.


## Exact raw MorphyNet source-row snapshots for the seven additions

The run #1083 source-row audit reports 0 field mismatches and 0 unverified proposals. The exact original row strings and POS codes are:

| Row | Exact raw TSV row | Audit status |
|---:|---|---|
| 9875 | `shall\tchell\tV\tU\tch\tprefix` | exact six-field match |
| 62895 | `perturbative\tnonpertubative\tJ\tJ\tnon\tprefix` | exact six-field match |
| 78118 | `nim\twithername\tV\tN\twither\tprefix` | exact six-field match |
| 7030 | `enclave\texclave\tN\tN\tex\tprefix` | exact six-field match |
| 4763 | `logia\teulogy\tN\tN\teu\tprefix` | exact six-field match |
| 109809 | `could\tchud\tV\tU\tch\tprefix` | raw target POS is unknown; overlay enrichment is separately flagged |
| 109947 | `acridine\tnitracrine\tN\tN\tnitr\tprefix` | exact six-field match |

Do not replace `nonpertubative` with `nonperturbative`, infer a POS for `chell` or `chud`, or reconstruct `withername` from its spelling. The `could → chud` overlay's verb assignment is a review-layer POS enrichment; the original TSV target code remains `U`. For all seven, preserve the six raw fields as shown and store any later lexical interpretation separately.


### Updated finding: `nim#verb → withername#noun`

This case is no longer wholly unresolved. The target *withername* is an attested historical legal noun, also spelled *withernam*. The source record's `wither` prefix and `nim` base have a genuine historical explanation: `wither-` means “against,” while `nam` is a seizure/taking form connected to Old English `niman` “to take.” A Wiktionary-derived historical analysis traces the word through Old English `wiþernām` and Old Norse `viðrnam`, equivalent to `wither- + nim`.

The exact MorphyNet row remains `nim\twithername\tV\tN\twither\tprefix`. That row is source-faithful, but it compresses a historical formation and a POS shift. The evidence supports an etymological component relationship, not yet a clean claim that the modern English verb *nim* directly produced the noun *withername*. Keep the row pending and classify the relationship as historical formation/shared etymological base, with the POS and historical pathway made explicit.
