# Light: Exact OEWN 2025 Sense Extraction and Fixture Crosswalk

**Status:** Exact source extraction complete; semantic review still required.  
**Research branch:** `research/dataset-integration-2026-12-12`  
**Workflow:** https://github.com/Bukoooooo/Boku/actions/runs/50304689552  
**Artifact:** `boku-light-oewn-2025-senses` (source-attributed JSON; 30-day artifact retention)

## 1. Source verification

The Light entry was extracted from the private mirror pinned to:

- Source: Open English WordNet 2025 Edition
- Upstream tag: `2025-edition`
- Upstream commit: `dc343f2683279ecbb13fab4e2fd778d7b162d287`
- Private mirror revision: `7251b0194967b607fb8126efce2d09b7c068e7ca`
- Upstream archive SHA-256: `7d749f6e2c39e6970e4997839dcf6e42fd281f3c2fae0171d2192bae8cfa4b51`
- Private mirror: 73/73 JSON files previously verified byte-identical to the official 2025 archive.
- Licence: CC BY 4.0 with underlying Princeton WordNet terms. Retain attribution to the Open English WordNet Community and Princeton WordNet and preserve the exact 2025 notice.

The extraction resolved **all 47 sense records**, with no missing synset references and no senses missing glosses.

## 2. Exact 2025 counts

| Part of speech | OEWN sense records |
|---|---:|
| Noun | 14 |
| Verb | 7 |
| Adjective, including satellite adjectives | 25 |
| Adverb | 1 |
| **Total** | **47** |

This is the verified count for the pinned OEWN 2025 archive, not an estimate from the live website.

## 3. Crosswalk against the 15-item PR #219 fixture

PR #219 contains 15 provisional Boku-friendly paraphrases (5 noun, 3 verb, 6 adjective, 1 adverb). It is a UI test fixture; its OEWN `sourceSynsetId` values are all null.

The following crosswalk distinguishes a direct sense match from a paraphrase that combines several source senses.

| Fixture item | Source alignment | Assessment |
|---|---|---|
| Noun n-01: visible electromagnetic radiation | `light%1:19:00::` / `11494354-n` | Direct |
| Noun n-02: brightness/illumination from a source | `light%1:07:01::` / `05025269-n`; `light%1:15:00::` / `08663763-n`; `light%1:26:00::` / `14006789-n` | Combined; split into distinct senses |
| Noun n-03: device that produces light | `light%1:06:00::` / `03670692-n` | Direct; does not cover the separate lighter/igniter sense |
| Noun n-04: perspective or aspect | `light%1:09:01::` / `06220526-n` | Direct |
| Noun n-05: source of understanding, knowledge, or guidance | `light%1:09:00::` / `05815941-n`; `light%1:26:01::` / `14587365-n` | Combined/loose; distinguish mental understanding from spiritual awareness |
| Verb v-01: provide light | `light%2:30:00::` / `00292635-v` | Direct |
| Verb v-02: cause something to start burning | `light%2:43:00::` / `02765572-v`; `light%2:30:01::` / `00589392-v` | Combined; distinguish causing ignition from starting/maintaining a fire |
| Verb v-03: become bright or begin to shine | No matching OEWN 2025 `light` verb sense | Unsupported by OEWN; separately supported by Webster's Reliable (1911), PDF p. 286 / printed p. 266 |
| Adjective a-01: low physical weight | `light%3:00:01::` / `01189951-a` | Direct; preserves the existing Boku legacy meaning |
| Adjective a-02: pale colour | `light%3:00:05::` / `00409737-a` | Direct |
| Adjective a-03: illuminated/bright | `light%3:00:06::` / `00270855-a` | Direct |
| Adjective a-04: small amount, degree, or intensity | `light%3:00:03::` / `01194536-a`; `light%3:00:08::` / `01195419-a` | Combined; distinguish degree/quantity from intensity/force |
| Adjective a-05: not difficult, serious, or demanding | `light%5:00:00:undemanding:01` / `00715651-s`; `light%5:00:02:frivolous:00` / `02128852-s`; `light%5:00:00:frivolous:00` / `02128704-s` | Combined; separate effort, seriousness/entertainment, and triviality |
| Adjective a-06: moving easily/gracefully | `light%5:00:00:light-footed:00` / `01195936-s` | Direct |
| Adverb r-01: travelling with few burdens | `light%4:02:00::` / `00392845-r` | Direct |

### Crosswalk totals

- **9 fixture items** have a direct one-to-one source alignment.
- **5 fixture items** combine or blur multiple source senses and should be split or rewritten.
- **1 fixture item** (verb v-03) has no matching `light` verb sense in pinned OEWN 2025.
- The 15 fixture items map to 21 OEWN sense records when combined groups are expanded; 26 additional OEWN sense records are not represented in the fixture.

These are mapping findings, not an automatic approval of all source senses for Boku.

## 4. All 47 OEWN 2025 sense identifiers

The following index preserves the exact source IDs and gives a short non-verbatim locator label. Full source glosses and examples are in the source-attributed workflow artifact.

### Nouns (14)

| Sense ID | Synset ID | Locator | Fixture status |
|---|---|---|---|
| `light%1:06:00::` | `03670692-n` | Device/source of illumination | Direct: n-03 |
| `light%1:06:01::` | `03671917-n` | Lighter/igniter device | Missing |
| `light%1:07:00::` | `04958550-n` | Visual effect of light in art | Missing |
| `light%1:07:01::` | `05025269-n` | Luminosity/brightness | Partial: n-02 |
| `light%1:07:02::` | `04960557-n` | Gleam/animation of expression | Missing |
| `light%1:09:00::` | `05815941-n` | Mental understanding | Partial: n-05 |
| `light%1:09:01::` | `06220526-n` | Perspective/aspect | Direct: n-04 |
| `light%1:09:02::` | `05620489-n` | Public awareness/exposure | Missing |
| `light%1:10:00::` | `06887069-n` | Visual warning signal | Missing |
| `light%1:15:00::` | `08663763-n` | Illuminated area | Partial: n-02 |
| `light%1:18:00::` | `10296356-n` | Beloved person (figurative) | Missing |
| `light%1:19:00::` | `11494354-n` | Visible electromagnetic radiation | Direct: n-01 |
| `light%1:26:00::` | `14006789-n` | Condition of abundant illumination | Partial: n-02 |
| `light%1:26:01::` | `14587365-n` | Spiritual awareness/divine illumination | Partial: n-05 |

### Verbs (7)

| Sense ID | Synset ID | Locator | Fixture status |
|---|---|---|---|
| `light%2:30:00::` | `00292635-v` | Introduce illumination | Direct: v-01 |
| `light%2:30:01::` | `00589392-v` | Start or maintain a fire | Partial: v-02 |
| `light%2:34:00::` | `01202519-v` | Begin smoking | Missing |
| `light%2:38:00::` | `01982714-v` | Come to rest/settle | Missing |
| `light%2:38:01::` | `01962311-v` | Alight from a horse | Missing |
| `light%2:40:12::` | `02234610-v` | Fall to someone by assignment or chance | Missing |
| `light%2:43:00::` | `02765572-v` | Cause to ignite/burn | Partial: v-02 |

### Adjectives and adjective satellites (25)

| Sense ID | Synset ID | Locator | Fixture status |
|---|---|---|---|
| `light%3:00:01::` | `01189951-a` | Low physical weight | Direct: a-01 |
| `light%3:00:02::` | `01193859-a` | Cheerful/free from sadness | Missing |
| `light%3:00:03::` | `01194536-a` | Low degree/quantity/number | Partial: a-04 |
| `light%3:00:04::` | `01196589-a` | Light military/industrial equipment | Missing |
| `light%3:00:05::` | `00409737-a` | Pale colour | Direct: a-02 |
| `light%3:00:06::` | `00270855-a` | Characterised by/emitting light | Direct: a-03 |
| `light%3:00:07::` | `01194991-a` | Low atomic weight | Missing |
| `light%3:00:08::` | `01195419-a` | Low intensity/power/force | Partial: a-04 |
| `light%5:00:00:digestible:00` | `01185958-s` | Easily digested/not rich | Missing |
| `light%5:00:00:frivolous:00` | `02128704-s` | Silly/trivial | Partial: a-05 |
| `light%5:00:00:ill:01` | `02555295-s` | Faint/light-headed | Missing |
| `light%5:00:00:insignificant:00` | `02172875-s` | Of little importance | Missing |
| `light%5:00:00:insufficient:00` | `02345399-s` | Less than a full/correct amount | Missing |
| `light%5:00:00:light-duty:00` | `01191729-s` | Designed for low weight/easy movement | Missing |
| `light%5:00:00:light-footed:00` | `01195936-s` | Nimble/light in movement | Direct: a-06 |
| `light%5:00:00:loose:02` | `00505439-s` | Loose-grained soil | Missing |
| `light%5:00:00:nonfat:00` | `00996467-s` | Relatively few calories | Missing |
| `light%5:00:00:pure:02` | `01912661-s` | Sound/colour without dulling elements | Missing |
| `light%5:00:00:shallow:02` | `00697019-s` | Easily disturbed sleep | Missing |
| `light%5:00:00:temperate:00` | `02410587-s` | Moderate in consumption | Missing |
| `light%5:00:00:thin:01` | `02422984-s` | Thin/insubstantial | Missing |
| `light%5:00:00:unchaste:00` | `00362917-s` | Historical/derogatory sexual-behaviour sense | Missing; usage review required |
| `light%5:00:00:undemanding:01` | `00715651-s` | Requiring little effort | Partial: a-05 |
| `light%5:00:00:unstressed:00` | `02328120-s` | Unstressed vowel/syllable | Missing |
| `light%5:00:02:frivolous:00` | `02128852-s` | Entertainment, not serious/profound | Partial: a-05 |

### Adverb (1)

| Sense ID | Synset ID | Locator | Fixture status |
|---|---|---|---|
| `light%4:02:00::` | `00392845-r` | With few burdens | Direct: r-01 |

## 5. Research decisions and cautions

1. Preserve the existing Boku adjective definition as the legacy meaning and link it to `light%3:00:01::`; do not replace its wording automatically.
2. Split combined fixture definitions before they are treated as separate sense records.
3. Do not attribute v-03 to OEWN 2025. If Boku wants a "become bright" use, it needs a different source and independent validation.
4. The less common senses need usage/register/domain labels. The historical sexual-behaviour sense is derogatory and should not be displayed without a deliberate editorial decision and warning label.
5. The 47-source-sense count is not a recommendation to display all 47 at once. Boku should distinguish common central senses from technical, literary, historical, figurative, and specialist senses.
6. Exact source sense IDs, synset IDs, POS, glosses, examples, release, and licence attribution must remain attached to every accepted record.
7. Do not silently upgrade from OEWN 2025 to 2026. The 2026 release has separate schema and relation-graph changes already documented in the source register.

## 6. Next research steps

- Compare the 47 OEWN 2025 senses with Webster's Complete, International, and Reliable entries for Light.
- Validate headword boundaries and sense segmentation in the PDF entry structure.
- Build a Boku editorial shortlist: common core senses first, then technical/specialised/figurative/historical senses with appropriate labels.
- Review the 15 prototype paraphrases and produce corrected, one-sense-per-record paraphrases with exact source mappings.
- Continue the 500-headword dictionary coverage probe.
- No production import or website change is authorised by this research report.


## Frequency evidence limitation

The extracted OEWN 2025 Light sense records include sense keys, synset IDs, POS, glosses, examples, members, and source attributes, but no sense-frequency or tag-count field. Therefore the source's sense ordering must not be treated as a frequency ranking. Primary-sense decisions need independent corpus/learner evidence and editorial review.


## Historical WordNet 3.0 tag-count evidence

The 47 OEWN Light sense keys were matched against Princeton WordNet 3.0 `dict/index.sense`:
- 28 senses have a positive historical semantic-concordance tag count.
- 18 are present with tag count 0.
- 1 OEWN sense is absent from the WordNet 3.0 sense index.

Highest counts by POS:
- Noun: physical light/radiation 46; source of illumination 23; perspective 13; brightness 10.
- Adjective: low physical weight 14; pale colour 9; lightly armed/equipped 4.
- Verb: introduce light into 12; begin to smoke / `light up` 10; settle/perch 3; ignite 2.
- Adverb: travel light has 0 historical tags.

These are 2001-era semantic-concordance counts, not modern usage frequencies. Princeton warns that WordNet sense ordering should not be treated as accurate frequency evidence. Full method and limitations: `research/datasets/LIGHT_WORDNET30_TAG_COUNT_EVIDENCE_2026-12-18.md`.
