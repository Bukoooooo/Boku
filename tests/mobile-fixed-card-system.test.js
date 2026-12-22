const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const css = fs.readFileSync(path.join(root, 'styles', 'mobile-fixed-card-system.css'), 'utf8');
const worker = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');

test('fixed-frame mobile card system is loaded and cached', () => {
  assert.ok(html.includes('mobile-fixed-card-system.css'));
  assert.ok(worker.includes('mobile-fixed-card-system.css'));
});

test('mobile card sizing is isolated from desktop layout', () => {
  const clean = css.replace(/\/\*[\s\S]*?\*\//g, '');
  assert.match(clean, /@media \(max-width: 600px\)/);
  assert.match(clean, /body\.mobile-layout-101-active/);
  assert.doesNotMatch(clean, /body\.layout-hybrid/);
});

test('Main WordCard uses one fixed mobile frame', () => {
  assert.match(css, /--mobile-main-card-height: 320px/);
  assert.match(css, /#featuredWordCard[\s\S]*?height: var\(--mobile-main-card-height\)/);
  assert.match(css, /min-height: var\(--mobile-main-card-height\)/);
  assert.match(css, /max-height: var\(--mobile-main-card-height\)/);
});

test('SecondaryWordCardViewer uses a separate fixed frame and shared two-column grid', () => {
  assert.match(css, /--mobile-secondary-card-height: 230px/);
  assert.match(css, /grid-template-columns: repeat\(2, minmax\(0, 1fr\)\)/);
  assert.match(css, /height: var\(--mobile-secondary-card-height\)/);
  assert.match(css, /min-height: var\(--mobile-secondary-card-height\)/);
  assert.match(css, /max-height: var\(--mobile-secondary-card-height\)/);
});

test('mobile hero stage reserves space for its heading above the fixed Main WordCard', () => {
  assert.match(css, /hero-wordcard-stage\s*\{[\s\S]*?height: calc\(var\(--mobile-main-card-height\) \+ 40px\)/);
  assert.match(css, /#featuredWordCard[\s\S]*?height: var\(--mobile-main-card-height\)/);
});

test('mobile History restores WordCard metadata and definitions without restoring audio controls', () => {
  assert.match(css, /#wordHistoryPanel[\s\S]*?\.word-meta[\s\S]*?display: flex !important/);
  assert.match(css, /#wordHistoryPanel[\s\S]*?\.chunks-row[\s\S]*?display: flex !important/);
  assert.match(css, /#wordHistoryPanel[\s\S]*?\.definition[\s\S]*?display: -webkit-box !important/);
});

test('mobile Browse reserves space below pagination for the fixed bottom navigation', () => {
  assert.match(css, /#wordBrowsePanel\s*\{[^}]*padding-bottom: calc\(112px \+ env\(safe-area-inset-bottom\)\)/);
});

test('mobile Home WordCard is separated from the header and following Home content', () => {
  assert.match(css, /\.boku-promo-shell\.boku-wordcard-only\s*\{[\s\S]*?margin: 30px 0 22px/);
  assert.match(css, /#wordSection\s*\{[\s\S]*?clear: both/);
});

test('mobile Browse pagination has clear space above the fixed navigation', () => {
  assert.match(css, /#wordBrowsePanel\s*\{[\s\S]*?padding-bottom: calc\(132px \+ env\(safe-area-inset-bottom\)\)/);
  assert.match(css, /#wordBrowsePanel \.browse-pagination\s*\{[\s\S]*?margin-bottom: 22px/);
});


test('mobile featured card clears the header and fixed navigation has full scroll clearance', () => {
  assert.match(css, /margin-top: 76px !important/);
  assert.match(css, /#wordSection,[\s\S]*?padding-bottom: calc\(176px \+ env\(safe-area-inset-bottom\)\)/);
  assert.match(css, /#bokuWordShelf\s*\{[^}]*padding-bottom: calc\(176px \+ env\(safe-area-inset-bottom\)\)/);
  assert.match(css, /\.boku-hero-slide::before[\s\S]*?display: none !important/);
});

test('mobile main shell reserves page-end space for History and Browse behind the dock', () => {
  assert.match(css, /#MobileLayOut101\s*\{[^}]*padding-bottom:calc\(190px \+ env\(safe-area-inset-bottom\)\)/);
});


test('mobile Home History clears the fixed bottom dock before the next section', () => {
  assert.match(css, /#wordHistoryPanel\s*\{\s*margin-bottom: calc\(104px \+ env\(safe-area-inset-bottom, 0px\)\)/);
});


test('mobile Browse uses the same compact SecondaryWordCardViewer template as Viewing History', () => {
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
  const css = fs.readFileSync(path.join(root, 'styles', 'mobile-browse-familytree-fix.css'), 'utf8');
  assert.ok(html.includes('mobile-browse-familytree-fix.css'));
  assert.match(css, /body #wordBrowsePanel #wordList\.browse-word-grid \.browse-word-entry/);
  assert.match(css, /grid-auto-rows: 120px/);
  assert.match(css, /\.boku-shelf-card\.secondary-card-view/);
  assert.match(css, /\.secondary-card-view > \.word-card/);
});

test('opening the Main WordCard family tree removes the fixed-height clipping', () => {
  const css = fs.readFileSync(path.join(root, 'styles', 'mobile-browse-familytree-fix.css'), 'utf8');
  assert.match(css, /#featuredWordCard:has\(\.family-tree-toggle\[open\]\)/);
  assert.match(css, /\.boku-wordcard-stack-layer\.is-front \{[\s\S]*?height: auto !important/);
  assert.match(css, /\.family-tree-content \{[\s\S]*?max-height: none !important/);
  assert.match(css, /overflow: visible !important/);
});
