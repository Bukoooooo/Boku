# MorphyNet POS-enrichment interpretation audit

**Branch:** `research/word-family-expansion-2026-12-09`  
**Input:** workflow #887 artifact `16426052095`, source-row audit `build/word-family-boundary-morphynet-source-row-audit.json` and `.md`  
**Pinned MorphyNet source:** `eng/eng.derivational.v1.tsv`, commit `378144f64df58c78db5245af19d16a511ccecf3a`  
**Source SHA-256:** `5920edacc1888b14464fc5cd96beea0a721221d56d1dc0e49de22f4c7c537c50`

## Finding

The artifact's 18 `pos_enrichment_review` statuses all arise from the **target POS field** in the review overlay. The raw TSV rows retain `U/U` (unknown source POS / unknown target POS). In these 18 cases, the lexical overlay supplies a target POS, while the source POS remains unresolved.

Therefore:

- The raw source data has not been rewritten.
- The target POS shown in the proposal record is an overlay enrichment, not the MorphyNet annotation.
- The 18 flags are provenance/annotation reconciliation cases, not 18 proven linguistic errors.
- An enriched target POS does not validate the proposed derivational edge or identify the true source lemma.
- Keep the original TSV `U/U` values and the overlay POS in separate fields.

The 18 rows are:

| MorphyNet row | Raw source token | Target token | Raw POS | Overlay target POS | Morpheme |
|---:|---|---|---|---|---|
| 181953 | `afferentbaroafferent` | `baroafferent` | U/U | adjective | `baro` |
| 171994 | `allelictransallelic` | `transallelic` | U/U | adjective | `trans` |
| 172143 | `genotypeimmunogenotype` | `immunogenotype` | U/U | noun | `immuno` |
| 6242 | `wayunderway` | `underway` | U/U | noun | `under` |
| 169712 | `boratepolyborate` | `polyborate` | U/U | noun | `poly` |
| 89733 | `clapbeclap` | `beclap` | U/U | verb | `be` |
| 158397 | `criticismautocriticism` | `autocriticism` | U/U | noun | `auto` |
| 179279 | `regulatorymyoregulatory` | `myoregulatory` | U/U | adjective | `myo` |
| 13545 | `electronantielectron` | `antielectron` | U/U | noun | `anti` |
| 202479 | `eruptiveaneruptive` | `aneruptive` | U/U | adjective | `an` |
| 125847 | `finalsuperfinal` | `superfinal` | U/U | noun | `super` |
| 65873 | `meanbemean` | `bemean` | U/U | verb | `be` |
| 168150 | `metabolicphotometabolic` | `photometabolic` | U/U | adjective | `photo` |
| 1858 | `midamid` | `amid` | U/U | adjective | `a` |
| 9157 | `nuclideradionuclide` | `radionuclide` | U/U | noun | `radio` |
| 184587 | `penguinlikeunpenguinlike` | `unpenguinlike` | U/U | adjective | `un` |
| 35516 | `showforeshow` | `foreshow` | U/U | verb | `fore` |
| 16689 | `stayforestay` | `forestay` | U/U | noun | `fore` |

A nineteenth concatenated-looking row, `roundaround → around` (row 2790), also has raw `U/U`, but its audit status is `exact_match` because the review overlay did not enrich either POS field. It must not be silently counted as one of the 18 POS-enrichment cases.

## Audit totals and interpretation

The run #887 source-row audit covers 188 unique referenced rows:

- 150 exact six-field source-row matches.
- 4 normalized matches.
- 18 POS-enrichment review statuses.
- 16 placeholder-endpoint unresolved statuses.
- 0 substantive source-row field mismatches.
- 0 unverified proposals.
- 188/188 decisions remain pending; no approvals or rejections were created.

The 18 POS-enrichment records overlap the concatenated-source anomaly investigation, but the two classifications answer different questions. The concatenated-source label describes suspicious raw lemma shape; POS-enrichment describes a difference between raw source annotation and the review overlay. Neither classification is a linguistic verdict.

## Safe handling rule

Store and display these as separate facts:

1. Exact raw MorphyNet source and target strings.
2. Raw source and target POS codes (`U/U` here).
3. Any external/overlay lexical POS resolution, with its source and version.
4. A separate linguistic assessment of whether the edge is a direct derivation, a different formation type, or unresolved.

Do not replace the raw unknown POS with an overlay value, split the concatenated source string automatically, or approve/reject any edge based on this audit alone.
