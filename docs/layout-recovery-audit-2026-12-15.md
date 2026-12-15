# Boku Layout Recovery and Isolation Audit

Date: 2026-12-15
Audit branch: `recovery/layout-isolation-audit-2026-12-15`
Audited baseline: `main` at `3603799ea09ee2fbfeb7f9893a9637586e3761c4`
Historical checkpoint: `backup/pre-expansion-2026-12-09` at `3dd3d341b04ccee9c49d6d66a1f2ffdd42518c5c`

## Purpose

Recover the established Boku experience and prevent desktop, tablet, and mobile layout changes from interfering with one another. This is a recovery and architecture task, not a visual redesign. Preserve the existing Browse, Reading Library, practice, WordCard, vocabulary, collections, and navigation features.

No files on `main` or the live site were changed by this audit. The audit branch is based on the current main commit.

## Findings confirmed from GitHub

### 1. The main document has accumulated too many responsibilities

Current `index.html`:
- 435,279 characters.
- 10 embedded style blocks containing approximately 178,925 CSS characters.
- 95 media-query blocks, across 18 distinct query spellings/ranges.
- 8 script blocks containing approximately 216,623 JavaScript characters.
- 191 HTML IDs, with no duplicate IDs detected by the simple static scan.

Historical checkpoint `backup/pre-expansion-2026-12-09`:
- 212,820 characters in `index.html`.
- 1 style block and 2 script blocks.
- Approximately 12,512 CSS characters and 185,028 inline JavaScript characters.
- 4 media-query blocks across 3 distinct query forms.

The current file is about twice the historical checkpoint's size. The largest growth is styling and structural markup, not inline JavaScript. The current architecture contains many layers of appended CSS overrides.

### 2. Desktop and mobile have separate renderers in some areas, but not fully isolated presentation

- Desktop Browse is implemented in `desktop-browse.js`.
- The mobile Browse renderer remains in `browse-topics.js`.
- Mobile has a dedicated `#MobileLayOut101` workspace.
- Both experiences still live in the same page document, share global navigation/state, and are affected by global selectors and broad responsive rules.
- The desktop canonical-layout test confirms one canonical root grid, but other stylesheets still contain responsive and feature-specific layout overrides.
- The mobile test imports desktop Browse compatibility styles from the main document, demonstrating that the layout boundary is not yet clean.

Separate JavaScript renderers are useful, but they do not by themselves prevent CSS or DOM layout interference.

### 3. Existing tests are valuable but mainly assert source patterns

Current tests cover:
- Canonical desktop workspace grid.
- Mobile workspace and navigation.
- Independent desktop and mobile Browse renderers.
- Mobile Browse three-column list.
- Reading Library rendering.
- WordCard behavior.

The layout tests often verify that expected strings and selectors exist in the HTML. They do not yet provide enough computed-style, viewport-matrix, screenshot, overflow, or cross-viewport regression coverage to prove that the rendered layouts never overlap.

### 4. The December 9 backup is not a safe full-site rollback

Comparing the checkpoint with current main shows 142 commits ahead and 18 changed files. The checkpoint predates important work now present on main, including:
- The dedicated desktop Browse module.
- Mobile workspace isolation work.
- Reading Library implementation and glossary data.
- Collections and navigation repairs.
- Expanded vocabulary and word metadata.
- WordCard modules and their test coverage.

Therefore, do not restore the whole site from this branch. Use it as a historical design/reference source only. Recover individual features from known-good commits or branches after comparing them.


### 5. The mobile workspace is nested inside the desktop page's main element

The markup confirms that `#MobileLayOut101` is a child of the single page-level `<main>`, not a sibling mobile application shell. It wraps the same feature sections used by the desktop experience, including the Home WordCard area, Browse, Topics, Reading Library, Collections, and practice destinations.

This means the current implementation has separate some renderers and styles, but it does not have two independent shell trees. Both presentations still depend on one shared content tree, one page header, and page-level classes. That shared structure is another direct source of coupling.

The target architecture must therefore define a deliberate shell boundary. The shared vocabulary and feature state can remain common, but shell-specific navigation, workspace geometry, and presentation must have explicit ownership. Before physically splitting or reparenting feature DOM, tests must establish which event handlers are delegated from ancestors and which state is held in the DOM, so the refactor does not silently break interactions.

## Root-cause assessment

The evidence points to a combination of:
1. A monolithic page containing application markup, multiple layout systems, styling, and scripts.
2. Repeated CSS overrides appended over time instead of editing a single source of truth.
3. Shared page-level containers and body classes controlling multiple experiences.
4. Breakpoints that overlap or differ slightly (560, 600, 620, 680, 700, 900, 950, 951, 980, 1120, 1150, 1250, 1500, 1501 pixels).
5. Tests that do not sufficiently inspect actual rendered geometry across viewport sizes.

This is a structural isolation problem, not something that can be solved by adding more width sliders.

## Target architecture

Keep the current site and its content. Refactor incrementally into clear ownership boundaries:

- **Shared application core:** vocabulary data, WordCard data/behaviour, search state, collections, reading content, and practice logic. No desktop/mobile layout styling.
- **Shared feature components:** reusable behaviour and semantic components with minimal neutral styling.
- **Desktop shell:** owns desktop header, navigation, workspace grid, side panels, and desktop feature placement.
- **Mobile shell:** owns MobileLayOut101, mobile navigation, mobile workspace, and mobile feature placement.
- **Feature presentation:** Browse, Reading Library, practice, collections, and WordCard each own their presentation rules within the active shell.
- **Design tokens:** one shared set of colour, typography, spacing, and surface variables. Shell-specific geometry remains separate.

Desktop and mobile may call the same feature/data APIs, but must not share layout containers or use broad selectors that style the other shell.

## Required safeguards

1. No desktop layout rule may target mobile-only containers.
2. No mobile layout rule may target desktop-only containers.
3. Shared styles must be limited to neutral component appearance and tokens, not shell geometry.
4. Use explicit shell roots and scope all shell-specific selectors beneath them.
5. Consolidate breakpoints into a documented viewport strategy. Avoid near-duplicate thresholds unless a tested device/layout requirement justifies them.
6. Add browser-level tests at representative phone, tablet, laptop, and wide-desktop sizes.
7. Assert no horizontal overflow, no unintended element intersection, visible navigation, and correct active workspace.
8. Capture visual baselines for the established desktop and mobile designs before changing their appearance.
9. Preserve feature behaviour and data while moving presentation boundaries.
10. Keep changes on this recovery branch and use reviewable PRs. Do not merge or deploy without explicit user approval.


## Additional cross-boundary evidence

A closer scan of the current style blocks found these concrete examples:

- The first, global style block contains about 160,181 CSS characters and 80 media-query blocks. It mixes general feature styling with mobile navigation, mobile Browse, desktop header/workspace, themes, and practice presentation.
- A style block named `desktop-browse-layout-compatibility` contains selectors rooted at `body.mobile-layout-101-active #wordBrowsePanel`. Mobile Browse layout is therefore still defined inside a stylesheet explicitly labelled as desktop Browse compatibility.
- The canonical desktop shell uses `body.layout-hybrid`, while mobile also toggles `mobile-layout-101-active` on the body. Some selectors explicitly combine both classes, including `body.mobile-layout-101-active.layout-hybrid main`.
- Desktop layout selectors are spread across the original global stylesheet and later blocks for the canonical grid, proportion adjustments, temporary layout editor, and persistent control panel.
- The current stylesheet uses many close breakpoint values, including 600px, 620px, 680px, 700px, 900px, 950px, 951px, 980px, 1120px, 1150px, 1250px, 1500px, and 1501px.

These are confirmed coupling points. They should be treated as first-class targets for isolation, not patched with more specificity.

## Historical feature map (initial)

- **Mobile shell:** commit `b9ad4769319000ee9039e8ba678bd2c57c3da9d7` introduced the dedicated `MobileLayOut101` workspace. It changed `index.html` and the mobile layout test, so it is a key point for reviewing when the separate mobile shell was introduced.
- **Mobile Browse:** commit `b7599133ea9be2025cb8213163db302b51b3c6b0` rebuilt the mobile Browse implementation in `browse-topics.js`. It retained shared navigation/state bridges.
- **Desktop Browse:** commits `9e6bdf6d2443a364ab8d08618b549d93c0afc1ab` and `5fa4c595708f2b6f19fdfe1d862e5142e197caed` restored the prior desktop Browse and original WordCard presentation. Later, `f238097f1cbd2e02bef0ddaa64ab6c68673d5608` replaced desktop Browse with a new word-only renderer, and `5c75fce7e809e71e28890fc4883ffff2e7bf3a53` rebuilt it again.
- **Reading Library:** commit `a78035e11d776fb91d7564522b20f4063b807184` added the Reading Library, `novel-library.js`, glossary data, and dedicated tests. This feature can be preserved independently of shell refactoring.
- **Current desktop shell:** commits `58c8334d53ca67b252b83436a6e33e40c0d21abd`, `225928f69c7d85d43beb5ca8658b211d69ab16db`, and the later control-panel commits consolidated the current Hybrid workspace and desktop geometry.

This map identifies the right commits to inspect for recovery. It does not yet declare any one snapshot the user's preferred final appearance. The exact visual target should be confirmed against historical screenshots or a known-good deployment before changing feature presentation.

## Recovery sequence

### Phase A: Complete the evidence map
- Identify historical commits/branches for the preferred Browse, Reading Library, practice area, WordCards, and navigation.
- Compare current and historical markup/styles for those features.
- Record what should be restored, what should be preserved, and what must not be changed.
- Identify all selectors that cross desktop/mobile boundaries and all DOM nodes moved between shells.

### Phase B: Establish isolation tests
- Add browser tests that exercise both shells at multiple viewport sizes.
- Measure actual bounding boxes and detect unintended overlaps/overflow.
- Add cross-shell tests proving desktop-only changes do not alter mobile and vice versa.
- Establish screenshot baselines before refactoring.

### Phase C: Refactor the layout boundary
- Extract desktop shell styles from the monolithic page into a dedicated stylesheet.
- Extract mobile shell styles into a dedicated stylesheet.
- Scope styles under explicit desktop/mobile roots.
- Remove superseded override blocks only after tests prove the replacement.
- Keep the shared app state and feature logic intact.

### Phase D: Restore and verify the preferred experience
- Recover feature-specific presentation from verified historical commits where necessary.
- Validate Browse, Reading Library, practice, WordCards, collections, and navigation independently on desktop and mobile.
- Review screenshots and browser tests before any merge request.

### Phase E: Visual builder
Only after the layout architecture is stable, prototype a visual builder with safe, registered Boku components. The builder must not be allowed to edit arbitrary application internals or bypass layout boundaries.

## First implementation steps completed

On the recovery branch, the mobile Browse compatibility block was moved unchanged to `styles/mobile-browse.css`. The canonical desktop workspace and desktop sizing/control style blocks were moved to `styles/desktop-shell-base.css`, `styles/desktop-shell-proportions.css`, and `styles/control-panel.css`. Their links occupy the same cascade positions as the original blocks. The service-worker cache was updated for all extracted stylesheets. Static tests now read the external stylesheets rather than relying on inline style tags.

A Playwright-based browser test now checks viewport overflow and shell-region overlap at 390, 600, 768, 950, 951, 1280, and 1600 pixels. CI is being extended to install Chromium and run this test. No visual design declarations were intentionally changed.


## First browser regression found and corrected

The first Chromium run measured a real 8px horizontal overflow at a 390px viewport. The elements outside the viewport were the primary mobile navigation buttons: Home extended 8.4px beyond the left edge and Browse extended to 398.45px on a 390px screen. The cause was the mobile navigation using four max-content grid columns.

A mobile-only stylesheet now constrains the navigation to four equal, shrinkable columns and allows button labels to wrap. The navigation destinations remain unchanged. It does not change the four destinations or the desktop navigation. The browser test now passes at all eight tested widths: 390, 600, 601, 768, 950, 951, 1280, and 1600 pixels. A separate resize test also switches one browser session across mobile, tablet, and desktop widths to confirm the active shell classes never overlap.

Latest complete viewport validation before the stylesheet split: run 49514210316, 70 tests passed, 0 failed. The follow-up CI run is validating the later stylesheet ownership split. This validates the current extraction and the measured navigation correction. It does not yet prove that every possible viewport or interaction is free of layout issues.


## Dedicated mobile shell boundary implemented

The mobile layout now has a real top-level DOM container, `#mobileAppShell`. When the viewport is 600px or narrower, the runtime moves the existing header, main feature workspace, and collection study view into this wrapper. When the viewport grows above 600px, those same DOM nodes are restored as direct children of the desktop page so the existing Hybrid desktop grid can own them again.

This deliberately moves existing nodes rather than cloning them. WordCards, form values, feature state, and event listeners remain attached to the same elements. The progress and side panels remain desktop-level elements and are outside the mobile shell.

The browser regression suite now asserts:
- Mobile shell exists only at widths up to 600px.
- Header, main, and collection study view are direct children of the mobile shell on mobile.
- Those elements return to the desktop page on tablet/desktop widths.
- Resizing repeatedly across 600px does not leave stale shell classes or duplicate containers.
- Both layouts remain within the viewport and the desktop workspace regions do not overlap.

Latest shell-boundary validation: CI run 49516108509, 72 tests passed, 0 failed.


## Legacy responsive layer extracted without changing order

The final 24,058 characters of the large global stylesheet were moved into `styles/responsive-feature-overrides.css`. The split was made at a complete CSS rule boundary, and the new stylesheet link occupies the original cascade position immediately after the remaining global style block. This preserves the original order relative to the later feature and shell stylesheets.

The extracted layer contains the legacy responsive and Browse overrides. It is intentionally a migration staging file, not the final ownership destination. New rules must not be added to it. As each feature is audited, its rules should move into the owning desktop, mobile, Browse, WordCard, practice, or Library stylesheet.

The remaining first global style block is now 136,123 characters. The separate responsive file is 24,058 CSS characters before its ownership comment. Existing tests were updated to read the extracted file so they continue to validate the actual declarations.


## Desktop Browse feature styles extracted

The three desktop Browse style blocks were moved, in their original order, into `styles/desktop-browse.css`. The one mobile-only rule in the third block that hid the Collections tab was moved into the mobile navigation stylesheet and scoped to the active mobile shell. The desktop Browse stylesheet now contains only desktop Browse presentation rules, and the mobile Browse renderer and its three-column styling remain separate.

The static regression tests now load the relevant extracted stylesheets instead of assuming all CSS lives inline in `index.html`. Browser validation is running again after this feature-level extraction.


## Reading Library and Collections presentation separated

The Reading Library, collection management, and dedicated collection study view styles have been extracted from the remaining global stylesheet into:
- `styles/reading-library.css`
- `styles/collections.css`
- `styles/collection-study.css`

These three ranges were cut at their feature comment boundaries and loaded in the same order as the original CSS. The HTML structure, content, navigation, and feature behaviour were not changed. The Reading Library and collection tests continue to cover the underlying vocabulary and interactions, while the style ownership test checks the new stylesheet links and offline cache.


## Prefix and Suffix practice styles separated

The focused Prefix and Suffix practice selection and answer-field presentation rules were moved into `styles/practice.css`. The original rule declarations and ordering are unchanged. This separates practice feature presentation from the page-wide global stylesheet without changing the practice interface or logic.


## Universal WordCard styles separated

The WordCard control, active-card hierarchy, history preview, and Add WordCard presentation rules were moved into `styles/wordcard.css`. The extracted feature range includes the existing responsive WordCard rules and preserves their original order. This is a presentation-only move; the WordCard renderer, vocabulary data, interactions, and content remain unchanged.


## Mobile Settings presentation separated

The full-screen mobile Settings page styles were moved into `styles/mobile-settings.css`. The desktop Control Panel styles remain separate in `styles/control-panel.css`. This clarifies the ownership boundary between mobile Settings presentation and the desktop persistent dock while keeping the original declarations intact.


## Mobile history, header, and bottom navigation styles separated

The remaining mobile-only presentation block for compact history, the mobile header, and the five-item bottom navigation was moved into `styles/mobile-shell-presentation.css`. This keeps mobile navigation and history rules out of the desktop/global stylesheet while preserving the exact declarations and order.


## Shared header navigation separated

The base header navigation component styles were moved into `styles/navigation.css`, while mobile-only header and bottom-navigation geometry remains in the mobile shell styles. This establishes separate ownership for shared navigation appearance versus mobile shell layout and desktop workspace geometry.


## Measured stylesheet extraction progress

At the latest branch snapshot after the global base stylesheet extraction:
- `index.html` is 258,532 characters, down from 435,279 on the original main snapshot.
- No inline `<style>` blocks remain in `index.html`; the original approximately 178,925 characters of inline CSS are now external stylesheets.
- The extracted stylesheet directory now contains 32 CSS files plus its ownership guide.

This is a structural reduction of about 177,000 characters from the main HTML file. The reduction is stylesheet extraction, not removal of app features. All page CSS is now organized into external files, with the shared global foundation and feature/shell refinements separated by ownership.


## Latest regression milestone

CI run 49667272044 passed 91 tests with zero failures, including uncaught-browser-error checks across eight viewport widths. It includes the real-browser viewport matrix, repeated mobile/desktop shell switching, feature navigation, desktop/mobile Browse interactions, Boku branding consistency, and successful offline service-worker installation.


## Shared Browse controls separated

The shared Browse search, alphabet, and compact tile rules were moved into `styles/browse-shared.css`. Desktop Browse card layout remains in `styles/desktop-browse.css`, and the mobile three-column Browse list remains in `styles/mobile-browse.css`. This makes the shared Browse controls and the two distinct result presentations separately owned.


## Historical design baseline and Browse recovery

A historical reference branch, `recovery/historical-design-baseline-2026-12-14`, was created from commit `b3fddfd1059f9fa26d89ec8bd3477ac54819617cd` (14 December 2026, 08:06). This is the last known snapshot immediately before the mobile-development work began. It already contains the Reading Library, practice area, and the earlier Browse search/alphabet/pagination structure.

The later desktop Browse rebuild was introduced by PR #149 on 14 December and revised again in PR #154 on 15 December. The recovery branch is restoring the earlier Browse structure, but intentionally retains the later requirement that desktop Browse is a word-only index and clicking a word opens the full WordCard. The independent mobile Browse renderer and its three-column compact list remain untouched.


## Earlier Browse structure restored on the recovery branch

The original Browse panel markup has been restored from the 14 December baseline: search, category selector, A–Z alphabet, selection tools, summary, and pagination are back in their earlier arrangement. The renderer is adapted to that markup rather than restoring embedded WordCards: desktop results remain word-only tiles with collection checkboxes, and opening a tile navigates to the universal WordCard. The mobile renderer remains separate and retains the requested three-column list.

## Current status

- [x] Audit branch created from current main.
- [x] Current main and December 9 checkpoint compared.
- [x] Main document and layout-rule growth measured.
- [x] Existing desktop/mobile separation and tests inspected.
- [x] Unsafe whole-site rollback ruled out.
- [x] Identify major feature-introduction and Browse restoration commits; exact visual target still needs screenshot comparison.
- [x] Add a real-browser viewport/overlap and feature-navigation regression suite; CI run 49656738882 passed 88 tests with zero failures.
- [x] Establish an explicit top-level mobile shell and restore the same feature DOM to the desktop shell on wider screens.
- [ ] Continue isolating remaining shared and legacy CSS rules by shell and feature.
- [x] Extract the mobile Browse three-column rules into `styles/mobile-browse.css` without changing their declarations.
- [x] Extract desktop Browse presentation into `styles/desktop-browse.css` and move the mobile-only Collections-tab rule into mobile navigation styles.
- [x] Extract shared Browse search and alphabet presentation into `styles/browse-shared.css`.
- [x] Extract the canonical desktop grid and desktop sizing/control rules into `styles/desktop-shell-base.css`, `styles/desktop-shell-proportions.css`, and `styles/control-panel.css`, preserving their stylesheet order.
- [x] Extract Darkroom, Multiverse, Hyperspace Graphite, and Blue Graphite theme styles at their original cascade positions.
- [x] Extract the remaining Hybrid desktop workspace and header refinement rules into desktop-owned stylesheets.
- [x] Extract Word-building, shared responsive foundation, WordCard metadata, and compact navigation refinements into owned stylesheets.
- [x] Extract the final global base stylesheet; the HTML document now has no inline style blocks.
- [x] Extract the trailing responsive/Browse override layer without changing cascade order.
- [ ] Continue moving legacy responsive rules into their actual feature and shell owners without changing the established visual design.
- [x] Capture and inspect desktop/mobile Home and Browse visual baselines; broader feature-by-feature visual review remains.
- [ ] Request review before merging.

## Non-negotiable boundary

This audit and subsequent recovery work must not modify the live site or `main` without explicit approval. Mobile layout and desktop layout are separate products within Boku and must remain independently testable.


## Theme stylesheet extraction

The three reversible theme skins previously held in a dedicated inline style block have been moved unchanged into `styles/themes.css`. The stylesheet link replaces that style block at the same position in the document, preserving the cascade relative to the surrounding styles. The service-worker cache was incremented and now includes the theme stylesheet. No theme values, feature markup, or shell geometry were changed.

## Remaining theme styles extracted

The Darkroom, Multiverse, and Hyperspace Graphite theme rules were moved from the later global style block into `styles/themes-late.css`. The Blue Graphite theme rules were moved into `styles/themes-blue-graphite.css`. Each stylesheet link replaces the extracted theme prefix at its original cascade position, before the remaining Hybrid workspace rules. The declarations and theme options were not redesigned. The service-worker cache was advanced to `boku-dictionary-v153` and includes both files.

## Desktop shell refinement styles extracted

The remaining Hybrid desktop workspace and header refinement sections were moved into `styles/desktop-shell-refinements.css` and `styles/desktop-header-refinements.css`. Each link replaces the exact extracted prefix at its original position in the document, before the remaining dashboard, WordCard, mobile, and Browse rules. This keeps the desktop shell refinements in desktop-owned stylesheets without changing their declarations or their position in the cascade. The service-worker cache was advanced to `boku-dictionary-v154` and includes both files.

## Dashboard, audio, WordCard, mobile, and Browse refinements extracted

The remaining dashboard rail rules and shared speaker artwork were moved into `styles/dashboard.css` and `styles/audio-controls.css`. WordCard icon-control rules were moved into `styles/wordcard-controls.css`. The mobile safe-area and search refinements were moved into `styles/mobile-shell-refinements.css`, and mobile Browse pagination/list cleanup was moved into `styles/mobile-browse-refinements.css`. The later shared Browse refresh and search-control rules were moved into `styles/browse-refinements.css`. All six stylesheet links replace their original sections in the same order. The service-worker cache was advanced to `boku-dictionary-v155` and the browser test now checks that every new stylesheet is available offline.

## Mobile header search restored to the mobile shell

The extracted mobile search rules still referenced `body.layout-hybrid`, even though the mobile shell explicitly removes that desktop class. Those rules therefore could not reliably affect the mobile header. They now target `body.mobile-layout-101-active #mobileAppShell>header`, and the top spacing uses the actual safe-area inset rather than a fixed extra offset. A Playwright regression test checks that the mobile search row, search input, and Add Word control are visible, centered, and contained within a 390px viewport.

## Word-building, responsive foundation, WordCard metadata, and navigation extracted

The Word-building classroom rules were moved into `styles/word-building.css`; the iPhone-first shared responsive block was moved into `styles/responsive-foundation.css`; the WordCard metadata overrides were moved into `styles/wordcard-meta.css`; and the compact header navigation refinements were moved into `styles/navigation-refinements.css`. Each link replaces its original style block or section in the same order. The service-worker cache was advanced to `boku-dictionary-v157`, and the browser test verifies that all extracted files are precached.

## Global base stylesheet extracted

The final inline stylesheet block was moved unchanged into `styles/base.css`, and its stylesheet link occupies the original first style position in the document. `index.html` now contains no inline `<style>` blocks. The service-worker cache was advanced to `boku-dictionary-v158`, and the static and browser tests verify that the base stylesheet is linked and available offline.


## Latest viewport and Browse regression update

The independent mobile and desktop Browse renderers now respond when the viewport crosses the 600px breakpoint without requiring a page reload. Mobile Browse initializes when entering the mobile range, desktop Browse takes ownership when leaving it, and returning to mobile restores the mobile Browse state. A real-browser test exercises the full mobile → desktop → mobile transition and verifies that no stale renderer entries remain.

The responsive shell matrix covers 390, 600, 601, 768, 950, 951, 1280, and 1600 pixels. It checks shell ownership, horizontal overflow, desktop region overlap where the full desktop grid applies, and uncaught browser errors. The latest workflow run (49667272044, commit 33d8892a701b3df029eea8c689b67ea543a909b9) passed all 91 tests with zero failures.

Visual baselines from that passing run were downloaded and inspected:
- Desktop Home and Browse at 1280 × 900.
- Mobile Home and Browse at 390 × 844.

The recovery remains an open draft pull request. No changes have been merged into `main` or published to the live site.
