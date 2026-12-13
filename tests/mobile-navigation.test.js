const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

test('mobile navigation keeps four primary tabs at the top and remaining tools in the bottom bar', () => {
  const navStart = html.indexOf('<div class="navtabs header-nav">');
  const navEnd = html.indexOf('</div></div>', navStart);
  assert.ok(navStart >= 0 && navEnd > navStart, 'the header navigator exists');
  const nav = html.slice(navStart, navEnd);
  for (const id of ['tabWords', 'tabTopics', 'tabReading', 'tabBrowse']) {
    assert.ok(nav.includes('id="' + id + '"'), id + ' must remain in the top navigator');
  }
  for (const id of ['tabBuild', 'tabPartPractice', 'tabTransform', 'tabCheat']) {
    assert.ok(nav.includes('id="' + id + '"'), id + ' remains a real destination');
    assert.match(html, new RegExp('header \\\.header-nav #' + id + '\\\\{display:none!important\\\\}'), id + ' is moved out of the top row on mobile');
  }
  assert.match(html, /<nav id="mobileBottomNav" class="mobile-bottom-nav"/, 'the mobile bottom navigation exists');
  for (const id of ['tabBuild', 'tabPartPractice', 'tabTransform', 'tabCheat']) {
    assert.ok(html.includes('data-mobile-target="' + id + '"'), id + ' is reachable from the bottom bar');
  }
  assert.match(html, /data-mobile-action="add"/, 'Add Word is accessible from the bottom bar');
  assert.match(html, /data-mobile-action="settings"/, 'Settings is accessible from the bottom bar');
  assert.match(html, /#layoutSidePanel,\.layout-side-panel\{display:none!important/, 'the mistaken Study Tools dock is removed');
  assert.match(html, /#mobileBottomNav\.mobile-bottom-nav\{\s*display:grid!important/, 'the bottom bar is visible on mobile');
  assert.match(html, /if\(button\.dataset\.mobileAction==='add'\)/, 'Add Word invokes the existing Add Word control');
  assert.match(html, /if\(button\.dataset\.mobileAction==='settings'\)/, 'Settings invokes the existing Settings control');
});
