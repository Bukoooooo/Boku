# Kind curated-family lexical/POS and sense-aware derivation audit

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Curated forms *kind, kindly, kindness,* and *unkind*, with related forms *kindliness, unkindly,* and *unkindness*.  
**Status:** Research-only. No active vocabulary, POS metadata, curated membership, graph edges, approvals, or `main` changes.

## Lexical and morphological findings

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| kind | adjective, noun | Two historically related but synchronically distinct lexical/POS nodes | The adjective “kind, considerate” is the base for *kindly* and *kindness*. The noun “type, sort” must not be treated as the base of those derivatives merely because the spelling is identical. |
| kindly | adjective, adverb | Adjective: historically from Old English *gecyndelic*, related to *kind* + *-ly*; adverb: *kind#adjective + -ly* in modern productive analysis | Preserve both POS and their senses. The adjective has a long independent history (“natural”, later “pleasant, courteous”); the adverb means “in a kind manner”. |
| kindness | noun | `kind#adjective + -ness` | Etymonline dates it c. 1300 and explicitly gives *kind (adjective) + -ness*. It separately notes Old English *kyndnes* with a different historical meaning (“nation/produce”), which must not be conflated with modern compassionate *kindness*. |
| unkind | adjective | `un- + kind#adjective` | Negative adjective prefix, not a noun-derived form. |
| unkindly | adverb; also adjective in historical/less common usage | Adverb: `un- + kindly#adverb` or `unkind#adjective + -ly`, depending on the sense/history | Etymonline gives an early adverbial form from *un-* + *kindly* and dates senses including “discourteously”. Preserve the layered and sense-specific analysis. |
| unkindness | noun | `un- + kindness` or `unkind#adjective + -ness` | Etymonline explicitly records both possible formations. Morphological selection supports the latter order: *un-* attaches to adjective *kind* before *-ness* nominalizes it. |
| kindliness | noun | `kindly#adjective + -ness` | Etymonline lists it as a related noun under adjective *kindly*. Do not use the adverb sense as the base. |

## Source evidence

1. **Kind and kindly:** Etymonline distinguishes *kind* as noun (“class, sort”) from the adjective “friendly, deliberately doing good to others.” It separately documents *kindly* as both adjective and adverb, with the adjective historically from Old English *gecyndelic* and the adverb from *gecyndelice*. Dictionary.com likewise records both POS and the Old English origin.  
   Sources: [Etymonline: kind](https://www.etymonline.com/word/kind), [Etymonline: kindly](https://www.etymonline.com/word/kindly), [Dictionary.com: kindly](https://www.dictionary.com/browse/kindly).

2. **Kindness:** Etymonline gives *kind (adjective) + -ness* and dates the modern “courtesy, noble deeds” noun to c. 1300. It warns that Old English *kyndnes* had a distinct historical sense “nation” and “produce, an increase”; that older homograph is not the same semantic node as modern *kindness*.  
   Source: [Etymonline: kindness](https://www.etymonline.com/word/kindness).

3. **Unkindness:** Etymonline records the alternatives *un-* + *kindness* or *unkind* + *-ness*. A linguistics textbook explains the affix-selection constraint: *un-* with negative meaning attaches to adjectives, while *-ness* attaches to adjectives to form nouns, so the correct morphological order is `un- + kind → unkind → unkindness`, not noun *kindness* followed by *un-*.  
   Sources: [Etymonline: kindness](https://www.etymonline.com/word/kindness), [Essentials of Linguistics, 2nd ed.](https://files.znu.edu.ua/files/Bibliobooks/Inshi85/0064870.pdf#page=258).

4. **Unkindly:** Etymonline explicitly traces the adverb to *un-* + *kindly* and records its early meanings and later “discourteously, maliciously” senses. Its current adverbial meaning should be attached to the relevant adverb/adjective sense rather than treated as a single unambiguous edge.  
   Source: [Etymonline: kindly](https://www.etymonline.com/word/kindly).

5. **Kindliness:** Etymonline lists *kindliness* as a related noun under adjective *kindly*. This supports a candidate adjective-to-noun path, while its lexical sense should remain distinct from *kindness*.  
   Source: [Etymonline: kindly](https://www.etymonline.com/word/kindly).

## Exact Boku active-dataset reconciliation

Exact spelling lookup in the research-branch `vocabulary.json` and POS lookup in `word-metadata.json`:

| Lemma | Curated membership | Active vocabulary | Boku POS |
|---|---:|---|---|
| kind | Yes | Present | adjective, noun |
| kindly | Yes | Present | adjective, adverb |
| kindness | Yes | Present | noun |
| unkind | Yes | Absent | None |
| kindliness | No | Absent | None |
| unkindly | No | Absent | None |
| unkindness | No | Absent | None |

Three of the four curated forms are active and have POS metadata. *Unkind* is absent, despite being a central adjective in the negative branch. The three related forms are absent from active vocabulary and metadata. This is a coverage report, not an inclusion recommendation.

## Graph and WordCard safeguards

- Keep `kind#adjective → kindness#noun`; do not use `kind#noun` as the base of this abstract noun.
- Keep the two POS senses of *kindly* distinct. It is both an adjective and an adverb, and its adjective sense has historical lexical development beyond a simple contemporary suffix gloss.
- Keep `kind#adjective → kindly#adverb` as the modern transparent adverbial relation, with historical provenance retained.
- Keep `un- + kind#adjective → unkind#adjective → unkindness#noun` as the morphologically selected order.
- Keep *unkindly* as a layered negative branch with source evidence for *un-* + *kindly*; do not silently reduce every sense to one immediate base.
- Keep *kindliness* separate from *kindness*: the immediate bases and meanings differ.
- Boku's missing *unkind* intermediate means the existing curated group does not currently represent a complete negative branch in active dictionary cards.
- All relation and inclusion decisions remain pending.
