// Tạo ra sw.js bằng `npm run build`; VERSION đổi theo nội dung tệp nên người dùng luôn nhận bản mới.
const CACHE = 'noi-tieng-trung-VERSION', NET = 'noi-tieng-trung-net-chu';
const FILES = FILELIST;
self.addEventListener('install', e => e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES.map(f => new Request(f, { cache: 'reload' })))).then(() => self.skipWaiting())));
self.addEventListener('activate', e => e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('noi-tieng-trung') && k !== CACHE && k !== NET).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return;
  const strokes = u.pathname.includes('/data/net/') || u.pathname.includes('/lib/');
  e.respondWith((async () => {
    const hit = await caches.match(e.request, { ignoreSearch: true }); if (hit) return hit;
    const r = await fetch(e.request);
    if (r.ok && strokes) (await caches.open(NET)).put(e.request, r.clone());
    return r;
  })());
});
