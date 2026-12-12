# Look-family lexical and POS audit (2026-12-12)

## Scope and method

This research-only audit checks 53 unique spellings and expressions against the exact `vocabulary.json` and `word-metadata.json` snapshots on `research/word-family-expansion-2026-12-09`. Active status requires an exact vocabulary row. Metadata-only records are counted separately. The candidate set deliberately includes inflections, derivatives, compounds, phrasal expressions, and spelling controls.

## Dataset reconciliation

- Unique candidates checked: **53**.
- Active vocabulary entries: **4**.
- Active entries with POS metadata: **4 of 4**.
- Absent from active vocabulary: **49**.
- Metadata-only candidates: **1** (`overlook`).

### Active entries and POS

| Word | POS metadata |
|---|---|
| `look` | noun, verb |
| `looking` | adjective, noun, verb |
| `lookout` | noun |
| `overlooked` | adjective, verb |

### Metadata-only candidate

- `overlook`: POS metadata exists, but no exact active vocabulary row was found. Treat this as a data-integrity/reconciliation item, not an automatic repair.

### Absent candidates

`looks`, `looked`, `looker`, `lookers`, `lookable`, `lookability`, `look-out`, `lookoutman`, `lookouts`, `outlook`, `overlooking`, `overlooker`, `overlookable`, `onlooker`, `onlookers`, `good-looking`, `good-lookingness`, `good-looker`, `good-lookers`, `looking-glass`, `look-see`, `look-sees`, `look-in`, `look-up`, `lookdown`, `look-alike`, `lookalike`, `look-alikes`, `looky-loo`, `lookout's`, `unlooked-for`, `well-looking`, `ill-looking`, `looksism`, `lookism`, `lookist`, `lookish`, `lookless`, `lookful`, `lookwise`, `lookaround`, `look-around`, `look-after`, `look-through`, `look-throughs`, `look-back`, `lookback`, `look-forward`, plus the absent `overlook` active-vocabulary row (metadata-only).

## Morphological and historical findings

1. **`look` is an inherited Old English verb and noun.** Old English `locian` continues a West Germanic form; its deeper origin is unknown. The noun is historically derived from the verb. Do not invent a modern English root segmentation beyond the inherited lexical base.
2. **`looks`, `looked`, and verbal `looking` are inflections.** They belong in an inflection paradigm, not as separate derivational edges. `looking` also has lexicalized noun and adjective uses, which justify its multiple POS labels in Boku.
3. **`looker` is an agent noun.** It continues Old English `locere`, formed with the agent suffix `-er`. Its later senses include a person who watches over something and, colloquially, an attractive person. The source history is stronger than merely inferring `look + -er` from spelling.
4. **`overlook` is a genuine `over- + look` formation.** It is recorded from Middle English with senses involving inspecting/surveying; later senses include failing to notice and supervising. `overlooked` and `overlooking` are inflected forms/participles of this verb. Boku has the participle but only metadata, not an active vocabulary row, for the lemma `overlook`.
5. **`outlook` is a prefixal compound/derivative from `out- + look`.** Its historical senses include a place from which one watches and a mental view or prospect. It is not an inflection of `look`.
6. **`lookout` is phrase-derived.** It comes from the verbal phrase `look out` (“be on the watch”) and names a watcher/scout or a vantage point. Preserve the closed compound `lookout` separately from the open verb phrase and hyphenated variant `look-out`.
7. **`onlooker` is built on the agent noun.** It is `on + looker`, not a direct `on- + look` derivation. The modern verb `onlook` is reported as a later back-formation from `onlooker`; do not reverse the direction.
8. **`good-looking` is a compound adjective** from `good + looking/look`, not a suffixal derivative of `look`. Related `good looks` is a phrase. It belongs in a broader cross-family network only if Boku supports compound memberships and multiple bases.
9. **Other compounds and phrase formations need their own labels.** `looking-glass` is a compound; `look-see` is a reduplicative/Chinese-English contact formation meaning an inspection; `look-alike` is a compound from `look + alike`. These should not be flattened into simple prefix/suffix family edges.
10. **Phrasal verbs are not one-word derivatives.** `look after`, `look into`, `look up`, `look over`, `look forward`, `look around`, and related expressions have phrase-level senses. Their open spelling and particle structure should be preserved. A closed or hyphenated form should be included only when independently attested as a lexical item.
11. **`unlooked` and `unlooked-for` are participial formations.** The negative adjective is `un- + looked`, with `unlooked-for` a phrase-level extension. Do not model it as an ordinary suffixal derivative.
12. **Reject visual overgeneration.** Candidates such as `lookability`, `lookful`, `lookless`, `lookish`, `lookwise`, and `lookist` require independent headword/usage evidence; plausible morphology alone is insufficient. `lookism` is a separate modern coinage candidate and should be researched on its own rather than assumed from `look + -ism`.

## Data and modeling recommendations

- Preserve the active POS for `look`, `looking`, `lookout`, and `overlooked`.
- Keep inflections (`looks`, `looked`, verbal `looking)) separate from derivational relations.
- Model `looker` as the agent noun; `onlooker` as `on + looker`.
- Model `overlook` and `outlook` as distinct `over- / out- + look` formations, retaining the missing active lemma and metadata-only mismatch for review.
- Keep `lookout`, `good-looking`, `looking-glass`, `look-see`, and `look-alike` in compound/phrase-formation categories, not simple suffixal derivation.
- Preserve open phrasal verbs and their particles rather than normalizing them into invented closed spellings.
- Do not create graph edges or vocabulary entries from candidate plausibility or spelling resemblance alone.

## Sources

- Etymonline, look: https://www.etymonline.com/word/look
- Etymonline, looking: https://www.etymonline.com/word/looking
- Etymonline, looker: https://www.etymonline.com/word/looker
- Etymonline, overlook: https://www.etymonline.com/word/overlook
- Etymonline, outlook: https://www.etymonline.com/word/outlook
- Etymonline, lookout: https://www.etymonline.com/word/lookout
- Etymonline, onlooker: https://www.etymonline.com/word/onlooker
- Etymonline, good-looking: https://www.etymonline.com/word/good-looking
- Etymonline, look-see: https://www.etymonline.com/word/look-see
- Etymonline, unlooked: https://www.etymonline.com/word/unlooked
- Etymonline, look-alike: https://www.etymonline.com/word/look-alike

## Review boundary

This is a targeted lexical/POS and morphology audit, not an exhaustive dictionary survey. Candidate absence does not prove invalidity; external attestation does not approve a word for Boku. No vocabulary, metadata, family membership, graph edge, approval, production data, or `main` changes were made.
