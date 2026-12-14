"""Pure aggregate helpers for comparing lexical and morphological relations."""
from __future__ import annotations

from itertools import combinations


def compare_relation_sets(left: set[tuple[str, str]], right: set[tuple[str, str]]) -> dict:
    """Compare directed relations and their undirected counterparts without exposing rows."""
    left = {(a, b) for a, b in left if a and b}
    right = {(a, b) for a, b in right if a and b}
    left_undirected = {tuple(sorted((a, b))) for a, b in left}
    right_undirected = {tuple(sorted((a, b))) for a, b in right}
    shared_undirected = left_undirected & right_undirected
    same_direction = left & right
    reversed_only = {
        (a, b) for a, b in left
        if (b, a) in right and (a, b) not in right
    }
    return {
        "left_unique_directed_pairs": len(left),
        "right_unique_directed_pairs": len(right),
        "shared_directed_pairs": len(same_direction),
        "left_only_directed_pairs": len(left - right),
        "right_only_directed_pairs": len(right - left),
        "shared_undirected_pairs": len(shared_undirected),
        "left_to_right_reversed_only_pairs": len(reversed_only),
        "interpretation": (
            "Directed counts preserve base-to-derived orientation. Undirected overlap "
            "only indicates that the same two forms are linked, not that relation labels, "
            "senses, or direction are semantically equivalent."
        ),
    }


def pairwise_set_overlaps(named_sets: dict[str, set[str]]) -> list[dict]:
    """Return aggregate pairwise intersections for named sets."""
    rows = []
    for left_name, right_name in combinations(sorted(named_sets), 2):
        left, right = named_sets[left_name], named_sets[right_name]
        intersection = len(left & right)
        union = len(left | right)
        rows.append({
            "set_a": left_name,
            "set_b": right_name,
            "intersection": intersection,
            "jaccard_pct": round(100 * intersection / union, 2) if union else 0,
        })
    return sorted(rows, key=lambda row: (-row["intersection"], row["set_a"], row["set_b"]))
