# 2026-12-11: Compulsory family, direct edges versus shared etymology

## Why this case matters

The ten-affix pilot contains a useful example where the source graph's endpoint/POS checks are not enough to validate a directed relationship. The MorphyNet graph proposes both a potentially false immediate-base edge and two legitimate English suffix derivatives.

## Source rows in the pinned MorphyNet dataset

| Source | Target | Morpheme | Source row | MorphyNet status |
|---|---|---|---:|---|
| compulsion (noun) | compulsory (adjective) | suffix -ory | 220655 | lexically supported candidate |
| compulsory (adjective) | compulsoriness | suffix -ness | 23934 | review required: target lacks external lexical support |
| compulsory (adjective) | compulsoryness | suffix -ness | 188868 | review required: target lacks external lexical support |
| compulsory (adjective) | compulsorily (adverb) | suffix -ly | 6691 | lexically supported candidate |
| compulsory (adjective) | semicompulsory | prefix semi- | 199105 | review required |
| compulsory (adjective) | noncompulsory | prefix non- | 79560 | review required |

The source status is a candidate classification, not a human decision.

## Independent lexical and etymological evidence

- Collins lists **compulsoriness** as a noun and explicitly says it is derived from *compulsory*: https://www.collinsdictionary.com/dictionary/english/compulsoriness
- Collins lists **compulsoriness** as a derived form of *compulsory*, alongside *compulsorily*: https://www.collinsdictionary.com/dictionary/english/compulsory
- Wiktionary gives *compulsory + -ness* as the formation of **compulsoriness**, and lists **compulsoryness** as an alternative form: https://en.wiktionary.org/wiki/compulsoriness
- Etymonline traces **compulsory** to Medieval Latin *compulsorius*, from Latin *compulsus* and *compellere*: https://www.etymonline.com/word/compulsory
- Etymonline separately traces **compulsion** to Old French *compulsion* / Latin *compulsionem*, also ultimately from *compellere*: https://www.etymonline.com/word/compulsion

## Review interpretation

1. **compulsory → compulsoriness** is a strong direct English derivation candidate. Collins supplies noun POS and direct derivational evidence. The current MorphyNet endpoint-support warning should be resolved with the independent lexical citation, not treated as a reason to reject the edge.
2. **compulsory → compulsoryness** is a spelling-variant candidate. Wiktionary identifies it as an alternative form of *compulsoriness*. Keep the variant relationship explicit rather than silently merging spellings.
3. **compulsory → compulsorily** is a plausible direct -ly derivation and is independently listed by Collins as a derived adverb.
4. **compulsion → compulsory** should not be accepted as an English immediate-base derivation. The etymological sources show two English borrowings from different Latin/French forms related to *compellere*, not an English formation of *compulsory* from *compulsion*. This is a false immediate-base edge even though both endpoints are real and historically related.
5. The family-membership layer may separately consider whether *compulsion* and *compulsory* belong in one shared-etymological-base group. That would require an explicit etymological membership decision and must not be represented as a directed *compulsion → compulsory* edge.
6. **semicompulsory** and **noncompulsory** remain pending until independent lexical, POS, and sense evidence is recorded.

## Data-model consequence

This is a concrete reason to keep directed-edge decisions separate from family-membership decisions:

- A real-word match does not validate the proposed edge.
- A shared historical root does not prove immediate English derivation.
- A lexicalized derived form can be accepted as an edge after independent dictionary evidence resolves missing POS/attestation.
- A family can preserve shared-etymology membership without inventing a direct derivational edge.

No review ledger was populated, no learner-facing approval was granted, and no production data was changed.
