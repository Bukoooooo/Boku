# Supplemental lexical-source audit: English Speller Database (ESDB / SCOWL)

Date: 2026-12-16  
Status: promising spelling-candidate source; research only, not an approved dictionary import.  
Boku baseline compared: public `main` `vocabulary.json` snapshot (10,927 unique entries). No files on `main` were changed.

## Executive result

The official English Speller Database (ESDB, formerly SCOWL) is a materially useful candidate source for expanding Boku's spelling coverage. Its maintainer provides a permissive, MIT-like permission notice that explicitly allows use, copying, modification, distribution and sale of ESDB or word lists created from it, provided the copyright and permission notices are preserved. The official documentation says the size-60 list has been vetted for errors and size 70 should also be usable as a spell-checker dictionary.

A pinned generated US-English output was compared locally in-memory with Boku's current public vocabulary:

| Measure | Count |
|---|---:|
| Boku vocabulary entries | 10,927 |
| ESDB generated `en_US.txt` lines | 109,142 |
| Lowercase alphabetic/apostrophe/hyphen forms | 88,175 |
| Lowercase forms without apostrophes (hyphens retained) | 79,455 |
| Lowercase non-apostrophe forms already in Boku | 10,015 |
| Lowercase non-apostrophe forms not in Boku | **69,440** |
| Unique raw capitalized/uppercase forms excluded | 20,967 |
| Unique normalized capitalized/uppercase forms excluded | 20,875 |
| Novel lowercase forms with apostrophes held separately | 8,720 |

These are spelling-list surface forms, not 69,440 approved dictionary headwords. They include inflections, abbreviations, variants and other forms that need lexical filtering. The output list has no POS, definition, sense, etymology or word-family metadata. Do not add the 69,440 count to Boku's approved vocabulary total. The reproducible pinned audit supersedes the earlier 20,941 capitalization figure: it distinguishes 20,967 unique raw capitalized/uppercase forms from 20,875 normalized forms (11,259 alphabetic-only and 9,708 containing nonalphabetic characters). The 8,720 novel lowercase forms containing apostrophes are held in a separate pool and are not included in the 69,440 main candidate count.

The reproducible aggregate audit also cross-checked the 69,440 novel lowercase forms against Boku's 11,473-entry `word-metadata.json`: 543 candidates already have both POS and syllable metadata despite not appearing in `vocabulary.json`. Of the 65 novel forms already present in the 40 curated word-family groups, only 5 have both POS and syllable metadata; 60 lack those metadata fields. These are useful prioritization signals only; neither existing family membership nor metadata presence is an approval to add a WordCard. The metadata/family cross-check does not increase the 69,440 unique spelling-candidate count.

## Exact source identity

- ESDB source repository: https://github.com/en-wl/wordlist
- Reviewed source branch: `v2`
- Source commit: `92f7c7b7943e0f51d29a267cb5f402d5ed78f28b` (2026-12-04)
- Generated-output repository: https://github.com/en-wl/wordlist-diff
- Reviewed generated-output commit: `fb126c0b3666c73ee6e2e76a0302c3725cca0ac7`
- The generated-output commit message points back to the exact source commit above.
- File: `en_US.txt`
- File size: 1,024,457 bytes
- Git blob: `2f851e84a7f58f928f0ca852ee3c156381a8ca54`
- SHA-256: `148a0f38631a989759b7852b35d274185c865084cd7c3b656e36200e3a6dd43a`
- Reproducible aggregate audit: [run 49820228517](https://github.com/Bukoooooo/Boku/actions/runs/49820228517), including POS/syllable metadata cross-check
- Companion notice: `Copyright`, 7,178 bytes, blob `efca59787cec3cae06819a52eb8397a5ee81c8ac`

The generated-output repository explains that its commits correspond to commits in the source repository, making it possible to identify which source revision produced each output. The generated output itself is a plain word list, not the full ESDB database.

## Licence and source-chain interpretation

The source repository's `Copyright` file states:

- Copyright 2000–2026 by Kevin Atkinson.
- Permission to use, copy, modify, distribute and sell any part of ESDB or word lists created from it, without fee, provided the copyright notice appears in copies and both the copyright and permission notice appear in supporting documentation.
- ESDB is derived from multiple sources, most of which are public domain; 12dicts and ENABLE2K are identified as its primary word sources.
- COCA 3-gram data was used in ESDB construction. The maintainer states that its use is under a purchased-data NDA and that no separate COCA licence is required for the permitted ESDB use while the ESDB notice is preserved.
- Additional source-specific conditions apply to Australian English, UKACD-derived words in lists larger than size 80, and affix files.

Importantly, the notice explicitly says a plain word list created from ESDB that does not include Australian English requires no additional copyright beyond the main notice. It separately warns that distributing the full database or non-word-list outputs may invoke additional AU/UKACD notices and potentially the WordNet notice. Boku should therefore use only a qualifying generated plain word list, exclude Australian English, avoid size levels above 80, and retain the complete applicable notice. Do not take the ESDB database, source tables, affix files or other derived outputs under the simpler plain-word-list interpretation.

This is a documented upstream permission grant, not an independent legal opinion. Keep the source notice intact and obtain qualified review before any public or commercial redistribution decision.

## Quality and Boku suitability

Strengths:
- Designed specifically for spelling dictionaries and word lists.
- Covers multiple English dialects and records spelling variants, basic POS and inflection information in the underlying database.
- The maintained source documents a size-60 quality-vetted list.
- Provides explicit filtering for abbreviations and special categories.
- Provides an output repository with traceable source-to-generated-output commits.

Limitations:
- The plain `en_US.txt` file contains 20,941 capitalized/uppercase forms, including names and abbreviations; these were excluded from the comparison rather than treated as ordinary learner headwords.
- Even after excluding capitalized forms and apostrophe-containing forms, the 69,440 novel lowercase forms are not necessarily lemmas. They include inflected and derived forms, abbreviations and rare/technical terms.
- The plain list has no part of speech, definition, sense, etymology or evidence for family links.
- The generated list's exact size/profile settings are not encoded in its file itself. For a future controlled build, prefer the documented database command with explicit size, dialect, variant, abbreviation and category filters, then pin the exact source revision, command, generated-file hash and notice.
- The upstream database includes a WordNet 1.6 POS-assignment lineage note. The plain-list notice distinguishes this from distributing the full database or other non-list outputs; preserve the actual output type and notice boundaries.

## Recommended next technical step

Treat ESDB as a high-priority **spelling-candidate and surface-form source**, not as a direct dictionary-definition or word-family source.

If later approved for a controlled test:
1. Rebuild from the pinned source commit rather than relying on a floating branch.
2. Generate an explicit American list at size 60, excluding abbreviations and special categories where the upstream CLI supports it; generate British spelling variants separately rather than silently mixing regional spellings.
3. Preserve the upstream licence/attribution notice with every generated artifact.
4. Compare candidates against Boku's vocabulary and existing word-family/inflection data.
5. Classify headwords, inflections, spelling variants, proper names, abbreviations, rare/technical terms and uncertain items separately.
6. Keep candidate status until authentic POS, spelling and learner-use review is complete. Never infer a derivational family solely from co-occurrence in the spelling list.

## Disposition

- **Research priority:** high for spelling coverage.
- **Potentially usable output:** pinned, plain, non-Australian generated word lists with the required notice, subject to qualified review.
- **Direct WordCard imports:** not approved.
- **Definitions, roots, prefixes, suffixes and family links:** not supplied by this source.
- **Production changes:** none.
- **Branch boundary:** this audit is on the research branch only; `main` and the live website were not modified.
