const assert = require('node:assert/strict');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');
const test = require('node:test');
const { chromium } = require('playwright');

const root = path.resolve(__dirname, '..');
const mimeTypes = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.webmanifest': 'application/manifest+json; charset=utf-8',
  '.png': 'image/png',
  '.svg': 'image/svg+xml'
};

let server;
let browser;
let origin;

test('real Chromium service worker installs, controls desktop/mobile pages, and serves WordSense assets offline', { timeout: 90000 }, async t => {
  server = http.createServer((req, res) => {
    const pathname = decodeURIComponent(new URL(req.url, 'http://localhost').pathname);
    const relative = pathname === '/' ? 'index.html' : pathname.replace(/^\/+/, '');
    const filePath = path.resolve(root, relative);
    if (!filePath.startsWith(root + path.sep) && filePath !== path.join(root, 'index.html')) {
      res.writeHead(403).end('Forbidden');
      return;
    }
    fs.stat(filePath, (statError, stat) => {
      if (statError || !stat.isFile()) {
        res.writeHead(404).end('Not found');
        return;
      }
      res.writeHead(200, {
        'Content-Type': mimeTypes[path.extname(filePath)] || 'application/octet-stream',
        'Cache-Control': 'no-store',
        'Service-Worker-Allowed': '/'
      });
      fs.createReadStream(filePath).pipe(res);
    });
  });

  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  origin = 'http://127.0.0.1:' + server.address().port;
  browser = await chromium.launch({ headless: true });
  t.after(async () => {
    if (browser) await browser.close();
    if (server) await new Promise(resolve => server.close(resolve));
  });

  const context = await browser.newContext({ serviceWorkers: 'allow', viewport: { width: 1440, height: 1000 } });
  const page = await context.newPage();
  await page.goto(origin + '/index.html', { waitUntil: 'domcontentloaded' });
  await page.evaluate(async () => {
    await navigator.serviceWorker.ready;
  });
  // A newly installed service worker does not control the page that registered it.
  // Reload once so the next document is served under service-worker control.
  await page.reload({ waitUntil: 'domcontentloaded' });
  await page.waitForFunction(() => Boolean(navigator.serviceWorker.controller), { timeout: 15000 });

  const registration = await page.evaluate(async () => {
    const reg = await navigator.serviceWorker.getRegistration();
    const cacheNames = await caches.keys();
    return {
      scope: reg && reg.scope,
      active: Boolean(reg && reg.active),
      controller: Boolean(navigator.serviceWorker.controller),
      cacheNames
    };
  });
  assert.equal(registration.active, true, 'service worker should activate in Chromium');
  assert.equal(registration.controller, true, 'page should be controlled by the service worker');
  assert.ok(registration.cacheNames.includes('boku-dictionary-v212'), 'current app cache should be installed');

  const precached = await page.evaluate(async () => {
    const cache = await caches.open('boku-dictionary-v212');
    const requests = await cache.keys();
    const urls = requests.map(request => new URL(request.url).pathname);
    return {
      loader: urls.some(url => url.endsWith('/word-sense-loader.js')),
      data: urls.some(url => url.endsWith('/word-senses.json')),
      shell: urls.some(url => url.endsWith('/index.html'))
    };
  });
  assert.deepEqual(precached, { loader: true, data: true, shell: true }, 'WordSense assets and app shell should be in the real browser cache');

  for (const width of [1440, 390]) {
    await page.setViewportSize({ width, height: 900 });
    const viewport = await page.evaluate(() => ({ width: innerWidth, controlled: Boolean(navigator.serviceWorker.controller) }));
    assert.equal(viewport.width, width);
    assert.equal(viewport.controlled, true);
  }

  await page.reload({ waitUntil: 'domcontentloaded' });
  await page.waitForFunction(() => Boolean(navigator.serviceWorker.controller));
  await context.setOffline(true);
  // Stop the local server as well: Chromium may still reach loopback while offline mode is enabled.
  // A closed origin makes the fetch rejection deterministic and exercises the SW catch fallback.
  await new Promise(resolve => server.close(resolve));
  server = null;

  const offlineResults = await page.evaluate(async () => {
    const loader = await fetch('./word-sense-loader.js');
    const data = await fetch('./word-senses.json');
    const fallback = await fetch('./offline-route-that-does-not-exist.json');
    const fallbackText = await fallback.text();
    return {
      loaderStatus: loader.status,
      loaderContainsMerge: (await loader.text()).includes('mergeWords'),
      dataStatus: data.status,
      dataIsJson: (await data.text()).trim().startsWith('{'),
      fallbackStatus: fallback.status,
      fallbackIsAppShell: /<!doctype html>/i.test(fallbackText)
    };
  });
  assert.deepEqual(offlineResults, {
    loaderStatus: 200,
    loaderContainsMerge: true,
    dataStatus: 200,
    dataIsJson: true,
    fallbackStatus: 200,
    fallbackIsAppShell: true
  }, 'actual offline fetches should serve cached WordSense files and the app shell');

  await context.setOffline(false);
  await context.close();
});
