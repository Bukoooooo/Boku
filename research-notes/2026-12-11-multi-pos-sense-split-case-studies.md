# 2026-12-11: Multi-POS target and sense-split case studies

These two sampled target lemmas show why the review sample must group one spelling across all POS-specific graph nodes, retain every incoming edge, and keep edge decisions separate from word-level membership.

## 1. redoubt: noun/verb sense collision and false prefix analysis

### MorphyNet records

| Source node | Target node | Proposed analysis | Source row | Status |
|---|---|---|---:|---|
| doubt#noun | redoubt#noun | prefix re- | 220025 | review required |
| doubt#noun | redoubt#unknown | prefix re- | 10641 | review required |

The sample groups both target nodes under the spelling **redoubt**. The noun target is the ordinary fortification/refuge sense. Etymonline and Oxford trace that noun to French *redoute*, Italian *ridotto*, and Medieval Latin *reductus*, ultimately Latin *reducere*. Both explain that the written **b** was added through association with the unrelated verb *redoubt* meaning “to dread.” Sources:

- https://www.etymonline.com/word/redoubt
- https://www.oxfordlearnersdictionaries.com/definition/english/redoubt
- https://en.wiktionary.org/wiki/redoubt

Wiktionary distinguishes two etymologies: the noun from French *redoute*, and the archaic verb from Old French *redouter*, related to *doubt*. Etymonline likewise treats the obsolete verb separately, from French *redouter* and the intensive prefix *re-* plus *douter*.

### Review interpretation

- The **noun** edge doubt → redoubt is a false immediate-base analysis and should be rejected for the fortification sense.
- The unknown-POS edge must not be silently merged with the noun. It requires a sense/POS split before a decision. The archaic verb sense is historically related to *doubt*, but that does not automatically establish a productive English re- derivation from modern *doubt*.
- A word-level WordCard may contain both noun and verb senses, but family memberships and derivational paths must retain their sense/POS distinctions.

This is a strong needs_sense_split review example, not an automatic approval.

## 2. reheat: valid noun evidence outside OEWN and a source-POS mismatch

### MorphyNet records

| Source node | Target node | Proposed analysis | Source row | Status |
|---|---|---|---:|---|
| heat#noun | reheat#verb | prefix re- | 209926 | review required: endpoint POS |
| heat#noun | reheat#noun | prefix re- | 20215 | review required: edge POS not supported by OEWN |

The sample groups **reheat#verb** and **reheat#noun** under one spelling and retains both incoming edges.

Independent evidence shows why the noun must not be rejected merely because OEWN lacks the same POS entry:

- Oxford Advanced Learner's Dictionary lists *reheat* as a verb: https://www.oxfordlearnersdictionaries.com/definition/english/reheat
- Collins lists both verb senses and a British-English noun in aeronautics, meaning another name for afterburning: https://www.collinsdictionary.com/dictionary/english/reheat
- Wiktionary lists noun senses (an afterburner; informally, the act of heating again) and the verb, with the formation *re-* + *heat*: https://en.wiktionary.org/wiki/reheat

### Review interpretation

- The verb derivation is plausible, but the source row identifies **heat#noun** as the immediate base. The intended base for the verb sense should be **heat#verb**. Preserve the original row and POS annotation; do not silently rewrite it.
- The noun is independently attested, especially in aeronautics. Its lexical existence is supported, but its immediate derivational path needs sense-specific review. It may be a nominal use of the verb rather than a direct noun-to-noun prefix formation.
- The OEWN POS mismatch is a review signal, not proof that the noun does not exist.

## Data-model consequences

1. Sample and review by target lemma/WordCard spelling, while retaining every POS-specific node and incoming edge.
2. Record lexical evidence separately from source POS and immediate-base evidence.
3. Do not infer that one POS analysis validates another.
4. Use the needs_sense_split decision or quarantine where the source conflates senses or POS; never force the ambiguity into a single accepted edge.
5. No human decisions or learner-facing approvals were added by these case studies.
