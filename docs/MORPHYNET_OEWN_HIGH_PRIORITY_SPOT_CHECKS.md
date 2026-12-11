# MorphyNet / OEWN exact-match sample: relation-type spot checks

**Status: research only.**

## Scope

These are purposive examples from the strongest exploratory subset of the MorphyNet/OEWN overlap: both endpoints are already in Boku, both POS values come from source annotations, the graph validator has no review flags, and OEWN target senses are resolved. This is not a random sample and must not be used as a precision estimate.

The six examples show why even an exact cross-source lemma/POS match is not an approval of direct derivational direction or relation type.

| Candidate edge | Evidence and interpretation | Boku handling |
|---|---|---|
| `response#noun → responsive#adjective` (`edge:09f9e3b341d4205a9caa`) | Etymonline traces `response` to Latin `responsum` and `responsive` to Latin `responsivus`, both from `respondere`. OEWN has sense-level derivation records for both the `respond / responsive` and `response / responsive` pairs, plus a pertainym record. The graph contains the response-to-responsive edge but no `respond → response` or `respond → responsive` edge, although `respond#verb` is a Boku node. The pair is sense-sensitive and may be better represented through the common anchor `respond`, rather than as one universal direct parent-child edge. See [Etymonline: response](https://www.etymonline.com/word/response), [responsive](https://www.etymonline.com/word/responsive), and [respond](https://www.etymonline.com/word/respond). | Preserve exact sense evidence. Review whether the family should be anchored at `respond` and whether the relation should be direct, shared-root, or sense-specific. |
| `bile#noun → bilious#adjective` (`edge:0df100d48449a3515010`) | `Bilious` comes through French from Latin `biliosus`, from `bilis` ("bile"); English `bile` also comes from Latin `bilis`. This is a historical shared-base relationship, not a straightforward modern English `bile + -ious` formation. See [Etymonline: bilious](https://www.etymonline.com/word/bilious) and [bile](https://www.etymonline.com/word/bile). | Keep as historical-root evidence unless a direct English derivation is independently established. |
| `sympathy#noun → sympathetic#adjective` (`edge:0fff24810f589f37a598`) | `Sympathy` comes from Greek `sympatheia`; `sympathetic` comes from Greek `sympathetikos`. Both descend from the same Greek base. See [Etymonline: sympathy](https://www.etymonline.com/word/sympathy) and [sympathetic](https://www.etymonline.com/word/sympathetic). | Treat as shared historical-root membership unless sense-level evidence supports a direct English derivation. |
| `anatomy#noun → anatomic#adjective` (`edge:0d278760d9ca43cc591e`) | `Anatomic` comes from Latin `anatomicus`, from Greek `anatomikos`, from `anatomia`. This is a genuine historical relationship, but the adjective is a learned borrowing rather than a clearly productive modern English `-ic` formation. See [Etymonline: anatomy](https://www.etymonline.com/word/anatomy) and [anatomic](https://www.etymonline.com/word/anatomic). | Retain the historical relationship with its source path. Do not generalize the surface `-ic` pattern from this example alone. |
| `antagonist#noun → antagonistic#adjective` (`edge:0393531a7241c178aa1f`) | Etymonline derives `antagonistic` from `antagonist + -ic`. See [Etymonline: antagonist](https://www.etymonline.com/word/antagonist) and [antagonistic](https://www.etymonline.com/word/antagonistic). | Good direct-derivation candidate, still pending human review. |
| `law#noun → lawyer#noun` (`edge:020e93fe88b9a604314f`, `edge:4367e2a8c08490fde368`) | Etymonline traces `lawyer` to Middle English `lawe` plus Old French `-iere`. MorphyNet emits competing `-yer` and `-er` segmentations for the same pair. See [Etymonline: lawyer](https://www.etymonline.com/word/lawyer). | The lexical relation is plausible, but preserve both source analyses for affix-surface review rather than silently choosing one segmentation. |

## Implications

1. Exact MorphyNet/OEWN pair overlap is useful for prioritizing review, not for accepting a direct edge.
2. OEWN derivational relatedness is sense-level and direction-neutral. Multiple sense pairs can connect the same word forms.
3. Some exact matches are best represented as shared historical roots or sibling forms under a common anchor.
4. WordCard should distinguish direct derivation from historical relatives and sense-specific lexical relations.
5. No edge in this document is approved for production.
