# 2026-12-11: High-priority affix pilot coverage results

## Scope and source

This is a diagnostic profile of the ten-affix pilot defined in `2026-12-11-high-priority-affix-edge-review-pilot.md`: `un-`, `re-`, `pre-`, `dis-`, `-ness`, `-ment`, `-able`, `-less`, `-ful`, and `-tion`.

Source artifact: successful GitHub Actions run [48704691507](https://github.com/Bukoooooo/Boku/actions/runs/48704691507), artifact `boku-word-family-research`. All counts below refer to the pinned MorphyNet graph and pinned OEWN 2025 source in that artifact.

## Overall result

- Pilot MorphyNet relationship records: **22,192**.
- `lexically_supported_candidate`: **2,491**.
- `review_required`: **19,701**.
- Exact MorphyNet/OEWN lemma-and-POS pair matches: **1,460**.
- Human approvals: **0**.
- Production approvals: **0**.

The word-level status `lexically_supported_candidate` only says that the endpoints have lexical-listing support under the current validator. It does not establish that the proposed derivational relationship, affix analysis, sense fit, or learner-facing family membership is correct.

Likewise, the 1,460 OEWN matches are pair-level relatedness evidence, not direction evidence or automatic approvals. OEWN's `derivation` relation is symmetric and appears on both senses. Its stored source/target row order must not be interpreted as base-to-derived direction. See the OEWN format specification: https://github.com/globalwordnet/english-wordnet/blob/main/FORMAT.md (the symmetric-relation rule for `derivation`).

## Per-affix profile

| Pilot affix | Candidate edges | Lexically supported candidates | Review required | Exact OEWN pair matches |
|---|---:|---:|---:|---:|
| `un-` | 5,437 | 560 | 4,877 | 0 |
| `re-` | 2,358 | 215 | 2,143 | 0 |
| `pre-` | 1,648 | 46 | 1,602 | 0 |
| `dis-` | 524 | 97 | 427 | 0 |
| `-ness` | 5,932 | 1,040 | 4,892 | 1,185 |
| `-ment` | 571 | 169 | 402 | 161 |
| `-able` | 2,450 | 204 | 2,246 | 73 |
| `-less` | 2,379 | 69 | 2,310 | 0 |
| `-ful` | 833 | 50 | 783 | 0 |
| `-tion` | 60 | 41 | 19 | 41 |

The 1,460 OEWN matches consist of suffix-labelled MorphyNet edges: 1,185 `-ness`, 161 `-ment`, 73 `-able`, and 41 `-tion`. The only prefix-labelled edge among all 5,628 T1 matches in the full graph is `climate (noun) → acclimate (verb)`, annotated with `ac-`. There are no exact OEWN pair matches for the pilot prefixes `un-`, `re-`, `pre-`, or `dis-`, nor for `-less` or `-ful`.

This does **not** show that those affixes or relationships are invalid. OEWN coverage is incomplete for the purpose of this pilot, and absence of an OEWN match is not negative evidence.

## Morphological patterns and review traps

### Prefixes

- **`un-`**: 3,186 of 5,437 edges are adjective-to-adjective. Other POS transitions also occur. The pilot must distinguish productive negation/reversal from lexicalized forms, uncommon coinages, and unsupported targets. Examples in the lexically supported set include `usable → unusable`, `acceptable → unacceptable`, and `knowingly → unknowingly`. These are candidates, not approvals.
- **`re-`**: the main POS patterns are verb-to-verb (906), noun-to-noun (668), and noun-to-verb (617). Review must distinguish repetition/renewal from reversal, restoration, and lexicalized senses. A same-spelling prefix is not sufficient evidence that the meaning is “again.”
- **`pre-`**: adjective-to-adjective (409), noun-to-adjective (388), noun-to-noun (381), and verb-to-verb (184) are prominent. The prefix can express temporal or ordering relations, but many rare technical forms require endpoint and meaning review.
- **`dis-`**: noun-to-noun (164) and verb-to-verb (149) are prominent, with other transitions too. The prefix can mark negation, reversal, separation, or removal. Do not treat every orthographic `dis-` beginning as the same derivational operation.

### Suffixes

- **`-ness`**: 5,090 of 5,932 edges are adjective-to-noun. This is the clearest POS pattern in the pilot, but lexical support does not establish that every proposed noun is conventional or useful to learners.
- **`-ment`**: 443 of 571 edges are verb-to-noun. Review nominalizations whose meanings are lexicalized or whose base-to-derived sense relationship is not transparent.
- **`-able`**: 1,435 edges are verb-to-adjective and 904 noun-to-adjective. Distinguish “can be V-ed,” “suitable for,” and other lexicalized readings; do not infer a single meaning from the spelling alone.
- **`-less`**: 2,124 of 2,379 edges are noun-to-adjective. Review whether the target means absence/lack of the base, whether the noun sense is the relevant base, and whether the resulting word is established.
- **`-ful`**: this affix is functionally split in the candidate data. There are 371 noun-to-adjective edges (e.g. quality/characteristic forms) and 322 noun-to-noun edges (e.g. container or quantity forms such as `basket → basketful`). Do not collapse these into one POS/meaning rule. A future affix explanation should distinguish adjective-forming `-ful` from noun-forming measure/container `-ful`.
- **`-tion`**: 51 of 60 edges are verb-to-noun, but noun-to-noun and adjective-to-noun cases also occur. Some derivations involve spelling changes and allomorphy; suffix recognition must not rely only on a literal final substring.

## Recommended use in Boku

1. Keep the 22,192 records in the research candidate pool; do not bulk-import them into learner-facing WordCards.
2. Use the 2,491 lexical-support candidates as a prioritized review pool, not an approval list.
3. Review the 19,701 review-required edges separately, retaining each reason and source row.
4. Treat OEWN exact matches as symmetric pair-relatedness evidence only. Preserve MorphyNet's proposed direction as a separate source claim that still needs review.
5. Review `-ful` by function/POS rather than as one undifferentiated suffix.
6. Keep each word's POS-specific entry distinct. A family card should show only approved direct relationships, with every displayed word resolving to its canonical WordCard.
7. Record explicit human decisions, evidence, reviewer rationale, and production approval separately from automated validation.

## Provenance

- MorphyNet English derivational morphology v1, source-row provenance retained in the artifact; CC BY-SA 3.0.
- Open English WordNet 2025, pinned revision and SHA-256 retained in the artifact; CC BY 4.0 plus the underlying Princeton WordNet 3.1 license notice.
- Workflow artifact: [run 48704691507](https://github.com/Bukoooooo/Boku/actions/runs/48704691507).

This report is diagnostic research only. It creates no human decisions, approvals, or production family memberships.


## Additional audit: automated preassessment and pilot gaps

The classified-affix preassessment artifact contains all 2,491 lexically supported candidates from this ten-affix pilot. Its machine-only triage is:
- 2,154 labelled likely valid derivational formation.
- 296 left pending because the conservative rule set does not cover the POS/function pattern.
- 41 labelled needs sense review, all from the exact -tion pilot label.
- Human decisions: 0.
- Production approvals: 0.

These are triage labels, not approvals. The clean classified-affix queue does not contain the 19,701 review-required pilot edges. Those must remain in a separate review queue and must not be omitted from human sampling. A review pilot that samples only the clean queue would be biased toward lexically supported endpoints.

Examples show why pending rules should not be converted automatically into approvals:
- The re- candidate member → remember is lexically supported at the endpoint level, but etymological evidence shows remember comes through Old French remembrer and Latin rememorari, not from the English noun member. This is not a direct member → remember derivation.
- The re- candidates solution → resolution and cognition → recognition are also unsafe as direct English base relationships. The words share Latin roots, but resolution is not formed by adding English re- to solution, and recognition is not formed by adding English re- to cognition.
- These examples demonstrate that endpoint lexical support does not validate the proposed immediate base or affix analysis.

The conservative preassessment also leaves valid-looking patterns pending where its rules are incomplete. Examples include adverb-to-adverb un- forms, noun-to-noun re- forms such as repayment or reabsorption, and some verb-to-adjective -ful forms. These should be reviewed by affix function and sense, not automatically rejected or approved.

## Broader -tion nominalization review

The exact -tion pilot label covers only 60 edges. The same broader action/result-noun formation area appears under separate MorphyNet labels:
- -tion: 60 edges, 41 lexically supported candidates, 41 OEWN pair matches.
- -ation: 833 edges, 317 lexically supported candidates, 276 OEWN pair matches.
- -ion: 554 edges, 326 lexically supported candidates, 307 OEWN pair matches.
- -ition: 16 edges, 10 lexically supported candidates, 11 OEWN pair matches.
- -ification: 194 edges, 38 lexically supported candidates, 26 OEWN pair matches.
- -isation: 156 edges, 15 lexically supported candidates, no exact OEWN pair match.
- -ization: 595 edges, 38 lexically supported candidates, 1 OEWN pair match.
- -sion: 2 edges, 1 lexically supported candidate, 1 OEWN pair match.

Together these labels contain 2,410 candidate edges, 786 lexically supported candidates, 1,624 review-required edges, and 663 exact OEWN lemma/POS pair matches. These are not one interchangeable suffix. Treat them as a broader nominalization review family with separate surface labels, stem alternations, and immediate-base analyses. The original -tion-only pilot is incomplete for this process family.

## Inflection and comparative warning

The full-graph POS/inflection evidence audit flags 55,035 edges for POS or morphology review. This includes 4,961 possible inflectional or comparative/superlative suffix cases, with the following surface labels: -ed, -es, -est, -ing, and -s. These categories overlap with other review reasons.

Do not assume every -ed or -ing edge is a simple inflection, because some participial adjectives and gerunds have independent lexical senses. Do not assume every such edge is derivational either. Keep inflectional forms, lexicalized participial adjectives, and derivational family links distinct until reviewed.

## Revised use of the pilot

1. Keep all 22,192 original pilot edges in scope.
2. Review both the 2,491 lexically supported candidates and representative samples from the 19,701 review-required edges.
3. Expand the nominalization pilot beyond the literal -tion label, retaining each separate source affix label.
4. Add explicit review cases for immediate-base errors and shared-root lookalikes.
5. Treat all automated preassessment output as workload ordering only. No record is approved.
