const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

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
