# Boku UI component baseline

This document records the approved reusable UI defaults. Treat these as the starting blocks for every new section and every future layout change. Reuse the existing components and owning stylesheets instead of creating a near-duplicate card or adding one-off CSS overrides.

## 1. Component blocks

### Main WordCard
- The Main WordCard is the primary, full-size interactive card.
- It owns the active word experience and its full content.
- Do not apply SecondaryWordCardViewer dimensions or compact-card rules to it.
- Do not change its structure or appearance as part of secondary-card work.

### SecondaryWordCardViewer
- This is the universal compact WordCard presentation for non-main word cards.
- Reuse it for Viewing History, Browse, My Collections, collection study lists, Boku Library shelf cards, Prefixes & Suffixes lists, and Suffix and Prefix Practice List word entries.
- Keep the card presentation consistent across those areas.
- Hide the spelling answer input and feedback area inside secondary cards.
- Keep the word, syllable/chunk display, and definition readable within the card.
- Long definition previews are limited to three lines and end with an ellipsis. The complete definition remains available when the full WordCard is opened.
- Do not let long words, chunks, or definitions expand a card beyond its shared layout frame.

### Full interactive practice tools
- Practice workspaces are not SecondaryWordCardViewers.
- Keep full spelling and affix practice tools at their proper larger interactive size.
- Never compress an actual practice activity into a compact word-card tile.

## 2. Approved dimensions and grids

| Area | Desktop (>950px) | Tablet (601-950px) | Mobile (<=600px) |
|---|---:|---:|---:|
| Secondary word-card grids | 4 columns | 3 columns | 2 columns |
| Viewing History cards | 4 columns, 250px card height | 3 columns, 250px card height | 2 columns, 230px card height |
| Shared centered workspace | max-width 1180px | max-width 1180px | full available width |

Viewing History has a deliberately fixed frame so every peer card remains the same height regardless of content length. Its initial four-card preview and downward expansion behaviour must remain intact.

Other secondary-card grids use the shared SecondaryWordCardViewer sizing rules, not the special fixed Viewing History height.

## 3. Shared page and navigation defaults

- Navigation sections use the same centered workspace viewpoint as the Home/Main WordCard area.
- Preserve the colorful icon shortcut navigation beneath the Main WordCard on Home.
- Keep the desktop four-column, tablet three-column, and mobile two-column grid rhythm for secondary word-card collections.
- Preserve the established responsive shell boundary: mobile at 600px and below; desktop Hybrid shell from 601px upward.
- Keep desktop and mobile shell geometry in their separately owned stylesheets.

## 4. Implementation rules

1. Reuse the existing SecondaryWordCardViewer renderer and component classes. Do not create a second compact-card implementation for a new section.
2. Put shared secondary-card presentation in `styles/secondary-card-view.css`; keep feature-specific and shell-specific rules in their documented owning stylesheets.
3. Do not append another cascade override to work around a layout conflict. Find and edit the owning rule.
4. Do not alter Main WordCard or full interactive practice tools while adjusting secondary cards.
5. Add or update style-ownership assertions in `tests/layout-style-ownership.test.js` and real viewport/browser checks in `tests/layout-viewport.browser.test.js` whenever these defaults are affected.
6. Keep stylesheet links and service-worker precache entries in sync when adding a stylesheet.
7. These are the approved defaults. Change them only when the user explicitly requests a different design.

## 5. Current source of truth

- Shared component styles: `styles/secondary-card-view.css`
- Stylesheet ownership and cascade rules: `styles/README.md`
- Browser and style regression coverage: `tests/layout-viewport.browser.test.js` and `tests/layout-style-ownership.test.js`
- The latest approved fixed-height Viewing History implementation is recorded in the merged change from PR #184.
