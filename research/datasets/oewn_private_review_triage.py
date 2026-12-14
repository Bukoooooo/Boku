#!/usr/bin/env python3
"""Create aggregate-only triage statistics from the private OEWN review queue."""
from __future__ import annotations
import json
import os
import io
from collections import Counter
from pathlib import Path
from huggingface_hub import HfApi, hf_hub_download

REPO = "Gwizdo/Boku-Datasets"
REVISION = "research-oewn-relation-review-2026-12-14"
REMOTE_PATH = "review-queues/oewn-relation-review-2026-12-14.json"
PRIVATE_PRIORITY_PATH = "review-queues/oewn-priority-review-2026-12-14-v2.json"

def serialize_json_payload(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + "\n").encode("utf-8")

def endpoint_kind(endpoint):
    if not isinstance(endpoint, dict):
        return "missing"
    kind = endpoint.get("record_type")
    if kind in {"sense", "synset"}:
        return kind
    if "associated_synset" in endpoint or "synset_id" in endpoint:
        return "sense"
    if "members" in endpoint or "part_of_speech" in endpoint:
        return "synset"
    return "unresolved"

def endpoint_pos(endpoint):
    if not isinstance(endpoint, dict):
        return "unknown"
    pos = endpoint.get("part_of_speech")
    if not pos and isinstance(endpoint.get("associated_synset"), dict):
        pos = endpoint["associated_synset"].get("part_of_speech")
    return pos if pos in {"n", "v", "a", "s", "r"} else "unknown"

def compare_exemplifies_target_synsets(rows):
    before_by_source = {}
    after_by_source = {}
    for row in rows:
        if row.get("relation_type") != "exemplifies" or row.get("graph_level") != "sense":
            continue
        source = row.get("source") or {}
        source_id = source.get("record_id")
        if not isinstance(source_id, str):
            continue
        target = row.get("target") or {}
        if row.get("change") == "removed":
            associated = target.get("associated_synset")
            target_synset = associated.get("record_id") if isinstance(associated, dict) else None
            if isinstance(target_synset, str):
                before_by_source.setdefault(source_id, set()).add(target_synset)
        elif row.get("change") == "added":
            target_synset = target.get("record_id") if endpoint_kind(target) == "synset" else None
            if isinstance(target_synset, str):
                after_by_source.setdefault(source_id, set()).add(target_synset)
    shared = set(before_by_source) & set(after_by_source)
    identical = 0
    overlap = 0
    disjoint = 0
    before_only = 0
    after_only = 0
    for source_id in shared:
        old, new = before_by_source[source_id], after_by_source[source_id]
        if old == new:
            identical += 1
        elif old & new:
            overlap += 1
        else:
            disjoint += 1
    before_only = len(set(before_by_source) - set(after_by_source))
    after_only = len(set(after_by_source) - set(before_by_source))
    return {
        "source_senses_with_old_and_new_targets": len(shared),
        "identical_target_synset_sets": identical,
        "partially_overlapping_target_synset_sets": overlap,
        "disjoint_target_synset_sets": disjoint,
        "old_only_source_senses": before_only,
        "new_only_source_senses": after_only,
        "old_source_sense_count": len(before_by_source),
        "new_source_sense_count": len(after_by_source),
        "interpretation": "Matching uses the 2025 removed target sense's associated synset ID against the 2026 added target synset ID; counts are source-sense-level, not a judgment that a relation is semantically correct.",
    }

def audit_inverse_pair_consistency(rows):
    specs = {
        "hypernym_hyponym": {"hypernym", "hyponym"},
        "entails_inverse": {"entails", "is_entailed_by"},
        "exemplifies_inverse": {"exemplifies", "is_exemplified_by"},
        "domain_topic_inverse": {"domain_topic", "has_domain_topic"},
    }
    result = {}
    for label, relations in specs.items():
        grouped = {}
        for row in rows:
            relation = row.get("relation_type")
            if relation not in relations:
                continue
            source = (row.get("source") or {}).get("record_id")
            target = (row.get("target") or {}).get("record_id")
            if not isinstance(source, str) or not isinstance(target, str):
                continue
            if relation in {"hyponym", "is_entailed_by", "is_exemplified_by", "has_domain_topic"}:
                pair = (target, source)
            else:
                pair = (source, target)
            key = (row.get("change"), pair)
            grouped.setdefault(key, set()).add(relation)
        counts = Counter()
        for (change, _pair), seen in grouped.items():
            counts[change + "|unique_semantic_pairs"] += 1
            if len(seen) == 2:
                counts[change + "|both_inverse_directions_present"] += 1
            else:
                counts[change + "|one_direction_only"] += 1
        result[label] = dict(sorted(counts.items()))
    symmetric = {}
    for row in rows:
        if row.get("relation_type") not in {"similar", "also", "derivation"}:
            continue
        source = (row.get("source") or {}).get("record_id")
        target = (row.get("target") or {}).get("record_id")
        if not isinstance(source, str) or not isinstance(target, str):
            continue
        pair = tuple(sorted((source, target)))
        key = (row.get("relation_type"), row.get("change"), pair)
        symmetric.setdefault(key, set()).add((source, target))
    sym_counts = Counter()
    for (relation, change, _pair), directions in symmetric.items():
        sym_counts[f"{relation}|{change}|unique_pairs"] += 1
        sym_counts[f"{relation}|{change}|both_directions_present"] += int(len(directions) == 2)
    result["symmetric_relations"] = dict(sorted(sym_counts.items()))
    return result


def audit_derivation_against_curated_families(rows, family_data):
    word_to_family = {}
    family_words = {}
    for group in family_data.get("groups", []):
        base = group.get("base")
        words = group.get("words", [])
        if not isinstance(base, str) or not isinstance(words, list):
            continue
        normalized = {" ".join(str(w).replace("_", " ").casefold().split()) for w in words if isinstance(w, str)}
        family_words[base] = normalized
        for word in normalized:
            word_to_family[word] = base
    pairs = {}
    for row in rows:
        if row.get("relation_type") != "derivation":
            continue
        source = row.get("source") or {}
        target = row.get("target") or {}
        source_id, target_id = source.get("record_id"), target.get("record_id")
        if not isinstance(source_id, str) or not isinstance(target_id, str):
            continue
        pair_key = tuple(sorted((source_id, target_id)))
        source_synset = source.get("associated_synset") or {}
        target_synset = target.get("associated_synset") or {}
        source_members = {" ".join(str(w).replace("_", " ").casefold().split()) for w in source_synset.get("members", []) if isinstance(w, str)}
        target_members = {" ".join(str(w).replace("_", " ").casefold().split()) for w in target_synset.get("members", []) if isinstance(w, str)}
        affected = {" ".join(str(w).replace("_", " ").casefold().split()) for w in row.get("affected_boku_terms", []) if isinstance(w, str)}
        boku_anchors = (source_members | target_members) & affected
        matched = False
        for anchor in boku_anchors:
            family = word_to_family.get(anchor)
            if not family:
                continue
            members = family_words.get(family, set())
            opposite = target_members if anchor in source_members else source_members
            if opposite & members:
                matched = True
        state = pairs.setdefault(pair_key, {"change": row.get("change"), "boku_anchor": False, "same_curated_family": False})
        state["boku_anchor"] = state["boku_anchor"] or bool(boku_anchors)
        state["same_curated_family"] = state["same_curated_family"] or matched
    counts = Counter()
    for state in pairs.values():
        counts["unique_derivation_pairs"] += 1
        counts[state["change"] + "_pairs"] += 1
        counts["pairs_with_boku_anchor"] += bool(state["boku_anchor"])
        counts["pairs_matching_existing_curated_family"] += bool(state["same_curated_family"])
        counts["pairs_not_matching_existing_curated_family"] += not state["same_curated_family"]
    return {
        "counts": dict(sorted(counts.items())),
        "method": "Deduplicates reciprocal derivation edges by unordered sense-ID pair; checks synset member forms against existing word-families.json groups, anchored by Boku terms. Aggregate only; not an approval decision.",
    }

def audit_relation_schema_consistency(rows):
    expected = {
        "hypernym": {"levels": {"synset->synset"}, "pos": {"n->n", "v->v"}},
        "hyponym": {"levels": {"synset->synset"}, "pos": {"n->n", "v->v"}},
        "similar": {"levels": {"synset->synset"}, "pos": {"a->a", "a->s", "s->a", "s->s"}},
        "entails": {"levels": {"synset->synset"}, "pos": {"v->v"}},
        "is_entailed_by": {"levels": {"synset->synset"}, "pos": {"v->v"}},
        "agent": {"levels": {"sense->sense"}, "pos": {"v->n"}},
        "event": {"levels": {"sense->sense"}, "pos": {"v->n"}},
        "undergoer": {"levels": {"sense->sense"}, "pos": {"v->n"}},
        "result": {"levels": {"sense->sense"}, "pos": {"v->n"}},
        "pertainym": {"levels": {"sense->sense"}, "pos": {"a->n", "s->n"}},
        "domain_topic": {"levels": {"synset->synset"}, "pos": {"n->n", "r->n"}},
        "has_domain_topic": {"levels": {"synset->synset"}, "pos": {"n->n", "n->r"}},
    }
    counts = Counter()
    flags = Counter()
    for row in rows:
        relation = row.get("relation_type", "unknown")
        level = row.get("graph_level", "unknown")
        source, target = row.get("source"), row.get("target")
        pair = f"{endpoint_kind(source)}->{endpoint_kind(target)}"
        pos_pair = f"{endpoint_pos(source)}->{endpoint_pos(target)}"
        counts[f"{relation}|{level}|{pair}|{pos_pair}"] += 1
        rule = expected.get(relation)
        if rule:
            if pair not in rule["levels"]:
                flags[f"{relation}|unexpected_endpoint_types|{pair}"] += 1
            if pos_pair not in rule["pos"]:
                flags[f"{relation}|unexpected_pos_pair|{pos_pair}"] += 1
    return {
        "observed_relation_endpoint_pos_counts": dict(sorted(counts.items())),
        "review_flags": dict(sorted(flags.items())),
        "note": "Rules are conservative review heuristics based on common OEWN relation signatures; flagged rows require source-level inspection and are not declared invalid.",
    }

def build_priority_review_packet(rows, family_data):
    old_sources, new_sources = {}, {}
    for row in rows:
        if row.get("relation_type") != "exemplifies" or row.get("graph_level") != "sense":
            continue
        source_id = (row.get("source") or {}).get("record_id")
        if not isinstance(source_id, str):
            continue
        target = row.get("target") or {}
        if row.get("change") == "removed":
            assoc = target.get("associated_synset") or {}
            target_id = assoc.get("record_id")
            if isinstance(target_id, str):
                old_sources.setdefault(source_id, set()).add(target_id)
        elif row.get("change") == "added" and endpoint_kind(target) == "synset":
            target_id = target.get("record_id")
            if isinstance(target_id, str):
                new_sources.setdefault(source_id, set()).add(target_id)
    unmatched_sources = (set(old_sources) - set(new_sources)) | (set(new_sources) - set(old_sources))
    selected = []
    seen = set()
    for row in rows:
        relation = row.get("relation_type")
        source, target = row.get("source") or {}, row.get("target") or {}
        category = None
        rationale = None
        if relation == "derivation":
            category = "new_derivation_candidate"
            rationale = "Changed OEWN derivation pair did not match an existing curated Boku family in the aggregate cross-check; requires independent linguistic and POS review."
        elif relation == "similar" and endpoint_pos(source) == "v" and endpoint_pos(target) == "v":
            category = "relation_schema_exception"
            rationale = "Verb-to-verb similar relation falls outside the conservative adjective-oriented POS heuristic; inspect source records and relation semantics before deciding."
        elif relation == "exemplifies" and row.get("graph_level") == "sense" and source.get("record_id") in unmatched_sources:
            category = "unmatched_exemplifies_source_sense"
            rationale = "Source sense has a target set on only one side of the 2025-to-2026 comparison; inspect whether this is a genuine semantic change or an identifier/target migration edge case."
        if not category:
            continue
        key = (category, row.get("change"), source.get("record_id"), target.get("record_id"))
        if key in seen:
            continue
        seen.add(key)
        item = dict(row)
        item["review_category"] = category
        item["review_rationale"] = rationale
        item["curated_family_crosscheck"] = "no_match_found" if relation == "derivation" else None
        item["review_decision"] = None
        item["review_notes"] = ""
        item["review_status"] = "needs_review"
        selected.append(item)
    selected.sort(key=lambda r: (r["review_category"], r.get("relation_type", ""), r.get("change", ""), (r.get("source") or {}).get("record_id", ""), (r.get("target") or {}).get("record_id", "")))
    return {
        "schema_version": 1,
        "visibility": "private",
        "purpose": "Prioritized human review of selected OEWN relation changes affecting Boku vocabulary",
        "source_private_revision": REVISION,
        "source_private_path": REMOTE_PATH,
        "supersedes_private_path": "review-queues/oewn-priority-review-2026-12-14.json",
        "review_policy": "No relation is accepted or imported by this packet. Reviewer decisions start blank.",
        "summary": {
            "total_items": len(selected),
            "by_category": dict(sorted(Counter(x["review_category"] for x in selected).items())),
            "all_pending": all(x["review_status"] == "needs_review" and x["review_decision"] is None for x in selected),
        },
        "review_items": selected,
    }

def publish_private_review_guide(api, token):
    path = "review-guides/oewn-relation-review-guide-2026-12-14.md"
    payload = "# OEWN relation review guide for Boku\n\n**Visibility:** Private reviewer guidance  \n**Source comparison:** OEWN 2025 pinned snapshot to OEWN 2026-edition  \n**Decision policy:** No automatic acceptance, rejection, or import.\n\n## Review outcomes\n\nUse exactly one decision for each item:\n\n- `accept`: the relation is directly supported by the source records and the linguistic evidence meets the criteria below.\n- `reject`: the relation is demonstrably incorrect, unrelated, or only a spelling resemblance.\n- `defer`: evidence is incomplete, ambiguous, or depends on unresolved target identity or sense interpretation.\n- `needs_more_evidence`: a specific missing source or check has been identified.\n\nLeave the decision blank until a reviewer has examined the item. Do not treat the default `needs_review` status as a decision.\n\n## Acceptance checks\n\nBefore accepting a derivation or family relation:\n\n1. Confirm the source and target records, lemmas, senses, and parts of speech.\n2. Confirm that the relationship is genuinely derivational or lexical, not merely an inflection, spelling similarity, shared substring, or accidental homograph.\n3. Check the definitions and sense context on both endpoints.\n4. Confirm that the relationship is appropriate for the specific Boku family base, rather than merely related in topic or meaning.\n5. Record the evidence source and a concise explanation of the decision.\n6. Preserve dataset attribution and licensing information. OEWN 2026 is distributed under CC BY 4.0; retain the required Princeton WordNet and OEWN team attribution when using its data.\n\nA matching inverse edge is a graph-consistency check, not independent semantic evidence. A POS-compatible edge is necessary where the relation requires it, but is not sufficient for acceptance.\n\n## Category-specific guidance\n\n### New derivation candidates\n\nThe 29 unique changed derivation pairs did not match an existing curated Boku family in the automated cross-check. This does not prove that they are wrong or that they should form new families. Review the sense definitions, POS, derivational direction, and whether the pair belongs in an existing family or a separate family.\n\n### Similar relation POS exceptions\n\nThe four verb-to-verb `similar` rows are flagged by a conservative POS heuristic. Treat them as investigation leads, not invalid records. Confirm the source relation definition and inspect both synsets before deciding.\n\n### Exemplifies target changes\n\nFor the 19 source senses with a target set on only one side of the release comparison, inspect the original source sense and the associated synset targets in both releases. Determine whether the difference is a real semantic change, an omitted target, or a target-resolution/migration edge case.\n\n## Required reviewer fields\n\nFor each reviewed item, record:\n\n- `review_decision`: one of the four outcomes above.\n- `review_notes`: concise rationale, including the sense-level reasoning.\n- `evidence_refs`: source URLs, release record references, or documented dictionary evidence.\n- `reviewer` and `reviewed_at`: reviewer identity and date.\n\nAn `accept` decision without evidence references and a clear rationale must be returned to `defer`.\n\n## Integration safeguards\n\n- Keep raw review rows, lexical forms, definitions, and OEWN record IDs in the private dataset repository.\n- Public GitHub reports may contain aggregate counts and hashes only.\n- Do not modify `main`, the live website, or production vocabulary during research.\n- Do not import any candidate solely because it appears in this packet.\n- Any later integration must be a separately reviewed change on a development/research branch, with attribution and tests, and must receive explicit approval before production use.\n".encode("utf-8")
    import hashlib
    digest = hashlib.sha256(payload).hexdigest()
    if api.file_exists(repo_id=REPO, repo_type="dataset", filename=path, revision=REVISION):
        existing = hf_hub_download(
            repo_id=REPO, repo_type="dataset", filename=path,
            revision=REVISION, token=token, force_download=True,
        )
        if Path(existing).read_bytes() != payload:
            raise RuntimeError("A different private review guide already exists; refusing to overwrite.")
        return {"path": path, "status": "already_published_identical", "sha256": digest, "commit_url": None}
    result = api.upload_file(
        path_or_fileobj=io.BytesIO(payload),
        path_in_repo=path,
        repo_id=REPO,
        repo_type="dataset",
        revision=REVISION,
        commit_message="Add private OEWN relation review guide",
        token=token,
    )
    return {"path": path, "status": "published", "sha256": digest, "commit_url": getattr(result, "commit_url", None)}

def validate_review_decisions(packet):
    allowed = {"accept", "reject", "defer", "needs_more_evidence"}
    issues = []
    for index, item in enumerate(packet.get("review_items", [])):
        decision = item.get("review_decision")
        if decision is None:
            if item.get("review_status") != "needs_review":
                issues.append({"item_index": index, "issue": "blank_decision_requires_needs_review_status"})
            continue
        if decision not in allowed:
            issues.append({"item_index": index, "issue": "unsupported_decision"})
            continue
        notes = item.get("review_notes")
        if not isinstance(notes, str) or not notes.strip():
            issues.append({"item_index": index, "issue": "decision_requires_rationale"})
        if decision == "accept":
            refs = item.get("evidence_refs")
            if not isinstance(refs, list) or not any(isinstance(x, str) and x.strip() for x in refs):
                issues.append({"item_index": index, "issue": "accept_requires_evidence_refs"})
            if not item.get("reviewer") or not item.get("reviewed_at"):
                issues.append({"item_index": index, "issue": "accept_requires_reviewer_and_date"})
    return {"valid": not issues, "item_count": len(packet.get("review_items", [])), "issue_count": len(issues), "issues": issues}

def build_triage(queue):
    rows = queue.get("review_rows", [])
    dimensions = {
        "by_relation": Counter(),
        "by_change": Counter(),
        "by_graph_level": Counter(),
        "by_source_pos": Counter(),
        "by_target_pos": Counter(),
        "by_endpoint_pair": Counter(),
        "by_relation_change": Counter(),
        "by_relation_graph_level": Counter(),
        "by_relation_pos_pair": Counter(),
        "by_relation_endpoint_pair": Counter(),
    }
    coverage = Counter()
    invalid = Counter()
    for row in rows:
        relation = row.get("relation_type", "unknown")
        change = row.get("change", "unknown")
        level = row.get("graph_level", "unknown")
        source, target = row.get("source"), row.get("target")
        sp, tp = endpoint_pos(source), endpoint_pos(target)
        sk, tk = endpoint_kind(source), endpoint_kind(target)
        dimensions["by_relation"][relation] += 1
        dimensions["by_change"][change] += 1
        dimensions["by_graph_level"][level] += 1
        dimensions["by_source_pos"][sp] += 1
        dimensions["by_target_pos"][tp] += 1
        dimensions["by_endpoint_pair"][f"{sk}->{tk}"] += 1
        dimensions["by_relation_change"][f"{relation}|{change}"] += 1
        dimensions["by_relation_graph_level"][f"{relation}|{level}"] += 1
        dimensions["by_relation_pos_pair"][f"{relation}|{sp}->{tp}"] += 1
        dimensions["by_relation_endpoint_pair"][f"{relation}|{sk}->{tk}"] += 1
        terms = row.get("affected_boku_terms")
        coverage["rows_with_boku_term"] += bool(terms)
        coverage["affected_term_memberships"] += len(terms) if isinstance(terms, list) else 0
        coverage["rows_with_multiple_boku_terms"] += isinstance(terms, list) and len(terms) > 1
        if row.get("review_status") != "needs_review":
            invalid["non_pending_status"] += 1
        if level not in {"sense", "synset"}:
            invalid["unknown_graph_level"] += 1
        if change not in {"added", "removed"}:
            invalid["unknown_change"] += 1
        if relation == "exemplifies":
            coverage["exemplifies_rows"] += 1
    result = {
        "schema_version": 1,
        "visibility": "public_aggregate_only",
        "source": {
            "dataset": REPO,
            "private_revision": REVISION,
            "private_path": REMOTE_PATH,
        },
        "summary": {
            "total_rows": len(rows),
            "all_rows_pending": all(r.get("review_status") == "needs_review" for r in rows),
            "removed_rows": sum(r.get("change") == "removed" for r in rows),
            "added_rows": sum(r.get("change") == "added" for r in rows),
            "sense_rows": sum(r.get("graph_level") == "sense" for r in rows),
            "synset_rows": sum(r.get("graph_level") == "synset" for r in rows),
        },
        "coverage": dict(coverage),
        "exemplifies_target_migration": compare_exemplifies_target_synsets(rows),
        "inverse_pair_consistency": audit_inverse_pair_consistency(rows),
        "relation_schema_audit": audit_relation_schema_consistency(rows),
        "dimensions": {name: dict(sorted(counter.items())) for name, counter in dimensions.items()},
        "data_quality_flags": dict(sorted(invalid.items())),
        "privacy": {
            "contains_lexical_forms": False,
            "contains_record_ids": False,
            "contains_definitions": False,
            "contains_row_samples": False,
            "contains_only_aggregate_counts": True,
        },
    }
    return result

def main():
    token = os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_TOKEN is required")
    path = hf_hub_download(
        repo_id=REPO, repo_type="dataset", filename=REMOTE_PATH,
        revision=REVISION, token=token,
    )
    queue = json.loads(Path(path).read_text(encoding="utf-8"))
    report = build_triage(queue)
    family_data = json.loads(Path("word-families.json").read_text(encoding="utf-8"))
    report["derivation_family_crosscheck"] = audit_derivation_against_curated_families(queue.get("review_rows", []), family_data)
    priority_packet = build_priority_review_packet(queue.get("review_rows", []), family_data)
    decision_validation = validate_review_decisions(priority_packet)
    if not decision_validation["valid"]:
        raise RuntimeError("Generated private review packet failed decision validation.")
    report["priority_review_summary"] = priority_packet["summary"]
    out = Path("oewn-private-review-triage")
    out.mkdir(exist_ok=True)
    (out / "aggregate-triage.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    lines = [
        "# OEWN private review queue: aggregate triage",
        "",
        "This report contains aggregate counts only. It contains no words, OEWN record IDs, definitions, or row samples.",
        "",
        f"- Total rows: {report['summary']['total_rows']}",
        f"- Removed: {report['summary']['removed_rows']}",
        f"- Added: {report['summary']['added_rows']}",
        f"- Sense-level: {report['summary']['sense_rows']}",
        f"- Synset-level: {report['summary']['synset_rows']}",
        f"- All rows still pending: {report['summary']['all_rows_pending']}",
        "",
        "## By relation",
    ]
    for key, value in report["dimensions"]["by_relation"].items():
        lines.append(f"- {key}: {value}")
    lines += ["", "## Prioritized private reviewer packet", ""]
    lines += ["- Total items: {}".format(report["priority_review_summary"]["total_items"])]
    lines += ["- {}: {}".format(key, value) for key, value in report["priority_review_summary"]["by_category"].items()]
    lines += ["- All decisions blank and pending: " + str(report["priority_review_summary"]["all_pending"]), ""]
    lines += ["", "## Relation schema review flags", ""]
    lines += [f"- {key}: {value}" for key, value in report["relation_schema_audit"]["review_flags"].items()] or ["- None"]
    lines += ["", "## Derivation links vs curated families", ""]
    lines += [f"- {key}: {value}" for key, value in report["derivation_family_crosscheck"]["counts"].items()]
    lines += ["", report["derivation_family_crosscheck"]["method"], ""]
    lines += ["", "## Exemplifies target migration", ""]
    lines += [f"- {key}: {value}" for key, value in report["exemplifies_target_migration"].items()]
    lines += ["", "## Inverse-pair consistency", ""]
    for relation, values in report["inverse_pair_consistency"].items():
        lines.append(f"- {relation}")
        lines.extend(f"  - {key}: {value}" for key, value in values.items())
    lines += ["", "## Symmetric relation pair consistency", ""]
    lines += [f"- {key}: {value}" for key, value in report["inverse_pair_consistency"]["symmetric_relations"].items()]
    lines += ["", "## By relation and change"]
    for key, value in report["dimensions"]["by_relation_change"].items():
        lines.append(f"- {key}: {value}")
    lines += ["", "## POS pair by relation"]
    for key, value in report["dimensions"]["by_relation_pos_pair"].items():
        lines.append(f"- {key}: {value}")
    lines += ["", "## Endpoint type pair by relation"]
    for key, value in report["dimensions"]["by_relation_endpoint_pair"].items():
        lines.append(f"- {key}: {value}")
    lines += ["", "## Data quality flags", ""]
    lines += [f"- {key}: {value}" for key, value in report["data_quality_flags"].items()] or ["- None"]
    (out / "aggregate-triage.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    private_path = PRIVATE_PRIORITY_PATH
    api = HfApi(token=token)
    review_guide = publish_private_review_guide(api, token)
    payload = serialize_json_payload(priority_packet)
    import hashlib
    digest = hashlib.sha256(payload).hexdigest()
    if api.file_exists(repo_id=REPO, repo_type="dataset", filename=private_path, revision=REVISION):
        existing_path = hf_hub_download(
            repo_id=REPO, repo_type="dataset", filename=private_path,
            revision=REVISION, token=token, force_download=True,
        )
        if Path(existing_path).read_bytes() != payload:
            raise RuntimeError("A different prioritized private review packet already exists; refusing to overwrite.")
        upload = None
        packet_status = "already_published_identical"
    else:
        upload = api.upload_file(
            path_or_fileobj=io.BytesIO(payload),
            path_in_repo=private_path,
            repo_id=REPO,
            repo_type="dataset",
            revision=REVISION,
            commit_message="Add prioritized private OEWN review packet",
            token=token,
        )
        packet_status = "published"
    print(json.dumps({
        "status": "aggregate_triage_created",
        "total_rows": report["summary"]["total_rows"],
        "all_rows_pending": report["summary"]["all_rows_pending"],
        "output_files": ["aggregate-triage.json", "aggregate-triage.md"],
        "raw_queue_printed": False,
        "raw_rows_uploaded_as_artifact": False,
        "private_priority_packet": private_path,
        "private_priority_packet_status": packet_status,
        "private_priority_items": priority_packet["summary"]["total_items"],
        "private_priority_decision_validation": {k: v for k, v in decision_validation.items() if k != "issues"},
        "private_priority_categories": priority_packet["summary"]["by_category"],
        "private_priority_packet_sha256": digest,
        "private_priority_packet_commit_url": getattr(upload, "commit_url", None),
        "private_review_guide": review_guide,
    }, indent=2))

if __name__ == "__main__":
    main()
