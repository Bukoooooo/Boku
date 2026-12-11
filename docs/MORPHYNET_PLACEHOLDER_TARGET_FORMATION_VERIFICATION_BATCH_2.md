# Independent Formation Verification: Remaining Placeholder Targets (Batch 2)

Branch: `research/word-family-expansion-2026-12-09`

## Scope

This follow-up checks the targets whose literal MorphyNet source field is `prefix` but for which the TSV did not contain a same-target, same-affix non-placeholder counterpart, plus the two POS-conflicted cases *amain* and *forehold*. It uses independent lexical and specialist references to verify the target's formation. It does not reconstruct or rewrite source rows.

## Findings

| Target | Independent source evidence | Morphological interpretation | MorphyNet source-field conclusion |
|---|---|---|---|
| **heterodont** | Wiktionary explicitly says hetero- + -odont and explains both Greek combining forms: https://en.wiktionary.org/wiki/heterodont | Combining-form construction. The second constituent is -odont, not a free English base word. | A lexical source word is not appropriate. The TSV's literal `prefix` is still a malformed source-field representation for this kind of formation. |
| **bering** | Wiktionary gives be- + ring and an attested dated verb sense: https://en.wiktionary.org/wiki/bering | Direct prefixal formation from the verb/noun *ring* (the entry's word-formation note itself does not supply a MorphyNet source row). | *ring* is a plausible lexical base, but no same-target *ring → bering* record was found in the TSV scan. Keep source endpoint pending. |
| **telenursing** | A peer-reviewed nursing technology article describes telenursing and says tele means connecting electronically to a remote location; NCBI MeSH defines the term as delivery of nursing services via remote telecommunications: https://onlinelibrary.wiley.com/doi/full/10.1111/jjns.12039 ; https://www.ncbi.nlm.nih.gov/mesh/D055817 | Technical compound/combining-form construction: tele- + nursing. | These sources confirm the technical term and structure, not a MorphyNet lexical source row. Keep as technical formation rather than inventing a lexical lemma for tele-. |
| **unforget** | Wiktionary explicitly gives un- + forget and labels the verb informal: https://en.wiktionary.org/wiki/unforget | Direct prefixal derivation from *forget*. | *forget* is the independently attested base, but no same-target *forget → unforget* record was found in the TSV scan. Preserve informal register. |
| **dioxin** | Wiktionary gives di- + oxy(gen) + -in and explains the two-oxygen reference: https://en.wiktionary.org/wiki/dioxin | Technical chemical formation with both prefix/combining element and suffix; not a single ordinary lexical-base derivation. | The MorphyNet row records only `di` as a prefix and has no lexical source. Its analysis is incomplete relative to the specialist decomposition. |
| **preformative** | Wiktionary gives pre- + formative and notes the grammatical term's modelling on Late Latin praeformativus: https://en.wiktionary.org/wiki/preformative | Prefixal formation from *formative*, with a distinct misspelling sense that must not be conflated. | *formative* is a plausible base, but no same-target source row was found in the TSV scan. Keep senses separate. |
| **befezzed** | Wiktionary gives be- + fezzed; it separately analyses *fezzed* as fez + -ed and supplies a historical 1862 quotation: https://en.wiktionary.org/wiki/befezzed | Layered derivation: fez → fezzed → befezzed. The immediate base is *fezzed*, not *fez*. | No same-target *fezzed → befezzed* row was found in the TSV scan. Do not substitute *fez* as the immediate base. |
| **unisex** | Wiktionary explicitly gives uni- + sex: https://en.wiktionary.org/wiki/unisex | Direct prefixal formation from *sex*. | The TSV also contains exact same-target, same-affix, same-POS counterpart `sex → unisex` at row 206968. This is strong internal corroboration, but still retain both original rows and do not auto-approve. |
| **amain** | Wiktionary Etymology 1 gives a- + main (“force, power, strength”) for the adverb; Etymology 2 is a separate verb borrowed from Spanish amainar: https://en.wiktionary.org/wiki/amain | The adverb and verb are separate etymological pathways and must not be merged. | Placeholder row is N→R and corresponds to the a- + noun *main* adverb pathway. The TSV counterpart `main → amain` is N→V, so its target POS conflicts and cannot replace the adverb row. |
| **forehold** (verb) | Wiktionary lists a separate verb sense with fore- + hold: https://en.wiktionary.org/wiki/forehold | The verb must remain distinct from the nautical noun sense. | The TSV contains `hold → forehold` N→N, which supports the noun only. No exact verb-POS counterpart was found; do not use the noun row to repair the verb row. |

## Reconciled status

- The two previously unchecked targets from batch 1, *unisex* and *amain*, now have independent etymological evidence.
- *Unisex* also has an exact same-target, same-affix, same-POS source-word counterpart in MorphyNet.
- *Amain* has a plausible source word (*main*) in another TSV row, but the target POS differs. The adverb and verb etymologies are separate; the mismatch remains unresolved.
- The remaining placeholder rows have enough evidence to describe the target's formation, but not enough to claim that the raw MorphyNet source field has been repaired.
- *Heterodont* and *dioxin* especially demonstrate why a universal “replace prefix with the stripped base” rule would be linguistically unsafe.
- *Befezzed* demonstrates why the immediate derivational base must be preserved: *fezzed*, not *fez*.

## Decision boundary

All findings are research evidence only. No raw TSV row, source annotation, proposal endpoint, family edge, human decision, approval/rejection, production data, learner-facing vocabulary, application file, or `main` branch content was changed.
