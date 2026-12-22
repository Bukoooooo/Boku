const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const css = fs.readFileSync(path.join(root, 'styles', 'mobile-visual-system.css'), 'utf8');
const responsiveCss = fs.readFileSync(path.join(root, 'styles', 'responsive-feature-overrides.css'), 'utf8');
const worker = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');

test('mobile visual system is linked after the fixed-card layer and cached offline', () => {
  assert.ok(html.indexOf('mobile-visual-system.css') > html.indexOf('mobile-fixed-card-system.css'));
  assert.ok(worker.includes("'./styles/mobile-visual-system.css'"));
});

test('mobile visual styling is scoped and leaves desktop layout untouched', () => {
  assert.match(css, /@media\s*\(max-width:\s*600px\)/);
  assert.match(css, /body\.mobile-layout-101-active/);
  assert.doesNotMatch(css, /body\.layout-hybrid/);
});

test('mobile navigation uses consistent inline SVG icons, not text-symbol placeholders', () => {
  const nav = html.slice(html.indexOf('<nav id="mobileBottomNav"'), html.indexOf('</nav>', html.indexOf('<nav id="mobileBottomNav"')) + 6);
  assert.equal((nav.match(/<svg\b/g) || []).length, 3);
  assert.doesNotMatch(nav, /<span class="nav-icon" aria-hidden="true">[^<]+<\/span>/);
});

test('mobile visual layer includes layered surfaces, focus states and reduced-motion support', () => {
  assert.match(css, /radial-gradient/);
  assert.match(css, /backdrop-filter/);
  assert.match(css, /:focus-visible/);
  assert.match(css, /prefers-reduced-motion/);
});

test('mobile page background keeps its layered gradients instead of being flattened by legacy overrides', () => {
  assert.match(responsiveCss, /body\.mobile-layout-101-active\s*\{[\s\S]*?background-image:[\s\S]*?radial-gradient/);
  assert.match(responsiveCss, /body\.mobile-layout-101-active main,[\s\S]*?background-color:transparent!important/);
  assert.doesNotMatch(responsiveCss, /html,body\.mobile-layout-101-active\s*\{[^}]*background-image:none!important/);
});

test('mobile home shortcuts use consistent inline SVG icons', () => {
  const start = html.indexOf('<nav class="market-shortcuts"');
  const end = html.indexOf('</nav>', start) + 6;
  const shortcuts = html.slice(start, end);
  assert.equal((shortcuts.match(/<svg\b/g) || []).length, 5);
  assert.doesNotMatch(shortcuts, /market-shortcut-icon[^>]*>[^<]+<\/span>/);
  assert.match(css, /\.market-shortcut-icon svg/);
});

test('mobile Home shortcuts use stacked title and subtitle copy beside SVG icons', () => {
  assert.match(css, /\.market-shortcuts \.market-shortcut-copy\s*\{[\s\S]*?flex-direction: column/);
  assert.match(css, /\.market-shortcuts \.market-shortcut\s*\{[\s\S]*?width: 100%/);
});

test('mobile shortcut and dock icons use a restrained multi-colour accent palette', () => {
  assert.match(css, /market-shortcuts \.market-shortcut:nth-child\(1\).*?#55c9d9/s);
  assert.match(css, /market-shortcuts \.market-shortcut:nth-child\(2\).*?#69d6b0/s);
  assert.match(css, /market-shortcuts \.market-shortcut:nth-child\(3\).*?#e9bd68/s);
  assert.match(css, /#mobileBottomNav button:nth-child\(4\).*?#7eafff/s);
  assert.match(css, /#mobileBottomNav button:nth-child\(5\).*?#e7a875/s);
});

test('mobile Home shortcuts fit above the fixed bottom dock in two compact columns', () => {
  assert.match(css, /grid-template-columns: repeat\(2, minmax\(0, 1fr\)\)/);
  assert.match(css, /min-height: 46px !important/);
});

test('mobile global search moves below the Main WordCard and hides in Browse', () => {
  assert.match(html, /const searchRow=body\.querySelector\('\.header-search-row'\)/);
  assert.match(html, /if\(searchRow&&header&&searchRow\.parentElement!==header\)header\.appendChild\(searchRow\)/);
  assert.match(html, /function showWordBrowse\(\)[\s\S]*?header-search-row'\)\?\.classList\.add\('hidden'\)/);
  assert.match(html, /function showWordHome\(\)[\s\S]*?header-search-row'\)\?\.classList\.remove\('hidden'\)/);
});


test('mobile theme uses rich midnight-glass surfaces and refined multi-colour icon treatment', () => {
  assert.match(css, /#07121d 0%, #0b1b29 48%, #0a1b20 100%/);
  assert.match(css, /rgba\(111, 193, 192, \.27\)/);
  assert.match(css, /drop-shadow\(0 1px 4px currentColor\)/);
  assert.match(css, /#66d9e6/);
  assert.match(css, /#79e0bb/);
  assert.match(css, /#f0c878/);
  assert.match(css, /#91baff/);
  assert.match(css, /#f0ad82/);
});


test('mobile featured Main WordCard fills its fixed frame without a black carousel slab', () => {
  assert.match(css, /\.boku-wordcard-carousel \.boku-hero-carousel,[\s\S]*?background: transparent !important/);
  assert.match(css, /\.boku-wordcard-carousel #featuredWordCard\s*\{[\s\S]*?width: 100% !important/);
  assert.match(css, /\.boku-wordcard-carousel #featuredWordCard \.boku-wordcard-stack-layer\.is-front > \.word-card/);
});


test('mobile featured WordCard promo shell has no legacy dark backdrop', () => {
  assert.match(css, /\.boku-promo-shell\.boku-wordcard-only,[\s\S]*?background-color: transparent !important/);
  assert.match(css, /\.boku-promo-shell\.boku-wordcard-only::before,[\s\S]*?display: none !important/);
});


test('mobile-only home correction removes Random Words and restores a landscape Main WordCard', () => {
  const mobileRules = css.slice(css.lastIndexOf('/* Mobile-only correction:'));
  assert.match(mobileRules, /@media \(max-width: 600px\)/);
  assert.match(mobileRules, /#bokuWordShelf\s*\{\s*display: none !important/);
  assert.match(mobileRules, /--mobile-main-card-height: 270px/);
  assert.match(mobileRules, /#addWordAction\s*\{[\s\S]*?position: static !important/);
  assert.doesNotMatch(mobileRules, /body\.layout-hybrid/);
});
