# Necessary-family missing derivatives: lexical POS follow-up

**Date:** 2026-12-12  
**Branch:** `research/word-family-expansion-2026-12-09`  
**Scope:** Follow up the four forms missing from the necessary-family seed audit: *necessitate*, *necessitous*, *necessitously*, and *unnecessariness*.  
**Status:** Research-only. No vocabulary rows, POS metadata, curated memberships, graph edges, human decisions, approvals, or `main` changes.

## Findings

| Lemma | POS | Immediate base / history | Treatment |
|---|---|---|---|
| necessitate | verb | Borrowed from Medieval Latin *necessitatus*, past participle of *necessitare*, ultimately from *necessitas* | Dictionary-attested transitive verb. Do not represent it as a simple modern English *necessary + -ate* edge; surface segmentation is not the same as historical derivation. |
| necessitous | adjective | *necessity + -ous*, historically after Middle French *nécessiteux* | Collins and Wiktionary confirm adjective POS and the *necessity + -ous* formation; preserve the French model/borrowing history. |
| necessitously | adverb | *necessitous + -ly* | Collins lists it as a derived adverb; pronunciation dictionary and historical dictionary attest the adverb form. Immediate base is the adjective, not *necessity*. |
| unnecessariness | noun | *unnecessary + -ness* | Morphologically transparent candidate noun from the adjective. Historical dictionary attestation supports the noun, but the form is rare and should not be treated as a core learner word. |

## Distinctions and cautions

1. **Necessitate is not a transparent derivative of necessary.** Its history runs through Medieval Latin *necessitatus / necessitare* and Latin *necessitas*. A modern reader may perceive a *necessitate* / *necessary* family relationship, but an edge must preserve the historical pathway and must not assert a direct English suffixation without evidence.
2. **Necessitous is not simply an inflection or variant of necessary.** It is an adjective associated with *necessity* and historically modeled on French *nécessiteux*. It has several senses, including needy/destitute and necessary/urgent.
3. **Necessitously belongs under necessitous.** The adverb is formed with *-ly* from the adjective. Do not attach it directly to *necessity*.
4. **Unnecessariness belongs under unnecessary.** The noun is a layered adjective-to-noun formation. Keep it distinct from *necessity* and *necessitousness*.
5. **Learner priority is separate from lexical validity.** *Necessitous* and *necessitously* are low-frequency/formal or archaic in some senses; *unnecessariness* is rare. Their attestation does not itself justify inclusion in Boku's active vocabulary.

## Sources

- Wiktionary, [necessitate](https://en.wiktionary.org/wiki/necessitate): verb POS and Medieval Latin/Latin borrowing history.
- Oxford Learner's Dictionaries, [necessitate](https://www.oxfordlearnersdictionaries.com/definition/english/necessitate): formal transitive verb POS, meaning, and early-17th-century origin.
- NETBible Word Study, [necessitate](https://classic.net.bible.org/lexicon.php/xml/xml/lexicon.php?word=necessitate): transitive verb POS and historical dictionary evidence.
- Collins Dictionary, [necessitous](https://www.collinsdictionary.com/us/dictionary/english/necessitous): adjective POS, *necessity + -ous* origin, and derived forms *necessitously* and *necessitousness*.
- Wiktionary, [necessitous](https://en.wiktionary.org/wiki/necessitous): adjective POS and explicit *necessity + -ous* formation after Middle French.
- Wiktionary, [necessitousness](https://en.wiktionary.org/wiki/necessitousness): noun formation from *necessitous + -ness*.
- Routledge Dictionary of Pronunciation for Current English, [entry scan](https://ebis.waterboard.lk/documentation/agmdoc/Nilmini/Data_I/Desktop%20Data/Prounounciation%20Dic%202.pdf#page=918): pronunciation attestations for *necessitously* and related forms.
- Historic Dictionary, [necessitous](https://historicdictionary.com/word/necessitous): historical lexical record.
- Historic Dictionary, [unnecessariness](https://historicdictionary.com/word/unnecessariness): noun attestation and lexical record.
- Etymonline, [necessarily](https://www.etymonline.com/word/necessarily): confirms the separate *necessary + -ly* adverb pathway and historical background of *necessary*.

## Boku reconciliation and review status

The named-family coverage audit lists *necessitate*, *necessitous*, *necessitously*, and *unnecessariness* as absent from active vocabulary. This follow-up verifies lexical/POS evidence only; it does not claim these forms are currently active or metadata-backed. The exact active dataset and metadata must be rechecked at the point of any future inclusion review.

Candidate relationships:
- `necessity#noun → necessitous#adjective` (source-attested formation with French historical qualification)
- `necessitous#adjective → necessitously#adverb`
- `unnecessary#adjective → unnecessariness#noun`
- `necessitate#verb` remains a historically borrowed verb node; do not force a direct modern English `necessary → necessitate` edge.

All relationships remain candidates. No graph edge, family membership, import, or human decision is approved.
