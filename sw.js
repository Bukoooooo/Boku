const CACHE_NAME = 'boku-dictionary-v212';
const APP_FILES = [
  './',
  './index.html',
  './Bokupng.png',
  './browse-topics.js',
  './vocabulary-topics.js',
  './desktop-browse.js',
  './styles/mobile-browse.css',
  './styles/mobile-fixed-card-system.css',
  './styles/mobile-visual-system.css',
  './styles/mobile-experience-v2.css',
  './styles/mobile-browse-familytree-fix.css',
  './styles/mobile-browse-home-separation.css',
  './styles/themes-late.css',
  './styles/themes-blue-graphite.css',
  './styles/desktop-shell-refinements.css',
  './styles/desktop-header-refinements.css',
  './styles/dashboard.css',
  './styles/audio-controls.css',
  './styles/wordcard-controls.css',
  './styles/mobile-shell-refinements.css',
  './styles/mobile-browse-refinements.css',
  './styles/browse-refinements.css',
  './styles/word-building.css',
  './styles/responsive-foundation.css',
  './styles/wordcard-meta.css',
  './styles/navigation-refinements.css',
  './styles/base.css',
  './styles/mobile-navigation.css',
  './styles/mobile-shell.css',
  './styles/responsive-feature-overrides.css',
  './styles/reading-library.css',
  './styles/collections.css',
  './styles/collection-study.css',
  './styles/practice.css',
  './styles/wordcard.css',
  './styles/secondary-card-view.css',
  './styles/browse-selection-mode.css',
  './styles/mobile-settings.css',
  './styles/themes.css',
  './styles/mobile-shell-presentation.css',
  './styles/navigation.css',
  './styles/browse-shared.css',
  './styles/desktop-shell-base.css',
  './styles/desktop-shell-proportions.css',
  './styles/control-panel.css',
  './styles/clean-wordcard-home.css',
  './styles/lootbar-inspired-home.css',
  './styles/lootbar-full-rebuild.css',
  './boku-market-home.js',
  './mobile-home-pagination.js',
  './boku-hero-wordcard.js',
  './styles/hero-wordcard.css',
  './styles/main-wordcard-featured.css',
  './styles/home-practice-refinements.css',
  './word-card.js',
  './word-sense-loader.js',
  './research/vocabulary-enrichment/light-test-data.js',
  './novel-library.js',
  './novel-glossaries.json',
  './vocabulary.json',
  './word-metadata.json',
  './word-families.json',
  './word-senses.json',
  './manifest.webmanifest'
];
self.addEventListener('install', event => {
  event.waitUntil(caches.open(CACHE_NAME).then(cache => cache.addAll(APP_FILES)));
  self.skipWaiting();
});
self.addEventListener('activate', event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key !== CACHE_NAME).map(key => caches.delete(key)))));
  self.clients.claim();
});
self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET' || new URL(event.request.url).origin !== self.location.origin) return;
  event.respondWith(caches.match(event.request).then(cached => cached || fetch(event.request).then(response => {
    if (response && response.ok) {
      const copy = response.clone();
      caches.open(CACHE_NAME).then(cache => cache.put(event.request, copy));
    }
    return response;
  }).catch(() => caches.match('./index.html'))));
});
