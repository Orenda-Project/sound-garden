// Sound Garden service worker: makes the site work offline after the first visit. No secrets.
//  - audio, pictures and printable pages live in their own long-lived cache, sg-v1 (name kept on purpose: devices already hold the clips
//    there, and it is never wiped by an update). Cache first: they never change under the same name; clips are stored as they are played.
//  - app code (index.html, scripts, styles, fonts) lives in a cache named for the build, sg-code-<build>. A new build installs next to the old one
//    and waits; it takes over when every Sound Garden window is closed, or when the page asks for it at Home with no lesson open.
//    So the code under an open lesson never changes. Pages and JSON are network first (3.5 s, then the cache), so a new deploy shows on the next load.
//  - only this site's own caches are ever deleted: names starting sg-code-. Other sites share this origin; their caches are never touched.
//  - the app can ask for the core clips (sounds, instructions) to be fetched ahead, a few MB, once
const BUILD = '__SG_BUILD__';
const MEDIA = 'sg-v1';
const CODE = 'sg-code-' + BUILD;
const MEDIA_RE = /\/(audio|img|practice)\/|\.(ogg|webp|pdf)$/;
const ASSET_RE = /\/assets\/|\.woff2$/;
// what older workers wrongly kept in sg-v1 next to the media: pages, scripts, styles, json, icons
const OLD_CODE_RE = /\/assets\/|\/$|\.(html|json|webmanifest|js|css|png|woff2)$/;
const NETWORK_WAIT = 3500;

// install: the pages plus every built script, style and font listed in asset-manifest.json (vite), so the whole app opens offline.
// Count the files that failed and keep the count at /__sg/precache-failures in the code cache (a number a test or a grown-up can read).
self.addEventListener('install', (e) => {
  e.waitUntil((async () => {
    const c = await caches.open(CODE);
    let failed = 0;
    const add = async (u, fresh) => { try { await c.add(new Request(u, fresh ? { cache: 'reload' } : undefined)); } catch { failed++; } };
    await Promise.all(['./', './index.html', './manifest.webmanifest', './icon-192.png'].map((u) => add(u, true)));
    try {
      const m = await (await fetch('./asset-manifest.json', { cache: 'no-store' })).json(), files = new Set();
      for (const v of Object.values(m)) { files.add(v.file); (v.css || []).forEach((f) => files.add(f)); (v.assets || []).forEach((f) => files.add(f)); }
      await Promise.all([...files].map((f) => add('./' + f, false)));
    } catch { failed++; /* dev server: no manifest */ }
    await c.put('/__sg/precache-failures', new Response(String(failed)));
  })());
});

// activate: drop older code caches (ours only), then take old code out of sg-v1 in small batches, one delete at a time per batch, never copying anything
self.addEventListener('activate', (e) => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith('sg-code-') && k !== CODE) await caches.delete(k);
  const c = await caches.open(MEDIA), reqs = await c.keys();
  const old = reqs.filter((r) => { const p = new URL(r.url).pathname; return !MEDIA_RE.test(p) && OLD_CODE_RE.test(p); });
  for (let i = 0; i < old.length; i += 50) await Promise.all(old.slice(i, i + 50).map((r) => c.delete(r)));
})()));

const sameOrigin = (u) => u.origin === location.origin;
self.addEventListener('fetch', (e) => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || !sameOrigin(u)) return;
  const media = MEDIA_RE.test(u.pathname);
  if (media || ASSET_RE.test(u.pathname)) {
    e.respondWith((async () => {
      const c = await caches.open(media ? MEDIA : CODE), hit = await c.match(r.url);
      if (hit) return hit;
      // a media request carries a Range header and gets a 206 that cannot be cached: fetch the whole file once instead
      const res = await fetch(new Request(r.url, { credentials: 'omit' }));
      if (res.ok) c.put(r.url, res.clone()).catch(() => {});
      return res;
    })());
    return;
  }
  // pages, json, manifest: network first, but never wait longer than NETWORK_WAIT when there is a copy to show
  e.respondWith((async () => {
    const c = await caches.open(CODE);
    const copy = async () => (await c.match(r)) || (r.mode === 'navigate' ? await c.match('./index.html') : undefined);
    const net = fetch(r.url, { cache: 'no-cache' }).then((res) => { if (res.ok) c.put(r, res.clone()).catch(() => {}); return res; });
    const first = await Promise.race([
      net.catch(async () => (await copy()) || Response.error()),
      new Promise((done) => setTimeout(async () => done(await copy()), NETWORK_WAIT)),
    ]);
    return first || net.catch(() => Response.error());
  })());
});

self.addEventListener('message', (e) => {
  const t = e.data?.type;
  if (t === 'activate') {
    // the page is at Home with no lesson open and asks this waiting worker to take over; refuse while a second window is open
    e.waitUntil((async () => {
      const wins = await self.clients.matchAll({ type: 'window', includeUncontrolled: true });
      if (wins.length <= 1) self.skipWaiting();
    })());
    return;
  }
  if (t !== 'prefetch') return;
  e.waitUntil((async () => {
    const c = await caches.open(MEDIA); let done = 0;
    for (let i = 0; i < e.data.urls.length; i += 8) {
      await Promise.all(e.data.urls.slice(i, i + 8).map(async (p) => { const u = new URL(p, self.registration.scope).href; if (await c.match(u)) { done++; return; } try { const res = await fetch(u); if (res.ok) { await c.put(u, res); done++; } } catch { /* offline: retry next visit */ } }));
    }
    (await self.clients.matchAll()).forEach((cl) => cl.postMessage({ type: 'prefetched', n: done }));
  })());
});
