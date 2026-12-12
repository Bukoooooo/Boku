# Possible-family remaining derivatives lexical/POS spot-check

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** *impossibly, impossibility, possibleness,* and *impossibleness*.  
**Boku snapshot:** Exact lookup in the research-branch `vocabulary.json` and `word-metadata.json`.  
**Status:** Research-only. No vocabulary, POS metadata, family edges, approvals, or `main` changes.

## Findings

| Lemma | POS | Source evidence and immediate-base interpretation | Review treatment |
|---|---|---|---|
| impossibly | adverb | Wiktionary explicitly gives `impossible + -ly`. | Clear English adverb formation from *impossible#adjective*. |
| impossibility | noun | Etymonline gives `impossible + -ity`, while noting it may be from or modeled on Old French *impossibilité*. Wiktionary records the historical French/Latin borrowing and a transparent surface analysis. | Preserve both the borrowing history and synchronic segmentation; do not pretend the English formation history is unambiguous. |
| possibleness | noun | Historic Dictionary records noun attestations in 1737 and 1755; WordNet 2025 also lists the noun. Its early dictionary etymologies point to Latin *possibilitas* / French *possibilité*, not an unequivocal modern English `possible + -ness` coinage. | Lexical item is attested, but preserve the historical formation uncertainty and low frequency. |
| impossibleness | noun | Wiktionary and WebDictionary give `impossible + -ness`; Historic Dictionary records a 1737 attestation and a 2025 WordNet entry. | English adjective-to-noun formation is directly supported; rare and lower priority. |

## Source evidence

1. **Impossibly:** Wiktionary explicitly analyzes the adverb as *impossible + -ly* and records several adverb senses, including “not possibly” and “to the point of impossibility.” WordNet-derived definitions also classify it as an adverb.  
   Sources: [Wiktionary: impossibly](https://en.wiktionary.org/wiki/impossibly), [Wordnik: impossibly](https://www.wordnik.com/words/impossibly).

2. **Impossibility:** Etymonline dates the noun to the late 14th century and gives *impossible + -ity*, while qualifying that it may be from or modeled on Old French *impossibilité*. Wiktionary gives the French/Latin borrowing history and explicitly notes the transparent surface analyses *im- + possibility* and *impossible + -ity*. The safest model preserves both the historical borrowing and the modern compositional reading.  
   Sources: [Etymonline: impossibility](https://www.etymonline.com/word/impossibility), [Wiktionary: impossibility](https://en.wiktionary.org/wiki/impossibility).

3. **Possibleness:** Historic Dictionary records *possibleness* as a noun in Bailey's 1737 dictionary and Scott-Bailey's 1755 dictionary, with etymologies pointing to Latin *possibilitas* and French *possibilité*. It also records Open English WordNet's 2025 noun entry. This is enough to establish lexical attestation, but not enough to claim the historical word was simply coined in English as *possible + -ness*.  
   Source: [Historic Dictionary: possibleness](https://historicdictionary.com/word/possibleness).

4. **Impossibleness:** Wiktionary explicitly gives *impossible + -ness* and noun POS. WebDictionary independently gives the same formation and definition. Historic Dictionary records a 1737 dictionary attestation and an Open English WordNet 2025 entry.  
   Sources: [Wiktionary: impossibleness](https://en.wiktionary.org/wiki/impossibleness), [WebDictionary: impossibleness](https://www.webdictionary.co.uk/words/impossibleness), [Historic Dictionary: impossibleness](https://historicdictionary.com/word/impossibleness).

## Exact Boku active-dataset reconciliation

| Lemma | Active vocabulary | Boku POS |
|---|---|---|
| impossibly | Absent | None |
| impossibility | Absent | None |
| possibleness | Absent | None |
| impossibleness | Absent | None |
| possible | Present | adjective, noun |
| impossible | Present | adjective, noun |
| possibility | Present | noun |

All four target forms are source-attested but absent from active Boku vocabulary and POS metadata. The three base/related forms shown are active with their existing POS metadata. Do not create WordCard targets or graph nodes in production from this report alone.

## Relation and inclusion safeguards

- Keep `impossible#adjective → impossibly#adverb` as the clear English derivational candidate.
- Preserve the historical French/Latin borrowing pathway for *impossibility* alongside its modern surface segmentation; do not force a single historical edge.
- Treat *possibleness* as a historically attested rare noun with unresolved English immediate-base status.
- Keep `impossible#adjective → impossibleness#noun` as the directly supported English formation.
- The existence of *possibleness* does not make it a productive or preferred substitute for *possibility*.
- All four remain research candidates; no human decisions or graph edges are approved.
