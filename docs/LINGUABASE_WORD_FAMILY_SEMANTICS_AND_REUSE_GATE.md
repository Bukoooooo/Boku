# Linguabase word-family semantics and reuse gate

**Date:** 2026-12-11  
**Pinned source revision:** `5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e`  
**Dataset release:** Linguabase v1.1 (November 2026)  
**License declared by dataset publisher:** CC0 1.0 Universal  
**Scope:** Research and import policy for Boku's morphology and vocabulary work.

## Findings

### 1. Licensing and redistribution

The Linguabase dataset card and publisher's download page identify the release as CC0 1.0, with commercial use permitted and no attribution required. This is a favorable redistribution position for Boku, subject to keeping the exact pinned source revision and its license evidence with any imported data.

- Dataset card: https://huggingface.co/datasets/linguabase/linguabase
- Publisher download page: https://www.linguabase.org/download.html
- Publisher's sample-data guide: https://www.linguabase.org/sample-data.html
- Versioned archive DOI: https://doi.org/10.5281/zenodo.20788427

The repository workflow pins a specific Hugging Face revision rather than downloading the mutable default branch. Preserve that revision and the SHA-256 checksums in all derived research artifacts.

### 2. The family table is intentionally mixed-relation

The publisher defines `word_families.relatives` as a list containing **inflections, derivations, and etymological relatives**. It is a family-membership list, not a typed, directed derivation graph. The public table example confirms that the list can mix:
- inflectional forms (e.g. `frosts`, `frosted`);
- derivational forms (e.g. `frostiness`, `defrost`);
- etymological or historically related items (e.g. `corona`, `corollary` in the `crown` family);
- multiword relatives (e.g. `elephant in the room`).

The table does not supply an explicit per-relative relation class, derivational direction, affix, morpheme boundary, POS pair, or source etymology for each individual pair. Do not convert a family membership into a direct derivational edge.

### 3. Quality signals and limitations

- v1.1 reports that 288,000 false cognates were removed from the word-family layer.
- The `core` word-family tier is described as additionally cleaned, including false-etymological-cognate removal and string-similarity filtering; it is not merely the full tier filtered by headword.
- The publisher nevertheless cautions that Linguabase is not ground truth, was built at scale with LLM assistance, and is not hand-verified end to end.
- Family membership should therefore be used as a discovery or corroboration lead, never as an automatic approval.

### 4. Correct Boku use

**Permitted research use:** lexical discovery, candidate family membership, review prioritization, finding potential missing vocabulary, and cross-checking whether two already-attested words may be related.

**Not permitted without independent adjudication:** direct parent-child edges, claims that a target was formed from a specific base, affix labels, root segmentation, POS inference, learner-facing family lists, or approval of a relationship.

For every candidate pair:
1. retain source revision, tier, exact source row number/ID, headword, relative, and original ordering;
2. keep the Linguabase relation undirected;
3. check both endpoints against Boku's canonical vocabulary and independent lexical sources;
4. compare against MorphyNet without treating shared/overlapping evidence as independent;
5. distinguish active MorphyNet matches from quarantined/review-only matches;
6. require historical/formation evidence and a separate human decision before creating a directed derivational edge;
7. route inflectional, etymological, multiword, affix-like, proper-name, and sense-ambiguous cases separately.

### 5. Existing workflow safeguards

The current research scripts preserve the source row and membership direction as a source presentation detail, but explicitly state that this does not establish derivational direction. The family membership queue prioritizes rows by Boku endpoint coverage and MorphyNet pair status. These tiers are prioritization signals only.

The vocabulary audit separately joins Linguabase's vocabulary to Boku, MorphyNet POS, WordNet POS, and SCOWL lexical attestation. Linguabase familiarity is not POS evidence, and a missing external POS match is not proof that a string is not a word.

The content-safety join retains all source label rows, flags duplicate label rows, uses an exact case-sensitive join, and keeps missing labels pending. It does not issue a safety approval. All audience-facing candidate words still require human content review.

## Decision

Linguabase is a **high-value, CC0, review-only supplemental source**. It can substantially expand discovery and lexical prioritization, but its mixed, undirected family-membership list must never be imported as a direct derivational graph. Keep the source evidence and the Boku adjudication layer separate.

No Linguabase rows, candidate edges, vocabulary entries, metadata, human decisions, or learner-facing data are approved by this document. No production files or `main` branch are changed.

## Evidence references

- Dataset card and license: https://huggingface.co/datasets/linguabase/linguabase
- Table examples and `word_families` definition: https://www.linguabase.org/sample-data.html
- Download page and CC0 statement: https://www.linguabase.org/download.html
- Pinned source revision in Boku workflow: `5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e`


## 6. Exact Open English WordNet sense-relation join (workflow run #1138)

The pair-level audit joined the full Linguabase family-pair export against exact Open English WordNet sense relations. Source artifact: GitHub Actions run #1138 (run ID `48768808551`), output `build/linguabase-pair-oewn-evidence.json`.

| Metric | Count |
|---|---:|
| Linguabase undirected pairs exported | 3,884,862 |
| Pairs with an exact OEWN sense-relation match | 17,415 |
| Pairs with OEWN derivational evidence | 12,090 |
| Pairs with pertainym evidence | 3,882 |
| Pairs with participle evidence | 60 |
| Pairs with other OEWN sense-relation evidence | 6,302 |
| Matched OEWN derivational relation rows | 44,788 |
| Derivational rows oriented A→B | 21,780 |
| Derivational rows oriented B→A | 21,780 |
| Pairs with derivational evidence in both directions | 11,836 |
| Pairs with A→B-only derivational evidence | 0 |
| Pairs with B→A-only derivational evidence | 0 |
| Human approvals / production approvals | 0 / 0 |

The relation-category pair counts overlap and must not be summed as exclusive categories. The key result is the directionality audit: OEWN's derivationally-related sense relation appears in both directions for every non-self pair match; there are no one-direction-only pairs. OEWN can therefore corroborate that two lexemes have a derivationally related sense, but this relation does not identify the parent/base and derived word. It must never be converted into a directed Boku family edge by itself.

The pair join is a large full-source audit, not a sample: 3,884,862 undirected Linguabase pairs were exported and checked. The overwhelming majority had no exact OEWN sense-relation match. Lack of a match is not evidence that two words are unrelated; it only means this particular OEWN sense relation did not corroborate that pair.

**Policy:** retain OEWN as typed sense-level corroboration (derivation, pertainym, participle, and other relations), preserve both directions where the source is symmetric, and require independent directional formation evidence before creating a directed derivational edge. No Linguabase membership or OEWN relation was approved or added to production.



## Full core-audit findings: multiword and non-WordCard candidates

Workflow #1144 audited the pinned core family table and produced 4,251,838 source membership rows, grouped into 3,884,862 unique undirected pairs. The pair-level audit found:

- **2,449,912 pairs (63.1%) have at least one multiword endpoint.**
- **2,632 pairs have an affix-like endpoint.**
- **351,193 pairs have duplicate source membership rows** (366,976 duplicate rows beyond the first occurrence).
- **1,789 self-memberships** were present in the source.
- **32,713 unique pairs** had active MorphyNet pair corroboration; **31** had quarantined-only MorphyNet matches.
- **17,415 unique pairs** matched an exact OEWN sense-relation pair; these include multiple relation types and do not make the Linguabase pair directional or approved.

### WordCard routing consequence

The full Linguabase family table is not a word-level WordCard family list. Multiword pairs make up nearly two-thirds of the unique pair set. They must not be surfaced as ordinary one-word family members. Keep them in a separate phrase/compound review lane, preserving original source orientation and row provenance. Affix-like endpoints likewise need separate morpheme/lexeme review rather than automatic inclusion as headwords.

The current audit deliberately preserves these rows and flags them rather than deleting them. That is correct for research completeness, but any later WordCard candidate export should add an explicit eligibility partition:
- single-word lexical endpoint pair;
- multiword/phrase endpoint pair;
- affix-like endpoint pair;
- self-membership or duplicate source membership;
- unresolved or quarantined evidence.

No family membership is approved by these counts or by a MorphyNet/OEWN match. The output remains a review dataset only.


### Existing-Boku anchor priority tiers

The generated membership priority queue preserves all 4,251,838 source rows and assigns these review-only tiers:

| Tier | Source rows | Meaning |
|---|---:|---|
| P1 | 39,007 | Both endpoints already occur in Boku |
| P2 | 40,077 | One Boku endpoint plus active MorphyNet pair corroboration |
| P3 | 1,346,611 | One Boku endpoint, no active MorphyNet pair corroboration |
| P4 | 12,918 | No Boku endpoint, active MorphyNet pair corroboration |
| P5 | 2,813,225 | No Boku endpoint and no active MorphyNet pair corroboration |

There are 59,811 membership rows with active MorphyNet pair corroboration and 50 rows with quarantined-only MorphyNet matches. These counts are row counts, not distinct approved edges. P1/P2 are useful first-review strata, but still require sense, relation-type, multiword, affix-like, and provenance checks. MorphyNet corroboration is not human approval and is not assumed to be statistically independent of Linguabase.


### P1/P2 single-word anchor batch

A row-level scan of the #1144 priority queue grouped endpoints using the same sorted casefolded pair key as the pair audit:

- 79,084 P1/P2 source rows reduce to **47,543 unique undirected pairs**.
- P1 contributes **25,313 unique pairs**; P2 contributes **22,230 unique pairs**.
- The 79,084 rows contain 31,541 repeated membership rows beyond the first occurrence of each unique pair.
- All P1/P2 rows have **zero multiword-endpoint flags and zero affix-like-endpoint flags**.

This makes the 47,543 unique P1/P2 pairs the cleanest first human-review batch for Boku's existing vocabulary. It is still only a prioritized review set: sense matching, relationship semantics, evidence independence, and explicit human adjudication remain required. No pair is approved.


The 47,543-pair P1/P2 population breaks down into four evidence strata:

| Tier / MorphyNet evidence status | Population pairs |
|---|---:|
| P1, no MorphyNet pair match | 22,104 |
| P1, active MorphyNet pair corroboration | 3,204 |
| P1, quarantined-only MorphyNet match | 5 |
| P2, active MorphyNet pair corroboration | 22,230 |

There are no P1/P2 mixed-evidence pairs in this run. With a deterministic sample cap of 50 per populated stratum, the planned review sample contains 155 pairs (50 + 50 + 5 + 50). This deliberately samples the tiny quarantined-only stratum in full while keeping the larger strata manageable.


### Self-membership adjustment for the WordCard sample

The 47,543 P1/P2 unique pairs include **526 self-membership pairs**. The sample builder excludes self-pairs as well as multiword and affix-like endpoints, leaving **47,017 eligible P1/P2 pairs**. All 526 P1/P2 self-pairs fall in the P1/no-MorphyNet stratum, reducing that stratum from 22,104 to 21,578. The other three strata are unchanged:
- P1/no MorphyNet: 21,578 eligible pairs;
- P1/active MorphyNet: 3,204;
- P1/quarantined-only: 5;
- P2/active MorphyNet: 22,230.

The 155-pair deterministic sample remains 50 + 50 + 5 + 50. Self-memberships remain preserved in the full audit, but are not meaningful family edges for WordCard review.


### Manual review checklist for the 155-pair sample

For each selected pair, reviewers should record:

1. **Lexical identity:** Are both endpoints valid single-word lexical entries in the intended sense, rather than inflected variants, affixes, compounds, or phrases?
2. **Part of speech and sense:** Which exact POS and sense of each endpoint are involved? Do not rely on spelling alone.
3. **Relation type:** Is the relation direct derivation, inflection, shared etymological root, analogical/contrastive coinage, phrase/compound membership, or unrelated?
4. **Direction:** Only assign a derivational direction when independent evidence supports it. Linguabase itself supplies undirected membership.
5. **Layering:** Does the apparent relationship require an intermediate form (for example, a participle or a derived base)? Do not flatten a multi-step path into a false direct edge.
6. **Evidence independence:** Record independent dictionary/academic sources. MorphyNet pair matches are useful corroboration, not proof and not assumed statistically independent.
7. **Decision provenance:** Record reviewer, date, source URLs/editions, exact sense/POS, and rationale in the separate human decision ledger. Never treat a sample row, preassessment, or automated score as approval.


### Spot-check observations from the deterministic sample

The sample is a review instrument, not a quality estimate, but its examples show why endpoint membership and cross-source matching cannot be treated as approvals:

- Active MorphyNet matches include `great ↔ greater` with adjective→adjective and adjective→noun records. The adjective comparative reading of *greater* is inflectional, so exact POS and sense must be checked.
- Active MorphyNet matches include `bite ↔ biting` with a noun→verb record. The common *biting* verb form may be an inflectional participle; the matching record does not by itself establish a derivational family edge.
- P1/no-MorphyNet examples include pairs such as `condensation ↔ density`, `dentistry ↔ periodontal`, and `inveterate ↔ venerate`. These may reflect broad family/semantic/etymological association rather than direct derivation.
- The five P1/quarantined-only pairs are `till ↔ until`, `butt ↔ abut`, `gather ↔ together`, `afford ↔ forth`, and `internet ↔ network`. Their corresponding MorphyNet records remain in cross-cluster or intra-cluster quarantine and must not be promoted because they appear in Boku.

These are individual sample observations only, not conclusions about all 47,017 eligible pairs. They reinforce the need for POS/sense adjudication, inflection separation, and quarantine preservation.


#### Follow-up on the quarantined `network ↔ internet` sample pair

Unlike the other quarantined examples, the **network/internet** pair has a plausible documented historical relationship. Etymonline records *internet* as a shortening of *internetwork/inter-network*, formed from `inter-` + `network`; the term *internetwork* was used from 1972 and *internet* from 1974 as its short form. RFC 675 (1974) is an early primary technical document using “Internet” in this context:
- https://www.etymonline.com/word/internet
- https://www.rfc-editor.org/rfc/rfc675

This supports a **layered historical path** `network → internetwork → internet`, not necessarily a simple direct `network → internet` prefixation edge. If Boku does not include `internetwork` as an intermediate lexical node, preserve the pair as a historical/related-term candidate rather than flattening it. The MorphyNet edge remains quarantined until a human review resolves the exact formation path and relation type.


#### Historical analysis of the other four quarantined sample pairs

A source check of the remaining quarantined-only pairs shows why the queue must preserve them for review rather than automatically accept or delete them:

| Pair | Independent historical evidence | Safe interpretation |
|---|---|---|
| `till ↔ until` | *Until* is historically a compound with `un-` from Old Norse `und` meaning “up to/as far as” plus *till*. A 2022 historical-linguistics article also treats *till* and *until* as Old Norse borrowings. | A historical compound/related-form candidate, not the negative English `un-` prefix. The quarantined MorphyNet row's `till#noun → until#unknown` POS annotation is not sufficient. |
| `butt ↔ abut` | *Abut* comes from Old French `aboter/abuter`, from `à` + `boter/bouter`; *butt* is separately traced to a related Old French/Germanic “push/strike” source. | Shared historical root or cognate relationship, not a direct English noun-to-verb derivation from *butt*. |
| `gather ↔ together` | Old English *tōgædere* is `to` + `gædere`, a form related to *geador* and the same historical root as *gather*. | Historical/etymological kinship, not a straightforward modern `to-` + *gather* derivation. |
| `forth ↔ afford` | *Afford* descends from Old English `geforðian`, from completive `ge-` + `forðian`, itself from `forð` (“forth/forward”). The old prefix later reduced to `a-`, and `th` changed to `d`; the modern spelling was later misread as a Latin-looking `af-`. | A genuine historical relation with a layered Old English formation, but not the simple modern `a-` + *forth* segmentation shown by the quarantined edge. The proposal's adjective POS for *forth* also needs correction. |

Sources:
- *Until*: https://www.etymonline.com/word/until and Kortmann, “The Emergence and Loss of the English Minor Complementizers till and until”: https://journals.sagepub.com/doi/10.1177/00754242221126698
- *Abut/butt*: https://www.etymonline.com/word/abut and https://www.etymonline.com/word/butt
- *Together/gather*: https://www.etymonline.com/word/together and the World English Historical Dictionary: https://www.wehd.com/95/Together.html
- *Afford/forth*: https://www.etymonline.com/word/afford and https://www.etymonline.com/word/forth

These cases support preserving historical and cognate relationships in a separate relation layer, while keeping them out of a direct derivational family graph unless the exact formation path, POS, and sense are established.


#### False-similarity example: `inveterate ↔ venerate`

The sample's Linguabase membership row links *inveterate* and *venerate*, but independent etymologies show unrelated roots:
- *Inveterate* comes from Latin `inveteratus`, from `inveterare` (“become old”), built on `vetus/veteris` (“old”): https://www.etymonline.com/word/inveterate
- *Venerate* comes from Latin `venerari` (“revere, worship”), from `venus/veneris` (“love, desire”): https://www.etymonline.com/word/venerate

The resemblance is orthographic, not a shared derivational or etymological family. This is a concrete example of why Linguabase membership cannot be surfaced directly as a WordCard family link.


#### Shared-root but not direct derivation: `solid ↔ solidarity`

The sampled pair *solid/solidarity* is historically related, but not as a direct English derivation. *Solid* comes through Old French *solide* from Latin *solidus*. *Solidarity* entered English from French *solidarité*, from *solidaire*, ultimately from the same Latin *solidus*. The relation is therefore a shared etymological base through French, not a direct `solid → solidarity` suffixation:
- https://www.etymonline.com/word/solid
- https://www.etymonline.com/word/solidarity
- https://www.etymonline.com/word/solidary

If Boku later supports historical cognate/shared-root links, this pair can be considered there. It should not be represented as a direct derivational edge.


#### P2 sample: active MorphyNet does not eliminate inflection and layering

The P2 sample also contains active MorphyNet matches whose exact POS pair changes the interpretation:

- `clean#adjective → cleanest#adjective`: comparative inflection, not a derivational family edge.
- `comply#verb → complying#verb` and `chant#verb → chanting#verb`: participial/inflectional forms, not derivational edges.
- `father#noun → fathered#verb` and `bite#noun → biting#verb`: the source POS and target form suggest a possible layered noun→verb→inflected-form path; do not flatten without sense/POS review.
- `James#noun → Jameson#noun`: a proper-name/patronymic-type relation, not an ordinary common-word family link.
- `dower#noun → dowry#noun`: historical/orthographic kinship needs separate review, not automatic suffixation.
- `hand#noun → handsome#adjective`: a real historical derivational formation with semantic development; it illustrates that some unusual-looking pairs may be valid, but need evidence.

These examples are drawn from the deterministic P2 sample and are not a complete classification of the sample. They demonstrate that even active MorphyNet corroboration must be checked against exact POS, inflection, register, and relation type.


### MorphyNet POS enrichment for the anchor sample

The deterministic sample builder also joins the selected 155 pairs to the directed MorphyNet graph. Each sample row now carries `morphynet_edge_records_json` with the exact source/target lemma and POS, original POS annotations and resolution, relation kind, morpheme type/label, graph partition status/reason, validation status/review reasons, MorphyNet source row IDs, source checksum, and approval state. The sample summary records the graph file checksum and the number of selected pairs with/without matching graph edges.

This enrichment lets reviewers distinguish, for example, adjective comparative forms from noun derivations, verb participles from lexicalized adjectives, and active graph edges from quarantined ones without assuming that an undirected Linguabase pair has a derivational direction.


### OEWN exact-sense evidence enrichment

The sample is generated after the exact OEWN pair join. Each sampled row also retains:
- exact OEWN derivation, pertainym, participle, and other relation-row counts;
- OEWN derivation source direction counts (A→B and B→A);
- the pipe-delimited source/target sense-ID pairs;
- OEWN evidence status, decision state, and approval state.

The sample builder validates that relation counts agree with the number of retained sense-pair IDs and that every OEWN decision remains pending/unapproved. OEWN direction is kept as a source diagnostic only; it does not assign direction to the Linguabase membership. The sample summary reports how many selected pairs have each OEWN relation type.
