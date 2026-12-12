# Have-family lexical and POS audit (2026-12-12)

## Scope and reconciliation

This is a research-only lexical/POS audit of 68 unique spellings and expressions related to **have**, its inflectional paradigm, the historical **behave** formation, and likely orthographic or etymological false positives. Candidate strings were normalized to lowercase and matched exactly against the current research-branch `vocabulary.json` and `word-metadata.json`.

Snapshot:
- `vocabulary.json` blob: `24748b12af356bd3e65ab2fd35c411a7eadcfecb`
- `word-metadata.json` blob: `1ece540d0e49e6449339f90f694cc4792bdd6038`

Results:
- 68 unique candidates checked.
- 9 exact active vocabulary entries: `have`, `has`, `had`, `haven`, `behave`, `behavior`, `behavioral`, `heaven`, `behalf`.
- All 9 active entries have POS metadata.
- 59 candidates are absent from both active vocabulary and metadata.
- No metadata-only candidates.

The active rows `heaven` and `behalf` are retained as false-positive controls, not members of the have family. `haven` is an etymological boundary case and should not be auto-linked.

## Candidate inventory

```text
have, has, had, having, haves, hast, hath, haven,
behave, behaves, behaved, behaving, behaver, behavers,
behavior, behaviour, behavioral, behavioural, behaviorism, behaviourism,
behaviorist, behaviourist, behavioristic, behaviouristic,
misbehave, misbehaves, misbehaved, misbehaving, misbehavior, misbehaviour,
misbehaver, well-behaved, badly-behaved, ill-behaved, unbehaved,
have-not, have-nots, have-to, had-to, having-to,
havens, havened, havening, haft, hafts, hafted, hafting,
haviour, havior, havering, haver, havers, heave, heaves, heaved,
heaving, behalves, behalved, haveable, haveful, havefulness,
haveability, overhave, underhave, rehave, mis-have
```

## Morphological and historical findings

### 1. Core verb and inflection

- **have** is inherited from Old English `habban`, through Middle English `haven/habben`; it is not a modern derivation from Latin `habere`.
- **has** is the third-person singular present form; **had** is the past tense and past participle. **having** is the present participle/gerund. These belong to the inflectional paradigm, not separate derivational lemmas.
- **hast** and **hath** are historical second- and third-person singular forms. **haves** is a rare/marked form and should not be treated as a normal separate lemma.
- Auxiliary uses and constructions such as **have to**, **had to**, and **having to** are grammatical constructions, not new derivational family members.

### 2. Behave branch

- **behave** is historically analyzed as `be-` + `have`, with an intensive sense related to bearing/conducting oneself. The historical Old English compound `behabban` meant “contain”; the precise route to the modern reflexive sense is not entirely settled.
- **behaves**, **behaved**, and **behaving** are inflectional forms of behave.
- **behavior/behaviour** is a noun formed from behave, but its ending was influenced by Middle English `havour`, a form associated with Old French `aveir/avoir`. Do not describe the full modern spelling as a transparent `behave + -ior` derivation.
- **behavioral/behavioural** derives from behavior/behaviour plus `-al`; the two spellings are regional variants.
- **behaviorism/behaviourism**, **behaviorist/behaviourist**, and **behavioristic/behaviouristic** form a later derivational branch through behavior and behaviorism/behaviorist.
- **misbehave** is `mis- + behave`; **misbehaves**, **misbehaved**, and **misbehaving** are inflections. **misbehavior/misbehaviour** is derived from misbehave. **misbehaver** is a possible agent noun but requires lexical validation before inclusion.
- **well-behaved**, **badly-behaved**, and **ill-behaved** are participial/adverbial compounds or phrase formations, not simple suffixal derivations. **unbehaved** should remain review-only unless a dictionary source and intended sense are confirmed.

### 3. Have-related historical and cognate forms

- **haft** is an Old English word for a handle, related historically to the semantic field of grasping/holding and often connected to the same reconstructed Indo-European root `*kap-`. It is not a modern English derivative formed from the verb **have**. Keep as a cognate/root-level relation only if the data model explicitly supports that relation type.
- **heave** is a distinct inherited verb, not a derivative of modern **have**. Etymological sources discuss a possible deeper relationship through the Germanic/Indo-European “grasp/take” root; preserve that as a cognate hypothesis, never a direct derivational edge.
- **haven** means a harbor. Some etymological accounts connect it with a notion of a place that “holds” ships and possibly the same deep root; others derive it from a separate Germanic harbor word. Its history is not secure enough for a direct `have → haven` derivational edge. The plural **havens** and rare verb forms belong to haven, not have.
- **haver/havers** are not accepted as standard derivatives of have without a specific dialectal or lexical sense and evidence. **havering** should not be inferred from spelling.
- **haviour/havior** are historical spelling/lexical forms associated with behavior and the Middle English/French-derived `havour`; do not add as ordinary modern family lemmas without a clear dictionary entry and regional/archaic label.

### 4. False positives and unsupported formations

- **heaven** is unrelated to **have** despite superficial spelling similarity.
- **behalf** is historically associated with **half/side**, not **have**.
- **overhave**, **underhave**, **rehave**, **haveful**, **havefulness**, **haveability**, **haveable**, and **mis-have** are not established standard family members in this audit. Do not manufacture them from productive-looking affixes.
- **have-not/have-nots** are compounds/constructions built from the independent word **have** and **not**, not ordinary derivational forms of the verb. Treat the pluralized social noun separately if the dictionary includes it.

## Recommended relationship policy

1. Keep `have` as the lexical base and its grammatical forms in an inflection layer.
2. Keep `behave` as a historically related prefixed lexeme with its own inflections.
3. Build the behavior branch from `behave`, preserving spelling variants and derivational stages.
4. Keep `misbehave` under `behave`; keep its inflections and noun derivative distinct.
5. Do not connect `heaven` or `behalf` based on string overlap.
6. Keep `haft`, `heave`, and possibly `haven` in a separate cognate/etymology review layer, never as direct modern derivatives.
7. Keep rare, archaic, dialectal, and speculative forms out of approved family membership until their lexical status, sense, and POS are verified.

## Sources consulted

- Etymonline, “have”: https://www.etymonline.com/word/have
- Etymonline, “behave”: https://www.etymonline.com/word/behave
- Etymonline, “behavior”: https://www.etymonline.com/word/behavior
- Etymonline, “misbehave”: https://www.etymonline.com/word/misbehave
- Etymonline, “haft”: https://www.etymonline.com/word/haft
- H. W. Fowler / Walter W. Skeat, *Origins: An Etymological Dictionary of Modern English*, entry “have”: https://ocw.ui.ac.id/pluginfile.php/1102/mod_folder/content/0/Origins%20-%20An%20Etymological%20Dictionary%20of%20Modern%20English.pdf

## Change boundary

This audit adds documentation only. It does not modify `vocabulary.json`, `word-metadata.json`, family memberships, graph edges, human decisions, approvals, production application files, or `main`.
