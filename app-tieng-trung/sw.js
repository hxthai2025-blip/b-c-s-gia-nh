// Ưu tiên mạng để luôn có bản mới; mất mạng thì dùng bản đã lưu.
const CACHE = 'noi-tieng-trung-v1';
const FILES = ['./', 'index.html', 'app.css', 'app.js', 'data/data.js', 'manifest.webmanifest', 'icon.svg', 'icon-512.png'];
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES))));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }
    return r;
  }).catch(() => caches.match(e.request)));
});
