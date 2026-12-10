# P1 split-boundary candidate review: morphology and sense-risk pass

**Status:** diagnostic research memo only.  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Input:** workflow artifact from run #871, artifact `16408056031`.  
**Scope:** the 30 P1 proposals whose two endpoint lemmas are attested by OEWN 2025 at the annotated POS.

## Interpretation rules

P1 means only that both endpoint lemma/POS pairs have lexical entries. It does not establish a derivational relationship. None of these 30 proposals has an exact directed OEWN derivation-pair match in the audited snapshot. OEWN glosses are sense context, not etymological proof. The classifications below are review hypotheses to help choose the next evidence source; they are not approvals, rejections, or replacements for the MorphyNet records.

Do not use spelling similarity, apparent prefix stripping, or semantic resemblance as sufficient evidence. In particular, parallel antonymic formations and shared historical roots must not be represented as direct parent-child derivations unless a source documents that exact relation. Layered forms should be traced through an attested intermediate where possible.

## Candidate review queue

| # | Candidate edge | MorphyNet row | Preliminary review hypothesis | Main question / next evidence |
|---:|---|---:|---|---|
| 1 | `accelerate#verb → decelerate#verb` (`de-`) | 11217 | Parallel/oppositional formation risk | Establish whether `decelerate` is formed directly from `accelerate` or independently from a shared Latin base; do not infer direct derivation from antonymy. |
| 2 | `accompany#verb → unaccompanied#adjective` (`un-`) | 204610 | Layered derivation / POS and inflection risk | Likely requires an intermediate such as `accompanied`; separate participial/inflectional formation from prefixation and verify the actual path. |
| 3 | `gather#verb → together#adverb` (`to#Etymology_2`) | 694 | Etymology/annotation ambiguity | The source’s `to#Etymology_2` label must be interpreted from source documentation. The modern senses overlap, but that does not establish a productive derivational edge. |
| 4 | `aesthesia#noun → anesthesia#noun` (`an-`) | 9014 | Plausible prefixal relation; spelling/variant review | Verify historical formation and whether the source treats `an-` as a privative prefix on this exact base. Preserve spelling and dialect variants. |
| 5 | `stun#verb → astonish#verb` (`a-`) | 2851 | High sense/shape mismatch risk | Glosses do not show a transparent derivational relationship. Require historical etymology before considering any relationship; surface resemblance is insufficient. |
| 6 | `bush#noun → rebuke#noun` (`re-`) | 4233 | Strong false-boundary candidate | Endpoint senses are unrelated in the supplied glosses and the proposed remainder does not preserve the base. Check source row and historical etymology; do not promote on form alone. |
| 7 | `butt#noun → abut#verb` (`a-`) | 212 | Possible historical/semantic relation, but POS and sense ambiguity | Check whether the relevant sense of `butt` is the base of `abut`; current noun-to-verb pairing needs historical and sense-specific evidence. |
| 8 | `buy#verb → aby#verb` (`a-`) | 216 | Archaic/rare target; unresolved etymology | Confirm that `aby` is a valid lexical item in the intended sense and whether it is historically derived from `buy`. Do not treat an archaic cognate or spelling variant as a productive derivative. |
| 9 | `capsule#noun → encapsulation#noun` (`en-`) | 205024 | Likely layered derivation | The gloss explicitly relates encapsulation to enclosing as in a capsule, but the likely path may be `capsule → encapsulate → encapsulation`. Verify each intermediate and retain only source-supported direct edges. |
| 10 | `will#verb → chill#verb` (`ch-`) | 4974 | Strong surface-match false-positive risk | OEWN verb senses differ; no transparent prefixal construction is apparent. Check original MorphyNet row and historical evidence. |
| 11 | `compact#noun → decompress#verb` (`de-`) | 206213 | POS/sense mismatch and possible wrong base | The source noun senses shown are not the expected base for `decompress`; investigate whether the intended source node should be another POS or another lemma. Do not silently rewrite the source annotation. |
| 12 | `complex#adjective → multiplex#adjective` (`multi-`) | 5477 | Shared element / parallel formation risk | The glosses suggest `multiplex` means many-part, not necessarily a direct derivative of `complex`. Check historical construction and the role of `-plex`; do not assume `multi- + complex`. |
| 13 | `conceptive#adjective → contraceptive#adjective` (`contra-`) | 5775 | Morphological remainder mismatch | Verify whether the target is built from `concept/conception` or another historical base rather than directly from `conceptive`. Sense similarity is not a derivation path. |
| 14 | `destroy#verb → self-destruct#verb` (`self-`) | 205749 | Shared root / lexicalized compound risk | The target contains `destruct`, not the source lemma `destroy`. Check the `destruct` family and compound formation; do not create a direct `destroy → self-destruct` edge without evidence. |
| 15 | `eat#verb → fress#verb` (`for-`) | 86664 | No visible surface relation; possible historical/variant issue | Glosses are near-synonymous but do not establish derivation. Verify source annotation, historical language, and whether `fress` is a separate lexical formation. |
| 16 | `eat#verb → fret#verb` (`for-`) | 204727 | Strong semantic mismatch risk | Target senses are unrelated to eating in the supplied glosses. Audit the source row and etymology; likely a source or alignment issue, but retain pending until evidence is checked. |
| 17 | `educational#adjective → co-ed#adjective` (`co-`) | 205576 | Abbreviation/lexicalization and false-boundary risk | `co-ed` is a lexicalized form with a distinct history; verify whether it is actually derived from `educational` or from `coeducational/coeducation`. |
| 18 | `electronics#noun → bionics#noun` (`bio-`) | 8651 | Parallel technical formation risk | The technical term `bionics` may combine `bio-` with an electronics-related element, but that does not make `electronics` its direct base. Verify coinage history and morphology. |
| 19 | `enzyme#noun → lysozyme#noun` (`lyso-`) | 12849 | Plausible technical combining-form construction | Verify the term’s coinage and whether `lyso-` attaches to `enzyme` as a constituent or whether the term is independently coined. Keep combining-form analysis distinct from ordinary prefixation. |
| 20 | `explosion#noun → implosion#noun` (`in-`) | 11239 | Parallel/oppositional formation risk | Likely contrastive formations sharing a root rather than a direct derivation. Establish historical formation and do not infer an `in-` prefix on `explosion`. |
| 21 | `interpolate#verb → extrapolate#verb` (`extra-`) | 5025 | Parallel technical formations / shared base risk | The words are contrasting technical terms with distinct histories. Verify whether either is derived from the other; do not collapse them into one direct chain based on the shared `-polate` sequence. |
| 22 | `fetus#noun → superfetation#noun` (`super-`) | 9766 | Shared Latin root / intermediate formation risk | Check the historical formation of `superfetation` and whether `fetus` is the direct English base or only a related Latin element. Preserve the distinction between etymological family and direct derivation. |
| 23 | `aught#noun → freight#noun` (`for-`) | 762 | Strong surface/semantic mismatch risk | Glosses provide no semantic bridge. Verify source row, historical spelling, and source tokenization; do not infer a relation from character overlap. |
| 24 | `greet#verb → regret#verb` (`re-`) | 1201 | Strong false-boundary candidate | The glosses are unrelated and the target does not transparently contain the source base. Check historical etymology and source alignment; spelling overlap is not evidence. |
| 25 | `inflate#verb → deflate#verb` (`de-`) | 2532 | Parallel/oppositional formation risk | These are semantic opposites and may be parallel formations. Verify the historical base and exact derivational direction rather than assuming `deflate` is formed from `inflate`. |
| 26 | `intensifier#noun → bewilder#verb` (`be-`) | 803 | Strong lemma/POS and semantic mismatch risk | Supplied glosses do not support a relation. Check whether the source row has a lemma/POS alignment problem or a historical explanation; retain pending. |
| 27 | `lair#noun → beleaguer#verb` (`be-`) | 11253 | Strong surface/semantic mismatch risk | Glosses do not support the proposed relation. Investigate historical forms and source-row integrity; do not derive from orthographic fragments. |
| 28 | `promote#verb → demote#verb` (`de-`) | 5765 | Parallel/oppositional formation risk | The verbs are antonyms but may be independent formations from a shared Latin base. Verify etymology and direct derivational direction. |
| 29 | `transportation#noun → teleportation#noun` (`tele-`) | 7959 | Coinage/parallel construction risk | `teleportation` is a coined technical term; check whether its formation uses `transportation` as a base or whether it combines `tele-` with a transport element. Avoid a false direct edge. |
| 30 | `university#noun → multiversity#noun` (`multi-`) | 110649 | Plausible analogical/compound formation; directness unresolved | The target is defined as a university system with multiple campuses. Verify whether it was coined directly from `university` plus `multi-` or formed by analogy; distinguish word formation from semantic description. |

## Cross-cutting findings

1. **The current triage labels are appropriately non-decisional.** Several candidates marked as near-base variants are not semantically transparent (`bush → rebuke`, `will → chill`), while some candidates with large string remainders have plausible semantic relationships (`capsule → encapsulation`, `enzyme → lysozyme`). Character-distance bins cannot be used as family-boundary decisions.
2. **Antonym pairs need a dedicated relation class.** `accelerate/decelerate`, `explosion/implosion`, `inflate/deflate`, and `promote/demote` should be tested as parallel formations or shared-root relationships, not presumed direct derivations.
3. **Layered derivation needs explicit paths.** `accompany/unaccompanied` and `capsule/encapsulation` illustrate why a surface prefix match may skip an intermediate form or an inflectional/participial step.
4. **Combining forms and lexicalized compounds need separate handling.** `enzyme/lysozyme`, `electronics/bionics`, `destroy/self-destruct`, and `transportation/teleportation` should not be forced into a simple prefix-to-base rule.
5. **Sense and POS context must be attached to review, not treated as proof.** The supplied OEWN glosses expose several strong mismatch warnings, but a dictionary gloss alone cannot establish historical morphology or invalidate a source row.
6. **No decisions are made here.** All 30 edges remain pending; original source direction, POS, MorphyNet row IDs, source hashes, and licenses remain unchanged. The decision ledger remains untouched.

## Recommended next implementation work

- Add a separate, deterministic **relationship-shape diagnostic** with labels such as `parallel_formation_candidate`, `possible_layered_derivation`, `combining_form_candidate`, `compound_or_lexicalized_form_candidate`, `sense_mismatch_warning`, and `historical_etymology_required`.
- Keep these labels in a diagnostic sidecar, not in the human decision ledger and not in the production graph.
- Include source-row text, exact endpoint POS, all available glosses, and explicit intermediate-form candidates in each dossier.
- Add tests proving that the diagnostic cannot mutate `human_decision`, `approved`, or production approval fields.
- Extend the same review process to P2 only after this P1 diagnostic is validated.

**Safety invariant:** this memo changes no graph edge, family membership, human decision, learner-facing output, production data, or `main` branch.
