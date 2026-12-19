"""Experimental page-column detection from PDF word-box geometry.

This module proposes horizontal column bands from page-wide whitespace gutters.
It does not extract or approve dictionary entries. It accepts PyMuPDF word tuples
and simple synthetic coordinate pairs so the geometry can be tested independently.
"""
from __future__ import annotations

from collections.abc import Mapping


def _horizontal_bounds(word):
    """Normalize a mapping, PyMuPDF word tuple, or (x0, x1) pair."""
    if isinstance(word, Mapping):
        return float(word["x0"]), float(word["x1"])
    if len(word) >= 4:
        # PyMuPDF words are (x0, y0, x1, y1, text, block, line, word_no).
        return float(word[0]), float(word[2])
    if len(word) == 2:
        return float(word[0]), float(word[1])
    raise ValueError("word must be an x0/x1 mapping, 2-item pair, or PDF word tuple")


def detect_column_bands(words, page_width, *, bin_width=2.0, min_gutter=14.0,
                        min_band_width=55.0, edge_margin=12.0):
    """Return left-to-right content bands separated by persistent empty x-gutters.

    Gaps are measured across the whole page. This is an exploratory heuristic:
    spanning headings and irregular layouts may still bridge or split columns.
    """
    if page_width <= 0 or bin_width <= 0:
        raise ValueError("page_width and bin_width must be positive")
    words = list(words)
    bounds = [_horizontal_bounds(word) for word in words]
    bins = max(1, int(page_width / bin_width) + 1)
    occupied = [False] * bins
    for x0, x1 in bounds:
        lo = max(0, min(bins - 1, int(max(0.0, x0) / bin_width)))
        hi = max(lo, min(bins - 1, int(min(page_width, x1) / bin_width)))
        for index in range(lo, hi + 1):
            occupied[index] = True

    left_edge = max(0, int(edge_margin / bin_width))
    right_edge = min(bins, int((page_width - edge_margin) / bin_width))
    gaps = []
    i = left_edge
    while i < right_edge:
        if occupied[i]:
            i += 1
            continue
        start = i
        while i < right_edge and not occupied[i]:
            i += 1
        gap_start = start * bin_width
        gap_end = min(page_width, i * bin_width)
        # Page margins are not inter-column gutters.
        if (
            (i - start) * bin_width >= min_gutter
            and gap_start > edge_margin + min_gutter
            and gap_end < page_width - edge_margin - min_gutter
        ):
            gaps.append((gap_start, gap_end))

    bands = []
    cursor = edge_margin
    for gap_start, gap_end in gaps:
        if gap_start - cursor >= min_band_width:
            bands.append((round(cursor, 2), round(gap_start, 2)))
        cursor = max(cursor, gap_end)
    if page_width - edge_margin - cursor >= min_band_width:
        bands.append((round(cursor, 2), round(page_width - edge_margin, 2)))

    centers = [(x0 + x1) / 2 for x0, x1 in bounds]
    return [
        band for band in bands
        if any(band[0] <= center <= band[1] for center in centers)
    ]
