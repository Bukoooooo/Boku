# Boku named-family lexical and POS coverage audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Inputs:** `data/research/named_family_audit_seeds.json`, `vocabulary.json`, and `word-metadata.json`.  
**Status:** Read-only diagnostic. No vocabulary rows, POS metadata, morphology metadata, family seeds, graph edges, human decisions, or production data were changed.

## Summary

The 31 named-family seed groups contain **332 expected lemmas**, all unique across the seed file. Compared directly against the current Boku `vocabulary.json`:

- **148 / 332** expected lemmas are present in Boku.
- **184 / 332** expected lemmas are absent from the active vocabulary.
- Of those 184 missing forms, **28** are nevertheless present in the 40-group curated `word-families.json` membership file; **156** are absent from both the active vocabulary and curated family memberships.
- All **148 present lemmas** have a non-empty POS list in `word-metadata.json`.
- Only **2** present lemmas have morphology metadata explicitly marked `verification: verified`: `beautiful` and `beautifully`.
- No duplicate expected lemmas occur across the 31 seed groups.

This is a Boku vocabulary coverage measurement, not a claim that the 184 absent forms should all be imported. Some are valid derivational candidates, some are participles or inflections, some are historical borrowings, some have ambiguous immediate bases, and some still need sense/POS review.

**Do not confuse this with exploratory graph coverage.** The separate named-family graph audit previously reported 328/332 expected forms present in the exploratory graph. That graph includes MorphyNet-derived candidates and other research nodes, including forms that are not in the active Boku vocabulary. The 148/332 figure here measures only exact membership in active `vocabulary.json`. Graph presence is not dictionary inclusion, and neither metric is a production approval.

## Per-family coverage

| Family | Expected | In Boku | Missing | Verified morphology metadata | Missing expected lemmas |
|---|---:|---:|---:|---:|---|
| separate | 8 | 8 | 0 | 0 | None |
| necessary | 8 | 4 | 4 | 0 | `necessitate`, `necessitous`, `necessitously`, `unnecessariness` |
| beauty | 7 | 3 | 4 | 2 | `beautify`, `beautification`, `beautician`, `beauteous` |
| act | 8 | 8 | 0 | 0 | None |
| produce | 9 | 8 | 1 | 0 | `reproducible` |
| connect | 11 | 4 | 7 | 0 | `connector`, `disconnect`, `disconnection`, `reconnect`, `reconnection`, `connectable`, `unconnected` |
| create | 15 | 6 | 9 | 0 | `creatively`, `recreate`, `recreation`, `recreationally`, `uncreative`, `uncreatively`, `uncreativeness`, `creationism`, `creationist` |
| different | 13 | 8 | 5 | 0 | `differ`, `differentiator`, `differentially`, `differentiable`, `indifferently` |
| educate | 13 | 4 | 9 | 0 | `educationally`, `educative`, `educability`, `educable`, `uneducated`, `miseducation`, `miseducate`, `reeducate`, `reeducation` |
| nation | 18 | 5 | 13 | 0 | `nationally`, `nationalistic`, `nationalize`, `nationalization`, `internationally`, `internationalism`, `internationalist`, `internationalize`, `internationalization`, `multinational`, `multinationally`, `denationalize`, `denationalization` |
| happy | 6 | 4 | 2 | 0 | `unhappily`, `unhappiness` |
| possible | 8 | 4 | 4 | 0 | `impossibly`, `impossibility`, `possibleness`, `impossibleness` |
| value | 13 | 6 | 7 | 0 | `valuably`, `evaluator`, `invaluable`, `devalue`, `overvalue`, `undervalue`, `valueless` |
| employ | 10 | 5 | 5 | 0 | `employ`, `employable`, `unemployable`, `employability`, `reemployment` |
| decide | 10 | 4 | 6 | 0 | `decisiveness`, `indecisive`, `indecisively`, `indecisiveness`, `undecided`, `decisional` |
| move | 11 | 4 | 7 | 0 | `movable`, `immovable`, `mover`, `removable`, `removalist`, `immovability`, `unmoved` |
| form | 20 | 14 | 6 | 0 | `formalize`, `formalization`, `transformative`, `conformist`, `informative`, `misinformation` |
| use | 17 | 5 | 12 | 0 | `usefully`, `usefulness`, `uselessly`, `uselessness`, `usable`, `usability`, `unusable`, `misuse`, `reuse`, `reusable`, `reusability`, `disuse` |
| care | 10 | 5 | 5 | 0 | `carefulness`, `carelessly`, `carelessness`, `uncaring`, `carer` |
| help | 11 | 3 | 8 | 0 | `helpfully`, `helpfulness`, `helplessly`, `helplessness`, `helper`, `unhelpful`, `unhelpfully`, `unhelpfulness` |
| govern | 9 | 4 | 5 | 0 | `governance`, `governable`, `ungovernable`, `misgovern`, `misgovernment` |
| organize | 10 | 5 | 5 | 0 | `organizationally`, `organizer`, `reorganize`, `disorganized`, `disorganization` |
| communicate | 9 | 3 | 6 | 0 | `communicator`, `communicatively`, `miscommunication`, `telecommunication`, `telecommunicate`, `telecommunicator` |
| develop | 10 | 4 | 6 | 0 | `developmentally`, `underdeveloped`, `undeveloped`, `redevelop`, `redevelopment`, `redeveloped` |
| manage | 11 | 3 | 8 | 0 | `manager`, `managerially`, `mismanage`, `mismanagement`, `manageable`, `unmanageable`, `manageability`, `mismanaged` |
| play | 9 | 2 | 7 | 0 | `playful`, `playfulness`, `playfully`, `playmate`, `replay`, `replayable`, `playability` |
| work | 12 | 3 | 9 | 0 | `workable`, `workability`, `workman`, `workwoman`, `overwork`, `underwork`, `workless`, `unworkable`, `workaholic` |
| run | 8 | 3 | 5 | 0 | `overrun`, `rerun`, `runny`, `outrun`, `underrun` |
| read | 10 | 3 | 7 | 0 | `readable`, `readability`, `unread`, `unreadable`, `reread`, `misread`, `readably` |
| write | 9 | 3 | 6 | 0 | `writable`, `rewrite`, `writerly`, `underwrite`, `underwriting`, `unwritten` |
| learn | 9 | 3 | 6 | 0 | `learned`, `learnedness`, `unlearn`, `relearn`, `unlearned`, `learnable` |

## Missing forms already present in curated family membership

These 28 forms occur in `word-families.json` but not in `vocabulary.json`. Their presence in a curated family group is not proof that they are valid direct derivatives or ready for import.

| Family | Curated but absent from vocabulary |
|---|---|
| beauty | `beautify`, `beautification` |
| create | `creatively`, `recreate`, `recreation` |
| different | `differ` |
| nation | `nationally`, `internationally` |
| possible | `impossibly` |
| employ | `employ` |
| decide | `indecisive` |
| move | `movable`, `immovable` |
| form | `informative`, `misinformation` |
| use | `usefully`, `uselessly`, `reuse`, `reusable` |
| care | `carelessly`, `carelessness` |
| help | `helpfully`, `helplessly`, `helper` |
| manage | `manager`, `mismanage`, `manageable` |
| write | `rewrite` |

## Full curated-family vocabulary coverage

A second comparison across all 40 curated groups in `word-families.json` finds:

- **254 unique curated words** across the 40 groups.
- **188 / 254** are present in active `vocabulary.json`.
- **66 / 254** are absent from active vocabulary.
- Of those 66 absent words, **5** still have POS metadata entries: `differ#verb`, `rely#verb`, `wonderful#adjective`, `knowledge#noun`, and `knowledgeable#adjective`. The other 61 have no POS metadata entry.

| Curated family | Words absent from active vocabulary |
|---|---|
| act | `reactivate` |
| beauty | `beautify`, `beautification` |
| care | `carelessly`, `carelessness` |
| create | `creatively`, `recreate`, `recreation` |
| differ | `differ` |
| employ | `employ` |
| help | `helpfully`, `helplessly`, `helper` |
| hope | `hopeful`, `hopelessly` |
| inform | `informative`, `uninformed`, `misinformation` |
| kind | `unkind` |
| manage | `manageable`, `manager`, `mismanage` |
| move | `movable`, `immovable` |
| nation | `nationally`, `internationally` |
| perform | `performer`, `performing` |
| possible | `impossibly` |
| predict | `predictably`, `unpredictably` |
| rely | `rely`, `reliably`, `reliability`, `unreliable`, `unreliability` |
| responsible | `responsibly`, `irresponsibly` |
| succeed | `unsuccessfully` |
| use | `usefully`, `uselessly`, `reuse`, `reuseable`, `reusable` |
| vary | `various` |
| wonder | `wonderful`, `wonderfully`, `wonderment` |
| friend | `friendliness`, `unfriendly` |
| comfort | `uncomfortably` |
| decide | `indecisive`, `indecision` |
| accept | `unacceptably` |
| apply | `inapplicable` |
| believe | `believable`, `unbelievable`, `believably` |
| explain | `explained` |
| know | `knowledge`, `knowledgeable`, `unknowingly` |
| science | `scientifically` |
| train | `trainee` |
| write | `rewrite`, `rewriting` |

The 66-word list is a membership-versus-vocabulary integrity check, not a recommendation to add every item. Some entries are adverbs, participles, inflections, compounds, or source-specific forms; each needs POS and lexical review.

## Metadata-only records

The same snapshot contains **11,422** non-source entries in `word-metadata.json` versus **10,865** rows in `vocabulary.json`. Across the entire metadata file, only **2 / 11,422** entries contain a morphology object marked verified: *beautiful* and *beautifully*. Every active vocabulary word has a metadata entry, but **557 metadata keys are absent from active vocabulary**. This confirms that the metadata file is a superset rather than a strict one-to-one mirror of the vocabulary. Among the 66 curated words absent from active vocabulary, five already have POS metadata: `differ#verb`, `rely#verb`, `wonderful#adjective`, `knowledge#noun`, and `knowledgeable#adjective`. The remaining 61 have neither active vocabulary rows nor metadata records.

These 557 metadata-only records may be retained for research or other project purposes; this audit does not classify them as errors or delete candidates. The source metadata attributes POS to Princeton WordNet 3.1 (with manual tagging for common function words). Git history shows a separate commit titled “Expand dictionary word classes with WordNet lexical entries,” and the five curated metadata-only words were absent from the earliest checked 5,000-word vocabulary snapshot. This supports treating the metadata file as a deliberate WordNet-derived superset, not as a strict mirror or a list of deleted words. The five curated metadata-only forms are separately listed in [the metadata-only curated-word review queue](BOKU_METADATA_ONLY_CURATED_WORD_REVIEW_QUEUE_2026-12-12.md). The very low morphology-metadata count is a separate coverage gap: the research case studies describe possible relationships, but they have not yet been converted into verified per-word morphology segments.

## Interpretation

1. **POS coverage is not the current bottleneck for existing seed lemmas.** Every expected lemma already present in the Boku vocabulary has POS metadata. This does not guarantee that the POS inventory is complete or sense-specific enough for every derivational decision.
2. **Morphology metadata coverage is very limited.** Only *beautiful* and *beautifully* have explicitly verified morphology segment metadata among these present named-family lemmas. The case-study notes describe candidate relationships, but they do not themselves populate Boku's production morphology metadata.
3. **The missing-word list is a research queue, not an import queue.** Before adding any absent word, check its lexical status, POS, sense, spelling variant, licensing/provenance, and whether it is a lemma, inflectional form, participle, compound, or borrowing.
4. **The audit intentionally does not infer family completeness from the curated `word-families.json` groups.** A curated group is a membership suggestion and may include words absent from the active vocabulary; it does not authorize automatic import or direct parent-child edges. The 28 overlaps above are useful review candidates, not import approvals.
5. **No automatic changes are recommended from this report.** Candidate imports should be staged in a review artifact with source evidence and human decisions, then validated before any production vocabulary or metadata update.

## Reproducibility notes

The calculation used exact case-insensitive membership against the first field of each row in `vocabulary.json`. POS coverage was checked by looking up each present lemma's `pos` array in `word-metadata.json`. Morphology coverage counted only entries whose morphology object had `verification = verified`. The seed groups' 332 expected lemmas were unique, so the per-family totals sum directly to the overall total.

