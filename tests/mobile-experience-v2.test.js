const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const css = fs.readFileSync(path.join(root, 'styles', 'mobile-experience-v2.css'), 'utf8');
const browse = fs.readFileSync(path.join(root, 'browse-topics.js'), 'utf8');
const browseFixCss = fs.readFileSync(path.join(root, 'styles', 'mobile-browse-familytree-fix.css'), 'utf8');

test('fresh mobile experience stylesheet is loaded last and cached offline', () => {
  assert.ok(html.indexOf('mobile-experience-v2.css') > html.indexOf('mobile-visual-system.css'));
  const worker = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');
  assert.ok(worker.includes('./styles/mobile-experience-v2.css'));
});

test('all new visual rules are restricted to mobile and do not target desktop layout classes', () => {
  assert.match(css, /@media \(max-width: 600px\)/);
  assert.doesNotMatch(css, /body\.layout-hybrid|@media\s*\(min-width/);
  assert.match(css, /--m2-main-card-height: 314px/);
  assert.match(css, /--m2-secondary-card-height: 120px/);
});

test('Main WordCard has a fixed frame and an independently scrollable meaning area', () => {
  assert.match(css, /#featuredWordCard[\s\S]*?height: var\(--m2-main-card-height\)/);
  assert.match(css, /#featuredWordCard \.word-meaning-group[\s\S]*?overflow-y: auto/);
  assert.match(css, /#featuredWordCard \.answer-row[\s\S]*?margin-top: auto/);
});

test('SecondaryWordCardViewer is a compact word plus bottom metadata card', () => {
  assert.match(css, /--m2-secondary-card-height: 120px/);
  assert.match(css, /\.secondary-card-view > \.word-card \.word-meta[\s\S]*?margin: auto 0 0/);
  for (const hidden of ['.chunks-row', '.word-meaning-group', '.answer-row', '.family-tree-toggle', '.word-listen', '.collection-add', '.star']) {
    assert.ok(css.includes(hidden), hidden + ' is hidden in secondary cards');
  }
});

test('mobile Browse retains a working category selector and swipeable A-Z navigation', () => {
  for (const id of ['wordBrowsePanel', 'wordSearchField', 'filter', 'browseAlphabet', 'wordList', 'wordPagination']) {
    assert.ok(html.includes('id="' + id + '"'), id + ' exists in the app');
  }
  assert.match(browse, /function renderLetterNav\(words\)/);
  assert.match(browse, /letterNav\?\.addEventListener\('click'/);
  assert.match(browse, /category\?\.addEventListener\('change'/);
  assert.match(browse, /search\?\.addEventListener\('input'/);
  assert.match(browse, /listRoot\?\.addEventListener\('click'/);
  assert.match(browse, /bridge\(\)\.bindCardActions\(list\)/);
});

test('mobile selectors and A-Z controls have touch-sized styling', () => {
  assert.match(css, /#wordSearchField select[\s\S]*?min-height: 40px/);
  assert.match(css, /#browseAlphabet button[\s\S]*?min-height: 31px/);
  assert.match(css, /#browseAlphabet button\.active/);
  assert.match(browseFixCss, /#wordList\.browse-word-grid[\s\S]*?grid-template-columns: repeat\(2, minmax\(0, 1fr\)\)/);
});

test('mobile navigation follows the LootBar hierarchy with a three-item bottom dock', () => {
  const start = html.indexOf('<nav id="mobileBottomNav"');
  const end = html.indexOf('</nav>', start) + 6;
  const nav = html.slice(start, end);
  assert.equal((nav.match(/<svg\b/g) || []).length, 3);
  assert.match(nav, /data-mobile-target="tabWords"[\s\S]*?>Home</);
  assert.match(nav, /data-mobile-target="tabTopics"[\s\S]*?>Topics</);
  assert.match(nav, /data-mobile-target="tabBrowse"[\s\S]*?>Browse</);
  assert.match(css, /header-nav[\s\S]*?#tabBrowse/);
  assert.match(css, /header-search-row[\s\S]*?header-word-search/);
  assert.match(css, /market-shortcuts[\s\S]*?grid-template-columns: repeat\(3, minmax\(0,1fr\)\)/);
  assert.match(css, /#wordHistoryPanel[\s\S]*?display: none/);
  assert.match(css, /#mobileBottomNav[\s\S]*?grid-template-columns: repeat\(3,minmax\(0,1fr\)\)/);
  assert.match(html, /id="bokuWordShelf"[\s\S]*?Random Words/);
});

test('mobile theme uses LootBar-inspired charcoal surfaces and yellow accents, not teal', () => {
  assert.match(css, /--m2-bg: #171717/);
  assert.match(css, /--m2-surface: #222222/);
  assert.match(css, /--m2-raised: #2d2d2d/);
  assert.match(css, /--m2-gold: #ffcc24/);
  assert.doesNotMatch(css, /#10191c|#182528|#203135|#293e42|65,\s*151,\s*143|120,164,155|127,164,155|119,164,153/i);
});
