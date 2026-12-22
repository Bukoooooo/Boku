const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8') + '\n' +
  fs.readFileSync(path.join(__dirname, '..', 'styles', 'responsive-feature-overrides.css'), 'utf8') + '\n' +
  fs.readFileSync(path.join(__dirname, '..', 'styles', 'mobile-shell-presentation.css'), 'utf8') + '\n' +
  fs.readFileSync(path.join(__dirname, '..', 'styles', 'navigation.css'), 'utf8') + '\n' +
  fs.readFileSync(path.join(__dirname, '..', 'styles', 'browse-shared.css'), 'utf8');
const browse = fs.readFileSync(path.join(__dirname, '..', 'browse-topics.js'), 'utf8');
const desktopBrowse = fs.readFileSync(path.join(__dirname, '..', 'desktop-browse.js'), 'utf8');
const mobileBrowseStyles = fs.readFileSync(path.join(__dirname, '..', 'styles', 'mobile-browse.css'), 'utf8');
const mobileBrowseFixStyles = fs.readFileSync(path.join(__dirname, '..', 'styles', 'mobile-browse-familytree-fix.css'), 'utf8');
const mobileBrowseRefinements = fs.readFileSync(path.join(__dirname, '..', 'styles', 'mobile-browse-refinements.css'), 'utf8');

test('MobileLayOut101 remains the single default mobile workspace', () => {
  const start = html.indexOf('<div id="MobileLayOut101"');
  const end = html.indexOf('</div>\n</main>', start);
  assert.ok(start >= 0 && end > start);
  const workspace = html.slice(start, end);
  for (const id of ['cryptoDashboardHome', 'wordSection', 'topicsSection', 'collectionsSection', 'readingSection', 'buildSection', 'partPracticeSection', 'transformSection', 'cheatSection', 'wordList']) {
    assert.ok(workspace.includes('id="' + id + '"'), id + ' remains in the workspace');
  }
  assert.match(html, /#MobileLayOut101\.mobile-layout-101\{[\s\S]*?display:flex!important/);
});

test('the Browse header destination and three-item mobile dock remain available', () => {
  assert.ok(html.includes('id="tabBrowse"'));
  assert.match(html, /<nav id="mobileBottomNav" class="mobile-bottom-nav"/);
  const bottomStart = html.indexOf('<nav id="mobileBottomNav"');
  const bottomEnd = html.indexOf('</nav>', bottomStart);
  const bottomNav = html.slice(bottomStart, bottomEnd);
  for (const id of ['tabWords', 'tabTopics', 'tabBrowse']) {
    assert.ok(bottomNav.includes('data-mobile-target="' + id + '"'), id + ' remains reachable from the mobile dock');
  }
  assert.equal((bottomNav.match(/data-mobile-target=/g) || []).length, 3);
  assert.match(html, /id="tabTopics"/);
  assert.match(html, /id="tabReading"/);
});

test('Browse owns one search field with its category selector and swipeable alphabet', () => {
  const panelStart = html.indexOf('<section id="wordBrowsePanel"');
  const panelEnd = html.indexOf('<section id="topicsSection"', panelStart);
  assert.ok(panelStart >= 0 && panelEnd > panelStart);
  const panel = html.slice(panelStart, panelEnd);
  const toolbar = panel.indexOf('id="wordToolbar"');
  const search = panel.indexOf('id="search"');
  const category = panel.indexOf('id="filter"');
  const alphabet = panel.indexOf('id="browseAlphabet"');
  assert.ok(toolbar >= 0 && search > toolbar && category > search && alphabet > category);
  assert.equal((html.match(/id="search"/g) || []).length, 1, 'there is only one Browse search input');
  assert.match(html, /#wordBrowsePanel \.browse-alphabet\{[^}]*flex-wrap:nowrap[^}]*overflow-x:auto[^}]*touch-action:pan-x/);
});

test('Create list controls appear before the Browse results and pagination', () => {
  const panelStart = html.indexOf('<section id="wordBrowsePanel"');
  const panelEnd = html.indexOf('<section id="topicsSection"', panelStart);
  const panel = html.slice(panelStart, panelEnd);
  const search = panel.indexOf('id="wordToolbar"');
  const create = panel.indexOf('id="collectionAddSelected"');
  const pages = panel.indexOf('id="wordPagination"');
  const list = panel.indexOf('id="wordList"');
  assert.ok(search >= 0 && create > search && list > create && pages > list);
  assert.match(panel, /Create a list from selected words/);
  assert.match(html, /#wordBrowsePanel \.browse-create-list\{display:block;width:100%/);
});

test('Desktop and mobile Browse both use SecondaryWordCardViewer cards', () => {
  assert.match(browse, /function initialize\(\)/);
  assert.match(browse, /media\.addEventListener\('change'/);
  assert.match(browse, /window\.BokuMobileBrowseRender = renderBrowse/);
  assert.match(html, /id="browseAlphabet"/);
  assert.match(html, /id="wordPagination"/);
  assert.match(desktopBrowse, /class="boku-shelf-card secondary-card-view" data-secondary-card-view="true"/);
  assert.match(desktopBrowse, /bridge\.renderCard\(item\)/);
  assert.match(browse, /bridge\(\)\.renderCard\(item, \{ definitionPreviewLimit: 80 \}\)/);
  assert.match(browse, /class="boku-shelf-card secondary-card-view"/);
  assert.match(browse, /data-collection-select=/);
  assert.match(browse, /bridge\(\)\.bindCardActions\(list\)/);
});
test('Mobile Browse keeps its own filters, alphabet, paging, and selection hooks', () => {
  assert.match(browse, /search\?\.addEventListener\('input'/);
  assert.match(browse, /category\?\.addEventListener\('change'/);
  assert.match(browse, /letterNav\?\.addEventListener\('click'/);
  assert.match(browse, /pageNav\?\.addEventListener\('click'/);
  assert.match(browse, /listRoot\?\.addEventListener\('click'/);
  assert.match(browse, /document\.addEventListener\('boku:app-render', renderBrowse\)/);
});

test('Browse selection uses the shared collection Set and updates the create-list button', () => {
  assert.match(browse, /bridge\(\)\.collectionSelection/);
  assert.match(browse, /data-collection-select=/);
  
  assert.match(html, /id="collectionAddSelected" class="primary browse-create-list" disabled/);
  assert.match(html, /collectionAddSelected'\)\.addEventListener\('click',\(\)=>openCollectionPicker\(\[\.\.\.collectionSelection\]\)\)/);
});

test('the Home header search is hidden while Browse is active', () => {
  assert.match(html, /body\.browse-view-active \.header-search-row\{display:none!important\}/);
  assert.match(browse, /classList\.add\('browse-view-active', 'mobile-browse-active'\)/);
  assert.match(browse, /classList\.remove\('browse-view-active', 'mobile-browse-active'\)/);
});

test('Vocabulary Topics remains available after the Browse rewrite', () => {
  assert.match(browse, /function showTopics\(\)/);
  assert.match(browse, /function renderTopics\(\)/);
  assert.match(browse, /document\.getElementById\('tabTopics'\)\?\.addEventListener\('click', showTopics\)/);
});


test('mobile Browse alphabet stays a compact horizontally swipeable strip', () => {
  assert.match(html, /#wordToolbar\.toolbar\.separated:not\(\.hidden\)\{[\s\S]*?display:block!important;width:100%/);
  assert.match(html, /#wordBrowsePanel \.browse-alphabet\{[\s\S]*?flex-flow:row nowrap!important/);
  assert.match(html, /#wordBrowsePanel \.browse-alphabet\{[\s\S]*?overflow-x:auto!important/);
  assert.match(html, /#wordBrowsePanel \.browse-alphabet button\{[\s\S]*?flex:0 0 32px!important/);
  assert.match(html, /#wordBrowsePanel \.browse-alphabet\{[\s\S]*?max-width:100%/);
});

test('mobile Browse and the full page keep the layered active theme background while scrolling', () => {
  assert.match(html, /html\{[\s\S]*?background-color:var\(--bg\)!important/);
  assert.match(html, /body\.mobile-layout-101-active\{[\s\S]*?background-image:[\s\S]*?radial-gradient/);
  assert.match(html, /body\.mobile-layout-101-active main,[\s\S]*?#wordBrowsePanel\{[\s\S]*?background-color:transparent!important/);
});


// Both Browse renderers use secondary cards, with compact two-column mobile layout.

test('mobile Browse refinements cannot affect desktop or non-mobile layouts', () => {
  const cleanCss = mobileBrowseRefinements.replace(/\/\*[\s\S]*?\*\//g, '');
  assert.match(cleanCss, /^\s*@media\s*\(max-width\s*:\s*600px\)\s*\{/);
  const selectors = [...cleanCss.matchAll(/([^{}]+)\{/g)]
    .map(match => match[1].trim())
    .filter(selector => !selector.startsWith('@media'));
  assert.ok(selectors.length > 0, 'mobile Browse refinement selectors are present');
  for (const group of selectors) {
    for (const selector of group.split(',')) {
      assert.match(selector.trim(), /^body\.mobile-layout-101-active(?:[.#\s:]|$)/, selector.trim());
    }
  }
});

test('Mobile Browse uses the compact two-column SecondaryWordCard grid', () => {
  assert.ok(mobileBrowseStyles, 'the legacy mobile Browse stylesheet remains present');
  assert.match(mobileBrowseFixStyles, /grid-template-columns: repeat\(2, minmax\(0, 1fr\)\) !important/);
  assert.match(mobileBrowseFixStyles, /grid-auto-rows: 120px/);
  assert.match(browse, /bridge\(\)\.renderCard\(item, \{ definitionPreviewLimit: 80 \}\)/);
  assert.match(browse, /class="boku-shelf-card secondary-card-view"/);
  assert.match(desktopBrowse, /class="boku-shelf-card secondary-card-view" data-secondary-card-view="true"/);
});
