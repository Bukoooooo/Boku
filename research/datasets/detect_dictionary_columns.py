"""Experimental dictionary-column detection using recurring local gutters.

Unlike page-wide whitespace detection, this method examines small vertical
regions independently. It proposes column bands only where the same gutter
recurs across multiple text-bearing regions. Output remains diagnostic.
"""
from __future__ import annotations

from collections.abc import Mapping


def _word_geometry(word):
    """Return x0, y0, x1, y1 for a mapping, PyMuPDF tuple, or x-pair."""
    if isinstance(word, Mapping):
        x0, x1 = float(word["x0"]), float(word["x1"])
        y0, y1 = float(word.get("y0", 0.0)), float(word.get("y1", 1.0))
        return x0, y0, x1, y1
    if len(word) >= 4:
        return float(word[0]), float(word[1]), float(word[2]), float(word[3])
    if len(word) == 2:
        return float(word[0]), 0.0, float(word[1]), 1.0
    raise ValueError("word must be an x0/x1 mapping, 2-item pair, or PDF word tuple")


def _clusters(words, split_gap):
    """Group words into horizontal text clusters for one local y-region."""
    ordered = sorted(words, key=lambda item: item[0])
    if not ordered:
        return []
    groups = [[ordered[0]]]
    for word in ordered[1:]:
        if word[0] - max(item[2] for item in groups[-1]) > split_gap:
            groups.append([word])
        else:
            groups[-1].append(word)
    return groups


def _line_boxes(words):
    """Build bounding boxes for individual PDF text lines when IDs exist."""
    grouped = {}
    for word in words:
        if isinstance(word, Mapping):
            if "block" not in word or "line" not in word:
                return None
            key = (word["block"], word["line"])
            x0, y0, x1, y1 = _word_geometry(word)
        elif len(word) >= 7:
            key = (word[5], word[6])
            x0, y0, x1, y1 = _word_geometry(word)
        else:
            return None
        box = grouped.setdefault(key, [x0, y0, x1, y1])
        box[0] = min(box[0], x0)
        box[1] = min(box[1], y0)
        box[2] = max(box[2], x1)
        box[3] = max(box[3], y1)
    return list(grouped.values())


def _line_gutters(words, min_gutter, y_bucket=10.0, min_overlap=2.0):
    """Find recurring horizontal gaps between vertically overlapping lines."""
    lines = _line_boxes(words)
    if lines is None:
        return None
    by_y = {}
    for i, left in enumerate(lines):
        for j in range(i + 1, len(lines)):
            right = lines[j]
            overlap = min(left[3], right[3]) - max(left[1], right[1])
            if overlap < min_overlap:
                continue
            if left[2] <= right[0]:
                gap = (left[2], right[0])
                left_center = (left[0] + left[2]) / 2
                right_center = (right[0] + right[2]) / 2
            elif right[2] <= left[0]:
                gap = (right[2], left[0])
                left_center = (right[0] + right[2]) / 2
                right_center = (left[0] + left[2]) / 2
            else:
                continue
            if gap[1] - gap[0] < min_gutter:
                continue

            # Only adjacent columns should vote. Pairing the first and third
            # lines on a three-column row creates one giant false gutter that
            # bridges the two real gutters and erases the middle column.
            has_intervening_line = any(
                k not in (i, j)
                and min(lines[k][3], left[3], right[3])
                    - max(lines[k][1], left[1], right[1]) >= min_overlap
                and left_center < (lines[k][0] + lines[k][2]) / 2 < right_center
                for k in range(len(lines))
            )
            if has_intervening_line:
                continue

            center_y = (max(left[1], right[1]) + min(left[3], right[3])) / 2
            bucket = int(center_y / y_bucket)
            by_y.setdefault(bucket, []).append(gap)
    return by_y


def detect_column_bands(
    words,
    page_width,
    *,
    page_height=None,
    region_height=32.0,
    split_gap=8.0,
    bin_width=2.0,
    min_gutter=5.0,
    min_band_width=55.0,
    edge_margin=12.0,
    min_support=0.55,
):
    """Propose content bands from gutters recurring across local y-regions.

    Each vertical region is analysed independently, so a spanning heading or
    illustration cannot erase gutters throughout the page. A candidate gutter
    must recur in a configurable share of text-bearing regions. This remains
    a heuristic and must be visually validated before any extraction use.
    """
    if page_width <= 0 or region_height <= 0 or min_gutter <= 0 or bin_width <= 0:
        raise ValueError("page_width, region_height, min_gutter and bin_width must be positive")
    geometry = [_word_geometry(word) for word in words]
    if not geometry:
        return []
    if page_height is None:
        page_height = max(item[3] for item in geometry)
    if page_height <= 0:
        raise ValueError("page_height must be positive")

    line_gutters = _line_gutters(words, min_gutter)
    if line_gutters:
        # Count each x-bin at most once per vertical band, so long text lines
        # or multiple line pairs cannot dominate the gutter vote.
        active_regions = len(line_gutters)
        bins = max(1, int(page_width / bin_width) + 1)
        votes = [0] * bins
        for gaps_in_band in line_gutters.values():
            band_votes = set()
            for start, end in gaps_in_band:
                lo = max(0, int(start / bin_width))
                hi = min(bins - 1, int(end / bin_width))
                band_votes.update(range(lo, hi + 1))
            for index in band_votes:
                votes[index] += 1
        threshold = max(1, int(active_regions * min_support + 0.999999))
        gaps = []
        i = max(0, int(edge_margin / bin_width))
        stop = min(bins, int((page_width - edge_margin) / bin_width))
        while i < stop:
            if votes[i] < threshold:
                i += 1
                continue
            start = i
            while i < stop and votes[i] >= threshold:
                i += 1
            a = min(page_width, start * bin_width + bin_width)
            b = max(0.0, min(page_width, i * bin_width) - bin_width)
            if b - a >= min_gutter:
                gaps.append((a, b))
        bands = []
        cursor = edge_margin
        for start, end in gaps:
            if start - cursor >= min_band_width:
                bands.append((round(cursor, 2), round(start, 2)))
            cursor = max(cursor, end)
        if page_width - edge_margin - cursor >= min_band_width:
            bands.append((round(cursor, 2), round(page_width - edge_margin, 2)))
        centers = [(x0 + x1) / 2 for x0, _, x1, _ in geometry]
        return [band for band in bands if any(
            band[0] <= center <= band[1] for center in centers
        )]

    region_count = max(1, int(page_height / region_height) + 1)
    region_words = [[] for _ in range(region_count)]
    for x0, y0, x1, y1 in geometry:
        index = max(0, min(region_count - 1, int(((y0 + y1) / 2) / region_height)))
        region_words[index].append((max(0.0, x0), y0, min(page_width, x1), y1))

    # A gutter is counted only in regions containing at least two distinct
    # horizontal text clusters. This avoids treating an empty neighbouring
    # column as a gutter when a region contains text in just one column.
    candidates = []
    active_regions = 0
    for region in region_words:
        groups = _clusters(region, split_gap)
        if len(groups) < 2:
            continue
        active_regions += 1
        for left, right in zip(groups, groups[1:]):
            gap_start = max(item[2] for item in left)
            gap_end = min(item[0] for item in right)
            if gap_end - gap_start >= min_gutter:
                candidates.append((gap_start, gap_end))

    if not candidates:
        # With text present but no qualifying inter-column gutter, treat the
        # page as one continuous content band rather than dropping it.
        return [(round(edge_margin, 2), round(page_width - edge_margin, 2))]

    # Vote on fixed x-bins. A bin is a gutter when enough independent
    # text-bearing regions show it as part of an inter-cluster gap.
    bins = max(1, int(page_width / bin_width) + 1)
    votes = [0] * bins
    for start, end in candidates:
        lo = max(0, int(start / bin_width))
        hi = min(bins - 1, int(end / bin_width))
        for index in range(lo, hi + 1):
            votes[index] += 1
    threshold = max(1, int(active_regions * min_support + 0.999999))
    gaps = []
    i = max(0, int(edge_margin / bin_width))
    stop = min(bins, int((page_width - edge_margin) / bin_width))
    while i < stop:
        if votes[i] < threshold:
            i += 1
            continue
        start = i
        while i < stop and votes[i] >= threshold:
            i += 1
        # Keep a small safety inset from each detected gutter edge. The vote
        # bins represent occupied gutter area, not the exact text boundary.
        a = min(page_width, start * bin_width + bin_width)
        b = max(0.0, min(page_width, i * bin_width) - bin_width)
        if b - a >= min_gutter:
            gaps.append((a, b))

    bands = []
    cursor = edge_margin
    for start, end in gaps:
        if start - cursor >= min_band_width:
            bands.append((round(cursor, 2), round(start, 2)))
        cursor = max(cursor, end)
    if page_width - edge_margin - cursor >= min_band_width:
        bands.append((round(cursor, 2), round(page_width - edge_margin, 2)))

    centers = [(x0 + x1) / 2 for x0, _, x1, _ in geometry]
    return [
        band for band in bands
        if any(band[0] <= center <= band[1] for center in centers)
    ]
