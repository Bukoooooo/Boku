# Lexical/POS spot-check reconciliation against Boku's active dataset

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Snapshot:** vocabulary.json and word-metadata.json read from the research branch at commit `a8491f205d486ec5c1ea659c441879582b4d8c96`.  
**Status:** Read-only reconciliation. No lexical rows, metadata, family memberships, graph edges, approvals, or production data were changed.

## Method

- Exact, case-sensitive spelling lookup against the first field of each `vocabulary.json` row.
- POS is copied only from the matching `word-metadata.json` entry's `pos` array.
- A missing active vocabulary row is reported as **absent**, even if a source note discusses the word. A metadata-only record would be reported separately; none of the absent forms below had a POS entry in the checked snapshot.
- Morphological evidence and immediate-base hypotheses remain those in the linked family spot-check notes. This report does not convert lexical evidence into a Boku inclusion decision.

## Results

### Employ

The lexical report treats employable as adjective and noun, employability as a noun based on employable#adjective, reemployment as a noun based on employment, and unemployable as a candidate needing stronger direct evidence.

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| `employ` | Absent | Not in active vocabulary |
| `employable` | Absent | Not in active vocabulary |
| `employability` | Absent | Not in active vocabulary |
| `reemployment` | Absent | Not in active vocabulary |
| `unemployable` | Absent | Not in active vocabulary |

### Decide

Only decide#verb and decisively#adverb are active vocabulary entries in this checked set. Other source-attested or candidate forms are not currently active vocabulary entries.

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| `decide` | Present | verb |
| `decisively` | Present | adverb |
| `decisiveness` | Absent | Not in active vocabulary |
| `indecisive` | Absent | Not in active vocabulary |
| `indecisively` | Absent | Not in active vocabulary |
| `indecisiveness` | Absent | Not in active vocabulary |
| `decisional` | Absent | Not in active vocabulary |

### Move

Only move#noun/verb is active. Borrowing history and modern reanalysis for movable-family derivatives remain separate; no absent form should be inferred from spelling.

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| `move` | Present | noun, verb |
| `movability` | Absent | Not in active vocabulary |
| `immovably` | Absent | Not in active vocabulary |
| `immovability` | Absent | Not in active vocabulary |
| `unmovable` | Absent | Not in active vocabulary |
| `unmovably` | Absent | Not in active vocabulary |
| `remover` | Absent | Not in active vocabulary |

### Govern

Active records are govern#verb, government#noun, and governmental#adjective. The adverb and specialist noun discussed in the lexical note are not active vocabulary entries.

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| `govern` | Present | verb |
| `governable` | Absent | Not in active vocabulary |
| `governability` | Absent | Not in active vocabulary |
| `ungovernable` | Absent | Not in active vocabulary |
| `ungovernability` | Absent | Not in active vocabulary |
| `ungovernableness` | Absent | Not in active vocabulary |
| `ungovernably` | Absent | Not in active vocabulary |
| `government` | Present | noun |
| `governmental` | Present | adjective |
| `governmentally` | Absent | Not in active vocabulary |
| `governmentality` | Absent | Not in active vocabulary |

### Organize

Active records are organize#verb, organization#noun, organizational#adjective, and reorganization#noun. Organizationally and reorganizational are not active entries.

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| `organize` | Present | verb |
| `organization` | Present | noun |
| `organizational` | Present | adjective |
| `organizationally` | Absent | Not in active vocabulary |
| `reorganization` | Present | noun |
| `reorganizational` | Absent | Not in active vocabulary |

### Learn

Only learn#verb is active. Learned and unlearned require POS- and sense-specific treatment; the report distinguishes lexicalized adjective senses from inflectional verb forms.

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| `learn` | Present | verb |
| `learnability` | Absent | Not in active vocabulary |
| `learnable` | Absent | Not in active vocabulary |
| `learnedness` | Absent | Not in active vocabulary |
| `learned` | Absent | Not in active vocabulary |
| `unlearned` | Absent | Not in active vocabulary |

### Play

Only play#noun/verb is active. The source's competing analyses for playability remain unresolved; playful-based forms are not active vocabulary entries.

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| `play` | Present | noun, verb |
| `playful` | Absent | Not in active vocabulary |
| `playfully` | Absent | Not in active vocabulary |
| `playfulness` | Absent | Not in active vocabulary |
| `playability` | Absent | Not in active vocabulary |

### Work

Only work#noun/verb is active. The report distinguishes adjective-based workably/workableness, the noun workability, compound workwoman, and workless → worklessness.

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| `work` | Present | noun, verb |
| `workable` | Absent | Not in active vocabulary |
| `workability` | Absent | Not in active vocabulary |
| `workableness` | Absent | Not in active vocabulary |
| `workably` | Absent | Not in active vocabulary |
| `workwoman` | Absent | Not in active vocabulary |
| `workless` | Absent | Not in active vocabulary |
| `worklessness` | Absent | Not in active vocabulary |

### Use

Only use#noun/verb is active. The lexical report preserves ambiguity in usability, distinct noun/verb records for reuse and disuse, and separate immediate bases for reusably and reusability.

| Lemma | Active vocabulary | Boku POS metadata |
|---|---|---|
| `use` | Present | noun, verb |
| `usable` | Absent | Not in active vocabulary |
| `usability` | Absent | Not in active vocabulary |
| `unusable` | Absent | Not in active vocabulary |
| `unusability` | Absent | Not in active vocabulary |
| `reuse` | Absent | Not in active vocabulary |
| `reusable` | Absent | Not in active vocabulary |
| `reusably` | Absent | Not in active vocabulary |
| `reusability` | Absent | Not in active vocabulary |
| `disuse` | Absent | Not in active vocabulary |

## Aggregate

- Unique checked spellings: **65**.
- Present in active vocabulary: **14**.
- Absent from active vocabulary: **51**.
- Present records with POS metadata: **14/14**.
- None of the absent spellings in this spot-check set has a POS metadata entry in the checked snapshot.

## Consequences for the research queue

1. Keep public-source lexical verification and Boku dictionary inclusion as separate decisions. A verified English lemma is not automatically a Boku vocabulary entry.
2. Do not create WordCard family links to absent forms as if they were searchable dictionary records. They may remain in research-only queues until inclusion is deliberately reviewed.
3. For present forms, use Boku's recorded POS as the current application state, but do not treat POS metadata as proof of a derivational edge.
4. Preserve the immediate-base distinctions in the source notes: for example `employable → employability`, `decisive → decisiveness`, `immovable → immovability`, `governmental → governmentally`, `organizational → organizationally`, `playful → playfully/playfulness`, `workable → workably/workableness`, and the separate `reusably` / `reusability` analyses.
5. No production or human-review state is changed by this reconciliation.

## Inputs

- `vocabulary.json`
- `word-metadata.json`
- `docs/EMPLOY_DECIDE_MOVE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md`
- `docs/GOVERN_ORGANIZE_LEXICAL_POS_SPOT_CHECK_2026-12-12.md`
- `docs/LEARN_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md`
- `docs/PLAY_WORK_LEXICAL_POS_SPOT_CHECK_2026-12-12.md`
- `docs/USE_FAMILY_LEXICAL_POS_SPOT_CHECK_2026-12-12.md`
