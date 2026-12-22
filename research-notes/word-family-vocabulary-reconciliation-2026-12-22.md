# Word-family and vocabulary reconciliation
Date: 2026-12-22

## Scope
Compared the existing `word-families.json` on `research/dataset-integration-2026-12-12` against the current vocabulary on `development/vocabulary-expansion-pilot-2026-12-20`.

This is a membership reconciliation only. It does not certify that every listed word belongs in its assigned family. The current family file has no per-edge source, relation type, confidence score, or licence/provenance metadata, so its links must remain unverified until matched to dataset evidence.

## Results
- Current development vocabulary: **12,376 rows**, **12,376 unique words**.
- Existing family groups: **40**.
- Unique words referenced by those groups: **254**.
- Family words already present in the current development vocabulary: **236**.
- Family words absent from the current development vocabulary: **18**.
- Duplicate membership across groups: **0**.
- Coverage: **92.9%** (236 of 254).

The research branch's own vocabulary snapshot is older (10,927 rows), so future reconciliation should target the active vocabulary branch or a deliberately refreshed research snapshot.

## Missing family members
These 18 entries are absent from the current development vocabulary:

| Family base | Missing members |
|---|---|
| inform | uninformed, misinformation |
| kind | unkind |
| manage | mismanage |
| move | immovable |
| perform | performing |
| rely | unreliable |
| use | reuseable, reusable |
| vary | various |
| decide | indecisive, indecision |
| explain | explained |
| know | knowledgeable, unknowingly |
| train | trainee |
| write | rewrite, rewriting |

Note: `reuseable` and `reusable` are separate spellings in the family file. Review them as a spelling/variant issue rather than automatically treating them as two independent vocabulary targets.

## Next integration requirements
1. Preserve the 40 groups as legacy candidate data, not as verified production relationships.
2. For each proposed edge, attach evidence identifying the source dataset and source record, plus the relation type (derivation, inflection, or other).
3. Keep inflectional forms distinct from derivational family members.
4. Reconcile missing vocabulary entries against learner relevance and definition availability before adding them.
5. Generate a review queue for unsupported, ambiguous, or conflicting relationships.
6. Do not import raw dataset files into the application repository; retain reproducible source retrieval and licence attribution in the pipeline.

## Compared revisions
- Family file: `research/dataset-integration-2026-12-12`, blob `b9bc30fff80033646c7bbe98307ba32bc7c16c90`.
- Vocabulary file: `development/vocabulary-expansion-pilot-2026-12-20`, blob `4fe88e70b46e9207a8eadacc836b5633fbd1fa35`.
