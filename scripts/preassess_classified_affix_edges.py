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


def make_assessment(edge):
    affix_id = edge.get("affix_id")
    source_pos = edge.get("source", {}).get("pos")
    target_pos = edge.get("target", {}).get("pos")
    rule = RULES.get(affix_id, {}).get((source_pos, target_pos))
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
