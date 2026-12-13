const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

test('mobile navigation uses the complete top header navigator only', () => {
  const nav = html.match(/<div class="navtabs header-nav">([\\s\\S]*?)<\\/div><\\/div>/);
  assert.ok(nav, 'the header navigator exists');
  for (const id of ['tabWords', 'tabTopics', 'tabReading', 'tabBrowse', 'tabBuild', 'tabPartPractice', 'tabTransform', 'tabCheat', 'addToggle']) {
    assert.match(nav[1], new RegExp('id="' + id + '"'), id + ' must be available in the top navigator');
  }
  assert.doesNotMatch(html, /id="mobileBottomNav"/, 'the duplicate bottom navigation is removed');
  assert.doesNotMatch(html, /id="mobileMorePanel"/, 'the bottom More panel is removed');
  assert.match(html, /header \.header-nav\{display:block!important/, 'mobile CSS must show the header navigator');
  assert.match(html, /#layoutSidePanel,\.layout-side-panel\{display:none!important/, 'the redundant mobile Study Tools side panel is hidden');
  assert.match(html, /#settingsToggle\{display:inline-flex!important\}/, 'Settings remains accessible from the header on mobile');
});
