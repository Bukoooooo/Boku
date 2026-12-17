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

test('hero WordCard is visible only on Home and practice words use four desktop columns', async () => {
  const server = await startServer();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 1000 }, serviceWorkers: 'block' });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    const address = server.address();
    await page.addInitScript(() => {
      localStorage.setItem('simpleSpellingList.v1', JSON.stringify({
        selectedWordId: 's0',
        viewHistory: ['beautiful', 'different', 'important']
      }));
    });
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => document.body.classList.contains('layout-hybrid'));
    await page.waitForFunction(() => document.body.classList.contains('boku-home-view'));
    assert.equal(await page.locator('.boku-hero-autoplay-toggle').count(), 0, 'WordCard-only feature area has no unrelated promotional carousel controls');
    assert.equal(await page.locator('.hero-copy, .hero-art, .boku-hero-dots').count(), 0, 'the feature area contains no marketing copy or decorative carousel art');
    const stage = page.locator('.hero-wordcard-stage');
    assert.equal(await stage.evaluate(node => getComputedStyle(node).display), 'flex');
    const activeCard = page.locator('#featuredWordCard .word-card');
    await page.waitForFunction(() => document.querySelector('[data-hero-word-position]')?.textContent.trim() === '1 / 3');
    assert.match(await activeCard.innerText(), /beautiful/i, 'the first featured card comes from the most recent Viewing History word');
    await page.locator('[data-hero-word-next]').click();
    await page.waitForFunction(() => document.querySelector('[data-hero-word-position]')?.textContent.trim() === '2 / 3');
    assert.match(await activeCard.innerText(), /different/i, 'the next control rotates to the second recent history WordCard');
    await page.locator('[data-hero-word-next]').click();
    await page.waitForFunction(() => document.querySelector('[data-hero-word-position]')?.textContent.trim() === '3 / 3');
    assert.match(await activeCard.innerText(), /important/i, 'the third recent history WordCard is included');
    await page.locator('[data-hero-word-prev]').click();
    await page.waitForFunction(() => document.querySelector('[data-hero-word-position]')?.textContent.trim() === '2 / 3');
    const originalCardBox = await activeCard.boundingBox();
    await page.locator('#layoutCardWidth').evaluate(node => { node.value = '70'; node.dispatchEvent(new Event('input', { bubbles: true })); });
    await page.locator('#layoutCardHeight').evaluate(node => { node.value = '420'; node.dispatchEvent(new Event('input', { bubbles: true })); });
    const adjustedCardBox = await activeCard.boundingBox();
    assert.ok(adjustedCardBox.width < originalCardBox.width, 'WordCard width slider resizes the hero WordCard');
    assert.ok(adjustedCardBox.height > originalCardBox.height, 'WordCard height slider resizes the hero WordCard');
    assert.ok(await stage.boundingBox(), 'the featured WordCard has a measurable stage');

    for (const tabId of ['tabBrowse', 'tabTopics', 'tabReading', 'tabCollectionsHeader', 'tabBuild', 'tabTransform', 'tabCheat']) {
      await page.locator('#' + tabId).evaluate(node => node.click());
      await page.waitForFunction(() => document.querySelector('.boku-promo-shell')?.classList.contains('hidden'));
      assert.equal(await page.locator('#bokuWordShelf').evaluate(node => node.classList.contains('hidden')), true,
        'Boku Library shelf is hidden in ' + tabId);
      await page.locator('#tabWords').evaluate(node => node.click());
      await page.waitForFunction(() => document.body.classList.contains('boku-home-view'));
      assert.equal(await page.locator('#bokuWordShelf').evaluate(node => node.classList.contains('hidden')), false,
        'Boku Library shelf returns on Home after ' + tabId);
    }

    await page.locator('#tabPartPractice').evaluate(node => node.click());
    await page.waitForFunction(() => !document.body.classList.contains('boku-home-view'));
    assert.equal(await stage.evaluate(node => getComputedStyle(node).display), 'none');
    await page.locator('#practiceCategoryGrid [data-practice-group]').first().click();
    await page.waitForFunction(() => !document.getElementById('practiceWork').classList.contains('hidden') && document.querySelectorAll('#practiceWordList .practice-row').length > 0);
    const columns = await page.locator('#practiceWordList').evaluate(node => getComputedStyle(node).gridTemplateColumns.split(' ').length);
    assert.equal(columns, 4, 'desktop practice list has four columns');

    await page.setViewportSize({ width: 768, height: 1024 });
    await page.waitForFunction(() => matchMedia('(max-width: 950px)').matches && getComputedStyle(document.getElementById('practiceWordList')).gridTemplateColumns.split(' ').length === 2);
    const tabletColumns = await page.locator('#practiceWordList').evaluate(node => getComputedStyle(node).gridTemplateColumns.split(' ').length);
    assert.equal(tabletColumns, 2, 'tablet practice list has two columns');

    await page.setViewportSize({ width: 390, height: 844 });
    await page.waitForFunction(() => matchMedia('(max-width: 520px)').matches);
    const mobileColumns = await page.locator('#practiceWordList').evaluate(node => getComputedStyle(node).gridTemplateColumns.split(' ').length);
    assert.equal(mobileColumns, 1, 'mobile practice list has one column');

    await page.locator('#tabWords').evaluate(node => node.click());
    await page.waitForFunction(() => document.body.classList.contains('boku-home-view'));
    assert.notEqual(await stage.evaluate(node => getComputedStyle(node).display), 'none', 'hero WordCard remains visible after returning Home');
    for (const viewport of [{ width: 768, height: 1024 }, { width: 390, height: 844 }]) {
      await page.setViewportSize(viewport);
      await page.waitForFunction(width => matchMedia(width <= 520 ? '(max-width: 520px)' : '(max-width: 950px)').matches, viewport.width);
      const bounds = await stage.boundingBox();
      const carousel = await page.locator('.boku-hero-carousel').boundingBox();
      assert.ok(bounds.x >= carousel.x && bounds.x + bounds.width <= carousel.x + carousel.width + 1,
        'hero WordCard stays inside the banner at ' + viewport.width + 'px');
      assert.ok(bounds.y >= carousel.y && bounds.y + bounds.height <= carousel.y + carousel.height + 1,
        'hero WordCard stays inside the banner vertically at ' + viewport.width + 'px: stage=' + JSON.stringify(bounds) + ', carousel=' + JSON.stringify(carousel));
    }
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});
