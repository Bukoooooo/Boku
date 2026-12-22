#!/usr/bin/env python3
"""Validate the learner-facing typed relationship projection.

This validator is deliberately fail-closed. It accepts only rows with recorded
editorial acceptance and distribution-specific rights clearance. It does not
make decisions, infer morphology, or authorize production release.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


def validate_index(index: dict, schema: dict) -> list[dict]:
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = []
    for error in validator.iter_errors(index):
        errors.append({
            "path": list(error.absolute_path),
            "message": error.message,
            "validator": error.validator,
        })

    rows = index.get("relationships", []) if isinstance(index, dict) else []
    seen_ids = set()
    seen_edges = set()
    for number, row in enumerate(rows):
        if not isinstance(row, dict):
            continue
        rid = row.get("relationship_id")
        if rid in seen_ids:
            errors.append({"path": ["relationships", number, "relationship_id"],
                           "message": "duplicate relationship_id"})
        seen_ids.add(rid)
        subject = row.get("subject", {})
        obj = row.get("object", {})
        relation = row.get("relation", {})
        if not all(isinstance(value, dict) for value in (subject, obj, relation)):
            continue
        subject_form = str(subject.get("form", "")).casefold()
        object_form = str(obj.get("form", "")).casefold()
        identity = (
            row.get("kind"),
            subject_form,
            tuple(sorted(subject.get("part_of_speech", []))) if isinstance(subject.get("part_of_speech", []), list) else (),
            subject.get("sense_id"),
            object_form,
            tuple(sorted(obj.get("part_of_speech", []))) if isinstance(obj.get("part_of_speech", []), list) else (),
            obj.get("sense_id"),
            relation.get("label"),
            relation.get("direction"),
        )
        if identity in seen_edges:
            errors.append({"path": ["relationships", number],
                           "message": "duplicate typed relationship identity"})
        seen_edges.add(identity)
        if subject_form and subject_form == object_form and row.get("kind") != "semantic_relation":
            errors.append({"path": ["relationships", number],
                           "message": "non-semantic relationship cannot connect a word to itself"})

        provenance = row.get("provenance", [])
        rights = row.get("rights_review", {})
        decisions = rights.get("decisions", []) if isinstance(rights, dict) else []
        decision_scopes = {
            (item.get("dataset_id"), item.get("dataset_version"),
             item.get("source_snapshot_sha256"), item.get("source_partition"),
             item.get("transformation_id"))
            for item in decisions if isinstance(item, dict)
        }
        for source_number, source in enumerate(provenance):
            if not isinstance(source, dict):
                continue
            scope = (
                source.get("dataset_id"), source.get("dataset_version"),
                source.get("source_snapshot_sha256"), source.get("source_partition"),
                source.get("transformation_id")
            )
            if scope not in decision_scopes:
                errors.append({
                    "path": ["relationships", number, "provenance", source_number],
                    "message": "no exact-scope rights decision matches this contributing source"
                })
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--index", required=True, type=Path)
    parser.add_argument("--schema", default="schemas/word-relationship-index.schema.json", type=Path)
    args = parser.parse_args()
    index = json.loads(args.index.read_text(encoding="utf-8"))
    schema = json.loads(args.schema.read_text(encoding="utf-8"))
    errors = validate_index(index, schema)
    print(json.dumps({
        "valid": not errors,
        "relationship_count": len(index.get("relationships", [])),
        "production_authorized": index.get("production_authorized") is True,
        "errors": errors[:100],
    }, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
