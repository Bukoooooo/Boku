# UD English treebank comparison and source-pinning audit

Date: 2026-12-11
Status: research only; no learner-facing vocabulary or POS decisions approved.

## Purpose

Assess whether Universal Dependencies (UD) English treebanks can support Boku's separate Core Grammar & Function Words topic. UD is useful as contextual grammatical evidence, not as a complete English dictionary or an automatic word-import list.

## Treebank comparison

The current UD English overview lists 13 active English treebanks. It explicitly warns that treebanks differ in source genre, annotation history, and conversion tools, even though UD attempts to harmonize them. Therefore, pool evidence across treebanks only while preserving the treebank identifier and release provenance.

### English EWT

- Official treebank page: https://universaldependencies.org/treebanks/en_ewt/
- Repository: https://github.com/UniversalDependencies/UD_English-EWT
- License reported by the treebank: CC BY-SA 4.0 for annotations/database rights.
- 254,820 words and 16,622 sentences; five web genres.
- All 17 UPOS tags occur.
- Lemmas are programmatically assigned with some manual corrections, not fully manually verified.
- UPOS and features are converted from a non-UD annotation scheme with some manual corrections.
- Underlying sentence texts have separate source rights and must not be copied into Boku.
- The corpus uses multiword-token records for contractions, e.g. a surface contraction can map to multiple syntactic words. Keep this distinct from derivation.

### English CHILDES

- Official treebank page: https://universaldependencies.org/treebanks/en_childes/
- Repository: https://github.com/UniversalDependencies/UD_English-CHILDES
- License reported: CC BY-SA 4.0.
- 48,183 sentences and 236,941 tokens, based on child-adult spoken interaction.
- Particularly useful supplementary evidence for basic pronouns, determiners, auxiliaries, and conversational function words. Its reported inventory includes many forms absent or rare in edited web text.
- High noise risk for a general learner dictionary: child pronunciations, nonstandard spellings, dialect forms, transcription artifacts, and age-specific vocabulary. Preserve corpus/genre and annotation metadata; do not promote every observed form to a canonical Boku headword.
- Lemmas and UPOS are programmatically assigned with some manual corrections; XPOS is not manually checked; morphological features are unavailable.

### English-Atis

- Official treebank page: https://universaldependencies.org/treebanks/en_atis/
- 5,432 sentences, 61,473 tokens, 61,879 syntactic words.
- Useful as a narrow secondary cross-check for function-word behavior in task-oriented dialogue. Its own page shows DET, PRON, AUX, and other closed-class evidence.
- Domain bias is substantial (air travel queries). Its small observed lemma inventories are not complete inventories of English.

### English-Pronouns

- Official page: https://universaldependencies.org/treebanks/en_pronouns/
- Specialized, small pronoun-focused treebank. Use only as a targeted corroborating source for pronoun and independent-genitive analysis, not as a general vocabulary inventory.

## Important annotation interpretation

- UD distinguishes AUX, DET, PART, PRON, CCONJ, SCONJ, ADP, and other grammatical categories. It is a contextual POS framework, not a traditional school-grammar word list.
- The same lemma can legitimately receive multiple POS tags depending on use. Examples in the English corpora include this/that/what/which as DET or PRON, and be/do/have/can as AUX or VERB.
- Do not force one permanent POS label onto an ambiguous lemma. Store multiple observed POS assignments, evidence counts, and corpus-specific contexts/feature summaries.
- Keep surface form, lemma, and multiword-token expansion separate. Contractions such as don't may be represented as a multiword token whose syntactic words include do and n't. Do not make contraction expansions derivational family links.
- UPOS PROPN is not a signal to import proper names as ordinary learner vocabulary.
- CHILDES evidence for a form does not automatically establish standard spelling or general learner suitability.

## Source pinning correction

The EWT repository commit inspected during this audit is dfb2804c6ea7a97c174ee1ea15680870b405d8ca. Its README identifies the treebank snapshot as UD v2.18, dated 2026-05-15. It is therefore **not** a verified v2.19 snapshot, despite the repository's current evaluation log having a later November 2026 update and the official UD download page listing release 2.19.

The exact file blobs inspected at that commit were:
- en_ewt-ud-train.conllu: e6202c973502063a42e7a1f114d5ae7a61f75ba8
- en_ewt-ud-dev.conllu: dcd6281e66995543249cacf98789cbe664a42ca0
- en_ewt-ud-test.conllu: de059e15c875a44adf2a738ac2a6ed2d6bdd2c73
- README.md: e8ef3f8a19d61db31f5a5b523d25d15f7313bac6
- LICENSE.txt: 547fb999d1fc888c7071f50a0cf6b7338eeae2fe

These hashes identify the inspected repository blobs, but do not prove that this commit is the v2.19 release archive. The official 2.19 archive handle is https://hdl.handle.net/11234/1-6316. It has not yet been downloaded and checksummed in this audit. Do not label the current inspected files as v2.19 or pin them as such until the official archive is retrieved and matched.

The EWT README confirms CC BY-SA 4.0 for annotations/database rights while warning that underlying sentence texts originate from third parties and may have separate rights. Any Boku extraction should be limited to the permitted annotation-derived lexical metadata, with attribution and ShareAlike obligations reviewed before distribution. Do not copy sentence text.

## Recommended Boku data model

Keep grammar/function-word evidence in a layer separate from the derivational family graph:

- canonical lemma/headword;
- observed surface form;
- UPOS and any English-specific/traditional POS mapping;
- corpus and release identifier;
- occurrence count and evidence source;
- morphological features where available;
- tokenization or contraction expansion relation;
- annotation confidence/quality caveat;
- human review state and learner-facing suitability decision.

For WordCard, one canonical headword can display multiple POS labels where justified. Contextual examples should be independently authored or sourced with clear rights, not copied from UD sentences. The grammar topic should be curated from multiple evidence sources and not be limited to whichever lemmas happen to occur in one corpus.

## Sources

- UD English overview: https://universaldependencies.org/en/
- UD 2.19 release page: https://universaldependencies.org/download.html
- EWT treebank documentation: https://universaldependencies.org/treebanks/en_ewt/
- CHILDES treebank documentation: https://universaldependencies.org/treebanks/en_childes/
- ATIS treebank documentation: https://universaldependencies.org/treebanks/en_atis/
- English-POS/UPOS guidelines: https://universaldependencies.org/v2/postags.html
- UD licensing overview: https://universaldependencies.org/contributing/licensing.html


## WordCard implication: do not collapse determiners and pronouns

The official UD English-specific DET and PRON documentation makes an important distinction for the Core Grammar & Function Words topic:

- A form is DET when it modifies a nominal (for example, this book); a demonstrative or wh-form can be PRON when it stands as the nominal itself (for example, this is mine; what happened?).
- English DET is not simply the traditional school-grammar determiner list. UD includes some forms that traditional grammars may call pronouns, and its language-specific guidance lists lexemes with grammatical features.
- The English PRON documentation separates personal, possessive, indefinite, demonstrative, reciprocal, and other pronoun patterns. It also treats inflected surface forms and lemmas distinctly.
- A single WordCard should therefore be able to display multiple POS/use labels and inflected forms, rather than splitting the same lemma into unrelated dictionary entries or assigning one context-free POS label.
- Boku may expose a learner-friendly traditional category as its primary label while preserving UD UPOS as source evidence. Do not present UD categories as the only correct school-grammar taxonomy.

This is especially relevant to the user's requested core words: the, a, an, this, that, these, those, what, which, your, they, them, and related forms. For example, them can appear in a demonstrative/determiner-like analysis in UD English-specific materials, while traditional teaching resources may classify it as a personal pronoun. Preserve the source-specific analysis and let Boku's learner-facing editorial policy decide the displayed explanation.

Official sources:
- English DET documentation: https://universaldependencies.org/en/pos/DET.html
- English PRON documentation: https://universaldependencies.org/en/pos/PRON.html
- Universal POS overview: https://universaldependencies.org/u/pos/


## UD 2.19 English-ESL release discrepancy and learner-corpus caution

The current English overview lists 13 active English treebanks and labels English-ESL retired, but the official English-ESL treebank page now says "Download all treebanks: UD 2.19". Its page describes 5,124 learner-essay sentences and 97,681 words, with original and error-corrected versions, and reports manually annotated UPOS/XPOS and dependency relations. Crucially, the underlying text is not included; the page says it must be obtained separately and merged using a distributed script.

This is a useful potential source for understanding learner-oriented annotation and error categories, but it is not presently a usable headword source because the word forms are withheld. Do not run the merge script or attempt to obtain the underlying FCE text as part of Boku research. The underlying corpus has separate access/licensing conditions. Use only the released annotation metadata if a concrete, rights-compliant research question justifies it.

This also means the overview's count of 13 active treebanks and the release's English-ESL inclusion are not perfectly synchronized. Treat release-specific treebank inclusion as authoritative for the archive, and current overview status as a separate maintenance/status statement.

Official source:
- English-ESL treebank page: https://universaldependencies.org/treebanks/en_esl/


## Auxiliary coverage for the core grammar topic

The official English AUX documentation lists modal auxiliaries can, could, may, might, shall, should, will, would, must, ought, need, and dare; non-modal auxiliaries be, have, do, and get can also function as auxiliaries. Several are ambiguous with lexical VERB uses, and get/need/dare are often lexical verbs rather than auxiliaries. Boku should therefore include the full candidate set in its Core Grammar & Function Words research queue, but preserve use-level distinctions rather than labeling every occurrence or sense as AUX.

The EWT statistics page reports 14 AUX lemmas and 15,925 AUX tokens, with be, have, will, do, can, would, could, should, may, and might among its most frequent lemmas. It also records ambiguity between AUX and VERB for be, have, do, will, and can, among others. This supports a multi-use WordCard design and confirms that a corpus frequency list is not a complete modal-auxiliary inventory.

Official sources:
- English AUX documentation: https://universaldependencies.org/en/pos/AUX
- EWT AUX statistics: https://universaldependencies.org/treebanks/en_ewt/en_ewt-pos-AUX.html


## Particle and infinitive-marker boundary

UD's general PART definition is deliberately restrictive: it is used only when a function word does not fit another POS category. English examples include negation not, clitic n't, the infinitive marker to, and possessive clitic 's. However, to is also an ADP in prepositional uses, and 's has more than one grammatical function. The word's use and tokenization must be represented, not inferred from its spelling alone.

A frequent trap for a learner dictionary is the phrase-particle use in verbs such as give in or end up. UD does **not** tag these verbal particles as PART; they are analyzed as ADP or ADV by origin, with a language-specific compound:prt relation to the verb. This relation is not a derivational suffix and must not enter Boku's prefix/suffix or derivational-family graph.

For Boku, keep grammatical particles, infinitive-marker uses, clitics, prepositions, and phrasal-verb particles as separate grammatical/use relationships. The visible WordCard may simplify the terminology, but its underlying evidence should preserve these distinctions.

Official sources:
- UD general PART definition: https://universaldependencies.org/u/pos/PART.html
- English-specific syntax and compound:prt: https://universaldependencies.org/en/specific-syntax.html
- English infinitive marker and clause marker: https://universaldependencies.org/en/dep/mark.html


## Core Grammar WordCard coverage: lemmas versus grammatical forms

Boku's learner-facing requirement is to make the actual common forms searchable and teachable, not to hide them behind a lemma. The underlying data should nevertheless distinguish a canonical lemma from its inflected or suppletive grammatical forms.

Recommended model:
- Keep distinct searchable WordCards for high-value surface forms such as I, me, my, mine; he, him, his; she, her, hers; we, us, our, ours; they, them, their, theirs; and the forms of be, have, and do.
- Link these through a dedicated grammatical-form/paradigm relationship (case, person, number, tense, aspect, participle, possessive, reflexive), not through the derivational word-family graph.
- Preserve the form's own spelling, pronunciation, syllables, definitions/use notes, and POS behavior on its WordCard. The paradigm link explains the relationship without making inflectional forms into derivational siblings.
- Keep irregular/suppletive forms explicit. For example, the personal-pronoun paradigm cannot be generated by a simple suffix rule, and be has multiple surface forms (am, is, are, was, were, been, being).
- Distinguish dependent possessives (my, your, his, her, its, our, their) from independent possessives (mine, yours, his, hers, ours, theirs) in the grammar metadata and explanation.

This design lets Boku include the basic grammar words as first-class learner content while preserving linguistic correctness and keeping derivational-family browsing clean.


## Conjunction and preposition ambiguity

The English UD guidelines make another important point for the core grammar topic: the same spelling can belong to different grammatical categories depending on what it connects and how it functions.

- CCONJ covers coordinating words such as and, or, but.
- SCONJ covers subordinators such as complementizer that, whether, if, because, although, while, and clause-introducing uses of when, since, before.
- Relative that and which are PRON when they fill a nominal role in the relative clause, not SCONJ.
- Before/after and similar forms can be ADP when they take a nominal complement, or SCONJ when they introduce a subordinate clause. The English guidelines preserve the category and relation evidence rather than pretending the spelling uniquely determines POS.
- ADP is the umbrella category for prepositions (and postpositions cross-linguistically). English examples include of, from, in, for, on, with, at, by, as, and to.

For Boku, these distinctions should appear as usage notes or multiple POS/use labels on the same WordCard. They should not create duplicate headwords simply because a word can function as both a preposition and a conjunction. A useful practice exercise can ask learners to identify the role from a sentence, but sentence examples should be independently authored or rights-cleared.

Official sources:
- English SCONJ documentation: https://universaldependencies.org/en/pos/SCONJ.html
- Universal CCONJ documentation: https://universaldependencies.org/u/pos/CCONJ.html
- Universal ADP documentation: https://universaldependencies.org/u/pos/ADP.html
