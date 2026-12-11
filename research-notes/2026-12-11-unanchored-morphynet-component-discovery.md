# Unanchored MorphyNet component discovery audit

Date: 2026-12-11  
Research branch: `research/word-family-expansion-2026-12-09`

## Finding

The current Boku candidate graph is deliberately anchored to existing Boku vocabulary and curated family seeds. It is not a complete export of every MorphyNet source component. A separate source-level audit shows that a substantial portion of MorphyNet is currently outside that Boku-anchored graph.

This is not evidence that the omitted words or edges are invalid. It identifies a separate discovery pool that could help Boku expand beyond its existing vocabulary.

## Pinned source and method

- MorphyNet English derivational morphology v1, pinned source revision `378144f64df58c78db5245af19d16a511ccecf3a`.
- Source SHA-256: `5920edacc1888b14464fc5cd96beea0a721221d56d1dc0e49de22f4c7c537c50`.
- License: CC BY-SA 3.0.
- Deduplication key: source lemma, target lemma, source POS, target POS, morpheme, and relation type. All original source rows remain attached.
- Connected components are calculated using the same undirected connectivity principle as the candidate generator, including curated seed links. Components are used only to locate candidate neighborhoods, never as automatic learner-facing families.

The pinned source contains **223,473** unique derivational edge records after the generator's input validation. It rejects 1,409 malformed word-form rows and 4 self-links.

## Full-source versus Boku-anchored coverage

| Scope | Components | Unique words | MorphyNet derivation edges |
|---|---:|---:|---:|
| Components anchored by Boku vocabulary or curated family seeds | 5,841 | 131,682 | 129,521 |
| Components with no Boku or curated-family anchor | 31,755 | 124,506 | 93,952 |
| **Full source graph** | **37,596** | **256,188** | **223,473** |

The selected Boku graph also contains 214 curated seed relationships, giving 129,735 total relationship records in the candidate export. Those 214 are not MorphyNet source edges.

The 93,952 unanchored edges are exactly the difference between the full source edge set and the exported Boku-anchored MorphyNet edge set. The current full MorphyNet/OEWN review queue and ten-affix sample cover the selected Boku-anchored graph only.

## Unanchored component size profile

| Component size | Component count |
|---|---:|
| 2–5 words | 27,056 |
| 6–10 words | 2,963 |
| 11–25 words | 1,454 |
| 26–100 words | 278 |
| Over 100 words | 4 |
| **Total** | **31,755** |

The four components over 100 words deserve special care. Large size is a review signal, not evidence of one coherent learner-facing family.

## Ten-affix pilot coverage outside the current Boku graph

The same ten pilot affix labels occur in **12,943** unanchored MorphyNet edges, across **12,895** target lemmas.

For comparison, the Boku-anchored portion contains 22,191 such edges across 22,043 target lemmas. Thus the ten-affix pilot's Boku-anchored queue is a useful first slice, but it omits a substantial second pool of source-attested candidates.

The source-level totals for the ten pilot affixes are therefore:
- 35,134 MorphyNet edge records across the full source.
- 22,191 in Boku-anchored components, across 21,860 target lemmas.
- 12,943 in unanchored components, across 12,895 target lemmas.
- 34,755 distinct target lemmas across the full source.

These are source candidate counts only. They do not establish that the endpoints are valid English lexical entries, that the edge is a true direct derivation, or that the word is useful to Boku learners.

## Examples of large unanchored neighborhoods

| Example component | Words | MorphyNet edges |
|---|---:|---:|
| `parasite` neighborhood | 144 | 151 |
| `spore` neighborhood | 131 | 130 |
| `syllable` neighborhood | 109 | 110 |
| `toxin` neighborhood | 103 | 102 |
| `pore` neighborhood | 93 | 92 |
| `granulate` neighborhood | 90 | 90 |
| `theism` neighborhood | 84 | 100 |
| `saccharide` neighborhood | 82 | 82 |
| `plankton` neighborhood | 76 | 81 |
| `autotroph` neighborhood | 76 | 79 |

These examples show that the unanchored pool contains potentially useful technical and academic vocabulary, not merely random fragments. They are still exploratory connected components. Each directed relationship and each proposed family boundary requires separate validation.


## Initial lexical-list evidence from SCOWL

A first-pass exact lowercase-headword comparison was run against the pinned SCOWL/ESDB US list from the same workflow source revision (`fb126c0b3666c73ee6e2e76a0302c3725cca0ac7`; SHA-256 `148a0f38631a989759b7852b35d274185c865084cd7c3b656e36200e3a6dd43a`). The comparison uses the same conservative lowercase word-form filter as the candidate validator.

- SCOWL lowercase headwords after filtering: **88,175**.
- Unanchored component words with an exact SCOWL match: **19,184** (about **15.4%**).
- Unanchored MorphyNet edges whose source and target both have SCOWL matches: **6,653** (about **7.1%**).
- Unanchored components with at least 50% of their members matched in SCOWL: **6,079**.
- Unanchored components with at least 80% matched: **395**.

This is lexical-list evidence only. SCOWL is not a comprehensive technical dictionary, so a missing match is not a rejection. The large unanchored scientific neighborhoods may be underrepresented in a general US English word list. The next audit should combine SCOWL with WordNet POS/sense evidence and independent dictionary checks before prioritizing learner-facing candidates.

Examples of unanchored components with relatively useful SCOWL coverage include:
- `merry`: 11 of 19 component words.
- `guile`: 10 of 20.
- `daunt`: 9 of 17.
- `nausea`: 8 of 10.
- `tact`: 8 of 10.
- `obtrusive`: 8 of 16.
- `scrupulous`: 8 of 18.
- `reverent`: 8 of 18.

These are priority leads for a later member-by-member review, not approvals.

## What this changes for Boku research

1. The existing Boku-anchored graph remains appropriate for improving relationships around words already present in Boku.
2. A separate expansion track should examine unanchored components for candidate words and coherent learner-useful subfamilies.
3. The unanchored pool needs endpoint validation against the same pinned lexical sources, plus independent dictionary/corpus evidence where useful.
4. Component-level ranking should consider lexical coverage, POS consistency, source anomalies, component size, multiple parents, and learner utility.
5. Large technical clusters should be split into smaller reviewed family groups where semantic or morphological boundaries require it.
6. No unanchored component should be imported wholesale into the WordCard family panel. Membership and direct relationships still require explicit review and approval.

## Scope and safety

This audit is a discovery inventory only. It does not assign human decisions, learner-facing approvals, or production approvals. It does not change `main`, the website-development branch, or the live site.

Preserve MorphyNet attribution to Batsuren, Bella & Giunchiglia (2021), *MorphyNet*, SIGMORPHON 2021, and comply with the CC BY-SA 3.0 obligations for derived data.
