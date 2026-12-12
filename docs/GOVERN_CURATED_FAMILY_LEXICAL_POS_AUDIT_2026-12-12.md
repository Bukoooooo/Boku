# Govern family: lexical/POS and immediate-base audit

**Date:** 2026-12-12  
**Branch:** research/word-family-expansion-2026-12-09  
**Scope:** The curated *govern* family and related historical, derivational, and inflectional forms.  
**Status:** Research-only. No vocabulary, metadata, family membership, graph edges, approvals, or main-branch records changed.

## 1. Curated family

| Lemma | POS | Immediate formation/base | Evidence and treatment |
|---|---|---|---|
| govern | verb | Borrowed through Old French *governer* from Latin *gubernare*, originally “steer, pilot” | The ultimate Greek *kybernan* connection is historical etymology, not a modern English prefix/root parse. |
| government | noun | Borrowed from Old French *governement*, from *governer* | Preserve the French borrowing. Although it resembles *govern + -ment*, the historical source is the French noun, not necessarily a fresh English suffixation. |
| governor | noun | Borrowed from Old French *governeor* and directly from Latin *gubernator* | Historical agent noun, but not a modern English *govern + -or* coinage. |
| governmental | adjective | *government* + *-al* | Clear later English derivative from *government*. |
| governing | adjective, noun, verb form | Present participle / gerund of *govern* | Keep inflectional verb-form status separate from lexicalized adjective and noun uses. |

## 2. Related forms and boundary decisions

| Form | POS / status | Treatment |
|---|---|---|
| governed | verb past / participle; noun by specialized use | Inflectional form of *govern*; do not treat as a derivational family member solely because it is stored as a separate spelling. |
| governance | noun | Borrowed through Middle English from Old French *governance*. Historically related to *govern*, but not a new English *govern + -ance* formation. |
| governable | adjective | Direct English *govern + -able* formation, attested from the 17th century. |
| misgovern | verb | *mis-* + *govern*, a clear English prefix formation. |
| ungoverned | adjective | *un-* + past participle *governed*. Preserve the participial base. |
| governability | noun | Potentially *governable + -ity*; not found in the checked Boku active vocabulary or metadata. |
| governorship | noun | Potentially *governor + -ship*; not found in the checked Boku active vocabulary or metadata. |

## 3. Exact Boku active-dataset reconciliation

The research-branch `vocabulary.json` and `word-metadata.json` were checked by exact spelling.

| Lemma | Curated | Active vocabulary | Boku POS metadata |
|---|---:|---|---|
| govern | Yes | Present | verb |
| government | Yes | Present | noun |
| governor | Yes | Present | noun |
| governmental | Yes | Present | adjective |
| governing | Yes | Present | adjective, noun, verb |
| governed | Related | Present | noun, verb |
| governance | Related | Absent | None |
| governable | Related | Absent | None |
| misgovern | Related | Absent | None |
| ungoverned | Related | Absent | None |
| governability | Related | Absent | None |
| governorship | Related | Absent | None |

All five curated spellings are active vocabulary rows and all have POS metadata. The active participial forms *governing* and *governed* must not be counted as independent derivations without a separate lexicalized-sense decision. Absence of related forms is a coverage observation only, not an import recommendation.

## 4. Source evidence

1. **Govern:** Etymonline traces *govern* through Old French *governer* to Latin *gubernare*, originally a nautical verb meaning “steer” or “pilot,” ultimately related to Greek *kybernan*. [Etymonline: govern](https://www.etymonline.com/word/govern)
2. **Government:** Etymonline traces *government* to Old French *governement* from *governer*, so a modern direct English suffix edge should not be presumed. [Etymonline: government](https://www.etymonline.com/word/government)
3. **Governor:** Etymonline traces *governor* to Old French *governeor* and Latin *gubernator*. [Etymonline: governor](https://www.etymonline.com/word/governor)
4. **Governmental:** Etymonline explicitly gives *government + -al*. [Etymonline: governmental](https://www.etymonline.com/word/governmental)
5. **Governable / misgovern / ungoverned:** Etymonline gives *govern + -able*, *mis- + govern*, and *un- +* past participle *governed* respectively. [Etymonline: govern](https://www.etymonline.com/word/govern)

## 5. Research decisions

- Keep the French/Latin borrowing history visible for *government* and *governor*; do not force modern English suffix edges.
- Treat *governmental* as a clear English derivative of *government*.
- Keep *governing* and *governed* as participial forms with their own POS and sense records.
- Treat *governance* as a historically related Old French borrowing.
- Distinguish *governable*, *misgovern*, and *ungoverned* as separate transparent English formations.
- Do not add missing vocabulary, metadata, or family edges as part of this audit.
