# MorphyNet counterpart formation verification: five P4 targets

**Date:** 2026-12-11  
**Status:** independent target-formation verification and source-candidate assessment only. No raw MorphyNet row is corrected and no proposal is approved or rejected.  
**Input:** literal-prefix audit and run #887 P4 case studies.

## Scope and method

The literal-prefix audit identified five same-target, same-affix counterpart rows with exact POS agreement: *petrodollar*, *unisex*, *revamp*, *outstrip*, and the noun sense of *forehold*. This pass checks whether independent lexical references support the target's proposed constituents and whether the candidate source lemma is plausible.

A current dictionary etymology is not proof of the exact Wiktionary revision or template used when MorphyNet was generated. It also does not prove whether the published TSV row came from direct extraction or enrichment. Those provenance questions remain open.

## Findings

| Target | Candidate source | Independent formation evidence | Assessment |
|---|---|---|---|
| *petrodollar* | *dollar* | Etymonline dates the English term to 1974 and explicitly gives petro- + dollar. Collins also identifies petro- + dollar. See https://www.etymonline.com/word/petrodollar and https://www.collinsdictionary.com/dictionary/english/petrodollars | Target formation and lexical candidate strongly supported. The morpheme is a technical/combining prefix petro-, not the ordinary free lexical word *petro*. The exact MorphyNet source row and extraction provenance still require original-source tracing. |
| *unisex* | *sex* | English Wiktionary gives uni- + sex and defines uni- as “one, single”: https://en.wiktionary.org/wiki/unisex | Target formation and candidate constituent supported. This is a prefix + lexical base formation. Current page evidence does not establish the historical revision used by MorphyNet. |
| *revamp* | *vamp* | English Wiktionary explicitly gives re- + vamp (“to patch, repair, or refurbish”) for the verb, and states the noun is derived from the verb: https://en.wiktionary.org/wiki/revamp | Strong support for *vamp → revamp* as a verb derivation. Keep the noun target as a separate layered path, not the same direct source-POS edge. The MorphyNet candidate counterpart is N→V, matching the verb formation. |
| *outstrip* | *strip* | English Wiktionary gives out- + strip and identifies the relevant base sense as obsolete “to move or pass by quickly”: https://en.wiktionary.org/wiki/outstrip | Strong support for the target formation, but sense-sensitive: the base is an obsolete verb sense, not the common modern verb sense “remove.” Boku must preserve the relevant sense/register note and not imply that the everyday modern meaning of *strip* is the source. |
| *forehold* (noun) | *hold* | English Wiktionary Etymology 1 explicitly gives fore- + hold (“the cargo area of an aircraft or ship”), with historical citations: https://en.wiktionary.org/wiki/forehold | Strong support for the noun candidate. The target is a nautical noun. Keep separate from Etymology 2, the rare verb *forehold* “hold or believe beforehand,” which is based on a different sense/POS of *hold*. |

## Important POS and sense distinction

The counterpart scan found an exact target/affix/POS match for the five records listed above. That is a mechanical same-file match, not a guarantee that the source annotation reflects every lexical sense. In particular:

- *revamp* noun is derived from the verb; the N→V counterpart concerns the verb.
- *forehold* has two separate etymologies and POS values. The exact N→N counterpart supports only the nautical noun pathway, not the rare verb pathway.
- *outstrip* depends on an obsolete sense of *strip*. A lemma-only family graph would conceal this semantic restriction.
- *petrodollar* uses the technical combining form petro-, so Boku should retain morpheme-type metadata instead of treating every prefix as semantically identical.
- *unisex* has both adjective and noun uses; the source record's target POS should remain distinct from any other POS not present in that row.

## Source-provenance status

For all five records:

- Current independent references support the target's constituent formation.
- Same-file counterpart rows support a candidate lexical source and matching target/affix/POS fields.
- The exact historical Wiktionary page revision used by MorphyNet has not been recovered.
- The actual morphology-template invocation used by WiktConv has not been recovered.
- No row is classified as confirmed direct extraction.
- No cross-lingual enrichment path is confirmed or excluded.
- No raw source field or POS code is changed.

Recommended provenance label remains `ORIGIN_UNRESOLVED` until the generation-time source evidence is recovered.

## Next steps

1. Recover the pinned MorphyNet source commit's file history and exact physical rows for all five candidates.
2. Retrieve Wiktionary revision history near the likely dataset-generation snapshot and inspect page revision content, not only current rendered pages.
3. Search the exact historical revision for the morphology template and its arguments. Distinguish an explicit derivation template from an etymology tree or plain prose.
4. Inspect WiktConv code and any release/commit referenced by the paper. Confirm whether the linked repository remains accessible and whether its code corresponds to the published dataset.
5. For *outstrip*, verify that the historical *strip* sense is represented in the relevant Wiktionary revision. For *forehold*, keep noun and verb etymologies separate.
6. Only after provenance is established should these candidates enter the human edge-adjudication queue. Approval remains a separate action.

## Decision boundary

- Candidate formations independently supported: 5/5.
- Generation-time Wiktionary revisions recovered: 0/5.
- Exact template invocations recovered: 0/5.
- Confirmed extraction/enrichment origin: 0/5.
- Raw source rows modified: 0.
- Human approvals/rejections created: 0.
- Production families and `main`: unchanged.
