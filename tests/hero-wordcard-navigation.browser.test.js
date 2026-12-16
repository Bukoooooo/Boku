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
      res.writeHead(200).end(data);
    });
  });
  return new Promise(resolve => server.listen(0, '127.0.0.1', () => resolve(server)));
}

test('three WordCards form a depth carousel and clicking either visible tail brings it to the centre', async () => {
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
    const stage = page.locator('#featuredWordStage');
    await page.waitForFunction(() => document.querySelectorAll('.boku-wordcard-carousel-card .word-card').length === 3);
    assert.equal(await page.locator('.boku-wordcard-carousel-card').count(), 3, 'exactly three WordCard positions are present');
    assert.equal(await page.locator('.hero-copy, .hero-art, .boku-hero-dots, .boku-hero-arrow').count(), 0, 'no promotional hero content or controls remain');
    const center = page.locator('#featuredWordCard');
    const left = page.locator('#featuredWordLeft');
    const right = page.locator('#featuredWordRight');
    const initialCenterWord = await center.getAttribute('data-word');
    const leftWord = await left.getAttribute('data-word');
    const rightWord = await right.getAttribute('data-word');
    assert.notEqual(leftWord, initialCenterWord);
    assert.notEqual(rightWord, initialCenterWord);
    assert.notEqual(leftWord, rightWord);
    const centerBox = await center.boundingBox();
    const leftBox = await left.boundingBox();
    const rightBox = await right.boundingBox();
    assert.ok(centerBox.width > leftBox.width, 'the centre WordCard is visibly larger than the left card');
    assert.ok(centerBox.width > rightBox.width, 'the centre WordCard is visibly larger than the right card');
    const stageBox = await stage.boundingBox();
    assert.ok(leftBox.x < stageBox.x + stageBox.width * .12, 'the left WordCard recedes behind the centre with a visible tail');
    assert.ok(leftBox.x + leftBox.width > stageBox.x, 'the left WordCard remains partly visible');
    assert.ok(rightBox.x + rightBox.width > stageBox.x + stageBox.width * .88, 'the right WordCard remains partly visible');

    await left.click({ position: { x: Math.min(leftBox.width * .9, 220), y: 30 } });
    await page.waitForFunction(expected => document.getElementById('featuredWordCard').dataset.word === expected, leftWord);
    assert.equal(await center.getAttribute('data-word'), leftWord, 'the clicked left card becomes the centre card');

    const updatedRightWord = await right.getAttribute('data-word');
    await right.click({ position: { x: Math.max(10, rightBox.width * .1), y: 30 } });
    await page.waitForFunction(expected => document.getElementById('featuredWordCard').dataset.word === expected, updatedRightWord);
    assert.equal(await center.getAttribute('data-word'), updatedRightWord, 'the clicked right card becomes the centre card');

    const originalCardBox = await center.locator('.word-card').boundingBox();
    await page.locator('#layoutCardWidth').evaluate(node => { node.value = '70'; node.dispatchEvent(new Event('input', { bubbles: true })); });
    await page.locator('#layoutCardHeight').evaluate(node => { node.value = '620'; node.dispatchEvent(new Event('input', { bubbles: true })); });
    const adjustedCardBox = await center.locator('.word-card').boundingBox();
    assert.ok(adjustedCardBox.width < originalCardBox.width, 'WordCard width setting resizes the centre card');
    assert.ok(adjustedCardBox.height > originalCardBox.height, 'WordCard height setting resizes the centre card');

    await page.locator('#tabPartPractice').evaluate(node => node.click());
    await page.waitForFunction(() => !document.body.classList.contains('boku-home-view'));
    assert.equal(await stage.evaluate(node => getComputedStyle(node).display), 'none', 'the three-card carousel disappears outside Home');
    await page.locator('#practiceCategoryGrid [data-practice-group]').first().click();
    await page.waitForFunction(() => !document.getElementById('practiceWork').classList.contains('hidden') && document.querySelectorAll('#practiceWordList .practice-row').length > 0);
    const columns = await page.locator('#practiceWordList').evaluate(node => getComputedStyle(node).gridTemplateColumns.split(' ').length);
    assert.equal(columns, 5, 'desktop practice list has five columns');

    await page.setViewportSize({ width: 768, height: 1024 });
    const tabletColumns = await page.locator('#practiceWordList').evaluate(node => getComputedStyle(node).gridTemplateColumns.split(' ').length);
    assert.equal(tabletColumns, 2, 'tablet practice list has two columns');
    await page.setViewportSize({ width: 390, height: 844 });
    const mobileColumns = await page.locator('#practiceWordList').evaluate(node => getComputedStyle(node).gridTemplateColumns.split(' ').length);
    assert.equal(mobileColumns, 1, 'mobile practice list has one column');

    await page.locator('#tabWords').evaluate(node => node.click());
    await page.waitForFunction(() => document.body.classList.contains('boku-home-view'));
    assert.notEqual(await stage.evaluate(node => getComputedStyle(node).display), 'none', 'the carousel returns with Home');
    for (const viewport of [{ width: 768, height: 1024 }, { width: 390, height: 844 }]) {
      await page.setViewportSize(viewport);
      const bounds = await stage.boundingBox();
      const leftCard = await left.boundingBox();
      const rightCard = await right.boundingBox();
      assert.ok(bounds.width > 0 && bounds.height > 0);
      assert.ok(leftCard.x + leftCard.width > bounds.x, 'left card remains visible at ' + viewport.width + 'px');
      assert.ok(rightCard.x < bounds.x + bounds.width, 'right card remains visible at ' + viewport.width + 'px');
    }
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});
