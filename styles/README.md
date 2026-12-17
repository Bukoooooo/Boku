# Boku stylesheet ownership

This directory is the stylesheet ownership boundary. `index.html` no longer contains inline style blocks. `responsive-foundation.css` remains the migration boundary for older shared rules; continue moving new feature and shell rules into their owning files rather than adding more mixed overrides.

## Current ownership

- `base.css`: global design tokens, document defaults, shared controls, and the core page foundation. Keep feature-specific and shell-specific rules in their dedicated files.
- `desktop-shell-base.css`: canonical desktop workspace grid. Desktop root selectors must be scoped under `body.layout-hybrid`.
- `reading-library.css`: Reading Library feature presentation.
- `collections.css`: collection creation and list-management presentation.
- `collection-study.css`: the dedicated full-page collection study view.
- `practice.css`: Prefix and Suffix practice feature presentation. Keep it shared across shells unless a specific layout rule belongs to one shell.
- `wordcard.css`: universal WordCard, history, and Add Word presentation. Shared feature rules belong here; shell-specific geometry must stay in the desktop or mobile shell styles.
- `desktop-shell-proportions.css`: desktop side-panel sizing, desktop navigation placement, and desktop WordCard-column geometry. Shell geometry must be scoped under `body.layout-hybrid`.
- `mobile-navigation.css`: phone navigation geometry. Selectors must be scoped under `body.mobile-layout-101-active`.
- `mobile-shell.css`: width and containment rules for the dynamically created `#mobileAppShell`, which owns the mobile header, main feature workspace, and collection study view.
- `mobile-settings.css`: full-screen mobile Settings page and its responsive controls. Keep this mobile-only; desktop Control Panel layout remains in `control-panel.css`.
- `mobile-shell-presentation.css`: mobile history, header, and bottom-navigation presentation. This is mobile-only and must not be used to style desktop navigation.
- `navigation.css`: shared header navigation component presentation. Keep its base component styling separate from mobile shell sizing and desktop workspace geometry.
- `navigation-refinements.css`: later compact header navigation rules, kept at their original cascade position.
- `word-building.css`: morphology lessons, practice rows, and spelling-rule presentation.
- `wordcard-meta.css`: WordCard part-of-speech, syllable, and listen-control metadata layout.
- `responsive-foundation.css`: legacy shared responsive foundation. It is a migration boundary for global touch sizing, safe-area, and core small-screen adjustments; new feature rules should go into their owning stylesheets instead.
- `browse-shared.css`: shared Browse search, alphabet, and desktop word-tile presentation. Mobile Browse list layout remains in `mobile-browse.css`.
- `mobile-browse.css`: mobile Browse list geometry. Selectors must be scoped under `body.mobile-layout-101-active`.
- `control-panel.css`: shared Control Panel component styling and its desktop dock placement. Keep desktop-only positioning behind the desktop root and wide-screen media query. Mobile settings adaptation belongs in the mobile shell styles when it is separated from the legacy block.

- `themes.css`: the first group of reversible theme skins.
- `themes-late.css`: Darkroom, Multiverse, and Hyperspace Graphite theme rules extracted at their later cascade position.
- `themes-blue-graphite.css`: Blue Graphite theme rules extracted at its later cascade position.
- `desktop-shell-refinements.css`: later desktop workspace grid and three-panel geometry refinements.
- `desktop-header-refinements.css`: later desktop header, navigation, search, and control-panel refinements.
- `dashboard.css`: dashboard rail presentation. Dashboard-specific rules must not leak into the normal WordCard workspace.
- `audio-controls.css`: shared speaker artwork and sizing for audio controls across features.
- `wordcard-controls.css`: WordCard icon-button sizing and accessible control presentation.
- `mobile-shell-refinements.css`: mobile safe-area and combined search refinements. Keep these under the mobile shell.
- `mobile-browse-refinements.css`: mobile Browse cleanup and pagination presentation.
- `browse-refinements.css`: later shared Browse search, selection, and pagination refinements.

## Shell rules

1. Desktop and mobile shell geometry must never be added to the same stylesheet.
2. Desktop shell selectors must be rooted at `body.layout-hybrid`.
3. Mobile shell selectors must be rooted at `body.mobile-layout-101-active`; the mobile shell wrapper is `#mobileAppShell`.
4. Shared component styles may style the component itself, but must not define shell geometry or reposition desktop/mobile navigation.
5. Preserve stylesheet order in `index.html`. The extracted links occupy the cascade positions of the original style blocks.
6. Add new stylesheet files to `sw.js` and the CI path filters.
7. Add ownership assertions to `tests/layout-style-ownership.test.js` and rendered viewport checks to `tests/layout-viewport.browser.test.js`.
8. Do not append new layout overrides to the legacy global style block. Migrate the owning feature or shell rule into its designated stylesheet.

## Current viewport contract

- `max-width: 600px`: MobileLayOut101 is active.
- `min-width: 601px`: desktop Hybrid shell is active, with tablet-specific panel behaviour where needed.
- `min-width: 951px`: the persistent desktop Control Panel dock is eligible to appear in the right workspace panel.

The browser regression suite covers both sides of these boundaries, tests horizontal overflow, checks desktop shell-region intersections, and resizes one browser session across shell states.

## Approved UI component defaults

The approved reusable component and layout contract is documented in [`docs/UI-COMPONENT-BASELINE.md`](../docs/UI-COMPONENT-BASELINE.md). Treat it as the default for new sections and future UI changes. Update the owning stylesheet and regression tests when a baseline rule changes; do not create parallel card implementations or append workaround overrides.
