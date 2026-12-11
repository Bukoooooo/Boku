# Linguabase anchor-pair sample: relationship-type spot checks

**Status: research only.**

## Scope and safeguards

This is a targeted review of representative pairs from the deterministic 155-pair Boku-anchor sample. It is not a random estimate of Linguabase's error rate and it does not approve any family membership or production edge.

- Linguabase v1.1 core snapshot: revision `5ac8e33ce0fb8ee2f1d10d1475214470f37c6a1e` (CC0 1.0).
- MorphyNet English derivational source: pinned commit `378144f64df58c78db5245af19d16a511ccecf3a` (CC BY-SA 3.0).
- Open English WordNet 2025: pinned commit `dc343f2683279ecbb13fab4e2fd778d7b162d287`.
- Every source membership remains undirected. MorphyNet and OEWN matches are evidence signals only; no human decision or production approval is created.

The sample preserves original Linguabase row IDs and endpoint orientation. Where a pair is case-folded for matching, the original casing remains available for review.

## Inflection, POS, and compounding cases

| Pair and source rows | Independent evidence and issue | Recommended Boku treatment |
|---|---|---|
| `bite / biting` (core rows 55151, 55204) | The attached MorphyNet candidate is `bite#noun → biting#verb` with `-ing`. `Biting` is a participial/gerund form of the verb `bite`; the source POS on this edge is inconsistent with that analysis. See [Etymonline: biting](https://www.etymonline.com/word/biting). | Route to POS and inflection review. Do not accept the noun-to-verb edge as derivation. |
| `great / greater` (core rows 154156, 154299) | MorphyNet contains adjective-to-adjective `-er` and adjective-to-noun candidate edges. The adjective `greater` is the comparative form of `great`, not an ordinary derivation. | Keep the comparative in the inflection layer. Review the noun endpoint as a separate sense/POS question. |
| `save / saving` (core rows 277162, 277226) | The candidate edge is `save#noun → saving#noun`. The noun `saving` is a verbal noun from `save` (verb), while `saving` can also be a participial form. See [Etymonline: saving](https://www.etymonline.com/word/saving). | Preserve the noun and participle senses separately. The noun-to-noun source POS edge should not be accepted without correction. |
| `fire / firewood` (core rows 133640, 134209) | `Firewood` is a compound built from `fire + wood`, not an affixal derivative. See [Etymonline: firewood](https://www.etymonline.com/word/firewood). | Use a separately typed compounding relation if Boku elects to display compounds. |

## Shared historical roots and sibling forms

| Pair and source rows | Independent evidence and issue | Recommended Boku treatment |
|---|---|---|
| `ecstasy / ecstatic` (core rows 118297, 118298) | Both histories lead to Greek `ekstasis` / `ekstatikos`. This is historical kinship, not a direct modern English `ecstasy → ecstatic` derivation. See [Etymonline: ecstasy](https://www.etymonline.com/word/ecstasy) and [ecstatic](https://www.etymonline.com/word/ecstatic). | If retained, record a shared etymological base. Do not infer a direct pairwise derivation. |
| `continuum / discontinuous` (core row 89451) | Both connect historically to Latin `continuus`; `discontinuous` includes the negative prefix `dis-`. See [Etymonline: continuum](https://www.etymonline.com/word/continuum) and [discontinuous](https://www.etymonline.com/word/discontinuous). | Shared-root membership only. Do not link the two English forms as direct derivatives. |
| `arrive / river` (core rows 23545, 270622) | The histories point to Latin `ripa`: `arrive` through `ad ripam`, and `river` through `riparia/riparius`. One source record capitalizes `River`, so the case-folded pair also needs proper-name/sense review. See [Etymonline: arrive](https://www.etymonline.com/word/arrive) and [river](https://www.etymonline.com/word/river). | Historical shared-root evidence only, with original capitalization and sense preserved. |
| `correspondence / correspondingly` (core rows 91471, 91482) | `Correspondence` and `correspondingly` are separate formations through `correspond`; the adverb is formed from `corresponding + -ly`. See [Etymonline: correspondence](https://www.etymonline.com/word/correspondence), [corresponding](https://www.etymonline.com/word/corresponding), and [Wiktionary: correspondingly](https://en.wiktionary.org/wiki/correspondingly). | Sibling forms through `correspond`, not a direct edge between the two sampled words. |
| `unlike / unlikely` (core rows 337410, 337419) | `Unlike` is `un- + like`; `unlikely` is `un- + likely`. The pair is not a direct derivation, even though the words belong to a broader `like/likely` family. See [Etymonline: unlike](https://www.etymonline.com/word/unlike) and [unlikely](https://www.etymonline.com/word/unlikely). | Link each form to its supported base. Do not create an unlike-to-unlikely edge. |
| `acquired / request` (core row 32537) | `Acquired` is a participial form of `acquire`; `acquire` and `request` descend from different Latin compounds of `quaerere` ("seek"). They are historical relatives, not direct English derivatives. See [Etymonline: acquire](https://www.etymonline.com/word/acquire) and [request](https://www.etymonline.com/word/request). | Keep `acquired` in the inflection/form layer. If useful, record the historical relationship between `acquire` and `request` separately. |
| `denomination / denominator` (core rows 103856, 103859) | Both forms connect to Latin `denominare`, but neither is a direct derivative of the other. See [Etymonline: denomination](https://www.etymonline.com/word/denomination) and [denominator](https://www.etymonline.com/word/denominator). | Represent as sibling formations under a supported historical base, not as a pairwise edge. |
| `concluding / exclusion` (core row 87648) | `Concluding` is a participial form of `conclude`; `conclude` and `exclude` are separate Latin formations built on `claudere` with different prefixes. See [Etymonline: conclude](https://www.etymonline.com/word/conclude) and [exclusion](https://www.etymonline.com/word/exclusion). | Keep `concluding` in the inflection/form layer. Any `conclude / exclude` connection belongs only in a separately labelled historical-root layer. |

## Proper names and false similarities

| Pair and source rows | Independent evidence and issue | Recommended Boku treatment |
|---|---|---|
| `James / Jameson` (core rows 14940, 14978) | `Jameson` is a patronymic surname meaning "son of James", not an ordinary derivational vocabulary item. See [Behind the Name: Jameson](https://surnames.behindthename.com/name/jameson). | Keep in a separate onomastic layer or exclude from ordinary learner word families. |
| `lighter / sunlight` (core row 191413) | The pair is sense-ambiguous. `Sunlight` uses `light` meaning illumination; `lighter` can be the comparative of `light` meaning not heavy, or a noun related to the verb `light` ("ignite"). These senses should not be collapsed. See [Etymonline: light](https://www.etymonline.com/word/light), [lighter](https://www.etymonline.com/word/lighter), [sunlight](https://www.etymonline.com/word/sunlight), and [Grammarphobia on the two senses of light](https://grammarphobia.com/blog/2018/01/light.html). | No family edge without sense-level evidence. Treat as a homonym/sense trap. |
| `den / density` (core row 103769) | `Den` descends from Old English `denn`; `density` comes from Latin `densus`. The resemblance is not shared derivation. See [Etymonline: den](https://www.etymonline.com/word/den) and [density](https://www.etymonline.com/word/density). | False similarity. Do not create a family relation. |

## Semantic relations mixed into the family candidates

The sample also contains pairs whose OEWN evidence is semantic or lexical rather than derivational. These are direct examples of why the separate word-relations layer is necessary.

| Pair and Linguabase rows | OEWN evidence | Boku treatment |
|---|---|---|
| `disobedience / obedience` (core rows 108873, 222988) | Four OEWN sense-relation records, all `antonym`. | Antonym relation in the separate word-relations database, not a word-family edge. |
| `capable / incapable` (core rows 69637, 174257) | Four OEWN sense-relation records, all `antonym`. | Antonym relation in the separate word-relations database. |
| `glorious / inglorious` (core rows 149841, 176051) | Two OEWN sense-relation records, both `antonym`. | Antonym relation, not a derivational family edge. |
| `detected / undetected` (core rows 105334, 335787) | Two OEWN sense-relation records, both `antonym`. | Antonym relation, not a derivational family edge. |
| `formal / formally` (core rows 140182, 140260) | Two OEWN `pertainym` records. | Keep the adverb/adjective lexical relation distinct from direct derivational evidence. |
| `precise / precisely` (core rows 248349, 248351) | One OEWN `pertainym` record. | Separate pertainym evidence from a reviewed `-ly` derivation. |
| `technical / technology` (core rows 317880, 317999) | Two OEWN `pertainym` records. | Related lexical forms, but not a direct derivational edge without separate evidence. |
| `friction / frictionless` (core rows 142239, 142245) | One OEWN `pertainym` record. | The surface `-less` formation may be reviewed separately; the OEWN relation itself is not a derivation approval. |

The 155-pair sample had **44** pairs with any exact OEWN relation evidence. Across those pairs, there were **33** derivation-evidence pairs, **11** pertainym-evidence pairs, **20** pairs with other sense relations, and **0** participle-evidence pairs. These categories overlap. The four antonym examples above alone account for multiple non-family sense relations.

## Design implications

1. Keep derivation, inflection, compounding, shared etymological roots, and semantic relations in separate layers.
2. Sibling derivatives should connect through a documented common base, not through each other.
3. Preserve source POS, original casing, sense, and source-row orientation. A case-folded pair key is not lexical identity.
4. Proper names and false similarities must not enter the default learner-facing family list.
5. Synonyms and antonyms belong in the separate word-relations database, not in the derivational graph.

All examples above remain research observations. No pair in this document is approved for production.
