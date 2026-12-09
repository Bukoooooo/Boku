# First-pass review of common derivational prefixes

**Status:** form-level research classifications only. No edge approvals or production changes.

## Scope

This first pass classifies 31 common English prefix labels from the MorphyNet candidate inventory. It excludes the specialized combining forms already reviewed in `combining_forms_reviewed.json`. Each record distinguishes one or more senses of the same spelling where necessary. The form classification does not validate every edge using that prefix.

## Reviewed labels

| Prefix | Classification | Main sense / caution |
|---|---|---|
| `non-` | Negative | Not, absence, or lack. |
| `un-` | Multisense | Negation/opposite with adjectives; reversal/removal with verbs. |
| `re-` | Multisense | Again or back; distinguish repeated action from return. |
| `anti-` | Oppositional | Against, opposed to, or preventing. |
| `pre-` | Temporal | Before or in advance of. |
| `over-` | Multisense | Too much, above, or surpassing. |
| `sub-` | Locative | Under, below, subordinate, or subdivision. |
| `super-` | Locative/degree | Above, beyond, or exceptionally. |
| `inter-` | Relational | Between, among, or mutually. |
| `de-` | Multisense | Reverse/remove, reduce, or move down/from. |
| `in-` | Homonymous/allomorphic | Not versus in/into/within; negative allomorphs include il-, im-, ir-. |
| `mis-` | Manner/evaluative | Wrongly, badly, or incorrectly. |
| `co-` | Relational | Together, jointly, or in partnership. |
| `under-` | Multisense | Beneath/below or insufficiently. |
| `post-` | Temporal | After or subsequent to. |
| `semi-` | Degree | Half, partly, or to some extent. |
| `pseudo-` | Evaluative | False, pretended, or apparently but not genuinely. |
| `out-` | Multisense | Surpass/exceed or outside. |
| `dis-` | Multisense | Negation/opposition, reversal, removal, or separation. |
| `counter-` | Oppositional | Against, in opposition to, or in response to. |
| `intra-` | Locative | Within or inside. |
| `trans-` | Locative/change | Across, through, or transfer/change. |
| `meta-` | Multisense | Beyond, higher-level, or about itself. |
| `pro-` | Attitudinal/directional | In favour of, forward, or in place of. |
| `ultra-` | Degree | Beyond or extremely. |
| `extra-` | Locative/degree | Outside/beyond or more than usual. |
| `mega-` | Degree/measure | Very large; one million in measurement contexts. |
| `mini-` | Size | Small, miniature, or reduced scale. |
| `hyper-` | Degree | Above, beyond, or excessive. |
| `hypo-` | Degree/locative | Under, below, or deficient. |
| `neo-` | Temporal/degree | New, recent, or revived. |

## Evidence

The first pass draws on Cambridge's overview of common English prefixes, Oxford's guide to prefix meanings, ELT Concourse's morphology guide, and MedlinePlus for technical locative and quantitative prefix senses.

- Cambridge Dictionary, Grammar: Prefixes: <https://dictionary.cambridge.org/grammar/british-grammar/prefixes>
- Oxford Guide to English Grammar, Prefixes: <https://www.seaproti.org/wp-content/uploads/2025/09/Oxford-Guide-to-English-Grammar.pdf#page=376>
- ELT Concourse, Word Formation: <https://www.eltconcourse.com/training/inservice/lexicogrammar/wordformation.html>
- MedlinePlus, Appendix A: <https://medlineplus.gov/appendixa.html>

## Safeguards

- Multisense forms retain separate meanings; a single string is not treated as a single meaning.
- Allomorphs and homonymous uses are not collapsed without evidence.
- Form-level classification is not edge-level validation.
- All matching source edges remain pending individual review.
- No family membership is created, no source edge is removed, and no production vocabulary or app file is modified.


## Third pass: scientific and numerical prefix labels

Nine further high-frequency labels have been classified, selected from the MorphyNet affix inventory by edge count. They account for 942 source edge records in total:

| Label | Inventory edge records | First-pass sense |
|---|---:|---|
| `tetra-` | 117 | four |
| `phyto-` | 114 | plant or vegetation |
| `cardio-` | 105 | heart |
| `allo-` | 102 | other, different; specialized chemical isomer sense |
| `meso-` | 102 | middle or median |
| `myo-` | 102 | muscle |
| `phospho-` | 101 | phosphorus, phosphoric acid, or phosphate-related biochemical group |
| `xeno-` | 100 | foreign, strange, alien, or guest |
| `exo-` | 99 | outside, outer, external, or beyond |

The review preserves documented allomorphs where relevant: `phyt-`, `my-`, `phosph-`, `all-`, and `xen-`. It also keeps specialized meanings separate. In particular, `phospho-` is treated as a biochemical nomenclature element, while `allo-` has a general other/different sense and a specialized chemistry sense. `cardio-` as a combining form is not conflated with the clipped standalone noun *cardio* for aerobic exercise.

Evidence includes Collins English Dictionary, Oxford Advanced Learner's Dictionary, the Language Portal of Canada, MedlinePlus, and the IUPAC Compendium of Chemical Terminology. Each reviewed label has its own source references in the machine-readable inventory.

This remains form-level classification only. It does not establish that every MorphyNet edge using one of these labels is a valid direct derivation. The 942 matching source edges remain individually unapproved and require edge-level review.


## Fourth pass: numerical and scientific prefix labels

Ten additional high-frequency prefix labels have been classified:

| Form | Main sense | Important distinction |
|---|---|---|
| `tri-` | three; threefold | Also occurs with a periodic 'every three' sense. |
| `oligo-` | few; little | Scientific/biological use; variant `olig-` before a vowel. |
| `penta-` | five | Also denotes five atoms or groups in chemistry; variant `pent-`. |
| `epi-` | on/upon/above; additional; after; near | Multisense Greek prefix; `ep-` and `eph-` variants occur. |
| `mal-` | bad/badly; wrong/wrongly; ill; defective | Negative/evaluative, not related to the word *male*. |
| `ortho-` | straight/upright; perpendicular; correct | Specialized chemistry senses are kept distinct; variant `orth-`. |
| `osteo-` | bone/bones | Medical combining form; variant `oste-`. |
| `glyco-` | sugar/glucose and derivatives | Biochemical use; variant `glyc-`, distinct from related `gluco-`. |
| `organo-` | organ(s); organic groups/compounds | Biological, medical, and chemistry senses must not be collapsed. |
| `stereo-` | solid/hard; three-dimensional | Scientific combining form; variant `stere-`, distinct from clipped noun *stereo*. |

Evidence is recorded per form from Collins English Dictionary, Dictionary.com, and APA Dictionary of Psychology. The records preserve documented variants and polysemy rather than treating all initial strings as one meaning.

These are form-level classifications only. They do not approve or validate the individual MorphyNet edges using these labels. The source graph and production vocabulary remain unchanged, and every matching edge remains pending.

## Seventh pass: fantasy mer- prefix

The label `mer-` is classified as a fantasy/folklore prefix associated with mermaids, mermen, and other mer-creatures. It appears in formations such as *merboy*, *merchild*, *merfolk*, *merperson*, and *merbeast*. The analysis treats it as a reanalysed sea-related element from *mermaid/merman*, not as a general synonym for 'sea' in every context.

Crucially, this label is kept separate from homonymous Greek elements `mer-`/`mero-` meaning 'part' or 'partial' and the Greek element meaning 'thigh'. Those technical forms are not the fantasy prefix reviewed here. Evidence: Merriam-Webster's *Dictionary of Prefixes, Suffixes, and Combining Forms*, [mer-](https://www.spellingbee.com/sites/default/files/inline-files/Merriam-Webster%27s%20Dictionary%20of%20Prefixes%2C%20Suffixes%20and%20Combining%20Forms.pdf#page=34), and the [American Heritage Dictionary](https://ahdictionary.com/word/search.html?q=mer).

The 41 source edge records carrying this label remain individually unapproved and require review of the sea-creature/fantasy sense. This is a form-level classification only; it does not create family membership or alter production vocabulary.



## Seventh pass: scientific and technical combining forms

Ten additional initial combining forms have been classified from the MorphyNet inventory:

| Form | Main sense | Important distinction |
|---|---|---|
| adeno- | gland/glandular | Variant aden- before a vowel. |
| audio- | hearing, sound, sound reproduction | Distinguish the bound combining form from standalone audio. |
| carbo- | carbon and carbon-containing compounds | Variant carb- before a vowel; standalone carbo is also a clipping of carbohydrate. |
| cyano- | dark blue; cyanogen/cyanide chemistry | Keep colour and chemical senses separate; variant cyan-. |
| gluco- | glucose and derivatives | Related to glyco-; preserve the exact source form and chemical context. |
| pneumo- | lung, air, respiration, pneumonia | Several related forms/allomorphs; meanings are not interchangeable. |
| thrombo- | blood clot, coagulation, thrombin | Variant thromb- especially before a vowel. |
| spectro- | spectrum/spectroscopic methods | Technical spectrum sense, not a general viewing prefix. |
| sulfo- | sulfur/sulfo group, sulfonic/sulfonyl chemistry | Related to sulf-/sulph- spelling and positional variants. |
| cosmo- | world/universe; modern space-related senses | Variant cosm- before a vowel; distinguish general cosmos from space travel. |

Evidence is recorded per form from Collins English Dictionary. The source entries explicitly identify these as combining forms and document the stated variants or technical senses. The Collins definition of [combining form](https://www.collinsdictionary.com/dictionary/english/combining-form) is also used to keep these bound classical/technical elements distinct from ordinary free-word prefixation.

The ten labels account for 160 MorphyNet source edge records in the current inventory. This count is only a workload signal. Form-level classification does not validate any individual edge, and no edges have been approved, rejected, or reconnected.


## Eighth pass: medical, scientific, and modern combining forms

Nine additional initial combining forms have been classified:

| Form | Main sense | Important distinction |
|---|---|---|
| chondro- | cartilage; also grain/granular | Keep medical and granular senses separate; variants chondri- and chondr-. |
| hydroxy- | hydroxyl group in chemical compounds | Layered from hydro- + oxy(gen); variant hydrox-. |
| hypno- | sleep; hypnosis/hypnotism | Variant hypn- before a vowel; preserve both senses. |
| heli- | sun-related helio- variant; helicopter clipping | Two distinct combining-form histories and meanings. |
| copro- | dung/excrement/feces; sometimes obscenity | Variant copr-; context-sensitive technical and figurative senses. |
| amphi- | both sides/ends, both kinds, around | Distinct from Latin ambi- despite overlap. |
| veno- | vein | Latin-derived anatomical form, distinct from Greek phlebo-. |
| anarcho- | anarchism-related compounds | Combines with nouns/adjectives; not a general negative prefix. |
| robo- | robot/machine/automation | Modern back-formation from robot; preserve automation sense. |

Evidence is recorded per form from Collins English Dictionary. The entries document the stated meanings and allomorphs; heli- has separate sun-related and helicopter-related analyses, and chondro- has both cartilage and grain senses. The homonymous uro- form remains separately classified.

The nine labels account for 153 MorphyNet source edge records. This is a workload count, not validation. Every edge remains individually pending and no production word-family links are created by these classifications.


## Ninth pass: medical, scientific, numerical, and anatomical combining forms

Eleven further initial combining forms have been classified:

| Form | Main sense | Important distinction |
|---|---|---|
| dermato- | skin/hide | Variants derma-, derm-, dermat-, and dermo-. |
| sesqui- | one and a half; chemical 2:3 ratio | Keep general numerical and chemical senses separate. |
| ichno- | track, footprint, trace | Variant ichn- before a vowel; especially trace-fossil terminology. |
| reno- | kidney/kidneys | Latin-derived; Collins records reno- as a variant of reni-. |
| octo- | eight | Variants octa- and oct- before a vowel. |
| agri- | agriculture/farming | Extracted from agriculture; related to, but distinct from, agro-. |
| atto- | SI factor 10^-18 | Exact measurement prefix with symbol a; not a general smallness marker. |
| oro- | mountain; mouth/oral | Two etymologically distinct combining-form senses; do not confuse with Spanish oro 'gold'. |
| proteo- | protein | Variant prote- before a vowel; biochemical sense. |
| vibro- | vibration | Mechanical/physical combining form. |
| temporo- | temple/temporal region | Anatomical sense from Latin tempor- 'temple', not time-related temporal. |

Evidence is recorded per form from Collins English Dictionary, with NIST's official [SI prefix table](https://www.nist.gov/pml/owm/metric-si-prefixes) supporting atto-. Collins documents the allomorphs and polysemous senses noted above.

The 11 labels account for 182 MorphyNet source edge records. This is a workload count, not validation. Every individual edge remains pending and no production family links are created by these classifications.

## Eighth pass: clipped, historical, and technical prefixes

Five additional prefix labels have been classified with sense-specific cautions:

| Form | Classification | Main sense / caution |
|---|---|---|
| perma- | Clipped form of permanent | Informal prefix/combining form indicating a fixed or lasting state (perma-tan, permaban, permadeath). Many formations are playful or nonce. |
| ur- | Homonymous Germanic and Greek elements | Germanic ur- means earliest/original/primitive; a separate Greek ur-/uro- element refers to urine or the urinary tract. Keep the senses separate. |
| viro- | Virus-related scientific combining form | Refers to viruses or virus-related processes and concepts (virotherapy, virotoxin, virochemistry). |
| visuo- | Vision/sight scientific combining form | Derived by surface analysis from visual; used in psychology, neuroscience, and cognitive science (visuospatial, visuomotor). Variant visu-. |
| yester- | Archaic previous-period combining form | Refers to yesterday or the previous corresponding period (yestereve, yesternight, yesterweek, yesteryear); now largely unproductive. |

Evidence: Collins [perma-](https://www.collinsdictionary.com/dictionary/english/perma); Oxford [ur-](https://www.oxfordlearnersdictionaries.com/definition/english/ur) and Collins [ur-](https://www.collinsdictionary.com/us/dictionary/english/ur); the American Heritage Dictionary [viro-/vir-](https://www.ahdictionary.com/word/search.html?id=V5123800); Wiktionary [visuo-](https://en.wiktionary.org/wiki/visuo-) and APA Dictionary of Psychology [visuospatial sketchpad](https://dictionary.apa.org/visuospatial-sketchpad); Collins [yester-](https://www.collinsdictionary.com/dictionary/english/yester).

The MorphyNet inventory contains 24 source records labelled perma-, 24 ur-, 17 viro-, 18 visuo-, and 23 yester-, for 106 source annotations. These are not verified family relationships. All supported POS patterns remain in human sense review. The Germanic/Greek homonyms under ur- remain distinct. No edge or production approvals are created.

## Ninth pass: historical, family-compound, and technical prefixes

Five additional labels have been classified with explicit structural distinctions:

| Form | Classification | Main sense / caution |
|---|---|---|
| at- | Homonymous Old English prefix and assimilated Latin allomorph | Old English æt- could mean at/near, toward/to, away/off, or against; separate Latin ad- assimilates to at- before t (attend, attempt, attest). Many source edges are obsolete or questionable. |
| with- | Historical English prefix | Old English with- had senses including away/from, back, and against/opposite. It survives in lexicalized forms such as withdraw, withhold, and withstand. Not the same as the free preposition with. |
| great- | Free family-generation compound modifier | Used before kinship terms to indicate one generation older (great-grandmother, great-aunt). It is an independent adjective, not a bound prefix. |
| basi- | Anatomical/botanical base-position combining form | Indicates the base or a position at/near the base (basicranial, basifixed, basipetal). Variant baso- also occurs. |
| disto- | Dental/anatomical distal combining form | Means distal, away from the midline/reference point (distobuccal, distolingual, disto-occlusal). Restricted technical use. |

Evidence: Chambers's [at-](https://en.wikisource.org/wiki/Chambers%27s_Twentieth_Century_Dictionary_1908/Prefixes_and_Suffixes) and the [Middle English Dictionary](https://multidict.net/dicts/CDME/dict1.html); Texas State University [English prefixes, with-](https://gato-docs.its.txst.edu/jcr%3Aa6ae7f67-3cf5-484a-aa2d-2d981a8bd292/Prefixes.pdf#page=1); Cambridge [great-](https://dictionary.cambridge.org/us/dictionary/english/great); Webster's [basi-](https://www.studylight.org/dictionaries/eng/web/b/basi.html) and Merriam-Webster's *Dictionary of Prefixes, Suffixes, and Combining Forms*, [basi-/baso-](https://fliphtml5.com/aoqhe/sbgh/A_Dictionary_Of_Prefixes_Suffixes_and_Combining_Forms/9/); DentalCare [dental terminology, disto-](https://assets.ctfassets.net/u2qv1tdtdbbu/5EoIOkvXOrI825fgpKh3Uu/e22eef42279461c7618241b53eca120e/ce21.pdf#page=10) and the *Oxford Dictionary of Dentistry* [disto-](https://studylib.net/doc/28387583/a-dictionary-of-dentistry--oxford-paperback-reference----...).

The MorphyNet inventory contains 20 source records labelled at-, 18 with-, 18 great-, 19 basi-, and 17 disto-, for 92 source annotations. These are not verified family relationships. All supported POS patterns remain in human sense review. The free compound element great-, historical with-, and homonymous at- senses are not treated as freely productive prefixes. No edge or production approvals are created.


## Tenth pass: numerical, medical, chemical, and biological combining forms

Twelve additional initial combining forms have been classified:

| Form | Main sense | Important distinction |
|---|---|---|
| idio- | one's own, personal, peculiar, distinct | Personal/individual sense and unusual/peculiar sense. |
| iatro- | healer, medicine, medical | Greek-derived medical combining form. |
| iodo- | iodine/iodine compounds | Variant iod- before a vowel. |
| twi- | two/twice | Native English numerical element, not Greek/Latin. |
| exa- | SI factor 10^18 | Official decimal multiple prefix, symbol E. |
| peta- | SI factor 10^15 | Official decimal multiple prefix, symbol P. |
| zetta- | SI factor 10^21 | Official decimal multiple prefix, symbol Z. |
| leuco- | white/colourless; white blood cell | Related leuko-, leuc-, and leuk- variants. |
| rhizo- | root | Variant rhiz- before a vowel. |
| sclero- | hard; sclera | Two distinct technical senses; variant scler-. |
| nona- | nine | Variant non- before a vowel; must be distinguished from negative non-. |
| toxico- | poison/toxicity/poisoning | Related tox-, toxic-, and toxo- forms; preserve source position. |

Evidence: Collins entries for [idio-](https://www.collinsdictionary.com/dictionary/english/idio), [iatro-](https://www.collinsdictionary.com/dictionary/english/iatro), [iodo-](https://www.collinsdictionary.com/dictionary/english/iodo), [twi-](https://www.collinsdictionary.com/dictionary/english/twi), [leuco-](https://www.collinsdictionary.com/dictionary/english/leuco), [rhizo-](https://www.collinsdictionary.com/dictionary/english/rhizo), [sclero-](https://www.collinsdictionary.com/dictionary/english/sclero), [nona-](https://www.collinsdictionary.com/dictionary/english/nona), and [toxico-](https://www.collinsdictionary.com/us/dictionary/english/toxico); the [BIPM SI prefix list](https://www.bipm.org/en/measurement-units/si-prefixes) documents exa, peta, and zetta with their exact factors and symbols.

The twelve labels account for 175 MorphyNet source edge records. This is a workload count, not validation. In particular, nona- requires careful separation from negative non-, and the SI prefixes retain their exact powers of ten.


## Eleventh pass: physical, medical, anatomical, and modern combining forms

Nine additional initial combining forms have been classified:

| Form | Main sense | Important distinction |
|---|---|---|
| gravi- | weight, heaviness, gravity | From Latin gravis 'heavy'. |
| glio- | glia/glial cells; glue-like material | Variants gli- and glio-; medical and material senses. |
| mesio- | toward the dental midline | Restricted dental/anatomical directional element. |
| proximo- | proximal/near position | Anatomical sense is distinct from proximo meaning 'next month'. |
| tribo- | friction | Greek tribein 'to rub'; technical physical/mechanical form. |
| mito- | thread, mitosis; mitochondria | Preserve thread/mitosis and mitochondrial senses separately. |
| pauci- | few, small number | Latin paucus; distinct from small-in-size parvi-. |
| sulpho- | sulfur/sulfur-containing group | British spelling variant of sulfo-/sulf-. |
| uber- | highest, greatest, most extreme | German-derived informal/journalistic intensifier; preserve register. |

Evidence: Dictionary.com [gravi-](https://www.dictionary.com/browse/gravimetry); Merriam-Webster's *Dictionary of Prefixes, Suffixes, and Combining Forms* for [glio-](https://www.spellingbee.com/sites/default/files/inline-files/Merriam-Webster%27s%20Dictionary%20of%20Prefixes%2C%20Suffixes%20and%20Combining%20Forms.pdf#page=24); the [Report of the Committee on Dental Nomenclature](https://pmc.ncbi.nlm.nih.gov/articles/PMC10109701/) for mesio-/disto-; Collins [proximo](https://www.collinsdictionary.com/dictionary/english/proximo) and [tribo-](https://www.collinsdictionary.com/dictionary/english/tribo); Collins [mitochondrion](https://www.collinsdictionary.com/dictionary/english/mitochondrion) etymology; the *Grammatical Dictionary of Botanical Latin* [pauc-](https://www.mobot.org/mobot/latindict/keyDetail.aspx?keyWord=pauc-); Collins [sulph-](https://www.collinsdictionary.com/dictionary/english/sulph) and [uber-](https://www.collinsdictionary.com/dictionary/english/uber).

The nine labels account for 132 MorphyNet source edge records. This is a workload count, not validation. The anatomical direction forms remain specialized, and the mitochondrial/thread senses of mito- are kept separate.


## Twelfth pass: geographic, historical, anatomical, and technical combining forms

Twelve additional initial elements have been classified:

| Form | Main sense | Important distinction |
|---|---|---|
| regio- | region/position in technical chemistry | Specialized in regiochemistry and regioselectivity; not a general prefix for regional. |
| Anglo- | English/England | Proper-name-based cultural/geographic combining form. |
| afore- | before/earlier | Native combining form; free afore is archaic/dialectal. |
| nether- | lower/below | Free adjective used in compounds, not a bound prefix. |
| acro- | height, summit, tip, extremity | Greek combining form; includes anatomical extremity sense. |
| athero- | fatty substance/arterial plaque | Medical combining form for plaque deposits. |
| caudo- | tail/tail-end | Latin anatomical direction/structure element. |
| gero- | old age/aging | Modern clipped form related to geronto-/gerontological; keep the source form distinct. |
| ichthyo- | fish/fish-related | Variant ichthy- before a vowel. |
| yotta- | SI factor 10^24 | Official decimal prefix, symbol Y. |
| necro- | death, corpse, dead tissue | Variant necr- before a vowel. |
| musculo- | muscle | Latin-derived anatomical combining form. |

Evidence: Collins [Anglo-](https://www.collinsdictionary.com/dictionary/english/anglo), [afore-](https://www.collinsdictionary.com/dictionary/english/afore), [acro-](https://www.collinsdictionary.com/dictionary/english/acro), [ichthyo-](https://www.collinsdictionary.com/dictionary/english/ichthyo), [geronto-](https://www.collinsdictionary.com/dictionary/english/geronto), [necro-](https://www.collinsdictionary.com/dictionary/english/necro), and [musculo-](https://www.collinsdictionary.com/dictionary/english/musculo); Pearson's [medical terminology reference for athero-](https://www.pearson.de/media/muster/ext/9781292053066.pdf#page=8); the [Dictionary of Word Roots and Combining Forms](https://www.penguinprof.com/uploads/8/4/3/1/8431323/dictionary_of_word_roots_and_combining_forms.pdf#page=138) for caudo-; BIPM's [official SI prefix table](https://www.bipm.org/en/measurement-units/si-prefixes) for yotta; Collins [nether](https://www.collinsdictionary.com/dictionary/english/nether); and the [IUPAC Gold Book](https://goldbook.iupac.org/terms/view/R05243) for regioselectivity.

The twelve labels account for 164 MorphyNet source edge records. This is a workload count, not validation. The nether- element is a free adjective in compounds, and regio- remains specialized and sense-dependent.


## Thirteenth pass: anatomical, biological, and scientific combining forms

Eight additional initial forms have been classified:

| Form | Main sense | Important distinction |
|---|---|---|
| apico- | apex, tip, apical region | Specialized anatomical and phonetic senses; not one unrestricted meaning. |
| cervico- | neck/cervix | Anatomical combining form; cervic- occurs before a vowel. |
| labio- | lip, or lip plus another articulatory/anatomical part | Includes phonetic and anatomical compounds; labi- is a variant. |
| leuko- | white, white blood cell | Keep leuco- and leuk- as documented variants and verify the medical/biological sense. |
| occipito- | occiput/back of head | Narrowly anatomical; historical lexicographic evidence. |
| ovo- | egg/ovum | Variant of ovi-; biological formations must carry the egg/ovum sense. |
| physico- | physical, physics, physical and | Keep separate from physio- and physiological senses. |
| supero- | situated above | Specialized anatomical/zoological position form; not the general intensifier super-. |

Evidence: Collins [apico-](https://www.collinsdictionary.com/dictionary/english/apico), [cervico-](https://www.collinsdictionary.com/dictionary/english/cervico), [labio-](https://www.collinsdictionary.com/dictionary/english/labio), [ovo-/ovi-](https://www.collinsdictionary.com/dictionary/english/ovi), and [physico-](https://www.collinsdictionary.com/dictionary/english/physico); Merriam-Webster's *Dictionary of Prefixes, Suffixes, and Combining Forms* for [apic-/apico-](https://www.spellingbee.com/sites/default/files/inline-files/Merriam-Webster%27s%20Dictionary%20of%20Prefixes%2C%20Suffixes%20and%20Combining%20Forms.pdf#page=11) and [supero-](https://www.spellingbee.com/sites/default/files/inline-files/Merriam-Webster%27s%20Dictionary%20of%20Prefixes%2C%20Suffixes%20and%20Combining%20Forms.pdf#page=55); Dictionary.com [leuko-](https://www.dictionary.com/browse/leuko); and the Oxford lexical archive's [occipito-](https://classic.net.bible.org/lexicon.php?word=occipito-).

The eight labels account for 100 MorphyNet source edge records in the full inventory. This is a source-workload count, not a count of validated formations. All individual edges remain pending human review; no automatic positive edge rules, source-graph changes, or production approvals are introduced by this form-level pass.


## Fourteenth pass: numerical, chemical, medical, and linguistic forms

Eight further initial forms have been classified:

| Form | Main sense | Important distinction |
|---|---|---|
| boro- | Boron in chemical compounds | Shortened bor- may occur before a vowel; restrict to chemical nomenclature. |
| dermo- | Skin/dermal | Variant related to dermato-; not freely interchangeable with derm-, derma-, or dermato- in every word. |
| deutero- | Second/secondary; deuterium in chemistry | Preserve ordinal and isotope-specific senses separately. |
| dodeca- | Twelve | Shortened dodec- before a vowel; precise numerical meaning. |
| feto- | Fetus/fetal | Variants feti-, foeto-, and foeti- are documented. |
| lexico- | Words, lexicon, lexical and | Linguistic/lexicographic formations, not an unrestricted prefix. |
| quinque- | Five, fivefold, or multiple of five | Latin numerical form; distinguish Greek penta-. |
| spatio- | Space; spatial and | Technical spatial form from Latin spatium. |

Evidence: Collins [boro-](https://www.collinsdictionary.com/dictionary/english/boro), [dermo-](https://www.collinsdictionary.com/dictionary/english/dermo), [deutero-](https://www.collinsdictionary.com/dictionary/english/deutero), [dodeca-](https://www.collinsdictionary.com/dictionary/english/dodeca), and [quinque-](https://www.collinsdictionary.com/dictionary/english/quinque); Merriam-Webster's *Dictionary of Prefixes, Suffixes, and Combining Forms* for [feto-/feti-](https://www.spellingbee.com/sites/default/files/inline-files/Merriam-Webster%27s%20Dictionary%20of%20Prefixes%2C%20Suffixes%20and%20Combining%20Forms.pdf#page=24) and [spatio-](https://cdn.gotoknow.org/assets/media/files/000/065/549/original_Webster-Dict_of_Prefix-Suffix.pdf#page=52); and Etymonline's [lexico-](https://www.etymonline.com/word/lexico-) entry.

These eight labels account for 89 MorphyNet source edge records. This is a workload count, not a count of verified derivations. Numerical and technical combining forms are not ordinary productive prefixes in every context. All edge decisions remain pending, and no automatic approvals or production changes are introduced.


## Fifteenth pass: numerical, chemical, and compound-forming elements

Six further initial forms have been classified:

| Form | Main sense | Important distinction |
|---|---|---|
| bis- | two, both, twice, doubled | Specialized chemical nomenclature may use bis- where di- would be ambiguous. |
| chemico- | chemical; chemical and | Distinct from chemo- and from arbitrary initial letter sequences. |
| duo- | two | Keep the numerical combining form distinct from the free noun duo; inspect duodec- lookalikes separately. |
| medico- | medical; medical and | Bound combining form is distinct from the standalone noun medico. |
| politico- | political; political and | Usually forms adjective compounds; distinct from the noun politico. |
| zepto- | SI factor 10^-21, symbol z | Official decimal SI submultiple; not a generic intensifier or binary prefix. |

Evidence: the [American Heritage Dictionary](https://www.ahdictionary.com/word/search.html?q=bis-) and Merriam-Webster's *Dictionary of Prefixes, Suffixes, and Combining Forms* for bis-; Collins [chemico-](https://www.collinsdictionary.com/dictionary/english/chemico), [medico-](https://www.collinsdictionary.com/dictionary/english/medico), and [politico-](https://www.collinsdictionary.com/dictionary/english/politico); Dictionary.com [duo-](https://www.dictionary.com/browse/duo); and BIPM's [official SI prefix table](https://www.bipm.org/en/measurement-units/si-prefixes) for zepto-.

The six labels account for 68 MorphyNet source edge records. This is a workload count, not a validation count. In particular, the duo- label includes source forms that may instead contain duodec- or another numeral, and bis- needs chemical-structure-aware review. All individual edge decisions remain pending.
