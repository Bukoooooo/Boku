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
    const relative = pathname === '/' ? 'index.html' : pathname.slice(1);
    const filename = path.resolve(root, relative);
    if (!filename.startsWith(root + path.sep) && filename !== path.join(root, 'index.html')) {
      res.writeHead(403).end('Forbidden');
      return;
    }
    fs.readFile(filename, (error, data) => {
      if (error) return res.writeHead(404).end('Not found');
      const extension = path.extname(filename);
      res.writeHead(200, { 'Content-Type': extension === '.css' ? 'text/css' : extension === '.js' ? 'text/javascript' : extension === '.json' ? 'application/json' : 'text/html' }).end(data);
    });
  });
  return new Promise(resolve => server.listen(0, '127.0.0.1', () => resolve(server)));
}

test('three oversized WordCards form a clickable, home-only stacked carousel', async () => {
  const server = await startServer();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 1000 }, serviceWorkers: 'block' });
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    const address = server.address();
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => document.body.classList.contains('boku-home-view'));
    const stage = page.locator('[data-wordcard-stack]');
    await page.waitForFunction(() => document.querySelectorAll('.boku-stack-card .word-card').length === 3);
    assert.equal(await page.locator('.boku-stack-card').count(), 3, 'exactly three WordCards are displayed');
    assert.equal(await page.locator('.hero-copy, .hero-art, .boku-hero-dots, .boku-hero-autoplay-toggle').count(), 0, 'no promotional panels, copy, art, dots or autoplay controls remain');
    assert.equal(await stage.evaluate(node => getComputedStyle(node).display), 'block');
    const sizes = await page.locator('.boku-stack-card').evaluateAll(nodes => nodes.map(node => ({
      position: node.dataset.position,
      width: node.getBoundingClientRect().width,
      height: node.getBoundingClientRect().height
    })));
    const center = sizes.find(item => item.position === 'center');
    const sides = sizes.filter(item => item.position !== 'center');
    assert.ok(center.width > sides[0].width && center.width > sides[1].width, 'the central WordCard is visibly larger than both side cards');
    assert.ok(await stage.boundingBox(), 'the three-card stage has measurable dimensions');

    const initialCenter = await page.locator('.boku-stack-card.is-center').getAttribute('data-word');
    const rightSlot = page.locator('.boku-stack-card.is-right');
    const rightWord = await rightSlot.getAttribute('data-word');
    const rightBox = await rightSlot.boundingBox();
    await rightSlot.click({ position: { x: rightBox.width * 0.25, y: rightBox.height / 2 } });
    await page.waitForFunction(expected => document.querySelector('.boku-stack-card.is-center')?.dataset.word === expected, rightWord);
    assert.equal(await page.locator('.boku-stack-card.is-left').getAttribute('data-word'), initialCenter, 'the previous centre card moves into the left preview');
    await page.waitForTimeout(700);
    const nextRightWord = await page.locator('.boku-stack-card.is-right').getAttribute('data-word');
    assert.notEqual(nextRightWord, rightWord, 'the carousel loads the next dictionary WordCard beyond the initial three');
    assert.notEqual(nextRightWord, initialCenter, 'the newly revealed side card is a different WordCard');
    await page.waitForTimeout(700);
    await page.locator('.boku-stack-card.is-left').focus();
    await page.keyboard.press('Enter');
    await page.waitForTimeout(700);
    assert.equal(await page.locator('.boku-stack-card.is-center').getAttribute('data-word'), initialCenter, 'keyboard activation also brings a side WordCard to the centre');

    await page.locator('#tabPartPractice').evaluate(node => node.click());
    await page.waitForFunction(() => !document.body.classList.contains('boku-home-view'));
    assert.equal(await page.locator('.boku-three-card-home').evaluate(node => getComputedStyle(node).display), 'none', 'the stacked cards disappear outside Home');
    await page.locator('#practiceCategoryGrid [data-practice-group]').first().click();
    await page.waitForFunction(() => !document.getElementById('practiceWork').classList.contains('hidden') && document.querySelectorAll('#practiceWordList .practice-row').length > 0);
    assert.equal(await page.locator('#practiceWordList').evaluate(node => getComputedStyle(node).gridTemplateColumns.split(' ').length), 5);

    await page.locator('#tabWords').evaluate(node => node.click());
    await page.waitForFunction(() => document.body.classList.contains('boku-home-view'));
    assert.equal(await page.locator('.boku-stack-card').count(), 3, 'returning Home restores all three WordCards');
    for (const viewport of [{ width: 768, height: 1024 }, { width: 390, height: 844 }]) {
      await page.setViewportSize(viewport);
      await page.waitForTimeout(150);
      const bounds = await stage.boundingBox();
      assert.ok(bounds && bounds.width <= viewport.width + 1, 'the stack fits the viewport at ' + viewport.width + 'px');
    }
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});
