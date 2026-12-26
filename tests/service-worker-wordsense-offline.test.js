const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const test = require('node:test');

const source = fs.readFileSync(path.resolve(__dirname, '..', 'sw.js'), 'utf8');

function createServiceWorkerHarness() {
  const listeners = new Map();
  const cacheEntries = new Map();
  let precacheFiles = [];
  let networkCalls = 0;
  const cache = {
    addAll: async files => {
      precacheFiles = files.slice();
      files.forEach(file => cacheEntries.set(new URL(file, 'https://boku.test/').href, { url: file, cached: true }));
    },
    put: async (request, response) => cacheEntries.set(request.url, response)
  };
  const caches = {
    open: async () => cache,
    keys: async () => ['boku-dictionary-v211', 'boku-dictionary-v212'],
    delete: async () => true,
    match: async request => cacheEntries.get(typeof request === 'string' ? new URL(request, 'https://boku.test/').href : request.url) || null
  };
  const self = {
    location: { origin: 'https://boku.test/' },
    clients: { claim: async () => {} },
    skipWaiting: () => {},
    addEventListener: (name, callback) => listeners.set(name, callback)
  };
  const context = {
    self,
    caches,
    URL,
    Promise,
    fetch: async request => {
      networkCalls++;
      if (request.url.includes('not-cached')) throw new Error('offline');
      return { ok: true, clone: () => ({ cached: true }), url: request.url };
    }
  };
  vm.runInNewContext(source, context, { filename: 'sw.js' });
  return { listeners, cacheEntries, getPrecacheFiles: () => precacheFiles, getNetworkCalls: () => networkCalls };
}

test('service worker precaches the WordSense loader and data with the current cache version', async () => {
  const harness = createServiceWorkerHarness();
  let installPromise;
  harness.listeners.get('install')({ waitUntil: promise => { installPromise = promise; } });
  await installPromise;
  const files = harness.getPrecacheFiles();
  assert.ok(files.includes('./word-sense-loader.js'));
  assert.ok(files.includes('./word-senses.json'));
  assert.ok(files.includes('./index.html'));
  assert.match(source, /boku-dictionary-v212/);
});

test('offline requests can read the cached WordSense assets without a network request', async () => {
  const harness = createServiceWorkerHarness();
  let installPromise;
  harness.listeners.get('install')({ waitUntil: promise => { installPromise = promise; } });
  await installPromise;

  for (const asset of ['./word-sense-loader.js', './word-senses.json']) {
    let responsePromise;
    harness.listeners.get('fetch')({
      request: { method: 'GET', url: new URL(asset, 'https://boku.test/').href },
      respondWith: promise => { responsePromise = promise; }
    });
    const response = await responsePromise;
    assert.equal(response.cached, true, asset + ' should be served from the precache');
  }
  assert.equal(harness.getNetworkCalls(), 0, 'cached offline assets should not invoke fetch');
});

test('uncached same-origin requests fall back to the cached app shell when offline', async () => {
  const harness = createServiceWorkerHarness();
  let responsePromise;
  harness.listeners.get('fetch')({
    request: { method: 'GET', url: 'https://boku.test/not-cached.json' },
    respondWith: promise => { responsePromise = promise; }
  });
  const response = await responsePromise;
  assert.equal(response.url, './index.html');
});
