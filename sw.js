// Guarda la portada (guía de campo) y el mapa para que funcionen sin cobertura.
const C = 'setas-v4';
const FILES = ['./', './index.html', './mapa.html', './especie.html', './comparar.html', './manifest.webmanifest', './icon-192.png', './icon-512.png', './favicon.png'];
const EXT = ['https://unpkg.com/leaflet@1.9.4/dist/leaflet.css', 'https://unpkg.com/leaflet@1.9.4/dist/leaflet.js'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(C).then(async c => { await c.addAll(FILES); for (const u of EXT){ try { await c.add(new Request(u, {mode:'cors'})); } catch(err){} } }));
  self.skipWaiting();
});
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== C).map(x => caches.delete(x))))); self.clients.claim(); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET') return;
  if (EXT.includes(u.href)){ e.respondWith(caches.match(e.request).then(r => r || fetch(e.request))); return; }
  if (u.origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => { const cp = r.clone(); caches.open(C).then(c => c.put(e.request, cp)); return r; }).catch(() => caches.match(e.request, {ignoreSearch: true}).then(r => r || caches.match('./index.html'))));
});
