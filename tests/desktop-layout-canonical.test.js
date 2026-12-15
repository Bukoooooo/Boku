const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const html = fs.readFileSync(path.join(__dirname, '..', 'index.html'), 'utf8');

test('Hybrid Workspace is the only selectable desktop layout', () => {
  const layoutSelect = html.match(/<select id="layout"[^>]*>([\s\S]*?)<\/select>/);
  assert.ok(layoutSelect, 'the layout setting remains available');
  assert.deepEqual(
    [...layoutSelect[1].matchAll(/<option value="([^"]+)">/g)].map(match => match[1]),
    ['hybrid'],
    'only Hybrid Workspace can be selected'
  );
});

test('legacy desktop layout implementations are removed from active CSS', () => {
  const styles = [...html.matchAll(/<style\b[^>]*>([\s\S]*?)<\/style>/gi)]
    .map(match => match[1])
    .join('\n');
  assert.doesNotMatch(styles, /body\.layout-(?:sidebar|sidebar-compact|three-panel|tabbed|command-center|modular-workspace|focus|floating|crypto-dashboard|wireframe)\b/);
  assert.match(styles, /body\.layout-hybrid\s*\{/);
});

test('desktop always applies Hybrid Workspace and migrates old saved layout choices', () => {
  assert.match(html, /function applyLayout\(\)\{[\s\S]*?if\(!mobileLayoutQuery\.matches\)document\.body\.classList\.add\('layout-hybrid'\)/);
  assert.match(html, /saved\.layout='hybrid'/);
  assert.match(html, /function syncLayoutForViewport\(\)[\s\S]*?applyLayout\(\)/);
  assert.doesNotMatch(html, /applyLayout\(isMobile\?'top'/);
});

test('MobileLayOut101 remains independent of the desktop layout class', () => {
  assert.match(html, /<div id="MobileLayOut101" class="mobile-layout-101"/);
  assert.match(html, /document\.body\.classList\.toggle\('mobile-layout-101-active',isMobile\)/);
  assert.match(html, /if\(!mobileLayoutQuery\.matches\)document\.body\.classList\.add\('layout-hybrid'\)/);
});
