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

test('desktop workspace structure has one canonical grid definition and responsive override', () => {
  const canonical = html.match(/<style id="canonical-hybrid-workspace-layout">([\s\S]*?)<\/style>/);
  assert.ok(canonical, 'the canonical Hybrid Workspace stylesheet exists');
  assert.equal(
    [...canonical[1].matchAll(/body\.layout-hybrid\s*\{/g)].length,
    3,
    'one base grid and two responsive layout overrides define the workspace'
  );
  assert.doesNotMatch(
    html.replace(canonical[0], ''),
    /body\.layout-hybrid\s*\{/,
    'no competing desktop workspace root definitions remain elsewhere'
  );
  assert.match(canonical[1], /grid-template-areas:\s*"header header header" "left main side"/);
  for (const selector of ['> header', '> .layout-progress-panel', '> main', '> .layout-side-panel']) {
    assert.ok(canonical[1].includes('body.layout-hybrid ' + selector), selector + ' is assigned to the canonical workspace');
  }
  assert.doesNotMatch(html, /html:has\(body\.layout-hybrid\)\s*\{\s*zoom:/, 'workspace layout must not force browser zoom');
});


test('first proportion pass keeps both side panels blank but preserves their sizing surfaces', () => {
  const pass = html.match(/<style id="workspace-proportion-test-pass">([\\s\\S]*?)<\\/style>/);
  assert.ok(pass, 'the isolated proportion test pass exists');
  assert.match(pass[1], /--workspace-left-width:\\s*clamp\\(220px, 18vw, 300px\\)/);
  assert.match(pass[1], /--workspace-right-width:\\s*clamp\\(220px, 18vw, 300px\\)/);
  assert.match(pass[1], /\.layout-progress-panel > \\*/, 'left panel contents are visually blanked');
  assert.match(pass[1], /\.layout-side-panel > \\*/, 'right panel contents are visually blanked');
  assert.match(pass[1], /display:\\s*none\\s*!important/);
});

test('all desktop navigation destinations are visible in the top header', () => {
  const pass = html.match(/<style id="workspace-proportion-test-pass">([\\s\\S]*?)<\\/style>/);
  assert.ok(pass);
  for (const id of ['tabBuild', 'tabPartPractice', 'tabTransform', 'tabCheat']) {
    assert.match(html, new RegExp('id="' + id + '"[^>]*class="[^"]*hybrid-hidden-nav-control'));
  }
  assert.match(pass[1], /\.hybrid-hidden-nav-control\\s*\\{\\s*display:\\s*inline-flex\\s*!important/);
  assert.match(pass[1], /flex-wrap:\\s*wrap/);
  assert.match(pass[1], /justify-content:\\s*center/);
});
