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

## Current status

- [x] Audit branch created from current main.
- [x] Current main and December 9 checkpoint compared.
- [x] Main document and layout-rule growth measured.
- [x] Existing desktop/mobile separation and tests inspected.
- [x] Unsafe whole-site rollback ruled out.
- [ ] Map the last known-good versions of each major feature.
- [ ] Build rendered viewport/overlap regression tests.
- [ ] Define exact desktop/mobile shell boundaries in code.
- [ ] Refactor styles without changing the established visual design.
- [ ] Verify all features and request review before merging.

## Non-negotiable boundary

This audit and subsequent recovery work must not modify the live site or `main` without explicit approval. Mobile layout and desktop layout are separate products within Boku and must remain independently testable.
