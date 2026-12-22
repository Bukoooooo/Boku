const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const test = require('node:test');
const { chromium } = require('playwright');

const root = path.join(__dirname, '..');
const mime = {
  '.css': 'text/css; charset=utf-8',
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.webmanifest': 'application/manifest+json',
  '.png': 'image/png'
};

function startServer() {
  const server = http.createServer((req, res) => {
    const pathname = decodeURIComponent(new URL(req.url, 'http://127.0.0.1').pathname);
    const relative = pathname === '/' ? 'index.html' : pathname.replace(/^\/+/, '');
    const filename = path.resolve(root, relative);
    if (!filename.startsWith(root + path.sep) && filename !== path.join(root, 'index.html')) {
      res.writeHead(403).end('Forbidden');
      return;
    }
    fs.readFile(filename, (error, data) => {
      if (error) {
        res.writeHead(404).end('Not found');
        return;
      }
      res.writeHead(200, { 'Content-Type': mime[path.extname(filename)] || 'application/octet-stream' });
      res.end(data);
    });
  });
  return new Promise(resolve => server.listen(0, '127.0.0.1', () => resolve(server)));
}

test('desktop and mobile shells remain within their viewport and do not overlap', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const results = [];

  try {
    for (const width of [390, 600, 601, 768, 950, 951, 1280, 1600]) {
      const context = await browser.newContext({
        viewport: { width, height: 900 },
        serviceWorkers: 'block'
      });
      const page = await context.newPage();
      const pageErrors = [];
      page.on('pageerror', error => pageErrors.push(error.message));
      await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
      await page.waitForFunction(() => document.body && document.getElementById('MobileLayOut101'));
      await page.evaluate(() => document.fonts && document.fonts.ready);

      const metrics = await page.evaluate(() => {
        const rect = element => {
          const box = element.getBoundingClientRect();
          const style = getComputedStyle(element);
          return {
            x: box.x, y: box.y, right: box.right, bottom: box.bottom,
            width: box.width, height: box.height,
            visible: style.display !== 'none' && style.visibility !== 'hidden' && box.width > 0 && box.height > 0
          };
        };
        const selectors = [
          'body.layout-hybrid > header',
          'body.layout-hybrid > .layout-progress-panel',
          'body.layout-hybrid > main',
          'body.layout-hybrid > .layout-side-panel'
        ];
        return {
          viewport: window.innerWidth,
          documentWidth: document.documentElement.scrollWidth,
          bodyWidth: document.body.scrollWidth,
          mobileActive: document.body.classList.contains('mobile-layout-101-active'),
          desktopActive: document.body.classList.contains('layout-hybrid'),
          mobileWorkspace: rect(document.getElementById('MobileLayOut101')),
          mobileShell: Boolean(document.getElementById('mobileAppShell')),
          headerDirect: Boolean(document.querySelector('body > header')),
          mainDirect: Boolean(document.querySelector('body > main')),
          collectionDirect: Boolean(document.querySelector('body > #collectionStudyPage')),
          shellChildren: document.getElementById('mobileAppShell') ? [...document.getElementById('mobileAppShell').children].map(node => node.tagName.toLowerCase() + (node.id ? '#' + node.id : '')) : [],
          main: rect(document.querySelector('body > main') || document.querySelector('#mobileAppShell > main')),
          overflowingElements: [...document.querySelectorAll('body *')].map(element => {
            const box = element.getBoundingClientRect();
            const style = getComputedStyle(element);
            return { tag: element.tagName.toLowerCase(), id: element.id, className: typeof element.className === 'string' ? element.className : '', left: box.left, right: box.right, width: box.width, height: box.height, visible: style.display !== 'none' && style.visibility !== 'hidden' && box.width > 0 && box.height > 0 };
          }).filter(item => item.visible && (item.left < -1 || item.right > window.innerWidth + 1)).sort((a, b) => Math.max(b.right - window.innerWidth, -b.left) - Math.max(a.right - window.innerWidth, -a.left)).slice(0, 15),
          shell: selectors.map(selector => {
            const element = document.querySelector(selector);
            return { selector, box: element ? rect(element) : null };
          })
        };
      });

      assert.ok(metrics.documentWidth <= width + 1, width + 'px viewport has no document horizontal overflow: ' + JSON.stringify(metrics));
      assert.ok(metrics.bodyWidth <= width + 1, width + 'px viewport has no body horizontal overflow: ' + JSON.stringify(metrics));
      assert.deepEqual(pageErrors, [], width + 'px viewport loads without uncaught browser errors');

      if (width <= 600) {
        assert.equal(metrics.mobileActive, true, width + 'px uses the mobile shell');
        assert.equal(metrics.desktopActive, false, width + 'px does not activate desktop shell styling');
        assert.ok(metrics.mobileWorkspace.visible, width + 'px MobileLayOut101 is visible');
        assert.ok(metrics.mobileWorkspace.width <= width + 1, width + 'px mobile workspace fits the viewport');
        assert.ok(metrics.mobileShell, width + 'px has a visible dedicated mobile shell');
        assert.equal(metrics.headerDirect, false, width + 'px header is not a desktop-level body child');
        assert.equal(metrics.mainDirect, false, width + 'px main is not a desktop-level body child');
        assert.equal(metrics.collectionDirect, false, width + 'px collection study view is inside the mobile shell');
        assert.deepEqual(metrics.shellChildren, ['header', 'main', 'section#collectionStudyPage'], width + 'px mobile shell owns header, main, and collection study view');
      } else {
        assert.equal(metrics.mobileActive, false, width + 'px does not activate the mobile shell');
        assert.equal(metrics.desktopActive, true, width + 'px uses the desktop workspace');
        assert.equal(metrics.mobileShell, false, width + 'px does not keep a mobile shell wrapper');
        assert.equal(metrics.headerDirect, true, width + 'px header returns to the desktop body grid');
        assert.equal(metrics.mainDirect, true, width + 'px main returns to the desktop body grid');
        assert.equal(metrics.collectionDirect, true, width + 'px collection study view returns to the desktop body grid');
      }

      if (width >= 951) {
        const visible = metrics.shell.filter(item => item.box && item.box.visible);
        for (let i = 0; i < visible.length; i++) {
          for (let j = i + 1; j < visible.length; j++) {
            const a = visible[i].box;
            const b = visible[j].box;
            const overlapX = Math.min(a.right, b.right) - Math.max(a.x, b.x);
            const overlapY = Math.min(a.bottom, b.bottom) - Math.max(a.y, b.y);
            assert.ok(!(overlapX > 1 && overlapY > 1),
              width + 'px desktop shell regions overlap: ' + visible[i].selector + ' / ' + visible[j].selector);
          }
        }
      }

      results.push({ width, documentWidth: metrics.documentWidth, mobile: metrics.mobileActive, desktop: metrics.desktopActive, pageErrors });
      await context.close();
    }
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }

  assert.deepEqual(results.map(item => item.width), [390, 600, 601, 768, 950, 951, 1280, 1600]);
});


test('resizing switches shell ownership without leaving stale layout classes or overflow', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 1280, height: 900 }, serviceWorkers: 'block' });
    const page = await context.newPage();
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    for (const width of [1280, 390, 600, 601, 950, 951, 1280]) {
      await page.setViewportSize({ width, height: 900 });
      await page.waitForFunction(expected => {
        const mobile = document.body.classList.contains('mobile-layout-101-active');
        const desktop = document.body.classList.contains('layout-hybrid');
        return expected <= 600 ? mobile && !desktop : desktop && !mobile;
      }, width);
      const state = await page.evaluate(() => ({
        width: window.innerWidth,
        scrollWidth: document.documentElement.scrollWidth,
        mobile: document.body.classList.contains('mobile-layout-101-active'),
        desktop: document.body.classList.contains('layout-hybrid'),
        mobileShell: Boolean(document.getElementById('mobileAppShell')),
        headerDirect: Boolean(document.querySelector('body > header')),
        mainDirect: Boolean(document.querySelector('body > main'))
      }));
      assert.ok(state.scrollWidth <= width + 1, width + 'px after resize has no horizontal overflow: ' + JSON.stringify(state));
      assert.notEqual(state.mobile, state.desktop, width + 'px activates exactly one shell state');
      assert.equal(state.mobileShell, width <= 600, width + 'px creates the mobile shell only below the mobile breakpoint');
      assert.equal(state.headerDirect, width > 600, width + 'px places the header in the correct shell');
      assert.equal(state.mainDirect, width > 600, width + 'px places main in the correct shell');
    }
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});


test('mobile search sits below the Main WordCard and Home shortcuts clear the bottom dock', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const page = await context.newPage();
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => document.querySelector('#featuredWordCard .word-card'));
    const home = await page.evaluate(() => {
      const promo = document.querySelector('.boku-promo-shell.boku-wordcard-only');
      const search = document.querySelector('.header-search-row');
      const card = document.querySelector('#featuredWordCard .word-card');
      const shortcuts = document.querySelector('#wordSection .home-layout .market-shortcuts');
      const dock = document.getElementById('mobileBottomNav');
      const browse = document.getElementById('tabBrowse');
      const browseRect = browse?.getBoundingClientRect();
      const headerNavRect = document.querySelector('.header-nav .navtabs-main')?.getBoundingClientRect();
      const cardRect = card?.getBoundingClientRect();
      const shortcutRect = shortcuts?.getBoundingClientRect();
      const iconCenters = [...document.querySelectorAll('.market-shortcut-icon')].map(node => {
        const rect = node.getBoundingClientRect();
        return rect.left + rect.width / 2;
      });
      return {
        searchInMain: search?.parentElement?.tagName === 'HEADER',
        searchAfterCard: search?.getBoundingClientRect().bottom <= card?.getBoundingClientRect().top + 1,
        shortcutColumns: getComputedStyle(shortcuts).gridTemplateColumns.trim().split(/\s+/).length,
        shortcutGap: shortcutRect && cardRect ? shortcutRect.top - cardRect.bottom : -1,
        firstRowEven: iconCenters.length === 5 && Math.abs((iconCenters[1] - iconCenters[0]) - (iconCenters[2] - iconCenters[1])) < 2,
        secondRowCentered: iconCenters.length === 5 && Math.abs(((iconCenters[3] + iconCenters[4]) / 2) - 195) < 3,
        browseIsTextLink: browse?.tagName === 'BUTTON',
        browseAlignedInFourLinkRow: browseRect && headerNavRect
          ? Math.abs((browseRect.left + browseRect.width / 2) - (headerNavRect.left + headerNavRect.width * 0.875)) < 3
          : false,
        browseHasNoButtonSurface: browse ? getComputedStyle(browse).backgroundColor === 'rgba(0, 0, 0, 0)' && getComputedStyle(browse).borderTopWidth === '0px' : false,
        dockFixed: getComputedStyle(dock).position === 'fixed'
      };
    });
    assert.equal(home.searchInMain, true, 'mobile global search remains inside the header');
    assert.equal(home.searchAfterCard, true, 'mobile global search appears above the featured Main WordCard');
    assert.equal(home.shortcutColumns, 6, 'Home shortcuts use the six-column grid to centre the second row');
    assert.ok(home.shortcutGap >= 24, 'Home shortcuts have a clear gap below the Main WordCard');
    assert.equal(home.firstRowEven, true, 'the three first-row shortcut icons are evenly aligned');
    assert.equal(home.secondRowCentered, true, 'the two second-row shortcut icons are centred as a pair');
    assert.equal(home.browseIsTextLink, true, 'the top Browse navigation is a clickable text-only control');
    assert.equal(home.browseAlignedInFourLinkRow, true, 'the top Browse text link occupies the fourth equal slot in the four-destination header row');
    assert.equal(home.browseHasNoButtonSurface, true, 'the top Browse text link has no button surface');
    assert.equal(home.dockFixed, true, 'the three-item bottom dock stays fixed to the viewport');

    await page.waitForSelector('#bokuWordShelfGrid .word-open', { timeout: 15000 });
    await page.locator('#bokuWordShelfGrid .word-open').first().click();
    await page.waitForSelector('#wordHistoryList .secondary-card-view .word-card', { timeout: 5000 });
    const secondary = await page.locator('#wordHistoryList .secondary-card-view').first().evaluate(node => {
      const card = node.querySelector('.word-card');
      return {
        height: Math.round(node.getBoundingClientRect().height),
        cardHeight: Math.round(card.getBoundingClientRect().height),
        wordVisible: getComputedStyle(card.querySelector('.word')).display !== 'none',
        metadataVisible: getComputedStyle(card.querySelector('.word-meta')).display !== 'none',
        chunksHidden: getComputedStyle(card.querySelector('.chunks-row')).display === 'none',
        definitionHidden: getComputedStyle(card.querySelector('.word-meaning')).display === 'none'
      };
    });
    assert.equal(secondary.height, 120, 'mobile SecondaryWordCardViewer keeps its approved compact height');
    assert.equal(secondary.cardHeight, 120, 'the secondary WordCard fills its compact frame');
    assert.equal(secondary.wordVisible, true, 'the secondary WordCard shows the word');
    assert.equal(secondary.metadataVisible, true, 'the secondary WordCard shows brief metadata');
    assert.equal(secondary.chunksHidden, true, 'the secondary WordCard hides detailed chunks');
    assert.equal(secondary.definitionHidden, true, 'the secondary WordCard hides full definitions');

    await page.locator('#tabBrowse').click();
    await page.waitForFunction(() => !document.getElementById('wordBrowsePanel').classList.contains('hidden'));
    assert.equal(await page.locator('.header-search-row').evaluate(node => getComputedStyle(node).display), 'none',
      'Browse uses its own search controls without a duplicate global search row');
    await page.locator('#mobileBottomNav [data-mobile-target="tabWords"]').click();
    await page.waitForFunction(() => !document.getElementById('wordHomeView').classList.contains('hidden'));
    assert.notEqual(await page.locator('.header-search-row').evaluate(node => getComputedStyle(node).display), 'none',
      'returning Home restores the global search row');
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});

test('Browse, Reading Library, practice, Collections, and Home remain reachable in both shells', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    for (const width of [390, 1280]) {
      const context = await browser.newContext({ viewport: { width, height: 900 }, serviceWorkers: 'block' });
      const page = await context.newPage();
      await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
      await page.waitForFunction(() => {
        const bridge = window.BokuBrowseBridge;
        return document.getElementById('MobileLayOut101') && bridge && Array.isArray(bridge.words) && bridge.words.length > 0;
      }, null, { timeout: 20000 });
      const destinations = [
        { button: 'tabBrowse', panel: 'wordBrowsePanel' },
        { button: 'tabReading', panel: 'readingSection' },
        { button: 'tabPartPractice', panel: 'partPracticeSection' },
        { button: 'tabCollectionsHeader', panel: 'collectionsSection' },
        { button: 'tabWords', panel: 'wordSection' }
      ];
      for (const destination of destinations) {
        await page.evaluate(id => document.getElementById(id)?.click(), destination.button);
        await page.waitForFunction(id => {
          const panel = document.getElementById(id);
          return panel && !panel.classList.contains('hidden');
        }, destination.panel, { timeout: 5000 });
        const state = await page.evaluate(() => ({
          width: window.innerWidth,
          scrollWidth: document.documentElement.scrollWidth
        }));
        assert.ok(state.scrollWidth <= width + 1,
          width + 'px ' + destination.panel + ' view has no horizontal overflow: ' + JSON.stringify(state));
      }
      await context.close();
    }
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});

test('Browse renderer switches correctly when resizing across the mobile breakpoint', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const page = await context.newPage();
    const pageErrors = [];
    page.on('pageerror', error => pageErrors.push(error.message));
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => window.BokuBrowseBridge && window.BokuBrowseBridge.words.length > 0);
    await page.locator('#tabBrowse').click();
    await page.waitForFunction(() => document.querySelectorAll('#wordList .browse-word-entry').length > 0);
    assert.ok(await page.locator('#wordList .browse-word-entry').count() > 0, 'mobile compact list is active initially');

    await page.setViewportSize({ width: 1280, height: 900 });
    await page.waitForFunction(() => document.querySelectorAll('#wordList .browse-word-entry .word-open[data-desktop-word]').length > 0);
    assert.ok(await page.locator('#wordList .browse-word-entry').count() > 0, 'desktop Browse renders its secondary-card entries');
    assert.equal(await page.evaluate(() => document.body.classList.contains('mobile-browse-active')), false, 'desktop mode clears mobile Browse state');

    await page.setViewportSize({ width: 390, height: 844 });
    await page.waitForFunction(() => document.body.classList.contains('mobile-browse-active') && document.querySelectorAll('#wordList .browse-word-entry .secondary-card-view .word-open[data-open-word]').length > 0);
    assert.ok(await page.locator('#wordList .browse-word-entry .secondary-card-view .word-open[data-open-word]').count() > 0, 'mobile Browse restores its SecondaryWordCards');
    assert.equal(await page.evaluate(() => document.body.classList.contains('mobile-browse-active')), true, 'returning to mobile restores mobile Browse state');
    assert.deepEqual(pageErrors, [], 'cross-breakpoint Browse switching produces no uncaught browser errors');
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});

test('Browse uses compact SecondaryWordCards on mobile and desktop', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    for (const width of [390, 1280]) {
      const context = await browser.newContext({
        viewport: { width, height: 900 },
        serviceWorkers: 'block'
      });
      const page = await context.newPage();
      const pageErrors = [];
      page.on('pageerror', error => pageErrors.push(error.message));
      await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
      await page.waitForFunction(() => {
        const bridge = window.BokuBrowseBridge;
        return bridge && Array.isArray(bridge.words) && bridge.words.length > 0;
      }, null, { timeout: 20000 });
      await page.evaluate(() => document.getElementById('tabBrowse')?.click());
      if (width <= 600) {
        await page.waitForFunction(() => document.querySelectorAll('#wordList .browse-word-entry').length > 0, null, { timeout: 10000 });
        const browse = await page.locator('#wordList').evaluate(element => ({
          columns: getComputedStyle(element).gridTemplateColumns.split(' ').length,
          entries: element.querySelectorAll('.browse-word-entry').length,
          secondaryCards: element.querySelectorAll('.secondary-card-view .word-card').length,
          libraryCards: element.querySelectorAll('.browse-word-entry>.boku-shelf-card').length,
          wordButtons: element.querySelectorAll('.browse-word-entry .secondary-card-view .word-open[data-open-word]').length,
          cardHeight: element.querySelector('.browse-word-entry>.secondary-card-view').getBoundingClientRect().height
        }));
        assert.equal(browse.columns, 2, 'mobile Browse uses the same two-column rhythm as Viewing History');
        assert.equal(browse.entries, 16, 'mobile Browse displays sixteen compact word entries per page');
        assert.equal(browse.secondaryCards, browse.entries, 'every mobile Browse result is a SecondaryWordCard');
        assert.equal(browse.libraryCards, browse.entries, 'each mobile Browse result uses the reusable card wrapper');
        assert.equal(browse.cardHeight, 120, 'mobile Browse cards match the compact Viewing History height');
        assert.equal(browse.wordButtons, browse.entries, 'each mobile card has one word-open control');

        const firstWord = await page.locator('#wordList .browse-word-entry .word-open[data-open-word]').first().getAttribute('data-open-word');
        await page.locator('#wordList .browse-word-entry .word-open[data-open-word]').first().click();
        await page.waitForFunction(word => {
          const home = document.getElementById('wordHomeView');
          const card = document.getElementById('featuredWordCard');
          const openedWord = card?.querySelector('.word-open')?.dataset.openWord;
          return home && !home.classList.contains('hidden') && openedWord && openedWord.toLocaleLowerCase('en-US') === String(word).toLocaleLowerCase('en-US');
        }, firstWord, { timeout: 5000 });
      } else {
        await page.waitForFunction(() => document.querySelectorAll('#wordList .browse-word-entry .word-open[data-desktop-word]').length > 0, null, { timeout: 10000 });
        const browse = await page.locator('#wordList').evaluate(element => ({
          entries: element.querySelectorAll('.browse-word-entry').length,
          wordButtons: element.querySelectorAll('.word-open[data-open-word]').length,
          selectionControls: element.querySelectorAll('button[data-collection-select]').length,
          secondaryCards: element.querySelectorAll('.secondary-card-view .word-card').length,
          libraryCards: element.querySelectorAll('.browse-word-entry>.boku-shelf-card').length,
          cardHeights: [...element.querySelectorAll('.browse-word-entry>.boku-shelf-card>.word-card')].map(card => Math.round(card.getBoundingClientRect().height)),
          pageSize: window.BokuDesktopBrowse?.pageSize
        }));
        assert.ok(browse.entries > 0, 'desktop Browse displays secondary-card entries');
        assert.equal(browse.wordButtons, browse.entries, 'each desktop entry has a full-WordCard navigation control');
        assert.equal(browse.selectionControls, browse.entries, 'each desktop entry has a separate selection-mode control');
        assert.equal(browse.secondaryCards, browse.entries, 'each desktop Browse entry uses a SecondaryWordCardViewer');
        assert.equal(browse.libraryCards, browse.entries, 'each desktop Browse entry uses the Boku Library card design');
        assert.equal(browse.pageSize, 32, 'desktop Browse shows eight rows of four SecondaryWordCardViewer cards per page');
        assert.ok(browse.cardHeights.every(height => height === 250), 'every desktop Browse SecondaryWordCardViewer is exactly 250px tall');

        assert.equal(browse.entries, 32, 'wide desktop Browse displays eight rows of four SecondaryWordCardViewer cards');

        const firstSelector = page.locator('#wordList button[data-collection-select]').first();
        const firstEntry = page.locator('#wordList .browse-word-entry').first();
        const firstWordButton = firstEntry.locator('[data-desktop-word]').first();
        await page.locator('#browseSelectionToggle').click();
        assert.equal(await page.locator('#wordList').evaluate(element => element.classList.contains('selection-mode')), true,
          'Select activates Browse selection mode');
        assert.equal(await firstSelector.isVisible(), true, 'selection controls appear only after Select is activated');
        await firstSelector.click();
        assert.equal(await firstEntry.evaluate(element => element.classList.contains('is-selected')), true,
          'the separate selection control marks its word as selected');
        assert.equal(await page.locator('#collectionSelectionCount').innerText(), '1',
          'the collection selection count updates immediately');
        await firstWordButton.click();
        assert.equal(await firstEntry.evaluate(element => element.classList.contains('is-selected')), false,
          'clicking a word while selecting toggles its selection instead of opening it');
        assert.equal(await page.locator('#wordHomeView').evaluate(element => element.classList.contains('hidden')), true,
          'selection mode keeps the user in Browse');
        await page.locator('#browseSelectionToggle').click();
        assert.equal(await page.locator('#wordList').evaluate(element => element.classList.contains('selection-mode')), false,
          'Done exits Browse selection mode');
        assert.equal(await firstSelector.isVisible(), false, 'selection controls are hidden again after Done');

      }
      assert.deepEqual(pageErrors, [], width + 'px Browse renders without uncaught browser errors');
      await context.close();
    }
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});

test('desktop Browse filters by letter and search, paginates, and opens the active WordCard', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 1280, height: 900 }, serviceWorkers: 'block' });
    const page = await context.newPage();
    const pageErrors = [];
    page.on('pageerror', error => pageErrors.push(error.message));
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => {
      const bridge = window.BokuBrowseBridge;
      return bridge && Array.isArray(bridge.words) && bridge.words.length > 0;
    }, null, { timeout: 20000 });
    await page.locator('#tabBrowse').click();
    await page.waitForFunction(() => document.querySelectorAll('#wordList .browse-word-entry .word-open[data-desktop-word]').length > 0);

    await page.locator('#browseAlphabet button[data-browse-letter="B"]').click();
    let words = await page.locator('#wordList .browse-word-entry .word-open[data-desktop-word]').evaluateAll(nodes => nodes.map(node => node.dataset.openWord));
    assert.ok(words.length > 0, 'letter B has matching dictionary words');
    assert.ok(words.every(word => word.toLocaleUpperCase('en-US').startsWith('B')), 'letter filter shows only B words');

    await page.locator('#search').fill('beautiful');
    words = await page.locator('#wordList .browse-word-entry .word-open[data-desktop-word]').evaluateAll(nodes => nodes.map(node => node.dataset.openWord));
    assert.ok(words.some(word => word.toLocaleLowerCase('en-US') === 'beautiful'), 'search finds Beautiful while the B letter filter is active');
    assert.ok(words.every(word => word.toLocaleLowerCase('en-US').includes('beautiful')), 'search results match the entered spelling');

    await page.locator('#search').fill('');
    await page.locator('#browseAlphabet button[data-browse-letter=""]').click();
    await page.locator('#nextPage').click();
    await page.waitForFunction(() => document.getElementById('pageInfo')?.textContent.includes('Page 2'));
    assert.ok((await page.locator('#pageInfo').innerText()).includes('Page 2'), 'desktop Browse advances to the next page');

    const selectedWord = await page.locator('#wordList .browse-word-entry .word-open[data-desktop-word]').first().getAttribute('data-open-word');
    await page.locator('#wordList .browse-word-entry .word-open[data-desktop-word]').first().click();
    await page.waitForFunction(word => {
      const home = document.getElementById('wordHomeView');
      const card = document.getElementById('featuredWordCard');
      const openedWord = card?.querySelector('.word-open')?.dataset.openWord;
      return home && !home.classList.contains('hidden') && openedWord && openedWord.toLocaleLowerCase('en-US') === String(word).toLocaleLowerCase('en-US');
    }, selectedWord, { timeout: 5000 });
    assert.deepEqual(pageErrors, [], 'desktop Browse interactions produce no uncaught browser errors');
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});

test('the installable app service worker successfully precaches every release asset', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 1280, height: 900 }, serviceWorkers: 'allow' });
    const page = await context.newPage();
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.evaluate(async () => {
      await navigator.serviceWorker.register('./sw.js');
      await navigator.serviceWorker.ready;
    });
    const cached = await page.evaluate(async () => {
      const serviceWorkerSource = await (await fetch('./sw.js')).text();
      const cacheName = serviceWorkerSource.match(/CACHE_NAME\s*=\s*['\"]([^'\"]+)['\"]/)[1];
      const cache = await caches.open(cacheName);
      const has = async path => Boolean(await cache.match(new URL(path, location.href).href));
      return {
        logo: await has('./Bokupng.png'),
        page: await has('./index.html'),
        manifest: await has('./manifest.webmanifest'),
        mobileBrowse: await has('./styles/mobile-browse.css'),
        dashboard: await has('./styles/dashboard.css'),
        audio: await has('./styles/audio-controls.css'),
        wordcard: await has('./styles/wordcard-controls.css'),
        mobileShell: await has('./styles/mobile-shell-refinements.css'),
        mobileBrowseRefinements: await has('./styles/mobile-browse-refinements.css'),
        browse: await has('./styles/browse-refinements.css'),
        wordBuilding: await has('./styles/word-building.css'),
        responsiveFoundation: await has('./styles/responsive-foundation.css'),
        wordcardMeta: await has('./styles/wordcard-meta.css'),
        navigationRefinements: await has('./styles/navigation-refinements.css'),
        cleanWordcardHome: await has('./styles/clean-wordcard-home.css'),
        lootbarInspiredHome: await has('./styles/lootbar-inspired-home.css'),
        base: await has('./styles/base.css'),
        heroWordcard: await has('./boku-hero-wordcard.js'),
        heroWordcardStyles: await has('./styles/hero-wordcard.css'),
        homePracticeStyles: await has('./styles/home-practice-refinements.css'),
        mobileFixedCards: await has('./styles/mobile-fixed-card-system.css'),
        mobileVisualSystem: await has('./styles/mobile-visual-system.css'),
        mobileExperience: await has('./styles/mobile-experience-v2.css')
      };
    });
    assert.deepEqual(cached, {
      logo: true, page: true, manifest: true, mobileBrowse: true,
      dashboard: true, audio: true, wordcard: true, mobileShell: true,
      mobileBrowseRefinements: true, browse: true, wordBuilding: true,
      responsiveFoundation: true, wordcardMeta: true, navigationRefinements: true, cleanWordcardHome: true, lootbarInspiredHome: true, base: true, heroWordcard: true, heroWordcardStyles: true, homePracticeStyles: true, mobileFixedCards: true, mobileVisualSystem: true, mobileExperience: true
    }, 'the Boku service worker installs and stores the key app assets');
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});

test('mobile WordCard-only feature area stays compact and contains no promotional carousel content', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const page = await context.newPage();
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => document.getElementById('featuredWordCard')?.querySelector('.word-card'));
    const state = await page.evaluate(() => {
      const feature = document.querySelector('.boku-wordcard-carousel');
      const stage = feature?.querySelector('.hero-wordcard-stage');
      const featureRect = feature.getBoundingClientRect();
      const stageRect = stage.getBoundingClientRect();
      return {
        featureWidth: featureRect.width,
        stageWidth: stageRect.width,
        stageInsideFeature: stageRect.left >= featureRect.left - 1 && stageRect.right <= featureRect.right + 1,
        marketingElements: feature.querySelectorAll('.hero-copy, .hero-art, .boku-hero-dots, .boku-category-row').length,
        cardVisible: Boolean(feature.querySelector('#featuredWordCard .word-card'))
      };
    });
    assert.ok(state.featureWidth > 300, 'mobile WordCard feature fills the available width');
    assert.ok(state.stageWidth > 0 && state.stageInsideFeature, 'the WordCard stage stays inside the feature area');
    assert.equal(state.marketingElements, 0, 'no promotional copy, art, dots, or category shortcuts remain');
    assert.equal(state.cardVisible, true, 'the active WordCard is visible on mobile');
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});

test('mobile featured WordCard is hidden outside Home views', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const page = await context.newPage();
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => window.BokuBrowseBridge && document.querySelector('#featuredWordCard .word-card'));
    await page.locator('#tabBrowse').click();
    await page.waitForFunction(() => document.getElementById('wordBrowsePanel') && !document.getElementById('wordBrowsePanel').classList.contains('hidden'));
    const feature = page.locator('.boku-promo-shell.boku-wordcard-only');
    assert.equal(await feature.evaluate(node => getComputedStyle(node).display), 'none', 'featured Main WordCard is not displayed in Browse');
    await page.locator('#mobileBottomNav [data-mobile-target="tabWords"]').click();
    await page.waitForFunction(() => document.body.classList.contains('boku-home-view'));
    assert.notEqual(await feature.evaluate(node => getComputedStyle(node).display), 'none', 'featured Main WordCard returns on Home');
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});

test('mobile header search and Add Word remain visible inside the mobile shell', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 390, height: 844 }, serviceWorkers: 'block' });
    const page = await context.newPage();
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => document.body.classList.contains('mobile-layout-101-active') && window.BokuBrowseBridge);
    const layout = await page.evaluate(() => {
      const header = document.querySelector('#mobileAppShell > header');
      const main = document.querySelector('#mobileAppShell > main');
      const row = header?.querySelector('.header-search-row');
      const searchWrap = row?.querySelector('#headerWordSearchWrap');
      const input = row?.querySelector('#headerWordSearch');
      const add = row?.querySelector('#addWordAction');
      const rect = element => {
        const box = element.getBoundingClientRect();
        const style = getComputedStyle(element);
        return { left: box.left, right: box.right, top: box.top, width: box.width, height: box.height, display: style.display };
      };
      return {
        header: rect(header),
        row: rect(row),
        searchWrap: rect(searchWrap),
        input: rect(input),
        add: rect(add),
        topicNav: {
          fontSize: getComputedStyle(header.querySelector('#tabTopics')).fontSize,
          overflowWrap: getComputedStyle(header.querySelector('#tabTopics')).overflowWrap,
          wordBreak: getComputedStyle(header.querySelector('#tabTopics')).wordBreak
        },
        viewport: window.innerWidth,
        topPadding: parseFloat(getComputedStyle(header).paddingTop)
      };
    });
    assert.equal(layout.row.display, 'block', 'mobile search row is displayed');
    assert.notEqual(layout.searchWrap.display, 'none', 'mobile search field is displayed');
    assert.notEqual(layout.add.display, 'none', 'Add Word remains visible');
    assert.ok(layout.row.width > 0 && layout.row.height > 0, 'mobile search control has a rendered size');
    assert.ok(layout.row.left >= -1 && layout.row.right <= layout.viewport + 1, 'mobile search control fits inside the viewport');
    assert.ok(Math.abs((layout.row.left + layout.row.right) / 2 - layout.viewport / 2) <= 2, 'mobile search control is centered');
    assert.ok(layout.add.left >= layout.row.left && layout.add.right <= layout.row.right, 'Add Word button sits inside the search control');
    assert.ok(layout.topPadding >= 7, 'mobile header retains its top safe-area spacing');
    assert.equal(layout.topicNav.fontSize, '11px', 'long mobile navigation labels use compact type');
    assert.equal(layout.topicNav.overflowWrap, 'normal', 'mobile navigation labels do not split words arbitrarily');
    assert.equal(layout.topicNav.wordBreak, 'normal', 'mobile navigation uses natural word boundaries');
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});

test('captures desktop and mobile home and Browse visual baselines', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  const outputDir = path.join(root, 'test-results');
  fs.mkdirSync(outputDir, { recursive: true });
  try {
    for (const viewport of [
      { name: 'mobile', width: 390, height: 844 },
      { name: 'desktop', width: 1280, height: 900 }
    ]) {
      const context = await browser.newContext({
        viewport: { width: viewport.width, height: viewport.height },
        serviceWorkers: 'block'
      });
      const page = await context.newPage();
      await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
      await page.waitForFunction(() => {
        const bridge = window.BokuBrowseBridge;
        return bridge && Array.isArray(bridge.words) && bridge.words.length > 0;
      }, null, { timeout: 20000 });
      await page.evaluate(() => document.fonts && document.fonts.ready);
      await page.screenshot({ path: path.join(outputDir, 'boku-' + viewport.name + '-home.png') });
      if (viewport.width <= 600) {
        assert.equal(await page.locator('#wordHistoryPanel').isVisible(), true, 'mobile Home restores Viewing History');
        await page.screenshot({ path: path.join(outputDir, 'boku-mobile-history.png') });
      }
      if (viewport.width > 600) {
        const shelfColumns = await page.locator('#bokuWordShelfGrid').evaluate(node => getComputedStyle(node).gridTemplateColumns.split(' ').length);
        assert.equal(shelfColumns, 4, 'Boku Library shelf uses four desktop columns');
        const shelfCard = await page.locator('#bokuWordShelfGrid .word-card').first().boundingBox();
        assert.ok(shelfCard.width > 0 && shelfCard.height > 0, 'Boku Library shelf SecondaryWordCardViewers have measurable dimensions');
        assert.equal(await page.locator('#bokuWordShelfGrid .word-card').first().evaluate(node => getComputedStyle(node).aspectRatio), 'auto', 'Boku Library shelf cards grow to fit their content');
      }

      if (viewport.width > 600) {
        await page.evaluate(() => {
          const bridge = window.BokuBrowseBridge;
          const preferred = ['beautiful', 'because', 'different', 'important', 'necessary', 'unnecessary'];
          const records = preferred.map(word => bridge.words.find(item => item.word.toLowerCase() === word)).filter(Boolean);
          const chosen = records.length >= 5 ? records : bridge.words.slice(0, 6);
          chosen.forEach(item => bridge.openWord(item.word));
        });
        await page.locator('#toggleWordHistory').click();
        await page.waitForFunction(() => document.querySelectorAll('#wordHistoryList .secondary-card-view').length >= 4);
        const historyColumns = await page.locator('#wordHistoryList').evaluate(node => getComputedStyle(node).gridTemplateColumns.split(' ').length);
        assert.equal(historyColumns, 4, 'desktop history retains four columns');
        const historyCardBoxes = await page.locator('#wordHistoryList .secondary-card-view .word-card').evaluateAll(nodes =>
          nodes.map(node => {
            const box = node.getBoundingClientRect();
            return { width: box.width, height: box.height };
          })
        );
        assert.ok(historyCardBoxes.length >= 4 && historyCardBoxes.every(box => box.width > 0),
          'desktop history SecondaryWordCardViewers have measurable dimensions');
        assert.ok(historyCardBoxes.every(box => Math.abs(box.height - 250) < 1),
          'desktop history SecondaryWordCardViewers retain their fixed height');
        await page.screenshot({ path: path.join(outputDir, 'boku-desktop-history.png') });
      }
      await page.locator('#tabBrowse').click();
      if (viewport.width <= 600) {
        await page.waitForFunction(() => document.querySelectorAll('#wordList .browse-word-entry').length > 0);
      } else {
        await page.waitForFunction(() => document.querySelectorAll('#wordList .browse-word-entry .word-open[data-desktop-word]').length > 0);
      }
      const browseColumns = await page.locator('#wordList').evaluate(node => getComputedStyle(node).gridTemplateColumns.split(' ').length);
      assert.equal(browseColumns, viewport.width >= 1200 ? 4 : viewport.width > 600 ? 3 : 2, 'Browse uses four wide-desktop, three compact desktop, and two mobile columns');
      await page.screenshot({ path: path.join(outputDir, 'boku-' + viewport.name + '-browse.png') });
      await context.close();
    }
    const screenshots = [
      'boku-mobile-home.png',
      'boku-mobile-history.png',
      'boku-mobile-browse.png',
      'boku-desktop-home.png',
      'boku-desktop-history.png',
      'boku-desktop-browse.png'
    ];
    for (const filename of screenshots) {
      const stat = fs.statSync(path.join(outputDir, filename));
      assert.ok(stat.size > 0, filename + ' visual baseline was captured');
    }
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});


test('desktop Browse uses four columns and the canonical WordCard remains present', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    const context = await browser.newContext({ viewport: { width: 1280, height: 900 }, serviceWorkers: 'block' });
    const page = await context.newPage();
    await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
    await page.waitForFunction(() => window.BokuBrowseBridge && window.BokuBrowseBridge.words.length > 0);
    await page.locator('#tabBrowse').click();
    await page.waitForFunction(() => document.querySelectorAll('#wordList .browse-word-entry .word-open[data-desktop-word]').length > 0);
    const columns = await page.locator('#wordList').evaluate(element => getComputedStyle(element).gridTemplateColumns.trim().split(/\s+/).length);
    assert.equal(columns, 4, 'wide desktop Browse presents four SecondaryWordCardViewer columns');
    await page.locator('#tabWords').click();
    await page.waitForFunction(() => document.querySelector('#featuredWordCard .word-card'));
    assert.ok(await page.locator('#featuredWordCard .word-card').boundingBox(), 'desktop Main WordCard has a measurable size');
    assert.equal(await page.locator('#layoutCardWidth, #layoutCardHeight').count(), 0, 'retired card-size sliders are absent');
    await context.close();
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});

test('LootBar-inspired desktop home features WordCard, shortcuts and compact history', async () => {
  const server = await startServer();
  const address = server.address();
  const browser = await chromium.launch({ headless: true, args: ['--no-sandbox'] });
  try {
    for (const width of [1280, 1600]) {
      const context = await browser.newContext({ viewport: { width, height: 900 }, serviceWorkers: 'block' });
      const page = await context.newPage();
      await page.goto('http://127.0.0.1:' + address.port + '/', { waitUntil: 'domcontentloaded' });
      await page.waitForFunction(() => document.getElementById('featuredWordCard')?.querySelector('.word-card'));
      await page.waitForFunction(() => document.querySelectorAll('#bokuWordShelfGrid .boku-shelf-card .word-card').length > 0);
      const state = await page.evaluate(() => {
        const nav = document.querySelector('body.layout-hybrid .header-nav');
        const card = document.querySelector('#featuredWordCard .word-card');
        const history = document.getElementById('wordHistoryPanel');
        const shortcuts = document.querySelector('.boku-category-row');
        return {
          navDirection: getComputedStyle(nav.querySelector('.navtabs-main')).flexDirection,
          cardVisible: Boolean(card && card.getBoundingClientRect().width > 400),
          historyVisible: Boolean(history && getComputedStyle(history).display !== 'none'),
          shortcutsVisible: Boolean(shortcuts && getComputedStyle(shortcuts).display !== 'none'),
          leftRail: getComputedStyle(document.getElementById('layoutProgressPanel')).display,
          rightRail: getComputedStyle(document.getElementById('layoutSidePanel')).display,
          stylesheet: [...document.styleSheets].some(sheet => sheet.href && sheet.href.includes('lootbar-inspired-home.css')),
          shelfCards: document.querySelectorAll('#bokuWordShelfGrid .boku-shelf-card .word-card').length,
          heroSlides: document.querySelectorAll('.boku-hero-slide').length
        };
      });
      assert.equal(state.navDirection, 'row', width + 'px desktop navigation is horizontal');
      assert.equal(state.cardVisible, true, width + 'px active WordCard is the featured hero');
      assert.equal(state.historyVisible, true, width + 'px recently viewed WordCards are visible');
      assert.equal(state.shortcutsVisible, false, width + 'px removed category shortcuts stay hidden');
      assert.equal(state.leftRail, 'none', width + 'px permanent left rail is removed');
      assert.equal(state.rightRail, 'none', width + 'px permanent right rail is removed');
      assert.equal(state.stylesheet, true, width + 'px LootBar-inspired stylesheet is loaded');
      assert.ok(state.shelfCards > 0, width + 'px interactive WordCard shelf is populated');
      assert.equal(state.heroSlides, 1, width + 'px feature area contains one WordCard-only slide');
      assert.equal(await page.locator('[data-hero-dot]').count(), 0, width + 'px promotional carousel dots are absent');
      await context.close();
    }
  } finally {
    await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
});
