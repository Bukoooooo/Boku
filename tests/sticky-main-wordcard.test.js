const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.join(__dirname, '..');
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
const stickyStyles = fs.readFileSync(path.join(root, 'styles', 'sticky-main-wordcard.css'), 'utf8');

test('the sticky Main WordCard stylesheet is loaded after the existing layout styles', () => {
  const link = '<link rel="stylesheet" href="./styles/sticky-main-wordcard.css">';
  assert.ok(html.includes(link), 'sticky stylesheet is linked from index.html');
  assert.ok(html.indexOf(link) > html.indexOf('./styles/mobile-browse-home-separation.css'));
});

test('desktop Main WordCard stays pinned near the top while the Home workspace scrolls', () => {
  assert.match(stickyStyles, /@media\s*\(min-width:\s*951px\)/);
  assert.match(stickyStyles, /grid-template-rows:\s*auto auto\s*!important/);
  assert.match(stickyStyles, /body\.layout-hybrid > main\s*\{[^}]*overflow:\s*visible\s*!important/s);
  assert.match(stickyStyles, /body\.layout-hybrid \.boku-promo-shell\.boku-wordcard-only\s*\{[^}]*position:\s*sticky\s*!important/s);
  assert.match(stickyStyles, /top:\s*10px\s*!important/);
  assert.match(stickyStyles, /z-index:\s*40\s*!important/);
  assert.match(stickyStyles, /align-self:\s*start\s*!important/);
});

test('the sticky treatment is desktop-only and leaves the mobile card layout untouched', () => {
  assert.doesNotMatch(stickyStyles, /@media\s*\(max-width:\s*600px\)[\s\S]*?position:\s*sticky/);
  assert.match(stickyStyles, /Desktop only:[\s\S]*?consume too much of the available reading area/);
});

test('the service worker refreshes its cache and precaches the sticky stylesheet', () => {
  const serviceWorker = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');
  assert.match(serviceWorker, /boku-dictionary-v212/);
  assert.ok(serviceWorker.includes("'./styles/sticky-main-wordcard.css'"));
});
