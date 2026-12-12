# Science, strong, and train families: lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** Curated family members and targeted related derivatives from the *science*, *strong*, and *train* families.  
**Status:** Research-only. Exact active-dataset status is reported without changing vocabulary, POS metadata, family membership, graph edges, approvals, or main.

## 1. Science family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| science | noun | Borrowed from Anglo-Norman / Old French *science*, from Latin *scientia* (“knowledge”), from *sciens* / *scire* | Preserve the borrowing path. Do not treat the English word as a new derivative of *scientific*. |
| scientific | adjective | Borrowed from French *scientifique*, from Medieval Latin *scientificus*; *scientia* + *-ficus* | A learned Latin/French formation. The English adjective is historically based on Latin *scientia*, not simply English *science + -ific*. |
| scientist | noun | Coined in English with *-ist*, on the basis of Latin *scientia*; some references allow *scientific + -ist* | Record the competing immediate-base analyses rather than forcing a single graph edge. |
| scientifically | adverb | *scientific* + *-ally* / adjective-to-adverb formation | Keep downstream of the adjective, not directly under *science*. |
| scientism | noun | *science* + *-ism* | A later ideological/philosophical noun; keep distinct from *scientist*. |
| scientificness | noun candidate | *scientific* + *-ness* | Morphologically possible, but lexical attestation and usage status require separate verification before inclusion. |

## 2. Strong family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| strong | adjective; adverb use | Native Old English *strang* | Preserve its independent adjective/adverb senses. |
| strength | noun | Old English *strengþu*, an abstract noun from the same Germanic root as *strong* | Historically related, but not a transparent modern English *strong + -th* derivation. The historical suffix is Old English / Proto-Germanic. |
| strongly | adverb | *strong* + *-ly* | Direct adjective-to-adverb formation. |
| strengthen | verb | *strength* + *-en* | Etymonline explicitly gives the noun as immediate base. |
| strengthening | noun; verb participle/gerund | *strengthen* + inflectional *-ing* for the verb form; lexical noun use from the verb | Preserve both POS uses and do not confuse it with a simple inflection-only record. |
| strengthened | verb participle; adjective | *strengthen* + inflectional *-ed* | Keep inflection and adjective use distinct. |
| strengthener | noun | *strengthen* + *-er* | Agent/instrument noun candidate, subject to dictionary-level lexical confirmation. |
| stronger / strongest | adjective inflections | Comparative and superlative forms of *strong* | Inflectional forms, not derivational descendants. |

## 3. Train family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| train | noun; verb | English borrowing through Old French *trainer*; historical sense developed from “draw, drag” to “instruct, discipline” | Preserve noun/verb POS and the semantic history; the teaching sense is a later extension. |
| trainer | noun | *train* (verb) + *-er* | Agent noun, “one who trains/instructs.” |
| training | noun; verb participle/gerund | *train* (verb) + *-ing* | A deverbal noun and inflectional/gerund form; distinguish the noun sense from the verb form. |
| trained | adjective; verb participle | *train* + inflectional *-ed* | Preserve adjective and verb-form POS. |
| trainee | noun | *train* (verb) + *-ee* | Recipient noun, a person undergoing training. Keep the agent/recipient contrast *trainer* vs *trainee*. |
| retrain | verb | *re-* + *train* | Transparent prefixed verb; exact lexical inclusion is separate from morphological plausibility. |
| untrained | adjective; verb participle | *un-* + *trained* | Layered negative formation; do not attach directly to *train* if the participial/adjectival base is intended. |
| trainable | adjective | *train* + *-able* | Potentially productive adjective; verify exact lexical status before adding. |
| trainability | noun | *trainable* + *-ity* | Layered adjective-to-noun formation; do not attach directly to *train*. |

## Source evidence

1. **Science / scientific:** Etymonline traces *science* through Old French to Latin *scientia*, and *scientific* through French *scientifique* to Medieval Latin *scientificus*, from *scientia* + *-ficus*.  
   Sources: [Etymonline: scientific](https://www.etymonline.com/word/scientific), [Oxford English Dictionary: science](https://blogs.shu.edu/theologyofscience/files/2018/05/Science-OED.pdf).

2. **Scientist:** The lexical history records William Whewell's coinage in 1834, formed with *-ist* on Latin *scientia* by analogy with *artist*; an alternative analysis from *scientific + -ist* is also reported. Keep this as competing formation evidence.  
   Source: [Etymologically: scientist](https://etymologically.com/en/scientist).

3. **Strong / strength / strengthen:** Etymonline traces *strength* to Old English *strengþu* and Proto-Germanic *strangitho*, from the same root as *strong*. It explicitly derives *strengthen* from *strength + -en*.  
   Sources: [Etymonline: strength](https://www.etymonline.com/word/strength), [Etymonline: strengthen](https://www.etymonline.com/word/strengthen).

4. **Train / trainer / training / trainee:** Etymonline traces the instructional verb *train* through an earlier physical sense of drawing/dragging; *trainer* is an agent noun from the verb, *training* is a verbal noun, and *trainee* is *train + -ee* for the recipient of training.  
   Sources: [Etymonline: trainer](https://www.etymonline.com/word/trainer), [Etymonline: training](https://www.etymonline.com/word/training), [Etymonline: trainee](https://www.etymonline.com/word/trainee).

## Exact Boku active-dataset reconciliation

The research-branch vocabulary.json and word-metadata.json were checked for exact spellings:

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| science | Present | noun |
| scientist | Present | noun |
| scientific | Present | adjective |
| scientifically | Absent | None |
| scientificness | Absent | None |
| scientism | Absent | None |
| strong | Present | adjective, adverb |
| strongly | Present | adverb |
| strength | Present | noun |
| strengthen | Present | verb |
| strengthening | Present | noun, verb |
| strengthened | Absent | None |
| strengthener | Absent | None |
| stronger | Absent | None |
| strongest | Absent | None |
| train | Present | noun, verb |
| trainer | Present | noun |
| training | Present | noun, verb |
| trained | Present | adjective, verb |
| trainee | Absent | None |
| retrain | Absent | None |
| retraining | Absent | None |
| untrained | Absent | None |
| trainable | Absent | None |
| trainability | Absent | None |

All active entries in this targeted check have POS metadata. Absence is a coverage observation, not an import recommendation. A source-attested or morphologically possible form is not automatically an approved Boku entry.

## Derivation graph and WordCard safeguards

- Keep *science* and *scientific* historically connected through Latin *scientia*, but preserve the French/Medieval Latin borrowing path.
- Keep *scientist* with competing immediate-base analyses documented; do not silently choose one.
- Keep *scientifically* under *scientific*.
- Keep *strength* historically related to *strong* as a same-root noun, not as a modern English suffixal child.
- Keep *strengthen* under *strength*; keep *strengthening* as both noun and verb form where appropriate.
- Keep *trainer* and *trainee* as distinct agent and recipient formations from *train*.
- Keep *training* and *trained* with their noun/adjective and inflectional senses separated.
- All lexical memberships and graph relations remain pending human review. No word or edge is approved by this report.
