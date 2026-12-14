/* AnkurX service worker: makes the site installable and readable offline.
   Pages and data: network first (always fresh when online), saved copy when offline.
   Images and fonts: saved copy first (saves mobile data). Bump VERSION to reset all caches. */
const VERSION = "v1";
const PAGES = "ankurx-pages-" + VERSION, DATA = "ankurx-data-" + VERSION, MEDIA = "ankurx-media-" + VERSION;
const SHELL = ["/", "/offline.html", "/manifest.webmanifest", "/app/icon-192.png", "/img/kk_author.jpg"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(PAGES).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", e => {
  const keep = [PAGES, DATA, MEDIA];
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("ankurx-") && !keep.includes(k)).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

function cleanUrl(u) { const x = new URL(u); x.search = ""; x.hash = ""; return x.toString(); }
async function trim(name, max) {
  const c = await caches.open(name), ks = await c.keys();
  for (let i = 0; i < ks.length - max; i++) await c.delete(ks[i]);
}
async function networkFirst(req, cacheName, fallbackOffline) {
  const key = cleanUrl(req.url);
  try {
    const res = await fetch(req);
    if (res && res.ok) { const c = await caches.open(cacheName); c.put(key, res.clone()); trim(cacheName, 150); }
    return res;
  } catch (err) {
    const hit = await caches.match(key);
    if (hit) return hit;
    if (fallbackOffline) return caches.match("/offline.html");
    throw err;
  }
}
async function cacheFirst(req, cacheName, max) {
  const hit = await caches.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res && (res.ok || res.type === "opaque")) { const c = await caches.open(cacheName); c.put(req, res.clone()); trim(cacheName, max); }
  return res;
}

self.addEventListener("fetch", e => {
  const req = e.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  const same = url.origin === self.location.origin;
  if (req.mode === "navigate" && same) { e.respondWith(networkFirst(req, PAGES, true)); return; }
  if (same && url.pathname.startsWith("/data/")) { e.respondWith(networkFirst(req, DATA, false)); return; }
  if (same && /\.(jpe?g|png|webp|gif|svg)$/i.test(url.pathname)) { e.respondWith(cacheFirst(req, MEDIA, 120)); return; }
  if (url.hostname === "fonts.googleapis.com" || url.hostname === "fonts.gstatic.com") { e.respondWith(cacheFirst(req, MEDIA, 120)); return; }
});
