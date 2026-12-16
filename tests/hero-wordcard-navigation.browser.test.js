const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const test = require('node:test');
const { chromium } = require('playwright');
const root = path.join(__dirname, '..');
const outputDir = path.join(root, 'test-results');
function startServer() {
  const server = http.createServer((req, res) => {
    const pathname = decodeURIComponent(new URL(req.url, 'http://127.0.0.1').pathname);
    const relative = pathname === '/' ? 'index.html' : pathname.slice(1);
    const filename = path.resolve(root, relative);
    if (!filename.startsWith(root + path.sep) && filename !== path.join(root, 'index.html')) return res.writeHead(403).end('Forbidden');
    fs.readFile(filename, (error, data) => {
      if (error) return res.writeHead(404).end('Not found');
      const extension = path.extname(filename);
      res.writeHead(200, { 'Content-Type': extension === '.css' ? 'text/css' : extension === '.js' ? 'text/javascript' : extension === '.json' ? 'application/json' : 'text/html' });
      res.end(data);
    });
  });
  return new Promise(resolve => server.listen(0, '127.0.0.1', () => resolve(server)));
}
test('three WordCards rotate through the dictionary without hiding the rest of Boku', async () => {
  const server = await startServer();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 1000 }, serviceWorkers: 'block' });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.goto('http://127.0.0.1:' + server.address().port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => document.body.classList.contains('boku-home-view'));
    await page.waitForFunction(() => document.querySelectorAll('.boku-stack-card .word-card').length === 3);
    fs.mkdirSync(outputDir, { recursive: true });
    await page.screenshot({ path: path.join(outputDir, 'boku-three-wordcard-desktop.png'), fullPage: true });
    const cards = page.locator('.boku-stack-card');
    assert.equal(await cards.count(), 3);
    assert.equal(await page.locator('.hero-copy, .hero-art, .boku-hero-dots, .boku-hero-autoplay-toggle').count(), 0);
    const dimensions = await cards.evaluateAll(nodes => nodes.map(node => {
      const r = node.getBoundingClientRect();
      return { position: node.dataset.position, width: r.width, height: r.height };
    }));
    const center = dimensions.find(item => item.position === 'center');
    assert.ok(dimensions.filter(item => item.position !== 'center').every(item => center.width > item.width && center.height > item.height));
    assert.equal(await page.locator('.boku-stack-card.is-left .word-open').evaluate(node => getComputedStyle(node).textAlign), 'right', 'left preview text is aligned into its visible tail');
    assert.equal(await page.locator('.market-shortcuts').count(), 1, 'homepage shortcuts remain in the document');
    assert.ok(await page.locator('#wordHistoryPanel').isVisible(), '#wordHistoryPanel remains visible');
    assert.equal(await page.locator('#bokuWordShelf').count(), 0, 'the retired word shelf stays removed');
    assert.equal(await page.locator('#wordBrowsePanel').count(), 1);
    const originalCenter = await page.locator('.boku-stack-card.is-center').getAttribute('data-word');
    const right = page.locator('.boku-stack-card.is-right');
    const rightWord = await right.getAttribute('data-word');
    const box = await right.boundingBox();
    await right.click({ position: { x: box.width * .17, y: box.height / 2 } });
    await page.waitForFunction(expected => document.querySelector('.boku-stack-card.is-center')?.dataset.word === expected, rightWord);
    assert.equal(await page.locator('.boku-stack-card.is-left').getAttribute('data-word'), originalCenter);
    await page.waitForTimeout(700);
    const leftWord = await page.locator('.boku-stack-card.is-left').getAttribute('data-word');
    await page.locator('.boku-stack-card.is-left').focus();
    await page.keyboard.press('Enter');
    await page.waitForFunction(expected => document.querySelector('.boku-stack-card.is-center')?.dataset.word === expected, leftWord);
    await page.locator('#tabPartPractice').evaluate(node => node.click());
    await page.waitForFunction(() => !document.body.classList.contains('boku-home-view'));
    assert.equal(await page.locator('.boku-promo-shell').evaluate(node => getComputedStyle(node).display), 'none');
    await page.locator('#tabWords').evaluate(node => node.click());
    await page.waitForFunction(() => document.body.classList.contains('boku-home-view'));
    assert.equal(await page.locator('.boku-stack-card .word-card').count(), 3);
    for (const viewport of [{ width: 768, height: 1024 }, { width: 390, height: 844 }]) {
      await page.setViewportSize(viewport);
      await page.waitForTimeout(150);
      await page.screenshot({ path: path.join(outputDir, viewport.width === 390 ? 'boku-three-wordcard-mobile.png' : 'boku-three-wordcard-tablet.png'), fullPage: true });
      const stage = await page.locator('[data-wordcard-stack]').boundingBox();
      const carousel = await page.locator('.boku-hero-carousel').boundingBox();
      assert.ok(stage && carousel && stage.width <= carousel.width + 1 && stage.height <= carousel.height + 1);
      assert.ok(await page.locator('.boku-stack-card.is-center .word-card').isVisible());
    }
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});
