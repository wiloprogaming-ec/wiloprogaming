const CACHE_WILO = "wilo-v6";
const FILES_WILO = ["/", "/manifest.json", "/icono-192.png", "/icono-512.png", "/wp_trending_v2.js"];
self.addEventListener("install", e => { self.skipWaiting(); e.waitUntil(caches.open(CACHE_WILO).then(c => c.addAll(FILES_WILO).catch(()=>{}))); });
self.addEventListener("activate", e => { self.clients.claim(); e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE_WILO).map(k => caches.delete(k))))); });
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  e.respondWith(fetch(e.request).then(r => { let cl = r.clone(); caches.open(CACHE_WILO).then(c => c.put(e.request, cl)).catch(()=>{}); return r; }).catch(() => caches.match(e.request)));
});
