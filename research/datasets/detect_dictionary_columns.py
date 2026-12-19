"""Experimental page-column detection from PDF word-box geometry.

This module deliberately does not extract dictionary entries. It proposes horizontal
column bands from repeated vertical whitespace gutters and returns diagnostics for
human review. It is independent of PyMuPDF so synthetic layouts can be tested.
"""
from __future__ import annotations


def detect_column_bands(words, page_width, *, bin_width=2.0, min_gutter=14.0,
                        min_band_width=55.0, edge_margin=12.0):
    """Return left-to-right content bands separated by persistent empty x-gutters.

    words: iterable of mappings with x0/x1 coordinates, or 2-item (x0, x1) pairs.
    Empty gaps are measured across the whole page. Very narrow gaps caused by
    ordinary inter-word spacing are ignored; margins are excluded.
    """
    if page_width <= 0 or bin_width <= 0:
        raise ValueError("page_width and bin_width must be positive")
    words = list(words)\n    bins = max(1, int(page_width / bin_width) + 1)
    occupied = [False] * bins
    for word in words:
        if isinstance(word, dict):
            x0, x1 = float(word["x0"]), float(word["x1"])
        else:
            x0, x1 = map(float, word[:2])
        lo = max(0, min(bins - 1, int(max(0.0, x0) / bin_width)))
        hi = max(lo, min(bins - 1, int(min(page_width, x1) / bin_width)))
        for index in range(lo, hi + 1):
            occupied[index] = True

    # Candidate content begins after the left margin and ends before right margin.
    left_edge = max(0, int(edge_margin / bin_width))
    right_edge = min(bins, int((page_width - edge_margin) / bin_width))
    runs = []
    i = left_edge
    while i < right_edge:
        if occupied[i]:
            i += 1
            continue
        start = i
        while i < right_edge and not occupied[i]:
            i += 1
        if (i - start) * bin_width >= min_gutter:
            runs.append((start * bin_width, min(page_width, i * bin_width)))

    bands = []
    cursor = edge_margin
    for gap_start, gap_end in runs:
        if gap_start - cursor >= min_band_width:
            bands.append((round(cursor, 2), round(gap_start, 2)))
        cursor = max(cursor, gap_end)
    if page_width - edge_margin - cursor >= min_band_width:
        bands.append((round(cursor, 2), round(page_width - edge_margin, 2)))

    # Remove bands that contain no word centers, including accidental margin bands.
    centers = []
    for word in words:
        if isinstance(word, dict):
            centers.append((float(word["x0"]) + float(word["x1"])) / 2)
        else:
            centers.append((float(word[0]) + float(word[1])) / 2)
    bands = [band for band in bands if any(band[0] <= x <= band[1] for x in centers)]
    return bands
