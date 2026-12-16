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
    const relative = pathname === '/' ? 'index.html' : (pathname.startsWith('/') ? pathname.slice(1) : pathname);
    const filename = path.resolve(root, relative);
    if (!filename.startsWith(root + path.sep) && filename !== path.join(root, 'index.html')) {
      res.writeHead(403).end('Forbidden');
      return;
    }
    fs.readFile(filename, (error, data) => {
      if (error) return res.writeHead(404).end('Not found');
      const extension = path.extname(filename);
      res.writeHead(200, { 'Content-Type': extension === '.css' ? 'text/css' : extension === '.js' ? 'text/javascript' : extension === '.json' ? 'application/json' : 'text/html' });
      res.end(data);
    });
  });
  return new Promise(resolve => server.listen(0, '127.0.0.1', () => resolve(server)));
}

test('hero WordCard is visible only on Home and practice words use five desktop columns', async () => {
  const server = await startServer();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 1000 }, serviceWorkers: 'block' });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    const address = server.address();
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => document.body.classList.contains('layout-hybrid'));
    await page.waitForFunction(() => document.body.classList.contains('boku-home-view'));
    const autoplay = page.locator('.boku-hero-autoplay-toggle');
    assert.equal(await autoplay.getAttribute('aria-pressed'), 'false');
    await autoplay.click();
    assert.equal(await autoplay.getAttribute('aria-pressed'), 'true', 'pause control exposes its pressed state');
    assert.equal(await autoplay.getAttribute('aria-label'), 'Play automatic highlights');
    await autoplay.click();
    assert.equal(await autoplay.getAttribute('aria-pressed'), 'false', 'play control resumes automatic highlights');
    assert.equal(await autoplay.getAttribute('aria-label'), 'Pause automatic highlights');
    const stage = page.locator('.hero-wordcard-stage');
    assert.equal(await stage.evaluate(node => getComputedStyle(node).display), 'flex');
    const activeCard = page.locator('#featuredWordCard .word-card');
    const originalCardBox = await activeCard.boundingBox();
    await page.locator('#layoutCardWidth').evaluate(node => { node.value = '70'; node.dispatchEvent(new Event('input', { bubbles: true })); });
    await page.locator('#layoutCardHeight').evaluate(node => { node.value = '420'; node.dispatchEvent(new Event('input', { bubbles: true })); });
    const adjustedCardBox = await activeCard.boundingBox();
    assert.ok(adjustedCardBox.width < originalCardBox.width, 'WordCard width slider resizes the hero WordCard');
    assert.ok(adjustedCardBox.height > originalCardBox.height, 'WordCard height slider resizes the hero WordCard');
    const homeCopy = await page.locator('[data-hero-slide="0"] .hero-copy').boundingBox();
    const cardStage = await stage.boundingBox();
    assert.ok(homeCopy.x + homeCopy.width <= cardStage.x + 2, 'hero copy does not overlap the WordCard');

    await page.locator('#tabPartPractice').evaluate(node => node.click());
    await page.waitForFunction(() => !document.body.classList.contains('boku-home-view'));
    assert.equal(await stage.evaluate(node => getComputedStyle(node).display), 'none');
    await page.locator('#practiceCategoryGrid [data-practice-group]').first().click();
    await page.waitForFunction(() => !document.getElementById('practiceWork').classList.contains('hidden') && document.querySelectorAll('#practiceWordList .practice-row').length > 0);
    const columns = await page.locator('#practiceWordList').evaluate(node => getComputedStyle(node).gridTemplateColumns.split(' ').length);
    assert.equal(columns, 5, 'desktop practice list has five columns');

    await page.locator('#tabWords').evaluate(node => node.click());
    await page.waitForFunction(() => document.body.classList.contains('boku-home-view'));
    assert.equal(await stage.evaluate(node => getComputedStyle(node).display), 'flex');
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});
