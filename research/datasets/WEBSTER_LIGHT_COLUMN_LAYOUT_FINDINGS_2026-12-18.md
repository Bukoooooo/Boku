# Webster Light Page Column-Layout Probe — 2026-12-18

## Result

The block-coordinate probe confirms that the two larger Webster PDFs have usable horizontal column geometry on the known Light pages. The first heuristic clustered too aggressively, splitting small page headers and indented fragments into extra groups, but the main text-column positions are visible.

Workflow: https://github.com/Bukoooooo/Boku/actions/runs/50310077437  
Artifact: `boku-webster-light-column-layout`

## Observed layout

| Dictionary / PDF page | Page width | Main text-column x-starts (approx.) | Light locator |
|---|---:|---|---|
| Complete 1886, p. 850 | 565 pt | 41, 210, 378 | Text layer places noun candidate in rightmost column; OCR PSM 3 read the left column only, so noun needs image review |
| Complete 1886, p. 851 | 565 pt | 17, 185, 354 | Adjective/verb/adverb material spans columns; page header and indented fragments create extra clusters |
| Complete 1886, p. 852 | 565 pt | 41, 210, 360 | No new Light headword; following L entries continue |
| International 1907, p. 957 | 576 pt | 26, 193, 359 | Text layer places noun candidate in middle column; OCR PSM 3 read the Lift column, so noun needs image review |
| International 1907, p. 958 | 576 pt | 51, 217, 384 | Adverb and verb entries in left main column at x≈51 |
| Reliable 1911, p. 286 | 348 pt | Block coordinates collapse around x≈20–29 | Text-layer block geometry does not expose useful column separation |

The column clustering produced 4–7 groups on some pages because small headings, page numbers, and indented blocks were treated as separate columns. The three main text columns are nevertheless identifiable in Complete and International.

## Headword and entry evidence

- Complete 1886, PDF p. 850: the text layer places `Light (lit), n.` in the rightmost main column, but OCR PSM 3 read only the Life/Left/Lift column. The noun page image is not yet confirmed.
- Complete 1886, PDF p. 851: OCR confirms the Light adjective entry and transitive verb material. The text layer suggests further verb material, but the intransitive portion still needs page-image confirmation.
- International 1907, PDF p. 957: the text layer places a Light noun candidate in the middle column, but OCR PSM 3 read the Lift column. The noun page image is not yet confirmed.
- International 1907, PDF p. 958: OCR confirms `Light, adv.` (lightly/cheaply) and the intransitive/archaic verb material in the captured columns.
- Reliable 1911, PDF p. 286: OCR confirms the compact noun/adjective/transitive/intransitive entry.

## OCR cross-check status

The OCR workflow used Tesseract PSM 3 for the two larger dictionaries and PSM 4/6 for Reliable. It did not capture every column on the Complete p. 850 or International p. 957 scans. Do not treat missing OCR text as proof that a column is absent. The rendered page-image previews are being generated for direct visual review.

## Parser implications

1. For Complete and International, use page-width-based or word-coordinate column segmentation. Do not rely on the current generic x0-gap clustering alone.
2. Group all text within each main column, ordered by y-coordinate, before detecting headwords or numbered senses.
3. Treat page headers, page numbers, and narrow decorative blocks separately from the three main text columns.
4. The Reliable 1911 PDF has a different text-layer geometry. Use word-level coordinates or OCR layout analysis for its two-column page rather than reusing the same block-clustering thresholds.
5. The known Light pages should remain parser fixtures and regression tests.

## Status

- Main column geometry identified for Complete and International: complete.
- Exact column segmentation algorithm: pending.
- Reliable page geometry: unresolved.
- Full entry segmentation: pending.
- No production import or website changes.
