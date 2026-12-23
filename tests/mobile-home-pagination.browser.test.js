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
  assert.match(serviceWorker, /boku-dictionary-v212/, 'cache version is incremented so existing devices install the updated assets');
  assert.match(serviceWorker, /\.\/mobile-home-pagination\.js/, 'mobile pagination script is precached for reliable loading');
  assert.match(serviceWorker, /\.\/styles\/mobile-browse-familytree-fix\.css/, 'mobile Browse and family-tree styles are precached');
  assert.match(serviceWorker, /\.\/styles\/mobile-browse-home-separation\.css/, 'Home and Browse view separation styles are precached');
});


test('mobile Browse opens history-style SecondaryWordCards and Main WordCard family trees expand fully', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, serviceWorkers: 'block' });
    const page = await context.newPage();
    const errors = [];
    page.on('pageerror', error => errors.push(error.message));
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => document.querySelector('#featuredWordCard .word-card'));

    for (const trigger of [
      '.market-shortcuts [data-market-target="tabBrowse"]',
      '.boku-shelf-heading [data-boku-target="tabBrowse"]',
      '#mobileBottomNav [data-mobile-target="tabBrowse"]'
    ]) {
      await page.locator(trigger).click();
      await page.waitForFunction(() => !document.querySelector('#wordBrowsePanel')?.classList.contains('hidden') &&
        document.querySelectorAll('#wordList .secondary-card-view .word-open[data-open-word]').length > 0);
      assert.ok(await page.locator('#wordList .secondary-card-view .word-open[data-open-word]').count() > 0,
        'Home Browse shortcut ' + trigger + ' opens the populated Browse workspace');
      await page.locator('#mobileBottomNav [data-mobile-target="tabWords"]').click();
    }

    await page.locator('#tabBrowse').click();
    await page.waitForFunction(() => document.querySelectorAll('#wordList .secondary-card-view .word-card').length > 0);
    const browse = await page.evaluate(() => {
      const cards = [...document.querySelectorAll('#wordList .browse-word-entry > .secondary-card-view')];
      return {
        count: cards.length,
        cardHeight: cards[0]?.getBoundingClientRect().height,
        cardTemplate: Boolean(cards[0]?.querySelector('.word-card .word-open[data-open-word]')),
        columns: getComputedStyle(document.querySelector('#wordList')).gridTemplateColumns,
        display: getComputedStyle(document.querySelector('#wordList')).display,
        listClass: document.querySelector('#wordList').className,
        mobileLayout: document.body.classList.contains('mobile-layout-101-active'),
        mediaMatch: matchMedia('(max-width:600px)').matches,
        stylesheetLoaded: Boolean(document.querySelector('link[href*="mobile-browse-familytree-fix.css"]')?.sheet)
      };
    });
    assert.ok(browse.count > 0, 'Browse should populate word cards');
    assert.equal(browse.cardHeight, 120, 'Browse cards should match compact Viewing History cards');
    assert.equal(browse.cardTemplate, true, 'Browse cards should use the full SecondaryWordCard template');
    assert.equal(browse.columns.trim().split(/\s+/).length, 2, 'Browse cards should use the same two-column mobile rhythm: ' + JSON.stringify(browse));

    await page.evaluate(() => window.BokuBrowseBridge.openWord('beautiful'));
    await page.waitForFunction(() => document.querySelector('#featuredWordCard .word')?.textContent.trim().toLowerCase() === 'beautiful');
    await page.waitForFunction(() => document.querySelector('#featuredWordCard .family-tree-toggle'));
    const tree = page.locator('#featuredWordCard .family-tree-toggle');
    assert.ok(await tree.count() > 0, 'Beautiful should expose its family tree on the Main WordCard');
    await tree.locator('summary').click();
    await page.waitForFunction(() => document.querySelector('#featuredWordCard .family-tree-toggle')?.open === true);
    const expanded = await page.evaluate(() => {
      const card = document.querySelector('#featuredWordCard .boku-wordcard-stack-layer.is-front > .word-card');
      const stage = document.querySelector('.boku-wordcard-carousel .hero-wordcard-stage');
      const content = document.querySelector('#featuredWordCard .family-tree-content');
      return {
        cardHeight: card.getBoundingClientRect().height,
        cardScrollHeight: card.scrollHeight,
        stageHeight: stage.getBoundingClientRect().height,
        contentHeight: content.getBoundingClientRect().height,
        contentScrollHeight: content.scrollHeight,
        contentOverflow: getComputedStyle(content).overflowY
      };
    });
    assert.ok(expanded.cardHeight >= 320, 'the Main WordCard should retain at least its collapsed frame while expanding for the family tree');
    assert.ok(expanded.cardScrollHeight <= expanded.cardHeight + 1, 'the expanded Main WordCard should not clip its contents');
    assert.ok(expanded.stageHeight >= expanded.cardHeight, 'the Main WordCard stage should reserve the expanded card height');
    assert.ok(expanded.contentHeight > 54, 'the family tree should no longer be confined to the old 54px viewport');
    assert.ok(expanded.contentHeight >= expanded.contentScrollHeight - 1, 'the complete family tree should be visible without internal clipping');
    assert.equal(expanded.contentOverflow, 'visible', 'the family tree content should not become a nested scroll area');
    assert.deepEqual(errors, [], 'mobile Browse and family tree interactions should not throw browser errors');
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});


test('Browse is a separate mobile view: Random Words stay on Home and header navigation is visible and text-first', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, serviceWorkers: 'block' });
    const page = await context.newPage();
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => document.querySelector('#featuredWordCard .word-card'));
    await page.locator('#tabBrowse').click();
    await page.waitForFunction(() => !document.querySelector('#wordBrowsePanel')?.classList.contains('hidden'));
    const browseState = await page.evaluate(() => ({
      randomWordsHidden: document.querySelector('#bokuWordShelf')?.classList.contains('hidden') &&
        getComputedStyle(document.querySelector('#bokuWordShelf')).display === 'none',
      featuredHidden: document.querySelector('.boku-promo-shell')?.classList.contains('hidden') &&
        getComputedStyle(document.querySelector('.boku-promo-shell')).display === 'none',
      browseVisible: getComputedStyle(document.querySelector('#wordBrowsePanel')).display !== 'none',
      navVisible: getComputedStyle(document.querySelector('header .header-nav')).display !== 'none',
      navDisplay: getComputedStyle(document.querySelector('header .header-nav .navtabs-main')).display,
      navDestinations: ['tabWords', 'tabTopics', 'tabReading', 'tabBrowse'].map(id => ({ id, display: getComputedStyle(document.getElementById(id)).display, width: document.getElementById(id).getBoundingClientRect().width })),
      browseTextOnly: getComputedStyle(document.querySelector('#tabBrowse')).backgroundColor === 'rgba(0, 0, 0, 0)' &&
        getComputedStyle(document.querySelector('#tabBrowse')).borderTopWidth === '0px'
    }));
    assert.equal(browseState.randomWordsHidden, true, 'Random Words must not appear inside Browse');
    assert.equal(browseState.featuredHidden, true, 'the featured Main WordCard belongs only to Home');
    assert.equal(browseState.browseVisible, true, 'Browse content must be the active view');
    assert.equal(browseState.navVisible, true, 'the header navigation must remain visible on mobile');
    assert.equal(browseState.navDisplay, 'flex', 'header navigation uses a single aligned row');
    assert.equal(browseState.navDestinations.length, 4);
    for (const destination of browseState.navDestinations) {
      assert.notEqual(destination.display, 'none', destination.id + ' must remain visible in the header');
      assert.ok(destination.width > 0, destination.id + ' must have visible width');
    }
    assert.equal(browseState.browseTextOnly, true, 'header navigation labels are text-first, not button surfaces');

    await page.locator('#tabWords').click();
    await page.waitForFunction(() => !document.querySelector('#bokuWordShelf')?.classList.contains('hidden'));
    assert.notEqual(await page.locator('#bokuWordShelf').evaluate(el => getComputedStyle(el).display), 'none',
      'Random Words return on Home');
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});
