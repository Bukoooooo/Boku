"""Pure aggregate comparison helpers for Linguabase family tiers."""
from __future__ import annotations


def compare_pair_sets(core_pairs: set[str], full_pairs: set[str]) -> dict[str, int | float]:
    """Compare exact directed-pair hashes without exposing the hashes themselves."""
    shared = core_pairs & full_pairs
    union = core_pairs | full_pairs
    return {
        "core_unique_pairs": len(core_pairs),
        "full_unique_pairs": len(full_pairs),
        "shared_unique_pairs": len(shared),
        "core_only_unique_pairs": len(core_pairs - full_pairs),
        "full_only_unique_pairs": len(full_pairs - core_pairs),
        "union_unique_pairs": len(union),
        "jaccard_similarity": (len(shared) / len(union)) if union else 1.0,
        "core_containment_in_full": (len(shared) / len(core_pairs)) if core_pairs else 1.0,
        "full_containment_in_core": (len(shared) / len(full_pairs)) if full_pairs else 1.0,
    }
