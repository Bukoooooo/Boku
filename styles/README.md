# Boku stylesheet ownership

This directory is being established as the layout ownership boundary. The large legacy style block in `index.html` still contains mixed rules and is not yet fully migrated. Do not assume the entire CSS architecture is isolated until the remaining migration is complete.

## Current ownership

- `desktop-shell-base.css`: canonical desktop workspace grid. Desktop root selectors must be scoped under `body.layout-hybrid`.
- `desktop-browse.css`: desktop Browse feature presentation. Keep its selectors scoped to Browse elements and its desktop rules behind the 601px breakpoint.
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
- `browse-shared.css`: shared Browse search and alphabet presentation. Desktop Browse card layout and mobile Browse list layout remain in their respective stylesheets.
- `mobile-browse.css`: mobile Browse list geometry. Selectors must be scoped under `body.mobile-layout-101-active`.
- `control-panel.css`: shared Control Panel component styling and its desktop dock placement. Keep desktop-only positioning behind the desktop root and wide-screen media query. Mobile settings adaptation belongs in the mobile shell styles when it is separated from the legacy block.

- `themes.css`: reversible theme skins and their theme-specific component colours. Theme rules must not define shell geometry or alter feature structure. This stylesheet replaces the theme-only inline block at the same cascade position.\n\n## Shell rules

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
