# Send-family lexical and POS audit (2026-12-12)

## Scope and method

This research-only audit checks a curated set of 45 unique spellings and expressions against the exact `vocabulary.json` and `word-metadata.json` on `research/word-family-expansion-2026-12-09`. Exact active status requires a vocabulary row. Metadata-only candidates are reported separately. The set deliberately includes inflections, derivatives, phrasal/compound forms, historical variants, and spelling controls to guard against false family links.

## Dataset reconciliation

- Unique candidates checked: **45**.
- Active vocabulary entries: **3**.
- Active entries with POS metadata: **3 of 3**.
- Absent from active vocabulary: **42**.
- Metadata-only candidates: **1** (`foresee`, verb).

### Active entries

| Word | POS metadata |
|---|---|
| `send` | verb |
| `sending` | noun, verb |
| `sent` | adjective, noun, verb |

### Absent candidates

`sends`, `sender`, `senders`, `sendee`, `sendees`, `sendable`, `sendability`, `resend`, `resends`, `resent`, `resenting`, `resending`, `resendable`, `resendability`, `unsent`, `unsend`, `unsending`, `unsentimental`, `forsend`, `foresend`, `foresee`, `send-off`, `sendoff`, `send-up`, `sendup`, `send-out`, `sendout`, `send-in`, `sendaway`, `send away`, `send forth`, `sended`, `sendest`, `sendeth`, `sendings`, `sending-off`, `sending out`, `godsend`, `god-sent`, `sendance`, `sendal`, `sendalwood`.

## Morphological and historical findings

1. **`send` is an inherited Old English verb**, not a modern transparent derivative. Etymonline traces Old English `sendan` through Proto-Germanic `*sond-`, a causative of a verb meaning “go/journey”; the deeper history is associated with the Indo-European root `*sent-`. This historical connection should not be confused with a productive modern English suffix or family of visually similar words.
2. **`sent` is the standard irregular past tense and past participle** of `send`. Boku also records adjective and noun POS, which should be retained as lexicalized uses rather than flattened into a verb-only inflection.
3. **`sending` is both the verb's -ing form and a noun** for the act or instance of sending. The noun and verb POS are both present in Boku and are appropriate to keep distinct at the sense level.
4. **`sender` is an agent noun** formed from `send + -er`; historical lexicographic evidence records it from around 1200. `sendee` is also recorded in English, but is a less common recipient-role noun. Both are absent from the active Boku vocabulary; do not add without separate lexical/POS review.
5. **`sendable` is listed as a derivative in Oxford-derived dictionary material**, and its likely structure is `send + -able`. `sendability` is a plausible further noun formation but needs direct headword and usage verification before it can be treated as an established Boku candidate.
6. **`resend` is a transparent modern `re- + send` verb**, meaning send again. Its forms `resends`, `resent` (past tense of *resend*), and `resending` should be attached as inflections to the `resend` lexeme. Crucially, the spelling `resent` is also the past tense/adjective of the unrelated verb `resent` (“feel bitterness”), so POS and sense must disambiguate it. It is not safe to infer the family relation from spelling alone.
7. **`unsent`** can function as the negative participial/adjectival form “not sent”; its analysis should be checked in context. Do not automatically add a productive `unsend` verb or `unsending` merely because the form is morphologically conceivable.
8. **Phrasal verbs and phrase-derived nouns** must be represented separately from suffixal derivatives. `send off` and `send up` are verbal phrases; `send-off` and `send-up` are established nouns derived from those phrases. Their hyphenated forms should not be collapsed into a single generic derivation edge. `sendout`, `send-in`, and similar closed/hyphenated variants need independent lexical verification.
9. **`godsend` is historically related but not a straightforward modern verb derivative.** It comes from Middle English `Godes sonde`, “God's messenger / what God sends,” where `sonde` was a noun associated with `sendan`; its spelling was later conformed to the verb. Model it as a historical related formation if included, not as a direct suffixal derivative.
10. **False-family controls:** `resent` (the bitterness verb) is a distinct lexical item despite its identical spelling to the past tense of `resend`; `foresee` is unrelated to `send` and appears only as a metadata-only control; `sendal` is a textile term and should not be grouped with `send`; `sendalwood` is not a verified derivative of the verb. The speculative `sendance` and forms such as `forsend` / `foresend` should remain unapproved absent direct evidence.

## Data and modeling recommendations

- Preserve current Boku POS for `send`, `sending`, and `sent`.
- Model `sent` as an irregular inflection of `send`, while preserving its independent adjective/noun uses.
- Model `sender` as an agent noun from `send`; assess `sendee` separately as a recipient-role noun.
- Treat `resend` as a prefixed verb derived from `send`; attach its inflections to the `resend` lexeme, and disambiguate `resent` by lemma and sense.
- Treat `send-off` and `send-up` as phrase-derived nouns, not ordinary suffixal derivatives.
- Keep `godsend` as a historically related formation with a nominal intermediary.
- Do not import absent candidates or create edges solely from spelling or morphological plausibility.

## Sources

- Etymonline, send: https://www.etymonline.com/word/send
- Etymonline, sender: https://www.etymonline.com/word/sender
- Etymonline, sended: https://www.etymonline.com/word/sended
- Etymonline, send-off / send-up and related entries: https://www.etymonline.com/word/send
- Oxford-derived dictionary entry for send (including sendable and sender): https://kamus.sabda.org/dictionary/Send
- Chambers, send and phrasal verbs: https://chambers.co.uk/search/?query=send&title=21st&xref=21C38383
- Wiktionary, send (supporting historical morphology and cognates): https://en.wiktionary.org/wiki/send

## Review boundary

This is a targeted lexical/POS and morphology audit, not an exhaustive dictionary survey. Candidate absence does not prove invalidity; external attestation does not approve a word for Boku. No vocabulary, metadata, family membership, graph edge, approval, production data, or `main` changes were made.
