const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');

const root = path.join(__dirname, '..');

test('Boku branding is consistent across the website, installable app, and README', () => {
  const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
  const manifest = JSON.parse(fs.readFileSync(path.join(root, 'manifest.webmanifest'), 'utf8'));
  const readme = fs.readFileSync(path.join(root, 'README.md'), 'utf8');
  const serviceWorker = fs.readFileSync(path.join(root, 'sw.js'), 'utf8');

  assert.ok(html.includes('<title>Boku Dictionary</title>'), 'browser tab uses the approved title');
  assert.ok(html.includes('<h1>Boku Dictionary</h1>'), 'visible site heading uses the approved name');
  assert.ok(html.includes('<link rel="icon" type="image/png" href="Bokupng.png">'), 'browser favicon uses the Boku logo');
  assert.ok(html.includes('<meta name="apple-mobile-web-app-title" content="Boku">'), 'iOS home-screen label uses Boku');
  assert.equal(manifest.name, 'Boku Dictionary', 'installed app uses the full product name');
  assert.equal(manifest.short_name, 'Boku', 'installed app uses the short product name');
  assert.equal(
    manifest.description,
    'Learn and practise English spelling, vocabulary, word roots, prefixes, and suffixes.',
    'installed app description matches the website subtitle'
  );

  const iconPaths = manifest.icons.map(icon => icon.src);
  assert.ok(iconPaths.length > 0, 'installable app declares an icon');
  assert.ok(iconPaths.every(iconPath => fs.existsSync(path.join(root, iconPath))), 'every installable app icon exists');

  const appFilesStart = serviceWorker.indexOf('const APP_FILES = [');
  const appFilesEnd = serviceWorker.indexOf('];', appFilesStart);
  assert.ok(appFilesStart >= 0 && appFilesEnd > appFilesStart, 'service worker declares its offline asset list');
  const appFilesBlock = serviceWorker.slice(appFilesStart, appFilesEnd);
  const cachedPaths = [...appFilesBlock.matchAll(/'([^']+)'/g)].map(match => match[1]);
  const missingAssets = cachedPaths.filter(asset => fs.existsSync(path.join(root, asset.startsWith('./') ? asset.slice(2) : asset)) === false);
  assert.deepEqual(missingAssets, [], 'every precached offline asset exists so service worker installation can complete');

  assert.ok(readme.startsWith('# Boku Dictionary'), 'README uses the approved product name');
});
