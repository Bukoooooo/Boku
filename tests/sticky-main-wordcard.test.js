const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const http = require('node:http');
const { chromium } = require('playwright');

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
  assert.match(serviceWorker, /boku-dictionary-v213/);
  assert.ok(serviceWorker.includes("'./styles/sticky-main-wordcard.css'"));
});


test('Chromium keeps the desktop Main WordCard pinned during real page scrolling', async () => {
  const mime = { '.css': 'text/css; charset=utf-8', '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.json': 'application/json; charset=utf-8', '.webmanifest': 'application/manifest+json', '.png': 'image/png' };
  const server = http.createServer((req, res) => {
    const pathname = decodeURIComponent(new URL(req.url, 'http://127.0.0.1').pathname);
    const relative = pathname === '/' ? 'index.html' : pathname.replace(/^\\/+/, '');
    const filename = path.resolve(root, relative);
    if (!filename.startsWith(root + path.sep) && filename !== path.join(root, 'index.html')) {
      res.writeHead(403).end('Forbidden');
      return;
    }
    fs.readFile(filename, (error, data) => {
      if (error) return res.writeHead(404).end('Not found');
      res.writeHead(200, { 'Content-Type': mime[path.extname(filename)] || 'application/octet-stream' });
      res.end(data);
    });
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
    await page.goto('http://127.0.0.1:' + server.address().port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => document.body.classList.contains('layout-hybrid') &&
      document.querySelector('#featuredWordCard .word-card') && window.BokuBrowseBridge?.words?.length > 0, null, { timeout: 20000 });
    const before = await page.locator('.boku-promo-shell.boku-wordcard-only').evaluate(node => ({
      position: getComputedStyle(node).position,
      top: node.getBoundingClientRect().top,
      scrollHeight: document.documentElement.scrollHeight,
      viewportHeight: window.innerHeight
    }));
    assert.equal(before.position, 'sticky', 'Chromium computes sticky positioning on the featured Main WordCard');
    assert.ok(before.scrollHeight > before.viewportHeight + 300, 'the Home page has enough real content to scroll');
    await page.evaluate(() => window.scrollTo(0, 500));
    await page.waitForFunction(() => window.scrollY >= 400);
    const afterFirstScroll = await page.locator('.boku-promo-shell.boku-wordcard-only').evaluate(node => ({
      top: node.getBoundingClientRect().top,
      bottom: node.getBoundingClientRect().bottom,
      scrollY: window.scrollY
    }));
    assert.ok(afterFirstScroll.scrollY >= 400, 'the browser actually scrolled the document');
    assert.ok(Math.abs(afterFirstScroll.top - 10) <= 2,
      'the Main WordCard remains pinned 10px from the viewport top after scrolling: ' + JSON.stringify(afterFirstScroll));
    await page.evaluate(() => window.scrollTo(0, 900));
    await page.waitForFunction(() => window.scrollY >= 800);
    const afterSecondScroll = await page.locator('.boku-promo-shell.boku-wordcard-only').evaluate(node => ({
      top: node.getBoundingClientRect().top,
      scrollY: window.scrollY
    }));
    assert.ok(Math.abs(afterSecondScroll.top - 10) <= 2,
      'the Main WordCard remains pinned after deeper scrolling: ' + JSON.stringify(afterSecondScroll));
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});
