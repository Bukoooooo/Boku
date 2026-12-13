"""Conservative policy for repeated Linguabase definition word keys.

The helper classifies exact payload repetition without deciding whether distinct
definitions represent senses, paraphrases, or conflicting text.
"""
from __future__ import annotations
import hashlib

def classify_definition_group(definitions):
    """Return hash-only classification for one normalized word-key group."""
    definitions=list(definitions)
    hashes=sorted({hashlib.sha256(str(value).encode("utf-8")).hexdigest()
                   for value in definitions if value is not None and str(value).strip()})
    row_count=sum(1 for value in definitions if value is not None and str(value).strip())
    if row_count <= 1:
        classification="unique"
    elif len(hashes)==1:
        classification="exact_repeated_payload"
    else:
        classification="multiple_distinct_payloads"
    return {
        "classification":classification,
        "row_count":row_count,
        "distinct_payload_count":len(hashes),
        "payload_hashes":hashes,
    }
