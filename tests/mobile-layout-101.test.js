const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');
const browseTopics = fs.readFileSync(path.join(__dirname, '..', 'browse-topics.js'), 'utf8');

test('MobileLayOut101 is the single default mobile workspace', () => {
  const start = html.indexOf('<div id="MobileLayOut101"');
  const end = html.indexOf('</div>\n</main>', start);
  assert.ok(start >= 0 && end > start, 'the dedicated mobile workspace wraps the main app content');
  const workspace = html.slice(start, end);
  for (const id of ['cryptoDashboardHome', 'wordSection', 'topicsSection', 'collectionsSection', 'readingSection', 'buildSection', 'partPracticeSection', 'transformSection', 'cheatSection', 'wordList']) {
    assert.ok(workspace.includes('id="' + id + '"'), id + ' remains inside the new workspace');
  }
  assert.match(html, /function syncLayoutForViewport\(\)\{const isMobile=!!mobileLayoutQuery\.matches;document\.body\.classList\.toggle\('mobile-layout-101-active',isMobile\);\$\('layout'\)\.disabled=isMobile;\$\('layout'\)\.value=applyLayout\(isMobile\?'top':\(saved\.layout\|\|'top'\)\);\}/);
  assert.match(html, /if\(mobileLayoutQuery\.matches\)\{\$\('layout'\)\.value='top';applyLayout\('top'\);return;\}/, 'mobile users cannot switch to legacy layouts');
  assert.match(html, /#headerControls \.field:has\(#layout\)\{display:none!important\}/, 'the layout selector is removed from mobile settings');
  assert.match(html, /#layoutProgressPanel,[\s\S]*?#layoutSidePanel,[\s\S]*?#cryptoDashboardRail,[\s\S]*?display:none!important/, 'legacy progress and Study Tools rails are removed from mobile flow');
  assert.match(html, /#MobileLayOut101\.mobile-layout-101\{[\s\S]*?display:flex!important/, 'the new mobile workspace has its own layout rules');
});

test('desktop layout options remain available outside the mobile workspace', () => {
  assert.match(html, /<select id="layout">[\s\S]*?<option value="three-panel">[\s\S]*?<option value="hybrid">/, 'desktop layout options remain intact');
});


test('MobileLayOut101 keeps the Study Tools side panel hidden and uses the dedicated bottom navigation', () => {
  assert.match(html, /#layoutSidePanel,\.layout-side-panel\{display:none!important\}/, 'the redundant Study Tools side panel stays hidden');
  assert.match(html, /<nav id="mobileBottomNav" class="mobile-bottom-nav"/, 'the dedicated mobile navigation bar is present');
  assert.match(html, /#mobileBottomNav\.mobile-bottom-nav\{[\s\S]*?position:fixed!important[\s\S]*?bottom:0!important/, 'the bottom navigation is fixed to the phone viewport');
});


test('Vocabulary Topics explicitly renders when its tab is selected', () => {
  assert.match(browseTopics, /document\.getElementById\('tabTopics'\)\.addEventListener\('click',showTopics\)/);
  assert.match(browseTopics, /function showTopics\(\)[\s\S]*?renderTopics\(\)/);
});

test('Browse selection styling is driven by the persistent selection Set', () => {
  assert.match(browseTopics, /const selected=window\.BokuBrowseBridge\.collectionSelection\.has\(input\.dataset\.collectionSelect\);[\s\S]*?row\.classList\.toggle\('is-selected',selected\)/);
});


test('Mobile Browse never substitutes WordCards for the compact word list', () => {
  assert.ok(browseTopics.includes('try{renderAlphabeticalBrowse()}'));
  assert.ok(browseTopics.includes('The word list could not be displayed.'));
  assert.equal(browseTopics.includes('keeping the original WordCards visible'), false);
  assert.equal(browseTopics.includes('root.querySelectorAll(".word-card").forEach(card=>{card.style.display="block"})'), false);
});


test('Browse tab opens the Browse view instead of rendering into a hidden panel', () => {
  assert.match(browseTopics, /setTimeout\(\(\)=>\{[\s\S]*?showWordBrowse\(\);[\s\S]*?renderAlphabeticalBrowse\(\);[\s\S]*?\},0\)/);
  assert.match(html, /function showWordBrowse\(\)[\s\S]*?wordBrowsePanel'\)\.classList\.remove\('hidden'\)/);
});

test('Browse uses compact word rows with independent multi-select buttons, never WordCards', () => {
  assert.match(browseTopics, /class="browse-word-select-button[\s\S]*?data-collection-select=/);
  assert.match(browseTopics, /selected\.has\(key\)\)selected\.delete\(key\);else selected\.add\(key\)/);
  assert.match(browseTopics, /row\.classList\.toggle\('is-selected',selected\)/);
  assert.match(html, /#wordBrowsePanel #wordList \.browse-word-select-button/);
  assert.match(html, /collectionSelectPage'\)\.addEventListener\('click',\(\)=>\{document\.querySelectorAll\('#wordList \[data-collection-select\]'\)\.forEach\(button=>collectionSelection\.add\(button\.dataset\.collectionSelect\)\)/);
});


test('Browse uses native multi-select checkboxes and a single-column word list', () => {
  assert.match(browseTopics, /type="checkbox" data-collection-select=/);
  assert.match(browseTopics, /collectionSelection\.has\(input\.dataset\.collectionSelect\)/);
  assert.match(html, /#wordBrowsePanel #wordList\{display:grid!important;grid-template-columns:1fr!important\}/);
  assert.match(html, /#wordBrowsePanel #wordList \.browse-word-checkbox input/);
});
