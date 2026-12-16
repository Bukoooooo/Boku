"""Strict JSON loading for OEWN source archives and private snapshots.

Python's default JSON decoder silently keeps the last occurrence of a duplicate
object key. That is unsafe for lexical records and relation payloads because it
can conceal conflicting source data.
"""

import json
from typing import Any


def reject_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON object key: {key}")
        result[key] = value
    return result


def strict_json_loads(value: str) -> Any:
    return json.loads(value, object_pairs_hook=reject_duplicate_keys)
