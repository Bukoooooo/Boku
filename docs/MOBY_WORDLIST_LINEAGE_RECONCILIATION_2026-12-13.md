# Moby-derived wordlist lineage reconciliation

Date: 2026-12-13  
Branch: `research/dataset-integration-2026-12-12`  
Scope: public-source evidence relevant to the recovered Tushar Dictionary `words.txt` input. This is a provenance reconciliation, not a legal opinion or redistribution clearance.

## Evidence reviewed

1. **Original Project Gutenberg Moby Word II record:** https://www.gutenberg.org/files/3201/3201-h/3201-h.htm  
   The original Etext identifies Moby Word II by Grady Ward and states that the documentation, software and/or database are public-domain material by grant from the author in January 2001. It enumerates separate collection files, including 354,984 single words, 74,550 common dictionary words, 256,772 compound words, 113,809 official crossword entries, acronyms, names and other specialist lists. The single-word list expressly excludes proper names, acronyms, compounds and phrases.

2. **dwyl preserved Moby header:** https://github.com/dwyl/english-words/blob/master/word_list_moby_README.txt  
   The preserved header repeats the public-domain-by-grant statement and the separate collection inventory. This is the upstream header associated with the dwyl repository's Moby-derived material.

3. **Infochimps Moby metadata:** https://github.com/infochimps-labs/wukong-example-data/blob/master/text/word_list-moby_all/infochimps_word-list---350000-words.icss.yaml  
   The metadata describes the 354,984 single-word collection and reproduces both Grady Ward's public-domain grant and a Project Gutenberg request to include its header file or the schema-file credit. The same metadata embeds the historical Project Gutenberg header and small-print text. Preserve this as source-attribution and notice evidence; do not independently reinterpret its legal effect.

4. **Recovered Tushar generator/input chain:** the legacy source manifest records the pinned Tushar repository and revision, the recovered `words.txt` blob, the byte-identical dwyl `words.txt` blob at the pinned dwyl revision, and the generator script that reads `words.txt` before generating dictionary records using NLTK WordNet synsets. The exact Dropbox output archive and generation-time NLTK corpus archive remain unverified.

## Reconciliation and limits

- The recovered Tushar `words.txt` has 466,547 entries. This does **not** match the 354,984 count documented for the original Moby **single-word** file.
- The previous normalized comparison found 466,049 of 466,544 distinct Tushar entries matched the compared Moby reference, leaving 495 unmatched. This is a comparison result, not proof that the Tushar file is the original Moby single-word file or that all matched entries share the same provenance.
- Moby Word II was distributed as multiple distinct lists with different intended populations. The original documentation's 354,984 figure applies to one named list, not to every possible combination, mirror, extraction or downstream compilation.
- The available evidence supports a lineage connection to the dwyl Moby-derived wordlist and an upstream public-domain-by-grant statement for original Moby Word II. It does not yet explain exactly how the 466,547-entry Tushar file was assembled, whether it combines multiple Moby lists or other sources, or which source populations account for the 495 unmatched entries.
- The Tushar generator uses NLTK WordNet, but its historical NLTK version, downloaded WordNet archive and exact Dropbox-generated output are not pinned. The separate WordNet dependency therefore remains part of the unresolved data chain.
- The Tushar copy omits the original Moby/Project Gutenberg header. Infochimps metadata records a request to include the header or schema credit. The exact notice treatment for Boku's transformed use should be confirmed by the qualified rights reviewer. This report does not decide whether the request is legally binding in Boku's circumstances.

## Safe disposition

Keep both Simple English Dictionary and Tushar Dictionary at `data_chain_rights_confirmation_required`. Do not mark the source cleared, do not silently substitute the 354,984 figure for the recovered file's measured count, and do not label the recovered 466,547-entry file as the original Moby single-word list. Retain the exact repository revisions, blob identities, generated-data uncertainty and attribution question in the source manifest. No source payload, lexical row, production vocabulary or licence status was changed.

## Consequences for further research

The remaining evidence needed to resolve the composition question is the original Infochimps Moby archive/schema or an independently hash-verified copy of the relevant Moby distribution files, plus a reproducible comparison against the recovered Tushar input. The Dropbox `data.7z` output and historical generation environment are also required to fully reconstruct the dictionary-data chain. If those historical artifacts cannot be recovered, document the gap as irreducible provenance uncertainty rather than infer a clean source chain.
