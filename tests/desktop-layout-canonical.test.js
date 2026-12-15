const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const desktopBase = fs.readFileSync(path.join(root, 'styles', 'desktop-shell-base.css'), 'utf8');
const desktopProportions = fs.readFileSync(path.join(root, 'styles', 'desktop-shell-proportions.css'), 'utf8');
const controlPanel = fs.readFileSync(path.join(root, 'styles', 'control-panel.css'), 'utf8');
const responsiveOverrides = fs.readFileSync(path.join(root, 'styles', 'responsive-feature-overrides.css'), 'utf8');
const readingLibraryStyles = fs.readFileSync(path.join(root, 'styles', 'reading-library.css'), 'utf8');
const collectionStyles = fs.readFileSync(path.join(root, 'styles', 'collections.css'), 'utf8');
const collectionStudyStyles = fs.readFileSync(path.join(root, 'styles', 'collection-study.css'), 'utf8');
const practiceStyles = fs.readFileSync(path.join(root, 'styles', 'practice.css'), 'utf8');
const wordcardStyles = fs.readFileSync(path.join(root, 'styles', 'wordcard.css'), 'utf8');
const inlineStyles = [...html.matchAll(/<style\b[^>]*>([\s\S]*?)<\/style>/gi)]
  .map(match => match[1])
  .join('\n');
const allStyles = inlineStyles + '\n' + desktopBase + '\n' + desktopProportions + '\n' + controlPanel + '\n' + responsiveOverrides + '\n' + readingLibraryStyles + '\n' + collectionStyles + '\n' + collectionStudyStyles + '\n' + practiceStyles + '\n' + wordcardStyles;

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
  assert.doesNotMatch(allStyles, /body\.layout-(?:sidebar|sidebar-compact|three-panel|tabbed|command-center|modular-workspace|focus|floating|crypto-dashboard|wireframe)\b/);
  assert.match(allStyles, /body\.layout-hybrid\s*\{/);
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
  assert.match(html, /<link rel="stylesheet" href="\.\/styles\/desktop-shell-base\.css">/);
  assert.match(html, /<link rel="stylesheet" href="\.\/styles\/desktop-shell-proportions\.css">/);
  assert.match(html, /<link rel="stylesheet" href="\.\/styles\/control-panel\.css">/);
  assert.equal(
    [...desktopBase.matchAll(/body\.layout-hybrid\s*\{/g)].length,
    3,
    'one base grid and two responsive layout overrides define the workspace'
  );
  assert.doesNotMatch(
    allStyles.replace(desktopBase, ''),
    /body\.layout-hybrid\s*\{/,
    'no competing desktop workspace root definitions remain elsewhere'
  );
  assert.match(desktopBase, /grid-template-areas:\s*"header header header" "left main side"/);
  for (const selector of ['> header', '> .layout-progress-panel', '> main', '> .layout-side-panel']) {
    assert.ok(desktopBase.includes('body.layout-hybrid ' + selector), selector + ' is assigned to the canonical workspace');
  }
  assert.doesNotMatch(html, /html:has\(body\.layout-hybrid\)\s*\{\s*zoom:/, 'workspace layout must not force browser zoom');
});

test('desktop proportions keep both side panels blank and match the intended sizing', () => {
  assert.ok(desktopProportions.includes('--workspace-left-width: clamp(240px, 19vw, 360px)'));
  assert.ok(desktopProportions.includes('--workspace-right-width: clamp(240px, 19vw, 360px)'));
  assert.ok(desktopProportions.includes('body.layout-hybrid > .layout-progress-panel > *'));
  assert.ok(desktopProportions.includes('body.layout-hybrid > .layout-side-panel > *'));
  assert.ok(desktopProportions.includes('display: none !important'));
});

test('the shared control panel stylesheet remains available', () => {
  assert.ok(controlPanel.includes('persistent-desktop-control-panel'));
  assert.ok(controlPanel.includes('#headerControls'));
});

test('all desktop navigation destinations are visible in the top header', () => {
  for (const id of ['tabBuild', 'tabPartPractice', 'tabTransform', 'tabCheat']) {
    assert.match(html, new RegExp('id="' + id + '"[^>]*class="[^"]*hybrid-hidden-nav-control'));
  }
  assert.ok(desktopProportions.includes('body.layout-hybrid .hybrid-hidden-nav-control'));
  assert.ok(desktopProportions.includes('display: inline-flex !important'));
  assert.ok(desktopProportions.includes('flex-wrap: wrap'));
  assert.ok(desktopProportions.includes('justify-content: center'));
});

test('desktop WordCard column is narrower than the centre workspace with balanced gaps', () => {
  assert.match(desktopProportions, /@media\s*\(min-width:\s*601px\)/);
  assert.match(desktopProportions, /#wordHomeView \.home-primary\s*\{[\s\S]*?max-width:\s*920px/);
  assert.match(desktopProportions, /margin-left:\s*auto/);
  assert.match(desktopProportions, /margin-right:\s*auto/);
});
