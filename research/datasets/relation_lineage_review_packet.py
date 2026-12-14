"""Build a private, human-readable packet for derivation-source differences."""
from __future__ import annotations
from datetime import datetime, timezone

def build_difference_packet(morphynet_only, unimorph_only, morphynet_analyses,
                            unimorph_analyses, morphynet_rows, morphynet_hashes,
                            unimorph_rows, unimorph_hashes, source_revision):
    items = []
    for pair in sorted(morphynet_only):
        items.append({
            "source_word": pair[0],
            "target_word": pair[1],
            "difference": "morphynet_only_directed_pair",
            "morphynet_analyses": [list(x) for x in sorted(morphynet_analyses.get(pair, set()))],
            "unimorph_analyses": [list(x) for x in sorted(unimorph_analyses.get(pair, set()))],
            "morphynet_row_locators": [f"row:{x}" for x in morphynet_rows.get(pair, [])],
            "morphynet_source_record_hashes": morphynet_hashes.get(pair, []),
            "unimorph_row_locators": [f"row:{x}" for x in unimorph_rows.get(pair, [])],
            "unimorph_source_record_hashes": unimorph_hashes.get(pair, []),
            "review_decision": None,
            "review_notes": "",
            "review_status": "needs_review",
        })
    for pair in sorted(unimorph_only):
        items.append({
            "source_word": pair[0],
            "target_word": pair[1],
            "difference": "unimorph_only_directed_pair",
            "morphynet_analyses": [list(x) for x in sorted(morphynet_analyses.get(pair, set()))],
            "unimorph_analyses": [list(x) for x in sorted(unimorph_analyses.get(pair, set()))],
            "morphynet_row_locators": [f"row:{x}" for x in morphynet_rows.get(pair, [])],
            "morphynet_source_record_hashes": morphynet_hashes.get(pair, []),
            "unimorph_row_locators": [f"row:{x}" for x in unimorph_rows.get(pair, [])],
            "unimorph_source_record_hashes": unimorph_hashes.get(pair, []),
            "review_decision": None,
            "review_notes": "",
            "review_status": "needs_review",
        })
    return {
        "schema_version": 1,
        "visibility": "private",
        "purpose": "Review exact directed-pair differences between MorphyNet and UniMorph English derivations",
        "source_revision": source_revision,
        "source_license": "CC BY-SA 3.0",
        "lineage_warning": "The sources share Wiktionary lineage and are not independent corroborating votes.",
        "summary": {
            "total_items": len(items),
            "morphynet_only": len(morphynet_only),
            "unimorph_only": len(unimorph_only),
            "all_pending": all(x["review_decision"] is None and x["review_status"] == "needs_review" for x in items),
        },
        "review_items": items,
    }
