const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const desktopBase = fs.readFileSync(path.join(root, 'styles', 'desktop-shell-base.css'), 'utf8');
const desktopControls = fs.readFileSync(path.join(root, 'styles', 'desktop-shell-controls.css'), 'utf8');
const allStyles = [...html.matchAll(/<style\\b[^>]*>([\\s\\S]*?)<\\/style>/gi)].map(match => match[1]).join('\\n') + '\\n' + desktopBase + '\\n' + desktopControls;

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
    [...canonical.matchAll(/body\.layout-hybrid\s*\{/g)].length,
    3,
    'one base grid and two responsive layout overrides define the workspace'
  );
  assert.doesNotMatch(
    allStyles.replace(canonical, ''),
    /body\.layout-hybrid\s*\{/,
    'no competing desktop workspace root definitions remain elsewhere'
  );
  assert.match(canonical[1], /grid-template-areas:\s*"header header header" "left main side"/);
  for (const selector of ['> header', '> .layout-progress-panel', '> main', '> .layout-side-panel']) {
    assert.ok(canonical[1].includes('body.layout-hybrid ' + selector), selector + ' is assigned to the canonical workspace');
  }
  assert.doesNotMatch(html, /html:has\(body\.layout-hybrid\)\s*\{\s*zoom:/, 'workspace layout must not force browser zoom');
});


test('reference proportion pass keeps both side panels blank and matches the intended wider sizing', () => {
  const pass = desktopControls;
  assert.ok(pass.includes('workspace-proportion-test-pass'), 'the extracted desktop control stylesheet exists');
  assert.ok(pass.includes('--workspace-left-width: clamp(240px, 19vw, 360px)'));
  assert.ok(pass.includes('--workspace-right-width: clamp(240px, 19vw, 360px)'));
  assert.ok(pass.includes('body.layout-hybrid > .layout-progress-panel > *'));
  assert.ok(pass.includes('body.layout-hybrid > .layout-side-panel > *'));
  assert.ok(pass.includes('display: none !important'));
});

test('all desktop navigation destinations are visible in the top header', () => {
  const pass = desktopControls;
  for (const id of ['tabBuild', 'tabPartPractice', 'tabTransform', 'tabCheat']) {
    assert.match(html, new RegExp('id="' + id + '"[^>]*class="[^"]*hybrid-hidden-nav-control'));
  }
  assert.ok(pass.includes('body.layout-hybrid .hybrid-hidden-nav-control'));
  assert.ok(pass.includes('display: inline-flex !important'));
  assert.ok(pass.includes('flex-wrap: wrap'));
  assert.ok(pass.includes('justify-content: center'));
});

test('desktop WordCard column is narrower than the centre workspace with balanced gaps', () => {
  const pass = desktopControls;
  assert.ok(pass.includes('desktop-wordcard-width-test'), 'the extracted WordCard width rules exist');
  assert.match(pass, /@media\s*\(min-width:\s*601px\)/);
  assert.match(pass, /#wordHomeView \.home-primary\s*\{[\s\S]*?max-width:\s*920px/);
  assert.match(pass, /margin-left:\s*auto/);
  assert.match(pass, /margin-right:\s*auto/);
});
