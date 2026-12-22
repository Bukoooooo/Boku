const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const test = require('node:test');
const { chromium } = require('playwright');

const root = path.join(__dirname, '..');
function startServer() {
  const server = http.createServer((req, res) => {
    const pathname = decodeURIComponent(new URL(req.url, 'http://127.0.0.1').pathname);
    const relative = pathname === '/' ? 'index.html' : pathname.replace(/^\/+/, '');
    const filename = path.resolve(root, relative);
    if (!filename.startsWith(root + path.sep) && filename !== path.join(root, 'index.html')) {
      res.writeHead(403).end('Forbidden'); return;
    }
    fs.readFile(filename, (error, data) => {
      if (error) { res.writeHead(404).end('Not found'); return; }
      const ext = path.extname(filename);
      const mime = ext === '.css' ? 'text/css; charset=utf-8' : ext === '.js' ? 'text/javascript; charset=utf-8' : ext === '.json' ? 'application/json' : ext === '.png' ? 'image/png' : 'text/html; charset=utf-8';
      res.writeHead(200, { 'Content-Type': mime }); res.end(data);
    });
  });
  return new Promise(resolve => server.listen(0, '127.0.0.1', () => resolve(server)));
}

test('mobile Home uses a restrained Browse header and swipe-paged compact word shelves', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, serviceWorkers: 'block' });
    const page = await context.newPage();
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => document.querySelectorAll('#bokuWordShelfGrid .mobile-swipe-page .boku-shelf-card').length > 0);
    const header = await page.evaluate(() => {
      const browse = document.querySelector('#tabBrowse');
      const search = document.querySelector('.header-search-row');
      const headerRect = document.querySelector('header').getBoundingClientRect();
      const searchRect = search.getBoundingClientRect();
      return {
        browseFont: parseFloat(getComputedStyle(browse).fontSize),
        browseWidth: browse.getBoundingClientRect().width,
        searchPosition: getComputedStyle(search).position,
        searchInsideHeader: searchRect.top >= headerRect.top && searchRect.bottom <= headerRect.bottom
      };
    });
    assert.ok(header.browseFont <= 18, 'Browse is a modest text navigation label, not an oversized heading');
    assert.ok(header.browseWidth < 120, 'Browse remains a compact clickable text target');
    assert.equal(header.searchPosition, 'static', 'search remains in normal document flow');
    assert.equal(header.searchInsideHeader, true, 'search sits directly under Browse inside the header');

    const shelf = await page.evaluate(() => {
      const viewport = document.querySelector('#bokuWordShelfGrid > .mobile-swipe-viewport');
      const pages = [...viewport.children];
      const first = pages[0].querySelector('.boku-shelf-card');
      return {
        pages: pages.length,
        cardsPerPage: pages.map(p => p.querySelectorAll('.boku-shelf-card').length),
        cardHeight: first.getBoundingClientRect().height,
        swipeEnabled: getComputedStyle(viewport).scrollSnapType.includes('x')
      };
    });
    assert.ok(shelf.pages >= 2, 'Random Words are divided into multiple pages');
    assert.ok(shelf.cardsPerPage.every(count => count <= 4), 'each Random Words page contains at most four cards');
    assert.equal(shelf.cardHeight, 120, 'Random Words use the compact SecondaryWordCard height');
    assert.equal(shelf.swipeEnabled, true, 'Random Words support horizontal snap swiping');

    const shelfWords = page.locator('#bokuWordShelfGrid .boku-shelf-card .word-open');
    for (let i = 0; i < Math.min(6, await shelfWords.count()); i++) await shelfWords.nth(i).click();
    await page.waitForFunction(() => document.querySelectorAll('#wordHistoryList .mobile-swipe-page .secondary-card-view').length >= 4);
    const history = await page.evaluate(() => {
      const viewport = document.querySelector('#wordHistoryList > .mobile-swipe-viewport');
      return {
        pages: viewport.children.length,
        cards: [...viewport.children].reduce((sum, page) => sum + page.querySelectorAll('.secondary-card-view').length, 0),
        cardHeight: viewport.querySelector('.secondary-card-view').getBoundingClientRect().height,
        swipeEnabled: getComputedStyle(viewport).scrollSnapType.includes('x')
      };
    });
    assert.ok(history.pages >= 2, 'Viewing History is divided into multiple swipe pages');
    assert.ok(history.cards >= 1, 'Viewing History retains opened words');
    assert.equal(history.cardHeight, 120, 'Viewing History uses compact SecondaryWordCards');
    assert.equal(history.swipeEnabled, true, 'Viewing History supports horizontal snap swiping');
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});


test('service worker refreshes the mobile Home cache and precaches pagination', () => {
  const serviceWorker = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');
  assert.match(serviceWorker, /boku-dictionary-v209/, 'cache version is incremented so existing devices install the updated assets');
  assert.match(serviceWorker, /\.\/mobile-home-pagination\.js/, 'mobile pagination script is precached for reliable loading');
});
