/* MindSkyra Institute – service worker
   • Pages: network first, saved copy when offline (every page a student opens is kept for offline use)
   • CSS / JS / fonts / images: served from the saved copy, refreshed in the background
   • Never touches logins, Firebase or analytics */
const VERSION = 'msk-v3';
const PAGES = VERSION + '-pages';
const ASSETS = VERSION + '-assets';
const PRECACHE = [
  '/', '/free-library.html', '/12th/', '/11th/', '/10th/', '/offline.html',
  '/free-library/study.css?v=1', '/free-library/study.js?v=1', '/assets/fonts/bodoni-moda.woff2',
  '/free-library/library.css', '/free-library/practice.css', '/free-library/practice.js',
  '/free-library/katex/katex.min.css', '/install.js',
  '/assets/logo-mark.png', '/assets/logo-mark-160.png', '/favicon-192x192.png'
];
const SKIP = /firestore|firebase|identitytoolkit|securetoken|googletagmanager|google-analytics|gtag|maps\.googleapis|places|recaptcha/i;
const NO_STORE_PAGES = /\/(admin|teacher|login)\.html/i;

self.addEventListener('install', e => {
  e.waitUntil(caches.open(PAGES).then(c => Promise.all(PRECACHE.map(u => c.add(u).catch(() => {})))));
  self.skipWaiting();
});

self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(k => !k.startsWith(VERSION)).map(k => caches.delete(k)));
    if (self.registration.navigationPreload) await self.registration.navigationPreload.enable();
    await self.clients.claim();
  })());
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (!url.protocol.startsWith('http') || SKIP.test(url.href)) return;

  // Pages
  if (req.mode === 'navigate') {
    e.respondWith((async () => {
      try {
        const fresh = (await e.preloadResponse) || await fetch(req);
        if (fresh && fresh.ok && url.origin === location.origin && !NO_STORE_PAGES.test(url.pathname)) {
          const copy = fresh.clone();
          caches.open(PAGES).then(c => c.put(url.pathname === '/index.html' ? '/' : url.pathname, copy));
        }
        return fresh;
      } catch (err) {
        const c = await caches.open(PAGES);
        return (await c.match(url.pathname === '/index.html' ? '/' : url.pathname)) ||
               (await c.match(url.pathname + '.html')) ||
               (await c.match('/offline.html'));
      }
    })());
    return;
  }

  // Static files from this site, KaTeX fonts, Google Fonts, Tailwind CDN
  const isAsset = /\.(css|js|woff2?|ttf|png|jpe?g|webp|svg|ico|json|webmanifest)$/i.test(url.pathname) ||
                  /fonts\.(googleapis|gstatic)\.com|cdn\.tailwindcss\.com|cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net/.test(url.host);
  if (!isAsset) return;
  e.respondWith((async () => {
    const c = await caches.open(ASSETS);
    const hit = (await c.match(req)) || (await caches.match(req));
    const net = fetch(req).then(r => { if (r && (r.ok || r.type === 'opaque')) c.put(req, r.clone()); return r; }).catch(() => null);
    if (hit) { e.waitUntil(net); return hit; }
    return (await net) || new Response('', { status: 504 });
  })());
});

// Lets the offline page list the chapters saved on this device
self.addEventListener('message', async e => {
  if (e.data !== 'saved-pages') return;
  const c = await caches.open(PAGES);
  const keys = (await c.keys()).map(r => new URL(r.url).pathname).filter(p => p.startsWith('/free-library/') && p.endsWith('.html'));
  e.source && e.source.postMessage({ savedPages: keys });
});
