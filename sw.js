const CACHE_NAME = 'spelling-trainer-v151';
const APP_FILES = [
  './',
  './index.html',
  './browse-topics.js',
  './desktop-browse.js',
  './styles/mobile-browse.css',
  './styles/mobile-navigation.css',
  './styles/mobile-shell.css',
  './styles/responsive-feature-overrides.css',
  './styles/desktop-browse.css',
  './styles/reading-library.css',
  './styles/collections.css',
  './styles/collection-study.css',
  './styles/practice.css',
  './styles/wordcard.css',
  './styles/mobile-settings.css',
  './styles/themes.css',
  './styles/mobile-shell-presentation.css',
  './styles/navigation.css',
  './styles/browse-shared.css',
  './styles/desktop-shell-base.css',
  './styles/desktop-shell-proportions.css',
  './styles/control-panel.css',
  './word-card.js',
  './novel-library.js',
  './novel-glossaries.json',
  './vocabulary.json',
  './word-metadata.json',
  './word-families.json',
  './manifest.webmanifest',
  './icons/icon-192.png',
  './icons/icon-512.png'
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
