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
