#!/usr/bin/env python3
"""Create conservative first-pass triage for clean classified-affix edges.

Rules use the reviewed affix sense plus source/target POS. They do not approve
edges. Manual ledger entries override generated triage and remain separate.
"""
import argparse
import json
from collections import Counter
from pathlib import Path

# Only high-confidence POS/function combinations are assigned a positive
# preliminary assessment. Ambiguous, layered, or inflection-sensitive cases
# are routed to sense review. Unknown patterns remain pending.
RULES = {
    "suffix:ness": {
        ("adjective", "noun"): ("likely_valid_derivational_formation", "high",
            "The reviewed -ness sense forms abstract nouns for a state, quality, or condition from adjectives. This edge has the expected adjective-to-noun POS transition and clean lexical validation."),
    },
    "suffix:ly": {
        ("adjective", "adverb"): ("likely_valid_derivational_formation", "high",
            "The reviewed adverb-forming -ly sense commonly derives adverbs from adjectives. This edge has the expected adjective-to-adverb POS transition and clean lexical validation."),
        ("noun", "adjective"): ("likely_valid_derivational_formation", "medium",
            "The reviewed adjectival -ly sense forms adjectives such as friendly or fatherly from nouns. This edge has the expected noun-to-adjective POS transition; lexical sense and lexicalization still need human review."),
    },
    "suffix:able": {
        ("verb", "adjective"): ("likely_valid_derivational_formation", "high",
            "The reviewed -able sense forms adjectives meaning capable of or suitable for the action expressed by a verb. The POS transition matches this derivational pattern."),
    },
    "suffix:less": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "high",
            "The reviewed -less sense forms adjectives meaning without or lacking the noun base. The POS transition matches this pattern."),
    },
    "suffix:like": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "high",
            "The reviewed -like sense forms adjectives meaning resembling or characteristic of the noun base. The POS transition matches this pattern."),
    },
    "suffix:ful": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "high",
            "The reviewed -ful sense forms adjectives meaning full of or characterized by the noun base. The POS transition matches this pattern."),
    },
    "suffix:ish": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "medium",
            "The reviewed -ish sense can form adjectives meaning resembling, somewhat, or characteristic of a noun. This POS transition is compatible, but the specific sense must be checked."),
    },
    "suffix:ity": {
        ("adjective", "noun"): ("likely_valid_derivational_formation", "high",
            "The reviewed -ity sense forms abstract nouns denoting a state, condition, or quality from adjectives. The POS transition matches this pattern; stem alternations may occur."),
    },
    "suffix:ment": {
        ("verb", "noun"): ("likely_valid_derivational_formation", "high",
            "The reviewed -ment sense forms nouns denoting an action, process, result, product, or means from verbs. The POS transition matches this pattern."),
    },
    "suffix:ation": {
        ("verb", "noun"): ("likely_valid_derivational_formation", "high",
            "The reviewed -ation sense forms action, process, state, or result nouns from verbs. The POS transition matches this pattern; stem changes and layered routes remain possible."),
    },
    "suffix:ion": {
        ("verb", "noun"): ("likely_valid_derivational_formation", "high",
            "The reviewed -ion sense forms action, process, state, or result nouns from verbs. The POS transition matches this pattern; stem allomorphy and immediate-base identity require human review."),
    },
    "suffix:ic": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "medium",
            "The reviewed -ic sense commonly forms adjectives meaning relating to or characteristic of a noun. The POS transition matches this pattern."),
    },
    "suffix:ize": {
        ("noun", "verb"): ("likely_valid_derivational_formation", "medium",
            "The reviewed -ize sense forms verbs meaning make, cause to become, or treat as, from nouns. The POS transition matches this pattern."),
        ("adjective", "verb"): ("likely_valid_derivational_formation", "medium",
            "The reviewed -ize sense forms verbs meaning make or cause to become from adjectives. The POS transition matches this pattern."),
    },
    "suffix:ship": {
        ("noun", "noun"): ("likely_valid_derivational_formation", "medium",
            "The reviewed -ship sense forms nouns denoting a state, relationship, office, skill, or collective status. The noun-to-noun transition is compatible."),
    },
    "suffix:hood": {
        ("noun", "noun"): ("likely_valid_derivational_formation", "medium",
            "The reviewed -hood sense forms nouns denoting a state, period, condition, group, or relationship. The noun-to-noun transition is compatible."),
    },
    "suffix:or": {
        ("verb", "noun"): ("likely_valid_derivational_formation", "medium",
            "The reviewed -or sense forms agent or instrument nouns from verbs, especially in learned formations. The POS transition matches this pattern."),
    },
    "suffix:ive": {
        ("verb", "adjective"): ("likely_valid_derivational_formation", "medium",
            "The reviewed -ive sense forms adjectives describing the nature, tendency, or function associated with a verb. The POS transition is compatible."),
        ("noun", "adjective"): ("likely_valid_derivational_formation", "medium",
            "The reviewed -ive sense can form adjectives describing a nature or property associated with a noun. The POS transition is compatible."),
    },
    "suffix:ee": {
        ("verb", "noun"): ("likely_valid_derivational_formation", "medium",
            "The reviewed -ee sense commonly forms nouns for a person who receives or participates in an action. Some words denote active participants, so the specific sense remains for human review."),
    },
    "suffix:ally": {
        ("adjective", "adverb"): ("needs_sense_review", "medium",
            "The target has the expected adverbial POS, but -ally may represent a layered -al + -ly formation. Verify whether the source adjective is the immediate base."),
    },
    "suffix:er": {
        ("verb", "noun"): ("likely_valid_derivational_formation", "medium",
            "The agentive -er sense commonly forms nouns for people or instruments that perform the verb's action. Distinguish this derivational sense from comparative -er."),
        ("noun", "noun"): ("needs_sense_review", "low",
            "The -er label has agentive, inhabitant, and other noun-forming senses. The noun-to-noun transition is plausible but requires sense-specific confirmation."),
        ("adjective", "adjective"): ("likely_inflectional_or_non_derivational", "medium",
            "Adjective-to-adjective -er commonly marks the comparative degree, which is inflectional rather than derivational. Verify that the source edge is not a comparative form."),
    },
    "suffix:ist": {
        ("noun", "noun"): ("needs_sense_review", "medium",
            "The reviewed -ist sense can form person nouns associated with a field, practice, or doctrine. The POS transition is compatible, but the intended person/specialist sense must be verified."),
        ("verb", "noun"): ("needs_sense_review", "medium",
            "The -ist label can form agent or specialist nouns, but the exact semantic route from this verb needs lexical confirmation."),
        ("adjective", "noun"): ("needs_sense_review", "medium",
            "The -ist label can form person nouns from adjectival or ideological bases. Verify the intended lexical sense and immediate base."),
    },
    "suffix:ism": {
        ("noun", "noun"): ("needs_sense_review", "medium",
            "The reviewed -ism sense forms nouns for doctrines, systems, practices, movements, or conditions. The POS transition is compatible, but the exact semantic relation requires review."),
        ("adjective", "noun"): ("needs_sense_review", "medium",
            "The reviewed -ism sense can form abstract nouns from adjectives. The POS transition is compatible, but the target's specific doctrine/quality sense requires review."),
    },
    "suffix:al": {
        ("noun", "adjective"): ("needs_sense_review", "medium",
            "The reviewed -al sense can form adjectives meaning relating to or characterized by the noun. Confirm the target sense and immediate base."),
        ("verb", "noun"): ("needs_sense_review", "low",
            "Some -al formations are action/result nouns from verbs, but the label has several historical and lexicalized analyses. Confirm the direct derivation."),
    },
    "suffix:y": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "medium",
            "The reviewed -y sense commonly forms adjectives meaning characterized by or having the quality of the noun. The specific lexical sense still needs review."),
        ("noun", "noun"): ("needs_sense_review", "low",
            "The -y label has diminutive and familiar noun-forming uses as well as adjectival uses. Verify the intended sense."),
    },
    "suffix:ability": {
        ("adjective", "noun"): ("needs_sense_review", "medium",
            "This is commonly a layered formation through an -able adjective plus -ity. Confirm that the source adjective is the immediate base and not a related form."),
    },
    "suffix:ization": {
        ("verb", "noun"): ("needs_sense_review", "medium",
            "This is commonly a layered formation from an -ize verb plus -ation/-ion. Confirm the immediate base and distinguish spelling variants."),
    },
    "suffix:gen": {
        ("noun", "noun"): ("needs_sense_review", "low",
            "The final combining form -gen has specialized senses such as that which produces. Each technical compound requires domain-specific sense and segmentation review."),
        ("adjective", "noun"): ("needs_sense_review", "low",
            "The final combining form -gen has specialized senses. Verify the technical meaning and immediate base."),
    },
    "suffix:logy": {
        ("noun", "noun"): ("needs_sense_review", "medium",
            "The final combining form -logy denotes a field or subject of study. Check whether the source noun is the intended domain base and whether the target is a direct formation."),
    },
    "suffix:ology": {
        ("noun", "noun"): ("needs_sense_review", "medium",
            "The final combining-form variant -ology denotes a field of study. Check the source meaning, linking vowel, and immediate derivational structure."),
    },
}


PREFIX_RULES = {
    "prefix:non": {
        ("noun", "noun"): "The non- prefix expresses negation or absence and commonly forms nouns denoting non-participation.",
        ("adjective", "adjective"): "The negative non- prefix commonly forms adjectives expressing absence or negation.",
    },
    "prefix:un": {
        ("adjective", "adjective"): "The negative un- sense commonly forms opposite or negative adjectives.",
        ("verb", "verb"): "The reversative un- sense can express undoing, removal, or reversal of a verb action.",
    },
    "prefix:re": {
        ("verb", "verb"): "The reviewed re- sense commonly forms verbs meaning do again or return to a prior state.",
    },
    "prefix:anti": {
        ("noun", "noun"): "The oppositional anti- sense commonly forms nouns for opposition to the base concept.",
        ("adjective", "adjective"): "The oppositional anti- sense commonly forms adjectives meaning opposed to the base concept.",
    },
    "prefix:pre": {
        ("noun", "noun"): "The temporal pre- sense means before the event or period named by the noun.",
        ("adjective", "adjective"): "The temporal pre- sense forms adjectives meaning prior to or preceding the base.",
    },
    "prefix:over": {
        ("verb", "verb"): "The degree/manner over- sense commonly forms verbs meaning do too much or excessively.",
        ("adjective", "adjective"): "The degree over- sense can form adjectives meaning excessive or too much.",
    },
    "prefix:sub": {
        ("noun", "noun"): "The locative sub- sense commonly forms nouns meaning a subdivision or something below/under the base.",
        ("adjective", "adjective"): "The locative/degree sub- sense can form adjectives meaning below or subordinate to the base.",
    },
    "prefix:super": {
        ("noun", "noun"): "The super- sense commonly forms nouns denoting something above, beyond, or additional to the base.",
        ("adjective", "adjective"): "The super- sense commonly forms adjectives meaning above, beyond, or exceptional.",
    },
    "prefix:inter": {
        ("noun", "noun"): "The relational inter- sense forms nouns involving relations between or among the base entities.",
        ("adjective", "adjective"): "The relational inter- sense forms adjectives meaning between or involving multiple groups.",
        ("verb", "verb"): "The relational inter- sense can form verbs expressing interaction between parties or entities.",
    },
    "prefix:de": {
        ("verb", "verb"): "The reversative/removal de- sense commonly forms verbs meaning reverse, remove, reduce, or undo the base action.",
    },
    "prefix:in": {
        ("noun", "noun"): "The in- form is homonymous: it can mean not or in/into/within. Sense review is required.",
        ("adjective", "adjective"): "The in- form is homonymous and has negative and locative senses; sense review is required.",
        ("verb", "verb"): "The in- form can be locative (in/into) or negative in learned formations; sense review is required.",
    },
    "prefix:mis": {
        ("verb", "verb"): "The manner/evaluative mis- sense commonly forms verbs meaning do wrongly or badly.",
    },
    "prefix:co": {
        ("noun", "noun"): "The relational co- sense commonly forms nouns denoting joint participation or partnership.",
        ("verb", "verb"): "The relational co- sense commonly forms verbs denoting joint action or operation.",
    },
    "prefix:under": {
        ("verb", "verb"): "The degree under- sense commonly forms verbs meaning insufficiently or below the required level.",
        ("adjective", "adjective"): "The degree under- sense can form adjectives meaning below or insufficient.",
    },
    "prefix:post": {
        ("noun", "noun"): "The temporal post- sense forms nouns relating to a period or event after the base.",
        ("adjective", "adjective"): "The temporal post- sense forms adjectives meaning subsequent to the base event or period.",
    },
    "prefix:semi": {
        ("noun", "noun"): "The degree semi- sense commonly forms nouns denoting a half or partial instance of the base.",
        ("adjective", "adjective"): "The degree semi- sense forms adjectives meaning partly or to some extent.",
    },
    "prefix:pseudo": {
        ("noun", "noun"): "The evaluative pseudo- sense forms nouns denoting something false or apparently but not genuinely the base.",
        ("adjective", "adjective"): "The evaluative pseudo- sense forms adjectives meaning false, pretended, or not genuinely the base.",
    },
    "prefix:out": {
        ("verb", "verb"): "The surpassing out- sense commonly forms verbs meaning exceed or perform better than the base action.",
    },
    "prefix:dis": {
        ("verb", "verb"): "The dis- prefix can mark reversal, removal, opposition, or negation of a verb action.",
        ("noun", "noun"): "The dis- prefix can form nouns expressing opposition, separation, or a contrary state.",
        ("adjective", "adjective"): "The dis- prefix can form adjectives expressing negation or an opposite quality.",
    },
    "prefix:counter": {
        ("noun", "noun"): "The oppositional counter- sense forms nouns denoting an opposing or responsive counterpart.",
        ("verb", "verb"): "The oppositional counter- sense forms verbs meaning act against or in response to the base action.",
    },
    "prefix:intra": {
        ("noun", "noun"): "The locative intra- sense forms nouns denoting something within the base system or group.",
        ("adjective", "adjective"): "The locative intra- sense forms adjectives meaning within or internal to the base.",
    },
    "prefix:trans": {
        ("noun", "noun"): "The trans- sense can form nouns involving movement or relation across boundaries.",
        ("verb", "verb"): "The trans- sense can form verbs meaning carry, move, or change across/from one state to another.",
        ("adjective", "adjective"): "The trans- sense can form adjectives meaning across or extending through the base domain.",
    },
    "prefix:meta": {
        ("noun", "noun"): "The meta- sense can form nouns referring to a higher-level or self-referential version of the base.",
        ("adjective", "adjective"): "The meta- sense can form adjectives meaning about the base itself or at a higher level.",
    },
    "prefix:pro": {
        ("noun", "noun"): "The pro- sense can form nouns denoting support for or advocacy of the base.",
        ("adjective", "adjective"): "The pro- sense can form adjectives meaning in favour of or supporting the base.",
    },
    "prefix:ultra": {
        ("adjective", "adjective"): "The degree ultra- sense forms adjectives meaning beyond the usual limit or extremely.",
        ("noun", "noun"): "The ultra- sense can form nouns denoting something beyond or at an extreme level.",
    },
    "prefix:extra": {
        ("adjective", "adjective"): "The extra- sense can form adjectives meaning outside/beyond or more than usual.",
        ("noun", "noun"): "The extra- sense can form nouns denoting something outside or additional to the base.",
    },
    "prefix:mega": {
        ("noun", "noun"): "The size/degree mega- sense forms nouns denoting something very large; measurement uses require the million-scale sense.",
        ("adjective", "adjective"): "The size/degree mega- sense can form adjectives meaning very large or great.",
    },
    "prefix:mini": {
        ("noun", "noun"): "The size mini- sense forms nouns denoting a smaller or miniature version of the base.",
        ("adjective", "adjective"): "The size mini- sense can form adjectives meaning small or reduced in scale.",
    },
    "prefix:hyper": {
        ("adjective", "adjective"): "The degree hyper- sense commonly forms adjectives meaning excessive or above normal.",
        ("noun", "noun"): "The hyper- sense can form nouns denoting an excessive or above-normal condition.",
    },
    "prefix:hypo": {
        ("adjective", "adjective"): "The degree hypo- sense commonly forms adjectives meaning deficient, below normal, or under.",
        ("noun", "noun"): "The hypo- sense can form nouns denoting a deficient or below-normal condition.",
    },
    "prefix:neo": {
        ("noun", "noun"): "The temporal neo- sense forms nouns denoting a new or revived form of the base.",
        ("adjective", "adjective"): "The temporal neo- sense forms adjectives meaning new, recent, or revived.",
    },
}


SUFFIX_SECOND_BATCH_RULES = {
    "suffix:ate": {
        ("noun", "verb"): ("likely_valid_derivational_formation", "medium", "The reviewed -ate ending can form causative verbs from nouns; some formations use bound stems, so lexical base identity still needs review."),
        ("adjective", "verb"): ("likely_valid_derivational_formation", "medium", "The reviewed -ate ending can form causative verbs from adjectives; verify the intended sense and whether the base is independent."),
    },
    "suffix:ward": {
        ("noun", "adverb"): ("likely_valid_derivational_formation", "medium", "The directional -ward suffix forms adverbs indicating movement or orientation toward a place or state."),
        ("adjective", "adverb"): ("likely_valid_derivational_formation", "medium", "The directional -ward suffix can form adverbs from adjectival bases; check lexicalized meanings."),
    },
    "suffix:proof": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "high", "Cambridge explicitly defines -proof as a suffix meaning protecting against or not damaged by the base. The noun-to-adjective transition is compatible with this protective suffix sense."),
    },
    "suffix:head": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The historical -head suffix means state or condition and survives mainly in a few lexicalized forms. Verify that the target uses this suffixal sense rather than the independent noun head."),
    },
    "suffix:ware": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ware element has traditional compound uses and a productive computing suffixal sense. Determine which formation applies to the individual target."),
    },
    "suffix:scape": {
        ("noun", "noun"): ("needs_sense_review", "medium", "Scape is a compound element meaning scene or view; determine whether the edge is compounding rather than bound suffixation."),
    },
    "suffix:worthy": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "Worthy is an independent adjective used as a second compound element. Check for compounding rather than suffixation."),
        ("verb", "adjective"): ("needs_sense_review", "medium", "Worthy is an independent adjective used as a second compound element. Check the immediate base and compound structure."),
    },
    "suffix:istic": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -istic ending may represent a layered -ist/-ism plus -ic formation. Confirm the immediate base."),
        ("adjective", "adjective"): ("needs_sense_review", "medium", "The -istic ending may be layered or lexicalized; verify the source adjective and target sense."),
    },
    "suffix:ify": {
        ("adjective", "verb"): ("likely_valid_derivational_formation", "medium", "The causative -ify suffix commonly forms verbs meaning make or cause to become from adjectives."),
        ("noun", "verb"): ("likely_valid_derivational_formation", "medium", "The causative -ify suffix commonly forms verbs from nouns; check spelling alternations and lexical sense."),
    },
    "suffix:ery": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ery suffix has place, activity, collection, and occupation senses. Verify which noun-forming sense applies."),
        ("verb", "noun"): ("likely_valid_derivational_formation", "medium", "The -ery suffix can form nouns denoting an activity, practice, or place associated with a verb."),
    },
    "suffix:ification": {
        ("verb", "noun"): ("needs_sense_review", "medium", "The target is commonly layered through -ify + -ation. Verify that the source verb is the immediate base."),
    },
    "suffix:oid": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "medium", "The similative -oid suffix forms adjectives meaning resembling or shaped like the noun base."),
        ("noun", "noun"): ("needs_sense_review", "medium", "The -oid form can be a noun meaning something resembling the base; verify the lexical sense and immediate formation."),
    },
    "suffix:ary": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -ary suffix can form relational adjectives; confirm the target meaning and immediate base."),
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ary suffix can form person/place/function nouns; confirm the target's specific sense."),
    },
    "suffix:ry": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ry suffix forms several types of nouns, including collective, place, state, and occupation nouns. Verify the target sense."),
        ("verb", "noun"): ("likely_valid_derivational_formation", "medium", "The -ry suffix can form nouns denoting a practice, activity, or result associated with a verb."),
    },
    "suffix:cy": {
        ("adjective", "noun"): ("likely_valid_derivational_formation", "medium", "The -cy suffix commonly forms abstract nouns denoting a state, quality, or condition from adjectives."),
        ("noun", "noun"): ("needs_sense_review", "medium", "The -cy ending has several historical and allomorphic analyses; verify the source base."),
    },
    "suffix:ial": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "medium", "The -ial suffix variant forms adjectives meaning relating to or characterized by a noun base; stem changes may occur."),
    },
    "suffix:ese": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "medium", "The -ese suffix forms adjectives for nationality, language, or cultural association."),
        ("noun", "noun"): ("likely_valid_derivational_formation", "medium", "The -ese suffix can form nouns for a person, language, or cultural group associated with the base."),
    },
    "suffix:ette": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ette suffix can mark small size, imitation, or historical feminine forms; the target's sense must be checked."),
    },
    "suffix:esque": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "medium", "The similative -esque suffix forms adjectives meaning in the style or manner of, or resembling, the noun base."),
    },
    "suffix:ance": {
        ("verb", "noun"): ("likely_valid_derivational_formation", "medium", "The -ance suffix commonly forms abstract nouns denoting an action, process, state, or result from verbs."),
    },
    "suffix:ine": {
        ("noun", "noun"): ("needs_sense_review", "low", "The ending -ine is highly multisense across chemical, biological, and general vocabulary. Verify the exact suffix sense and base."),
        ("noun", "adjective"): ("needs_sense_review", "low", "The ending -ine has several adjectival and technical uses. Verify the exact lexical sense and source relation."),
        ("adjective", "noun"): ("needs_sense_review", "low", "The ending -ine is ambiguous and may reflect historical stem formation rather than productive suffixation."),
    },
    "suffix:ant": {
        ("verb", "adjective"): ("needs_sense_review", "medium", "The -ant ending can form adjectives but may also be participial or learned. Distinguish derivation from participle."),
        ("verb", "noun"): ("needs_sense_review", "medium", "The -ant ending can form agent nouns; verify the agent sense and immediate base."),
    },
    "suffix:wards": {
        ("noun", "adverb"): ("likely_valid_derivational_formation", "medium", "The directional -wards ending forms adverbs; final -s is part of the conventional adverbial form, not a separate derivational step."),
        ("adjective", "adverb"): ("likely_valid_derivational_formation", "medium", "The directional -wards ending forms adverbs; check the source adjective and lexicalized direction."),
    },
    "suffix:ence": {
        ("verb", "noun"): ("likely_valid_derivational_formation", "medium", "The -ence suffix commonly forms abstract nouns denoting action, state, quality, or result from verbs."),
        ("adjective", "noun"): ("likely_valid_derivational_formation", "medium", "The -ence suffix can form abstract nouns denoting a quality or state from adjectives."),
    },
    "suffix:ible": {
        ("verb", "adjective"): ("likely_valid_derivational_formation", "medium", "The -ible suffix forms adjectives meaning capable of or able to be, commonly from Latin-derived verb stems."),
    },
    "suffix:ory": {
        ("verb", "adjective"): ("needs_sense_review", "medium", "The -ory suffix can form adjectives meaning serving or relating to an action; verify the lexical sense."),
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -ory suffix can form relational adjectives; verify the immediate base."),
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ory suffix can form place or function nouns; verify the target sense."),
    },
    "suffix:ster": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ster suffix can form person nouns with informal or pejorative force; verify the target's lexical sense."),
        ("verb", "noun"): ("needs_sense_review", "medium", "The -ster suffix can form person nouns associated with an activity; verify the agent relation."),
    },
    "suffix:ase": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The technical -ase suffix names enzymes. Confirm that the target is an enzyme acting on or associated with the source substance."),
    },
    "suffix:th": {
        ("adjective", "noun"): ("likely_valid_derivational_formation", "medium", "The nominal -th suffix can form abstract nouns denoting a state or quality from adjectives."),
        ("numeral", "numeral"): ("likely_inflectional_or_non_derivational", "medium", "The -th ending marks ordinal numerals and is inflectional, not a derivational family relation."),
    },
    "suffix:itis": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The medical suffix -itis denotes inflammation of the named organ or tissue. Confirm the anatomical base and target definition."),
    },
    "suffix:ome": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The technical -ome suffix denotes a complete set or totality, especially in biology. Confirm the source is the intended domain base."),
    },
}


SUFFIX_THIRD_BATCH_RULES = {
    "suffix:ess": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ess suffix historically forms female person/animal nouns, but its use is restricted and often marked. Verify that the target is genuinely formed from the source and not simply ends in -ess."),
    },
    "suffix:some": {
        ("noun", "adjective"): ("likely_valid_derivational_formation", "medium", "The native -some suffix can form adjectives meaning characterized by or tending to the noun base. Distinguish this from Greek combining-form -some meaning body."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "The -some ending may be lexicalized or may reflect the native adjective-forming suffix; verify the source meaning."),
        ("numeral", "noun"): ("needs_sense_review", "medium", "The -some suffix can form collective nouns with numerals, such as threesome. Verify the target sense."),
    },
    "suffix:ise": {
        ("noun", "verb"): ("likely_valid_derivational_formation", "medium", "The -ise ending commonly represents the British spelling of verb-forming -ize; check the specific word's etymology and spelling convention."),
        ("adjective", "verb"): ("likely_valid_derivational_formation", "medium", "The -ise ending commonly represents the British spelling of verb-forming -ize; check the specific word's etymology and spelling convention."),
        ("noun", "noun"): ("needs_sense_review", "low", "Some -ise words contain a distinct historical noun-forming element or no separable suffix. Verify the lexical structure."),
    },
    "suffix:wise": {
        ("noun", "adverb"): ("likely_valid_derivational_formation", "medium", "The -wise suffix forms adverbs expressing manner, direction, or position; a later informal 'with reference to' sense also exists."),
        ("adjective", "adverb"): ("likely_valid_derivational_formation", "medium", "The -wise suffix can form adverbs expressing manner or relation; verify the intended sense."),
    },
    "suffix:en": {
        ("adjective", "verb"): ("likely_valid_derivational_formation", "medium", "The causative -en suffix can form verbs meaning make or become the adjective base."),
        ("noun", "verb"): ("likely_valid_derivational_formation", "medium", "The causative -en suffix can form verbs meaning provide with or make into the noun base."),
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -en ending can form material adjectives (golden, ashen), but other -en forms are participial or inflectional. Verify the target sense."),
        ("verb", "verb"): ("likely_inflectional_or_non_derivational", "low", "Some -en forms are past participles rather than derivational verbs; verify whether this is an inflectional form."),
    },
    "suffix:ite": {
        ("noun", "noun"): ("needs_sense_review", "low", "The -ite suffix has many senses including adherent/person, mineral, chemical product, and other learned formations. Verify the target's specific sense."),
        ("adjective", "noun"): ("needs_sense_review", "low", "The -ite ending is highly multisense; confirm whether the target is derived from this adjective."),
        ("noun", "adjective"): ("needs_sense_review", "low", "Some -ite formations are adjectival or relational; verify the specific lexical analysis."),
        ("verb", "noun"): ("needs_sense_review", "low", "The -ite ending has specialized senses; do not infer a derivation without lexical evidence."),
    },
    "suffix:dom": {
        ("noun", "noun"): ("likely_valid_derivational_formation", "medium", "The -dom suffix forms nouns denoting state, rank, territory, office, or collective status."),
        ("adjective", "noun"): ("likely_valid_derivational_formation", "medium", "The -dom suffix can form abstract nouns denoting a state or quality from adjectives."),
    },
    "suffix:ling": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ling suffix has diminutive/young-being and associated-person senses; verify the target meaning."),
        ("adjective", "noun"): ("needs_sense_review", "medium", "The -ling suffix may form a person/thing noun or a lexicalized diminutive; verify the source relation."),
        ("verb", "noun"): ("needs_sense_review", "medium", "The -ling suffix can form agent/participant nouns, but the specific target sense needs review."),
        ("adjective", "adverb"): ("needs_sense_review", "low", "The adverbial -ling sense is rare and historical; confirm the intended formation."),
    },
    "suffix:ical": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -ical ending may be a variant of -ic or a layered -ic + -al formation. Confirm the immediate base."),
        ("adjective", "adjective"): ("needs_sense_review", "medium", "The -ical ending can be layered and may differ semantically from the corresponding -ic form. Verify the immediate base."),
    },
    "suffix:let": {
        ("noun", "noun"): ("likely_valid_derivational_formation", "medium", "The diminutive -let suffix forms nouns for smaller objects or beings, with some specialized article/body-part uses."),
    },
    "suffix:man": {
        ("noun", "noun"): ("needs_sense_review", "medium", "Man is a free lexical second element in compounds, not a bound suffix. Check compound structure and whether the target is a lexicalized gendered role."),
        ("adjective", "noun"): ("needs_sense_review", "medium", "Man is a free lexical compound element; verify the target compound and contemporary lexical sense."),
        ("verb", "noun"): ("needs_sense_review", "medium", "Man is a free lexical compound element; verify the target compound and immediate base."),
    },
}


PREFIX_THIRD_BATCH_RULES = {
    "prefix:en": {
        ("noun", "verb"): ("likely_valid_derivational_formation", "medium", "The causative/locative en- prefix can form verbs meaning put into, provide with, or cause to become the noun base."),
        ("adjective", "verb"): ("likely_valid_derivational_formation", "medium", "The causative en- prefix can form verbs meaning make or cause to become the adjective base."),
    },
    "prefix:im": {
        ("adjective", "adjective"): ("likely_valid_derivational_formation", "high", "The negative im- is an allomorph of in- before labial consonants and means not or without."),
    },
    "prefix:il": {
        ("adjective", "adjective"): ("likely_valid_derivational_formation", "high", "The negative il- is an allomorph of in- before l and means not or without."),
    },
    "prefix:ir": {
        ("adjective", "adjective"): ("likely_valid_derivational_formation", "high", "The negative ir- is an allomorph of in- before r and means not or without."),
    },
    "prefix:circum": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The locative circum- means around or surrounding. Verify the target's spatial/technical sense and immediate base."),
        ("adjective", "adjective"): ("needs_sense_review", "medium", "The locative circum- means around or surrounding. Verify the target's spatial/technical sense and immediate base."),
    },
    "prefix:con": {
        ("verb", "verb"): ("needs_sense_review", "medium", "The relational con- means with or together and has assimilated variants. Confirm the Latin relational sense rather than an accidental initial string."),
        ("noun", "noun"): ("needs_sense_review", "medium", "The relational con- means with or together and has assimilated variants. Confirm the target sense and base."),
    },
    "prefix:hexa": {
        ("noun", "noun"): ("likely_valid_derivational_formation", "medium", "The numerical hexa- combining form means six; confirm the target is a six-part or six-unit technical formation."),
        ("adjective", "adjective"): ("likely_valid_derivational_formation", "medium", "The numerical hexa- combining form means six; confirm the target's technical meaning."),
    },
    "prefix:dys": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The medical dys- means difficult, abnormal, defective, or impaired. Confirm the target's specific medical sense."),
        ("adjective", "adjective"): ("needs_sense_review", "medium", "The medical dys- means difficult, abnormal, defective, or impaired. Confirm the target's specific medical sense."),
    },
    "prefix:arch": {
        ("noun", "noun"): ("needs_sense_review", "medium", "Arch- has chief/principal, extreme, and historical/ancient senses. Verify the intended sense and lexical base."),
        ("adjective", "adjective"): ("needs_sense_review", "medium", "Arch- has chief/principal, extreme, and historical/ancient senses. Verify the intended sense and lexical base."),
    },
    "prefix:contra": {
        ("noun", "noun"): ("likely_valid_derivational_formation", "medium", "The oppositional contra- means against, opposite, or in contrast to the base."),
        ("adjective", "adjective"): ("likely_valid_derivational_formation", "medium", "The oppositional contra- means against, opposite, or in contrast to the base."),
        ("verb", "verb"): ("likely_valid_derivational_formation", "medium", "The oppositional contra- can form verbs expressing action against or in contrast to the base."),
    },
    "prefix:ex": {
        ("noun", "noun"): ("needs_sense_review", "medium", "Ex- can mean former or out of/from. Verify which sense applies to this noun formation."),
        ("verb", "verb"): ("needs_sense_review", "medium", "Ex- can mean out of/from or former in lexicalized formations. Verify the target meaning and immediate base."),
    },
    "prefix:per": {
        ("noun", "noun"): ("needs_sense_review", "low", "Per- has technical senses including through, throughout, and by/for each. Confirm the domain-specific meaning."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Per- has technical senses including through and throughout. Confirm the domain-specific meaning."),
    },
    "prefix:gastro": {
        ("noun", "noun"): ("needs_sense_review", "medium", "Gastro- relates to the stomach. Confirm the target's anatomical/medical meaning and direct base."),
        ("adjective", "adjective"): ("needs_sense_review", "medium", "Gastro- relates to the stomach. Confirm the target's anatomical/medical meaning and direct base."),
    },
    "prefix:angio": {
        ("noun", "noun"): ("needs_sense_review", "medium", "Angio- relates to vessels, especially blood or lymph vessels. Confirm the target's medical meaning and direct base."),
        ("adjective", "adjective"): ("needs_sense_review", "medium", "Angio- relates to vessels, especially blood or lymph vessels. Confirm the target's medical meaning and direct base."),
    },
    "prefix:demi": {
        ("noun", "noun"): ("needs_sense_review", "medium", "Demi- means half, partly, or an intermediate degree. Verify the target's exact quantitative or figurative sense."),
        ("adjective", "adjective"): ("needs_sense_review", "medium", "Demi- means half, partly, or an intermediate degree. Verify the target's exact quantitative or figurative sense."),
    },
}

SUFFIX_FOURTH_BATCH_RULES = {
    "suffix:ous": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -ous suffix can mean full of or characterized by, but some chemical uses encode a lower of two possible valence states. Confirm the target sense and immediate base."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "The -ous ending may be lexicalized or reflect a specialized chemical/technical sense. Verify the source-target relation."),
    },
    "suffix:age": {
        ("verb", "noun"): ("needs_sense_review", "medium", "The -age suffix can form action, process, result, collective, or place nouns. Verify which sense applies and whether the verb is the immediate base."),
        ("noun", "noun"): ("needs_sense_review", "medium", "The -age suffix has multiple noun-forming senses including collective, place, and result. Verify the target meaning and source base."),
        ("adjective", "noun"): ("needs_sense_review", "low", "The -age ending is multisense and may be lexicalized. Confirm the specific derivational relation."),
    },
    "suffix:wide": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -wide suffix means throughout the whole of a specified area or thing. Verify the target's geographic/organizational scope and direct base."),
        ("noun", "adverb"): ("needs_sense_review", "low", "The -wide ending can form adverbs with a whole-area meaning, but verify the target's function and lexical status."),
    },
    "suffix:free": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -free suffix has at least two senses: without/free from the base, and without charge. Verify the intended sense and target meaning."),
    },
    "suffix:wear": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -wear pattern forms clothing-category nouns, but its status as compound, suffix, or suffixoid is debated. Verify the clothing sense and immediate base."),
        ("verb", "noun"): ("needs_sense_review", "medium", "The -wear pattern can form clothing-category nouns from verbal bases. Confirm the intended clothing sense and direct derivation."),
        ("adjective", "noun"): ("needs_sense_review", "medium", "The -wear pattern can form clothing-category nouns from adjectival bases. Confirm the intended clothing sense and direct derivation."),
    },
    "suffix:gate": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The modern -gate suffix names a scandal or controversy. Verify that the target is a scandal name based on the source, not an ordinary compound ending in the noun gate."),
    },
    "suffix:most": {
        ("adjective", "adjective"): ("needs_sense_review", "medium", "The -most suffix forms specialized spatial/directional superlatives. Verify the target's superlative sense and base; distinguish from ordinary most and -est."),
        ("noun", "adjective"): ("needs_sense_review", "low", "Some -most forms use nominal or directional bases. Confirm the target's spatial superlative meaning and immediate base."),
        ("adverb", "adjective"): ("needs_sense_review", "low", "Some -most forms use adverbial directional bases. Verify the target's spatial superlative meaning and direct source."),
    },
    "suffix:an": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -an suffix commonly forms origin, association, or characteristic adjectives from place, proper, ideological, or field names. Verify the target sense, name status, and immediate base."),
        ("noun", "noun"): ("needs_sense_review", "low", "The -an suffix can form inhabitant, adherent, or specialist nouns. Confirm the intended lexical sense and direct derivation; distinguish the separately annotated -ian label."),
    },
    "suffix:ie": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ie ending can form familiar/diminutive nouns, but many personal-name forms require shortening or clipping and other words ending in -ie are unrelated. Verify the actual base and sense."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some colloquial -ie nouns derive from adjectives, but the ending has several familiarizing and lexicalized uses. Verify the target sense and immediate base."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some colloquial -ie nouns are associated with verbs, but clipping and lexicalization are common. Confirm the direct source-target relationship."),
    },
    "suffix:s": {
        ("verb", "verb"): ("likely_inflectional_or_non_derivational", "medium", "The -s ending on a verb commonly marks third-person singular present tense, an inflectional form rather than a new lexeme. Check for an exceptional lexicalized target."),
        ("noun", "noun"): ("needs_sense_review", "medium", "The -s ending on nouns is commonly plural inflection, but some lexicalized nouns and familiarity formations also end in -s. Verify the target's lexical status and sense."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some lexicalized nouns such as names of fields may end in -s without being ordinary plural forms. Verify the target sense; do not assume a productive derivational suffix."),
        ("adjective", "adverb"): ("needs_sense_review", "low", "A small number of lexicalized adverbs end in -s. Confirm the target's lexical meaning and whether the ending is derivational or fossilized."),
    },
    "suffix:in": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -in ending is a specialized chemical/biochemical noun-forming suffix, often related to -ine. Verify that the target is a scientific compound name and that the source is the immediate base."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some technical -in nouns are based on adjectival forms. Confirm the domain-specific meaning and immediate source."),
    },
    "suffix:le": {
        ("noun", "noun"): ("needs_sense_review", "low", "The spelling -le represents several historical suffixes and unrelated endings, including diminutive and instrumental nouns. Do not infer a derivation from spelling alone."),
        ("verb", "verb"): ("needs_sense_review", "medium", "Some -le verbs have historical frequentative or diminutive force, but many are lexicalized or unrelated. Verify the actual historical/semantic relationship."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some nouns ending in -le have agentive or instrumental histories, but the surface ending is highly heterogeneous. Check etymology and sense."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Some historical -le adjectives reflect older suffixes; verify the base and meaning rather than relying on the ending."),
    },
    "suffix:o": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -o ending may be a colloquial suffix or the result of clipping a longer noun. Distinguish these processes and verify the base."),
        ("adjective", "noun"): ("needs_sense_review", "medium", "The -o suffix can form colloquial or derogatory person/thing nouns from adjectives. Check the target's register and intended sense."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Some colloquial -o formations are adjectival. Confirm the target's register and meaning."),
        ("noun", "adjective"): ("needs_sense_review", "low", "Some colloquial -o formations are adjectival, but clipping and lexicalization are common. Verify the target sense."),
    },
    "suffix:son": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -son ending forms patronymic/matronymic surnames. Confirm the source is a personal name and that the target is a surname; inherited surnames are not ordinary lexical derivations."),
    },
    "suffix:woman": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The free element woman forms gendered role/person compounds. Verify the role sense and compound base; consider whether the target is an established lexical item."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -woman formations use adjectival or group descriptors as the first element. Verify the intended role/person sense and compound structure."),
    },
    "suffix:ville": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ville element forms real place names and informal nonce locatives. Verify whether the target is a toponym or a playful place/condition name."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Informal -ville formations may attach to adjectives to name a place or state. Confirm the target's intended locative or humorous sense."),
    },
    "suffix:work": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The free noun work is a second element in compounds naming an activity, product, material, or result. Verify compound meaning and immediate base."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some work compounds use adjectival first elements. Confirm the target's compound meaning and source."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some work compounds relate to verbal bases. Confirm that the target is a compound and the source is its immediate first element."),
    },
    "suffix:land": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The free noun land forms compounds and place names. Verify the territory/landscape meaning and distinguish proper names from ordinary lexical compounds."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some land compounds use adjectival first elements. Confirm the target's geographic meaning and direct compound base."),
    },
    "suffix:side": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The locative -side pattern may be a compound or suffixoid. Verify the target's area/position meaning and the role of the independent noun side."),
        ("noun", "adjective"): ("needs_sense_review", "low", "The -side element can form locative adjectives. Confirm the target's positional meaning and whether the formation is compound or suffixoid."),
        ("noun", "adverb"): ("needs_sense_review", "low", "The -side element can form locative adverbs. Confirm the target's positional meaning and lexical status."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Some -side adjectives are locative formations from adjectival bases. Verify the target's meaning and immediate base."),
    },
    "suffix:fest": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -fest combining form denotes a festival or event associated with the first element. Confirm the event sense and distinguish it from ordinary compounds."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some -fest event nouns use verbal bases. Verify the event meaning and direct base."),
    },
    "suffix:fy": {
        ("noun", "verb"): ("needs_sense_review", "medium", "The -fy suffix forms verbs meaning make, cause to become, or become. Verify the source sense, stem change, and distinguish the separately annotated -ify form."),
        ("adjective", "verb"): ("needs_sense_review", "medium", "The -fy suffix can form causative or inchoative verbs from adjectives. Verify the target meaning and direct base."),
    },
    "suffix:tion": {
        ("verb", "noun"): ("needs_sense_review", "medium", "The -tion suffix forms action, process, state, or result nouns, often with Latinate stem allomorphy. Verify the modern base and distinguish -tion from -ation, -sion, and -ion."),
        ("noun", "noun"): ("needs_sense_review", "low", "Some -tion nouns are formed from nominal or bound stems. Confirm the lexical relation and immediate base."),
    },
    "suffix:eer": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -eer suffix forms people connected with an activity or subject, sometimes pejoratively. Verify the target's person sense and immediate noun base."),
        ("verb", "verb"): ("needs_sense_review", "low", "Some -eer verbs are back-formations from nouns in -eering or have specialized meanings. Verify direction and sense."),
    },
    "suffix:ics": {
        ("adjective", "noun"): ("needs_sense_review", "medium", "The -ics suffix forms field, activity, or property nouns, often from -ic or -ical adjectives. Verify singular field sense versus plural activity/property sense and the immediate base."),
        ("noun", "noun"): ("needs_sense_review", "low", "Some -ics nouns derive from nominal or bound stems. Confirm the field/activity meaning and immediate base."),
    },
    "suffix:ative": {
        ("verb", "adjective"): ("needs_sense_review", "medium", "The -ative suffix can mean doing or tending to do something, but some formations are layered -ate plus -ive. Verify the structure and target meaning."),
        ("noun", "adjective"): ("needs_sense_review", "low", "Some -ative adjectives are based on nouns or stems. Confirm whether the formation is direct or layered."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "The -ative ending is multisense and may reflect layered morphology. Verify the target sense and immediate base."),
    },
    "suffix:arian": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -arian suffix forms person/adherent nouns and is often layered -ary plus -an. Verify the target role/belief and immediate base."),
        ("noun", "adjective"): ("needs_sense_review", "low", "Some -arian forms function as adjectives denoting association or belief. Verify the intended sense and layered structure."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -arian person nouns are based on adjectival stems. Confirm the source and semantic relation."),
    },
    "suffix:iform": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -iform ending is normally a classical combining form -i- plus -form, meaning shaped like or having a specified form. Verify the classical base and target shape sense."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Some -iform adjectives use adjectival or bound stems. Verify the target's shape/number sense and exact morphological structure."),
    },
    "suffix:osis": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -osis suffix forms process, state, condition, formation, or increase nouns. Verify the medical/scientific sense and distinguish normal processes from pathological conditions."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some -osis nouns relate to verbal processes or bound stems. Confirm the immediate base and semantic sense."),
    },

    "suffix:phobia": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The final combining form -phobia denotes fear, dread, or aversion. Verify the target sense and distinguish clinical disorder, ordinary fear, and aversion; the first element may be a combining form."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -phobia formations use adjectival bases. Confirm the intended fear/aversion sense and immediate component."),
    },
    "suffix:cide": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The final combining form -cide has distinct agent/thing and act-of-killing senses. Verify the target sense and the first combining element."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -cide formations may use adjectival or bound bases. Confirm the agent/action sense and source element."),
    },
    "suffix:ectomy": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The final combining form -ectomy denotes surgical excision/removal. Verify the anatomical structure, medical sense, and first combining element."),
    },
    "suffix:meter": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The final combining form -meter denotes a measuring instrument or, in prosody, a metrical line. Verify the intended sense and first combining element."),
    },
    "suffix:gram": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The final combining form -gram denotes something written, drawn, or recorded. Distinguish it from the free noun gram as a unit of mass and verify the first combining element."),
    },
    "suffix:graphy": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The final combining form -graphy denotes an art/science, image-production method, or writing/recording process. Verify the target sense and linking vowel/first combining element."),
    },

    "suffix:kin": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -kin diminutive is historical and limited; the same spelling also appears as a free element meaning kind/community in forms such as otherkin. Verify which analysis applies."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some recent or colloquial -kin formations use adjectival bases. Confirm diminutive meaning and distinguish the free element kin."),
    },
    "suffix:ium": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ium ending forms technical Latinized nouns including elements, ions, and biological structures. Verify the scientific naming pattern and immediate base."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -ium formations use adjectival or classical stems. Confirm the technical sense and base structure."),
    },
    "suffix:iferous": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -iferous combining form means bearing or having, often with a linking -i-. Verify the classical base and the intended bearing/containing sense."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Some -iferous forms use adjectival or bound stems. Confirm the exact combining-form analysis."),
    },
    "suffix:ferous": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -ferous combining form means bearing, producing, or yielding and often appears as -iferous. Keep source labels distinct and verify the base."),
        ("verb", "adjective"): ("needs_sense_review", "low", "Some -ferous formations may be interpreted from verbal stems. Confirm the classical root and semantic sense."),
    },
    "suffix:phile": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -phile combining form denotes a person or thing with strong liking, enthusiasm, or affinity. Verify the intended first element and distinguish -phil/-ophile variants."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -phile nouns use adjectival or bound bases. Confirm the affinity sense and immediate component."),
    },
    "suffix:ure": {
        ("verb", "noun"): ("needs_sense_review", "medium", "The -ure suffix forms action, process, result, state, or function nouns, but many forms are inherited/lexicalized and may not have a direct modern verb base."),
        ("noun", "noun"): ("needs_sense_review", "low", "Some -ure nouns are based on nominal or historical stems. Verify the target sense and immediate source."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -ure nouns use adjectival or bound stems. Confirm the historical and semantic relationship."),
    },
    "suffix:athon": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -athon element names a prolonged event or activity and may be a suffix or a libfix released from marathon. Verify the event sense and base."),
        ("verb", "noun"): ("needs_sense_review", "medium", "The -athon element often attaches to an activity verb to name a prolonged event. Confirm the event meaning and whether clipping/blending is involved."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -athon formations use adjectival bases. Verify the event sense and the status of the first element."),
    },
    "suffix:core": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The modern -core element names a music genre, style, subculture, or aesthetic. Verify the contemporary cultural sense and distinguish the free noun core."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -core labels use adjectival bases for styles or aesthetics. Confirm the target's contemporary cultural meaning."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some -core coinages use verbal bases. Verify the genre/style meaning and lexical status."),
    },
    "suffix:ual": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The surface ending -ual often reflects historical Latin -ualis or -u- plus -al, not an independent productive suffix. Verify the etymological base and modern relationship."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Some -ual adjectives are historical or allomorphic forms. Confirm whether the actual suffix is -al or a learned -ual formation."),
        ("verb", "adjective"): ("needs_sense_review", "low", "Some -ual forms may be related to verbs only through historical stems. Verify the immediate base rather than relying on surface spelling."),
    },
    "suffix:ably": {
        ("verb", "adverb"): ("needs_sense_review", "medium", "The ending -ably normally represents adjective -able plus adverb -ly. Check for the intermediate adjective (e.g. acceptable before acceptably); the verb is often not the immediate base."),
        ("noun", "adverb"): ("needs_sense_review", "low", "The -ably ending normally represents layered -able plus -ly and may require a changed or bound stem. Identify the intermediate adjective and verify the relation."),
    },

}


# Tenth suffix batch: multiplicative, technical, and free compound elements.
SUFFIX_FIFTH_BATCH_RULES = {
    "suffix:fold": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -fold suffix forms multiplicative adjectives from numerical or quantity expressions. Confirm that the source is being used numerically and that the target means the stated number of times/parts; ordinary noun-to-adjective spelling matches are insufficient."),
        ("noun", "adverb"): ("needs_sense_review", "medium", "The -fold suffix can form multiplicative adverbs from numerical or quantity expressions. Verify the numerical sense and the target's adverbial use."),
        ("numeral", "adjective"): ("needs_sense_review", "medium", "The -fold suffix forms multiplicative adjectives from numerals. Confirm the exact numerical reading and target sense."),
        ("numeral", "adverb"): ("needs_sense_review", "medium", "The -fold suffix forms multiplicative adverbs from numerals. Confirm the exact numerical reading and target sense."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Some -fold formations use quantity adjectives such as manyfold. Verify that the source expresses quantity and the target has the multiplicative sense."),
    },
    "suffix:craft": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The source label -craft is treated as a free compound-forming second element meaning skill, trade, or activity, not automatically as a bound suffix. Verify the compound meaning and immediate base."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some -craft compounds may use verbal bases. Verify the compound meaning and do not assume suffixation from the ending alone."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -craft formations may use adjectival first elements. Confirm the compound structure and intended sense."),
    },
    "suffix:omics": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The technical -omics element denotes a field studying or analysing a large set of entities/data and is layered from -ome + -ics. Verify the scientific field sense, the source concept, and the immediate base."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some technical -omics formations use verbal or clipped bases. Verify the intended scientific field and the immediate base."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some technical -omics formations use adjectival or clipped bases. Verify the field meaning and immediate base."),
    },
    "suffix:aholic": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The humorous -aholic libfix forms informal nouns for an obsession or strong attachment. Verify the intended base, tone, clipping, and whether the target is an established lexical item or nonce formation."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some -aholic coinages use verbal or clipped bases. Verify the intended humorous obsession sense and lexical status."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -aholic coinages use adjectival bases. Verify the humorous obsession sense, base shape, and lexical status."),
    },
    "suffix:t": {
        ("verb", "verb"): ("likely_inflectional_or_non_derivational", "medium", "The final -t can represent an irregular past/past-participle form or the /-t/ allomorph of past-tense inflection. Other matches may be unrelated endings or false segmentations; inspect the exact form."),
        ("noun", "adjective"): ("needs_sense_review", "low", "The final -t is not a coherent derivational suffix. Verify the complete morphological analysis and do not infer a relation from spelling."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some apparent final -t formations are historical or Latinate; verify the full stem and suffix rather than accepting a surface split."),
    },
    "suffix:n": {
        ("verb", "verb"): ("likely_inflectional_or_non_derivational", "medium", "The final -n can represent an irregular past participle (taken, known, been), but many other -n endings are unrelated or part of a different suffix. Verify the exact inflection."),
        ("noun", "adjective"): ("needs_sense_review", "low", "Final -n is highly heterogeneous and may be part of another suffix such as -an, -en, or -ian. Inspect the full ending and source."),
        ("noun", "noun"): ("needs_sense_review", "low", "Final -n is not a general noun-forming suffix. Verify whether the relation is a separate suffix, historical formation, or unrelated ending."),
    },
    "suffix:ar": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -ar suffix can form adjectives meaning connected with or similar to the base, but some forms overlap with -al/-ular and have stem changes. Verify the intended relation."),
        ("noun", "noun"): ("needs_sense_review", "low", "The -ar suffix can form person nouns such as beggar. Confirm the target's agent/person sense and immediate base."),
    },
    "suffix:on": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The scientific -on suffix forms names of particles, quanta, and other minimal units. Verify the technical sense and exact source element."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some scientific -on nouns derive from adjectival stems. Confirm the technical sense and stem formation."),
    },
    "suffix:et": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The historical -et suffix can be diminutive, but many words ending in -et are lexicalized or unrelated. Verify the diminutive or rank sense and immediate base."),
    },
    "suffix:ton": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ton ending is primarily an Old English place-name element meaning settlement/farmstead. Verify the target is a historical toponym and not an ordinary lexical derivative."),
    },
    "suffix:speak": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -speak element forms compounds naming a group's or situation's language/jargon/style. Verify the intended register and compound base."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -speak compounds use adjectival first elements. Confirm the target's style/jargon meaning and compound structure."),
    },
    "suffix:kind": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The free noun kind forms category/type compounds and newer identity/community labels. Verify the intended sense and context; it is not a bound suffix."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -kind compounds use adjectival descriptors. Confirm the category/community sense and compound structure."),
    },

}


# Twelfth suffix batch: classical endings, technical formations, and compounds.
SUFFIX_SIXTH_BATCH_RULES = {
    "suffix:ia": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The classical -ia ending occurs in place, disease, flower, and abstract nouns, but also marks certain inherited plurals. Verify whether the target is a newly formed noun, a proper name, or a plural form; spelling alone does not establish derivation."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -ia nouns may be related to adjectival bases, but classical and lexicalized formations are common. Confirm the target sense and immediate base."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some -ia nouns may be historically or semantically related to verbs. Verify the classical formation and do not infer a direct modern derivation from the ending."),
    },
    "suffix:ide": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The technical -ide suffix forms names of binary and other chemical compounds. Verify the exact chemical constituents and whether the source is the relevant element/combining form; keep unrelated noun-to-noun matches pending."),
    },
    "suffix:ridden": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "Ridden is an independent participial adjective used as a second element in compounds meaning full of, burdened by, or afflicted with the first element. It is not a bound suffix. Verify the compound meaning and distinguish lexicalized forms such as bedridden."),
    },
    "suffix:burger": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -burger element was extracted from hamburger and forms food-name compounds. Verify that the first element names a garnish or substitute ingredient and that the target is a food item; it is also an independent noun."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some -burger formations have verbal or clipped first elements. Confirm the food-name compound and lexical status."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -burger formations have adjectival first elements. Confirm the food-name compound and lexical status."),
    },
    "suffix:atory": {
        ("verb", "adjective"): ("needs_sense_review", "medium", "The learned -atory adjective ending is often historical/nonproductive and may correspond to a noun in -ation through affix replacement rather than a freely productive suffix. Verify the Latinate stem and immediate lexical relation."),
        ("noun", "adjective"): ("needs_sense_review", "low", "Some -atory adjectives use bound or nominal stems. Check whether the adjective is related through affix replacement to a noun in -ation."),
        ("noun", "noun"): ("needs_sense_review", "low", "Some -atory-labelled records may reflect lexicalized or nominal formations. Verify the target's part of speech and morphological structure."),
    },
    "suffix:genic": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The layered -genic element (-gen + -ic) forms technical adjectives meaning producing/causing, produced/caused by, gene-related, or suitable for a medium. Verify which sense applies and whether the base is immediate."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Some -genic adjectives are built on adjectival or bound technical bases. Confirm the generation, gene-related, or suitability sense."),
        ("verb", "adjective"): ("needs_sense_review", "low", "Some -genic formations may be associated with verbal bases, but the element is layered and technical. Verify the immediate stem and intended sense."),
    },
    "suffix:phobic": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -phobic element forms adjectives associated with fear, hatred, aversion, or scientific repulsion. It may be analysed as -phobe + -ic and must be distinguished from -phobia and -phobe. Verify the immediate base and sense."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Some -phobic formations use adjectival or technical bases. Confirm the fear/aversion or scientific repulsion sense and whether an intermediate -phobe form is involved."),
    },
    "suffix:holic": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The informal -holic libfix is a variant of -aholic, extracted from alcoholic. Verify the intended obsession/dependence sense, spelling variant, register, and lexical status; many formations are nonce or clipped."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some -holic coinages use verbal or clipped bases. Confirm the informal obsession sense and lexical status."),
    },
}


# Thirteenth suffix batch: free compounds, technical forms, and layered sequences.
SUFFIX_SEVENTH_BATCH_RULES = {
    "suffix:bound": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "Bound is an independent adjective/participle used in compounds for direction, restriction, or being prevented by a condition. It is not a bound suffix. Verify the exact compound sense and distinguish homebound/bedbound uses from eastbound/college-bound direction readings."),
    },
    "suffix:ologist": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The -ologist element names an expert in a subject of study and is related to -ology/-logy plus -ist. Verify that the target is a person noun and identify whether the immediate base is a field name or a learned combining-form construction; nonce formations are possible."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -ologist coinages may use adjectival or clipped bases. Verify that the target names a specialist and that the intended subject is clear."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some -ologist coinages may use verbal or clipped bases. Verify the specialist meaning and lexical status."),
    },
    "suffix:bot": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The modern -bot combining form is extracted from robot and commonly denotes an automated software program or agent. Verify the computing/robot sense, base, and lexical status; some forms are nonce coinages."),
        ("verb", "noun"): ("needs_sense_review", "low", "Some -bot formations use verbal bases. Verify that the target names an automated program/agent or robot-like entity, not merely a word ending in bot."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -bot formations use adjectival or clipped bases. Confirm the modern combining-form sense and lexical status."),
    },
    "suffix:centric": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -centric combining form forms adjectives meaning centered on or focused around the named thing, or having a specified center. Verify the target's center/focus sense and whether the source is the immediate base."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Some -centric formations use adjectival or learned bases. Confirm the intended center/focus meaning."),
    },
    "suffix:emia": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The medical -emia suffix denotes a blood condition and may have -hemia/-aemia/-haemia variants. Verify that the target is a clinical blood-condition term and that the source identifies the relevant substance, cell, or feature."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -emia formations may use adjectival or bound technical bases. Verify the blood-condition meaning and immediate base."),
    },
    "suffix:oma": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The medical -oma suffix denotes a tumor. Verify that the target is a tumor/neoplasm term and that the source identifies the relevant tissue, cell, or structure; not every word ending in -oma has this analysis."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some -oma targets may be formed from adjectival or bound medical bases. Confirm the tumor sense and immediate base."),
    },
    "suffix:ious": {
        ("noun", "adjective"): ("needs_sense_review", "medium", "The -ious ending is an adjective-forming variant/allomorph related to -ous, often with Latin stem material or an intermediate noun in -ion/-ity. Verify the exact stem, semantic relation, and whether the source is immediate."),
        ("verb", "adjective"): ("needs_sense_review", "low", "Some -ious adjectives have verbal or historical bases. Confirm the suffixal analysis and stem changes rather than infer a direct relation from the ending."),
        ("adjective", "adjective"): ("needs_sense_review", "low", "Some -ious forms have lexicalized or allomorphic adjective bases. Verify the intended meaning and immediate derivational path."),
    },
    "suffix:icity": {
        ("adjective", "noun"): ("needs_sense_review", "medium", "The -icity sequence usually replaces adjective-final -ic to form an abstract noun, and is analysed as -ic + -ity. Verify the immediate adjective base and state/quality meaning."),
        ("noun", "noun"): ("needs_sense_review", "low", "Some -icity targets may be based on a noun only through an intermediate adjective in -ic. Identify that adjective and verify the abstract-quality meaning."),
    },
}


# Fourteenth prefix batch: fantasy mer- is distinct from Greek homonyms.
PREFIX_FOURTH_BATCH_RULES = {

    "suffix:phobe": {
        ("noun", "noun"): ("needs_sense_review", "medium",
            "The final element -phobe forms a person noun meaning someone with a fear, aversion, or hostility toward the first element. Confirm the target's specific sense and distinguish clinical terminology from social or evaluative labels."),
    },
    "suffix:ana": {
        ("noun", "noun"): ("needs_sense_review", "medium",
            "The learned/borrowed -ana element forms collections, anecdotes, or material associated with a person or place, but source-to-target links can be proper-name or title compounds. Verify lexicalization and the exact sense."),
    },
    "suffix:ty": {
        ("adjective", "noun"): ("needs_sense_review", "medium",
            "The noun-forming -ty can denote a state, quality, or condition, but it is historically distinct from the numerical ending in words such as twenty. Confirm that the target is an abstract noun and the base is immediate."),
    },
    "suffix:yl": {
        ("noun", "noun"): ("needs_sense_review", "medium",
            "The chemical ending -yl names a univalent group derived from a hydrocarbon or other parent structure. Confirm the chemical nomenclature and structural relation; do not treat it as a general English noun suffix."),
    },
    "suffix:aceous": {
        ("noun", "adjective"): ("needs_sense_review", "medium",
            "The learned -aceous suffix forms adjectives meaning having the nature or qualities of the base, often in scientific or taxonomic vocabulary. Verify the precise target sense and the base form."),
    },
    "suffix:person": {
        ("noun", "noun"): ("needs_sense_review", "medium",
            "Person is a free compound-forming element, not a bound suffix. Verify the compound meaning and avoid treating every final -person as suffixation."),
    },
    "suffix:off": {
        ("verb", "noun"): ("needs_sense_review", "low",
            "Off is a free particle in compounds and phrasal formations; the target may be a lexicalized event or activity noun. Verify compound structure and semantic relation."),
    },
    "suffix:ass": {
        ("adjective", "adjective"): ("needs_sense_review", "low",
            "Ass is a free, informal intensifying compound element in some adjective formations. It is not a productive bound suffix; check register, hyphenation, and target lexicalization."),
    },
    "suffix:tard": {
        ("noun", "noun"): ("needs_sense_review", "low",
            "The ending -tard is a highly pejorative informal libfix/compound element, often offensive. Preserve the source annotation for research but require careful contextual and usage review."),
    },

    "suffix:n't": {
        ("verb", "verb"): ("likely_inflectional_or_non_derivational", "high",
            "The ending -n't is an inflectional negative suffix on finite auxiliary and modal forms, not derivational word formation. Preserve the form for morphological analysis but do not add a new derivational family edge."),
    },
    "prefix:mer": {
        ("noun", "noun"): ("needs_sense_review", "medium", "The fantasy prefix mer- is associated with mermaids, mermen, and other mer-creatures. Verify that the target is a sea-creature/fantasy compound and distinguish it from homonymous Greek mer-/mero- meaning part/partial or mer- meaning thigh."),
        ("adjective", "noun"): ("needs_sense_review", "low", "Some mer- formations may use adjectival or clipped bases. Verify the fantasy sea-creature sense and do not confuse the target with Greek technical mer-/mero- forms."),
    },
}


# Fourteenth suffix batch and the concurrent learned/technical suffix batch.
# These labels are layered, technical, homonymous, compound-like, or register-marked.
SUFFIX_EIGHTH_BATCH_RULES = {
    "suffix:phobe": {("noun","noun"):("needs_sense_review","medium","The -phobe combining form names a person/thing corresponding to -phobia. Verify fear/hatred/aversion sense and distinguish literal fear from broader hostility."),("adjective","noun"):("needs_sense_review","low","Verify the person/thing meaning and relation to -phobia."),("verb","noun"):("needs_sense_review","low","Verify the target referent and exact semantic relation.")},
    "suffix:ana": {("noun","noun"):("needs_sense_review","medium","The collection suffix -ana/-iana forms collective nouns for items or facts associated with a person/place/period. Verify the association."),("adjective","noun"):("needs_sense_review","low","Verify the associated collection sense and base.")},
    "suffix:ty": {("numeral","noun"):("needs_sense_review","medium","Numerical -ty is Old English -tig for multiples of ten; keep it separate from abstract noun -ty."),("adjective","noun"):("needs_sense_review","medium","Abstract noun -ty denotes state/quality/condition and may show Latinate stem changes; keep separate from numerical -ty."),("noun","noun"):("needs_sense_review","low","Verify which of the homonymous -ty suffixes is involved.")},
    "suffix:yl": {("noun","noun"):("needs_sense_review","medium","Chemical -yl names radicals/substituent groups. Verify parent hydride and chemical operation.")},
    "suffix:aceous": {("noun","adjective"):("needs_sense_review","medium","Learned -aceous forms relational/resemblance adjectives. Distinguish it from -acious, where -ac- may belong to the stem."),("adjective","adjective"):("needs_sense_review","low","Verify the learned/taxonomic base and sense.")},
    "suffix:person": {("noun","noun"):("needs_sense_review","medium","-person forms role/group nouns and can be a gender-neutral alternative. Verify role meaning and base."),("numeral","adjective"):("needs_sense_review","medium","Number-based -person adjectives indicate people involved/accommodated; verify numeral base.")},
    "suffix:off": {("verb","noun"):("needs_sense_review","medium","Final -off may form competition nouns or phrasal-verb nouns. Verify the exact particle construction."),("noun","noun"):("needs_sense_review","low","Identify the lexicalized particle construction and target sense.")},
    "suffix:ass": {("adjective","adjective"):("needs_sense_review","medium","Vulgar colloquial -ass is a restricted intensifier, not a neutral adjective suffix."),("adjective","noun"):("needs_sense_review","medium","Some -ass forms nominalize adjectives into vulgar/pejorative person nouns."),("noun","adjective"):("needs_sense_review","low","Verify construction and colloquial/vulgar pragmatic meaning.")},
    "suffix:tard": {("noun","noun"):("needs_sense_review","medium","Highly derogatory ableist -tard is a slur-derived libfix. Research-only; no neutral or learner-facing use."),("adjective","noun"):("needs_sense_review","low","Preserve the highly offensive/ableist warning; verify the coinage and do not provide learner examples.")},
    "suffix:atic": {("noun","adjective"):("needs_sense_review","medium","Learned -atic adjectives have historical and semantic variation. Verify immediate base and distinguish longer formations.")},
    "suffix:ent": {("verb","adjective"):("needs_sense_review","medium","Learned -ent adjectives may be historical or stem-alternating. Verify direct relation."),("noun","adjective"):("needs_sense_review","low","Verify learned adjectival formation and immediate base."),("verb","noun"):("needs_sense_review","low","Agent/instrument noun and lexicalized senses must be distinguished."),("noun","noun"):("needs_sense_review","low","Verify agent/instrument or historical noun formation.")},
    "suffix:fication": {("verb","noun"):("needs_sense_review","medium","-fication commonly nominalizes a corresponding -fy verb. Verify immediate verb base."),("noun","noun"):("needs_sense_review","low","Identify any intermediate -fy verb and process/result meaning."),("adjective","noun"):("needs_sense_review","low","Verify intermediate verb or stem alternation.")},
    "suffix:genesis": {("noun","noun"):("needs_sense_review","medium","Final -genesis is a learned combining form meaning origin/production/formation. Verify technical sense and base.")},
    "suffix:itude": {("adjective","noun"):("needs_sense_review","medium","Learned -itude forms abstract state/quality/degree nouns, often with stem changes."),("noun","noun"):("needs_sense_review","low","Verify lexicalized or learned stem and abstract meaning.")},
    "suffix:mania": {("noun","noun"):("needs_sense_review","medium","-mania denotes intense preoccupation/compulsion, from clinical to humorous senses; verify register."),("adjective","noun"):("needs_sense_review","low","Verify preoccupation sense and lexical status.")},
    "suffix:metry": {("noun","noun"):("needs_sense_review","medium","-metry denotes measurement or a field/method of measuring. Verify technical sense."),("adjective","noun"):("needs_sense_review","low","Verify technical measurement meaning and base.")},
    "suffix:ocracy": {("noun","noun"):("needs_sense_review","medium","-ocracy forms learned nouns for systems of government/rule. Verify the governing group and political sense.")},
    "suffix:ose": {("noun","adjective"):("needs_sense_review","medium","Adjectival -ose and chemical sugar -ose are distinct senses. Verify which applies."),("noun","noun"):("needs_sense_review","medium","Verify chemical sugar nomenclature; not every -ose noun is a sugar."),("verb","noun"):("needs_sense_review","low","Verify technical or historical formation and immediate base.")},
    "suffix:pathy": {("noun","noun"):("needs_sense_review","medium","-pathy has feeling/relationship, disease/disorder, and therapeutic-system senses. Verify the intended sense."),("adjective","noun"):("needs_sense_review","low","Verify technical base and intended -pathy sense.")},
    "suffix:scope": {("noun","noun"):("needs_sense_review","medium","-scope forms viewing/observing/examining instruments. Verify the device and object/process examined."),("verb","noun"):("needs_sense_review","low","Verify instrument sense and immediate base.")},
    "suffix:ule": {("noun","noun"):("needs_sense_review","medium","Learned -ule may be diminutive or denote a small unit/part. Verify size/part meaning and historical segmentation.")},
}


# Sixteenth suffix batch: learned endings, chemical nomenclature, and libfixes.
SUFFIX_NINTH_BATCH_RULES = {
    "suffix:ean": {
        ("noun","adjective"):("needs_sense_review","medium","-ean is an orthographic/allomorphic variant in the -an/-ian family. Verify the named place/person relation, stem changes, and exact suffix boundary."),
        ("noun","noun"):("needs_sense_review","low","Some -ean-labelled targets are lexicalized nouns or proper-name derivatives. Verify the target sense and whether the ending is actually -an/-ian."),
        ("adjective","noun"):("needs_sense_review","low","Verify the lexicalized or nominal use and the actual suffix boundary."),
    },
    "suffix:rix": {
        ("noun","noun"):("needs_sense_review","medium","The source label -rix usually reflects replacement of -tor by the learned feminine agent ending -trix, not a freely added suffix. Verify the stem alternation and historical/register status."),
        ("verb","noun"):("needs_sense_review","medium","Some -trix forms correspond to verbal agent bases through stem replacement. Verify the -tor/-trix relation and avoid treating -rix as independently productive."),
    },
    "suffix:uria": {
        ("noun","noun"):("needs_sense_review","medium","Medical -uria denotes a urine condition or presence/excretion of a substance in urine. Verify the clinical meaning and the named substance/organism."),
        ("adjective","noun"):("needs_sense_review","low","Verify the medical urine-condition sense and the technical base."),
    },
    "suffix:mobile": {
        ("noun","noun"):("needs_sense_review","medium","-mobile is a combining form extracted from automobile for vehicles/mobile service units. Verify the target is a vehicle/service unit and review nonce or commercial coinages."),
        ("adjective","noun"):("needs_sense_review","low","Verify the vehicle/mobile-service meaning and adjectival base."),
        ("verb","noun"):("needs_sense_review","low","Some playful -mobile coinages may use verbal bases. Verify the target and lexical status."),
        ("noun","verb"):("needs_sense_review","low","Some -mobile targets are used as verbs. Verify the intended vehicle-related meaning and conversion path."),
    },
    "suffix:cast": {
        ("noun","noun"):("needs_sense_review","medium","-cast is a splinter extracted from broadcast and forms media/data transmission terms. Verify the broadcast/transmission sense and distinguish the independent verb cast."),
        ("noun","verb"):("needs_sense_review","medium","Some -cast splinters form verbs meaning to transmit/distribute media or data. Verify the target's broadcast sense."),
        ("adjective","noun"):("needs_sense_review","low","Verify that the target is a transmission/media term rather than an ordinary compound with cast."),
        ("adjective","verb"):("needs_sense_review","low","Verify the broadcast-splinter meaning and lexical status."),
        ("verb","noun"):("needs_sense_review","low","Verify the target is a media/data transmission term and the base is immediate."),
        ("verb","verb"):("needs_sense_review","low","Verify the broadcast/transmission meaning and distinguish ordinary verb compounds."),
    },
    "suffix:ene": {
        ("noun","noun"):("needs_sense_review","medium","-ene has technical chemical nomenclature and separate lexical/demonymic uses. Verify the target's chemical class or nonchemical sense and the immediate base."),
        ("adjective","noun"):("needs_sense_review","low","Some -ene nouns may be lexicalized or learned formations. Confirm the chemical/demonymic analysis."),
        ("noun","adjective"):("needs_sense_review","low","Some -ene adjectives are demonymic/relational rather than chemical. Verify the place/name base and suffix boundary."),
    },
    "suffix:ergic": {
        ("noun","adjective"):("needs_sense_review","medium","Technical -ergic means activated by, sensitive to, releasing, or resembling the effect of a specified substance/phenomenon. Verify the biochemical/physiological relation."),
        ("adjective","adjective"):("needs_sense_review","low","Verify the technical sense and whether the base is immediate or clipped."),
    },
    "suffix:tastic": {
        ("noun","adjective"):("needs_sense_review","medium","Playful -tastic is a libfix extracted from fantastic. Verify the evaluative/sarcastic meaning, informal register, and whether the form is established or nonce."),
        ("adjective","adjective"):("needs_sense_review","low","Verify the informal evaluative meaning and source adjective."),
        ("verb","adjective"):("needs_sense_review","low","Verify the playful evaluative meaning, base, and lexical status."),
    },
    "suffix:long": {
        ("noun","adjective"):("needs_sense_review","medium","Long is an independent adjective used as a second element in duration compounds. Verify the period-duration meaning; distinguish lexicalized direction/manner forms."),
        ("noun","adverb"):("needs_sense_review","low","Some -long forms such as headlong are lexicalized direction/manner adverbs, not duration suffixations. Verify the sense."),
        ("verb","adjective"):("needs_sense_review","low","Verify the compound structure and duration or direction/manner sense."),
    },
    "suffix:ade": {
        ("noun","noun"):("needs_sense_review","medium","-ade has multiple action/result/participant/beverage senses and many lexicalized forms. Verify the specific target meaning and immediate base."),
        ("noun","verb"):("needs_sense_review","low","Some -ade-labelled records may be back-formations or conversions from lexicalized nouns. Verify the verb sense and direction of derivation."),
    },
}


# Seventeenth suffix batch: chemical/linguistic endings, loan forms, and inflection.
SUFFIX_TENTH_BATCH_RULES = {
    "suffix:ane": {
        ("noun","noun"):("needs_sense_review","medium","Chemical -ane names saturated hydrocarbons in systematic nomenclature. Verify the molecular structure and chemical naming operation; keep unrelated -ane endings out."),
    },
    "suffix:eme": {
        ("noun","noun"):("needs_sense_review","medium","The linguistic combining form -eme names a minimal unit in a linguistic system (phoneme, morpheme, grapheme). Verify that the target denotes a linguistic unit and that the source is the relevant linguistic concept."),
    },
    "suffix:iana": {
        ("noun","noun"):("needs_sense_review","medium","-iana is a variant of the collection suffix -ana, naming items/facts associated with a person, place, or period. Verify the association and collective meaning."),
    },
    "suffix:ista": {
        ("noun","noun"):("needs_sense_review","medium","Loan suffix -ista forms person nouns for practitioners, followers, enthusiasts, or members of a style/group. Verify the base, social meaning, and whether the target is established or a nonce coinage."),
        ("adjective","noun"):("needs_sense_review","low","Some -ista person nouns use adjectival bases. Verify the person/follower meaning and lexical status."),
    },
    "suffix:n't": {
        ("verb","verb"):("likely_inflectional_or_non_derivational","high","-n't is a negative auxiliary contraction/clitic, not a derivational suffix forming a new lexical word family. Preserve the source annotation for grammatical analysis but do not treat it as a derivational family edge."),
    },
    "suffix:sies": {
        ("noun","noun"):("needs_sense_review","medium","The -sies label groups heterogeneous playful, plural-like, and nonce forms rather than one coherent derivational suffix. Verify each item; many may be inflectional or lexicalized."),
        ("adjective","noun"):("needs_sense_review","low","Some -sies forms may be playful nominalizations or nonce formations. Verify each item and do not assume a stable suffix."),
        ("verb","noun"):("needs_sense_review","low","Some -sies forms may be playful/inflectional formations. Verify the individual word and its lexical status."),
    },
}


# Eighth prefix batch: clipped, historical, and scientific combining forms.
PREFIX_FIFTH_BATCH_RULES = {
    "prefix:perma": {
        ("noun","noun"):("needs_sense_review","medium","Clipped perma- comes from permanent and signals a fixed/lasting state. Verify the permanence sense; many formations are playful, commercial, or nonce."),
        ("noun","verb"):("needs_sense_review","low","Some perma- formations may be used as verbs. Verify the fixed-state meaning and conversion path."),
        ("adjective","adjective"):("needs_sense_review","low","Verify the permanence/fixed-state sense and the clipped base."),
        ("verb","adjective"):("needs_sense_review","low","Verify the target adjective's fixed-state meaning and whether the source is immediate."),
        ("verb","noun"):("needs_sense_review","low","Verify the clipped permanent meaning and lexical status."),
        ("verb","verb"):("needs_sense_review","low","Verify the fixed-state sense and whether the target is a nonce verb."),
    },
    "prefix:ur": {
        ("noun","noun"):("needs_sense_review","medium","Germanic ur- means earliest/original/primitive, while homonymous Greek ur-/uro- refers to urine or the urinary tract. Verify which sense applies; do not merge them."),
        ("adjective","adjective"):("needs_sense_review","low","Verify the primal/original or urinary technical sense and distinguish the homonymous elements."),
    },
    "prefix:viro": {
        ("noun","noun"):("needs_sense_review","medium","Viro- is a scientific combining form related to virus. Verify that the target is genuinely virus-related and distinguish it from other vir-/viral formations."),
        ("adjective","adjective"):("needs_sense_review","low","Verify the biomedical virus-related sense and the immediate base."),
        ("adverb","adverb"):("needs_sense_review","low","Verify the technical virus-related sense and whether the target is a lexicalized adverb."),
    },
    "prefix:visuo": {
        ("adjective","adjective"):("needs_sense_review","medium","Visuo- means vision/sight and is a technical combining form derived from visual. Verify the visual/perceptual sense and the specialized target."),
        ("noun","adjective"):("needs_sense_review","low","Verify the vision/sight relation and whether the target is an established technical adjective."),
        ("noun","noun"):("needs_sense_review","low","Verify the specialized visual-construction or perception sense."),
        ("verb","adjective"):("needs_sense_review","low","Verify the visual/perceptual sense and immediate base."),
    },
    "prefix:yester": {
        ("noun","adverb"):("needs_sense_review","medium","Yester- is an archaic/literary combining form for the preceding day or previous corresponding period. Verify the temporal meaning and whether the form is lexicalized."),
        ("noun","noun"):("needs_sense_review","medium","Verify the previous-period meaning and distinguish established historical compounds from nonce formations."),
        ("adjective","noun"):("needs_sense_review","low","Verify the archaic temporal sense and immediate base."),
        ("verb","noun"):("needs_sense_review","low","Verify the temporal meaning and lexical status; yester- is now largely unproductive."),
    },
}


# Ninth prefix batch: historical, family-compound, and technical forms.
PREFIX_SIXTH_BATCH_RULES = {
    "prefix:at": {
        ("adjective","adverb"):("needs_sense_review","low","At- has distinct Old English senses and a Latin ad- assimilated allomorph before t. Verify the historical source and do not infer a valid prefix from the initial letters."),
        ("noun","verb"):("needs_sense_review","low","At- formations may be historical, lexicalized, or nonce. Verify whether the target uses Old English at-/æt- or Latin ad- assimilation."),
        ("verb","verb"):("needs_sense_review","medium","At- may represent Old English at-/æt- or assimilated Latin ad-. Check the exact etymology and immediate base; many source examples are obsolete or questionable."),
    },
    "prefix:with": {
        ("noun","noun"):("needs_sense_review","low","Historical with- means away/back/against in lexicalized compounds. Verify the old prefix sense and distinguish the independent preposition with."),
        ("noun","verb"):("needs_sense_review","medium","With- survives in lexicalized verbs such as withhold/withstand/withdraw. Verify the historical prefix sense and target meaning; do not treat every nonce form as valid."),
        ("verb","verb"):("needs_sense_review","medium","With- is largely unproductive and survives in lexicalized verbs. Verify the historical sense and exact derivational relation."),
    },
    "prefix:great": {
        ("adjective","noun"):("needs_sense_review","medium","Great- is an independent adjective used as a free compound element in kinship terms to mark one generation older. It is not a bound prefix; verify the family-generation relation."),
        ("noun","noun"):("needs_sense_review","medium","Verify that the compound names the corresponding older-generation relative and not an ordinary adjective compound."),
    },
    "prefix:basi": {
        ("adjective","adjective"):("needs_sense_review","medium","Basi- is a technical anatomical/botanical combining form meaning at or near the base. Verify the positional sense and distinguish baso- variants or unrelated initial sequences."),
        ("adverb","adverb"):("needs_sense_review","low","Verify the technical base-position meaning and target's lexical status."),
        ("noun","adjective"):("needs_sense_review","low","Verify the anatomical/botanical base-position sense and the immediate base."),
        ("noun","noun"):("needs_sense_review","low","Some basi- nouns may be technical or chemical-base formations. Verify the intended sense and source."),
        ("verb","adjective"):("needs_sense_review","low","Verify the technical base-position meaning and immediate base."),
    },
    "prefix:disto": {
        ("adjective","adjective"):("needs_sense_review","medium","Disto- is a restricted dental/anatomical combining form meaning distal, away from the midline/reference point. Verify the exact directional surface and technical context."),
        ("adverb","adverb"):("needs_sense_review","low","Verify the distal directional meaning and whether the target is a technical adverb."),
        ("noun","noun"):("needs_sense_review","low","Verify the dental/anatomical distal sense and the immediate base."),
    },
}


def make_assessment(edge):
    affix_id = edge.get("affix_id")
    source_pos = edge.get("source", {}).get("pos")
    target_pos = edge.get("target", {}).get("pos")
    rule = (RULES.get(affix_id, {}).get((source_pos, target_pos)) or SUFFIX_SECOND_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or SUFFIX_THIRD_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or PREFIX_THIRD_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or PREFIX_FOURTH_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or PREFIX_FIFTH_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or PREFIX_SIXTH_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or SUFFIX_FOURTH_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or SUFFIX_FIFTH_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or SUFFIX_SIXTH_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or SUFFIX_SEVENTH_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or SUFFIX_EIGHTH_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or SUFFIX_NINTH_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)) or SUFFIX_TENTH_BATCH_RULES.get(affix_id, {}).get((source_pos, target_pos)))
    if rule:
        status, confidence, rationale = rule
    else:
        prefix_rationale = PREFIX_RULES.get(affix_id, {}).get((source_pos, target_pos))
        if prefix_rationale:
            status = "needs_sense_review" if affix_id == "prefix:in" else "likely_valid_derivational_formation"
            confidence = "medium"
            rationale = prefix_rationale + " The POS transition is compatible with the reviewed prefix sense, but the exact target meaning and immediate derivational relation remain for human review."
            rule = (status, confidence, rationale)
        else:
            rule = None
    if not rule:
        return {
            "preliminary_assessment": "pending",
            "assessment_confidence": "none",
            "assessment_rationale": "No conservative POS/function rule is defined for this edge. Leave it pending rather than infer validity from spelling.",
            "assessment_sources": edge.get("affix_classification_sources", []),
            "automated_triage_rule": None,
        }
    status, confidence, rationale = rule
    return {
        "preliminary_assessment": status,
        "assessment_confidence": confidence,
        "assessment_rationale": rationale,
        "assessment_sources": edge.get("affix_classification_sources", []),
        "automated_triage_rule": "%s:%s>%s" % (affix_id, source_pos, target_pos),
    }


def build_ledger(queue, manual_ledger):
    queue_edges = {edge["edge_id"]: edge for edge in queue.get("edges", [])}
    if len(queue_edges) != len(queue.get("edges", [])):
        raise ValueError("Duplicate edge IDs in classified-affix queue")
    manual_entries = manual_ledger.get("entries", [])
    manual = {entry["edge_id"]: entry for entry in manual_entries}
    if len(manual) != len(manual_entries):
        raise ValueError("Duplicate edge IDs in manual ledger")
    stale = sorted(set(manual) - set(queue_edges))
    if stale:
        raise ValueError("Manual ledger contains stale edge IDs: %s" % stale[:5])

    entries = []
    for edge_id, edge in queue_edges.items():
        assessment = make_assessment(edge)
        entry = {
            "edge_id": edge_id,
            "affix_id": edge.get("affix_id"),
            "source": edge.get("source", {}).get("lemma"),
            "target": edge.get("target", {}).get("lemma"),
            "source_rows": edge.get("source_rows", []),
            **assessment,
            "human_review_status": "pending",
            "human_decision": "pending",
            "human_reviewer": None,
            "human_review_date": None,
            "human_notes": "",
            "edge_approved": False,
            "production_approved": False,
        }
        # Explicit human ledger data takes precedence over generated triage.
        if edge_id in manual:
            entry.update(manual[edge_id])
        entries.append(entry)
    return {
        "schema_version": 1,
        "generated_by": "scripts/preassess_classified_affix_edges.py",
        "policy": {
            "automated_triage_is_not_human_review": True,
            "missing_manual_entries_default_to_pending_human_review": True,
            "production_approved": False,
        },
        "entries": entries,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--queue", required=True, type=Path)
    parser.add_argument("--manual-ledger", required=True, type=Path)
    parser.add_argument("--out-ledger", required=True, type=Path)
    args = parser.parse_args()
    queue = json.loads(args.queue.read_text(encoding="utf-8"))
    manual = json.loads(args.manual_ledger.read_text(encoding="utf-8"))
    ledger = build_ledger(queue, manual)
    args.out_ledger.parent.mkdir(parents=True, exist_ok=True)
    args.out_ledger.write_text(json.dumps(ledger, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    counts = Counter(item["preliminary_assessment"] for item in ledger["entries"])
    print(json.dumps({"edge_records": len(ledger["entries"]), "preliminary_assessments": dict(sorted(counts.items()))}, sort_keys=True))


if __name__ == "__main__":
    main()
