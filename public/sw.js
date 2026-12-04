// Sound Garden service worker: makes the site work offline after the first visit. No secrets.
//  - audio, pictures and printable pages live in their own long-lived cache, sg-v1 (name kept on purpose: devices already hold the clips
//    there, and it is never wiped by an update). Cache first: they never change under the same name; clips are stored as they are played.
//  - app code (index.html, scripts, styles, fonts) lives in a cache named for the build, sound-garden-code-<build>. Install is all or nothing: if any file
//    cannot be fetched the install fails and the old worker and old code stay in charge. A new build waits; it takes over when every Sound Garden window
//    is closed, or when a page asks for it (src/swupdate.js) at a moment it can reload straight after.
//  - taking over deletes nothing. Old code is cleared only when a page that runs the new code says so ({type:'cleanup'}), and until then old hashed
//    chunks are still served from the old caches, so a page that is still on old code keeps working.
//  - the page shell is served from this build's own copy and never overwritten; JSON is shown from the copy and refreshed in the background.
//  - only this site's own caches are ever deleted: names starting sound-garden-code-. Other sites share this origin; their caches are never touched.
//  - the app can ask for the core clips (sounds, instructions) to be fetched ahead, a few MB, once
//  - /soundcheck/ (the optional sound checker, 0.5 MB) is left alone the same way: the page keeps it in sound-garden-soundcheck-v1
//  - /whistle/ (the optional listening model) is not handled here at all: the page keeps those files in its own cache, sound-garden-whistle-v1 (not sg-v1, not sound-garden-code-*, so cleanup never touches it)
const BUILD = '__SG_BUILD__';
const MEDIA = 'sg-v1';
const CODE_PREFIX = 'sound-garden-code-';
const CODE = CODE_PREFIX + BUILD;
const MEDIA_RE = /\/(audio|img|practice)\/|\.(ogg|webp|pdf)$/;
const ASSET_RE = /\/assets\/|\.woff2$/;
// what older workers wrongly kept in sg-v1 next to the media: pages, scripts, styles, json, icons
const OLD_CODE_RE = /\/assets\/|\/$|\.(html|json|webmanifest|js|css|png|woff2)$/;

// install: the pages plus every built script, style and font listed in asset-manifest.json (vite), so the whole app opens offline.
// All or nothing: one failed file fails the install (the browser tries again on a later visit) and the half-filled cache is deleted.
self.addEventListener('install', (e) => {
  e.waitUntil((async () => {
    try {
      const c = await caches.open(CODE);
      const add = (u, fresh) => c.add(new Request(u, fresh ? { cache: 'reload' } : undefined));
      await Promise.all(['./', './index.html', './manifest.webmanifest', './icon-192.png'].map((u) => add(u, true)));
      const m = await (await fetch('./asset-manifest.json', { cache: 'no-store' })).json(), files = new Set();
      for (const v of Object.values(m)) { files.add(v.file); (v.css || []).forEach((f) => files.add(f)); (v.assets || []).forEach((f) => files.add(f)); }
      await Promise.all([...files].map((f) => add('./' + f, false)));
      await c.put('/__sg/precache-failures', new Response('0'));   // written last: the cache is complete
    } catch (err) {
      await caches.delete(CODE);
      throw err;
    }
  })());
});

// cleanup, asked for by a page that runs the new code: drop older code caches (ours only), then take old code out of sg-v1 in batches of 50
async function cleanup() {
  // another window may still be running old code (a child who left Home during a takeover): leave its chunks alone while more than the asking window is open
  if ((await self.clients.matchAll({ type: 'window', includeUncontrolled: true })).length > 1) return;
  if (self.registration.waiting || self.registration.installing) return;   // a newer build is on its way: its cache must not be mistaken for an old one
  for (const k of await caches.keys()) if (k.startsWith(CODE_PREFIX) && k !== CODE) await caches.delete(k);
  const c = await caches.open(MEDIA), reqs = await c.keys();
  const old = reqs.filter((r) => { const p = new URL(r.url).pathname; return !MEDIA_RE.test(p) && OLD_CODE_RE.test(p); });
  for (let i = 0; i < old.length; i += 50) await Promise.all(old.slice(i, i + 50).map((r) => c.delete(r)));
}

// this build's cache first, then the code of earlier builds (a page may still be on old code), then the old mixed sg-v1
async function codeHit(url) {
  const names = (await caches.keys()).filter((k) => k.startsWith(CODE_PREFIX) && k !== CODE);
  for (const n of [CODE, ...names, MEDIA]) { const hit = await (await caches.open(n)).match(url); if (hit) return hit; }
}

self.addEventListener('fetch', (e) => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin) return;
  if (u.pathname.startsWith(new URL('whistle/', self.registration.scope).pathname)) return;   // the listening files (18 MB) are fetched and kept by the page itself, in sound-garden-whistle-v1, only after a grown-up turns listening on: never cached here
  if (u.pathname.startsWith(new URL('soundcheck/', self.registration.scope).pathname)) return;   // the sound checker files (0.5 MB): fetched and kept by the page itself, in sound-garden-soundcheck-v1, only after a grown-up turns it on
  const media = MEDIA_RE.test(u.pathname);
  if (media || ASSET_RE.test(u.pathname)) {
    e.respondWith((async () => {
      const hit = media ? await (await caches.open(MEDIA)).match(r.url) : await codeHit(r.url);
      if (hit) return hit;
      // a media request carries a Range header and gets a 206 that cannot be cached: fetch the whole file once instead
      const res = await fetch(new Request(r.url, { credentials: 'omit' }));
      if (res.ok) (await caches.open(media ? MEDIA : CODE)).put(r.url, res.clone()).catch(() => {});
      return res;
    })());
    return;
  }
  // The page shell (navigations, index.html): the copy made by this build's own install, at once, and never overwritten. A new shell arrives only with
  // its own worker's all-or-nothing precache, so the page shown always has its chunks cached. (The build id changes whenever index.html does.)
  const shell = r.mode === 'navigate' || /\/$|\.html$/.test(u.pathname);
  if (shell) {
    e.respondWith((async () => {
      const c = await caches.open(CODE);
      const home = u.pathname === new URL('./', self.registration.scope).pathname || u.pathname.endsWith('/index.html');   // the app's own page, any query
      return (await c.match(r)) || (home && await c.match('./index.html')) || fetch(r.url).catch(() => Response.error());
    })());
    return;
  }
  // json, manifest: show the copy at once and refresh it in the background; with no copy, wait for the network
  let finished; e.waitUntil(new Promise((done) => { finished = done; }));
  e.respondWith((async () => {
    const c = await caches.open(CODE), copy = await c.match(r);
    const net = fetch(r.url, { cache: 'no-cache' }).then(async (res) => { if (res.ok) await c.put(r, res.clone()); return res; });
    net.then(finished, finished);
    return copy || net.catch(() => Response.error());
  })());
});

self.addEventListener('message', (e) => {
  const t = e.data?.type;
  if (t === 'activate') {
    // a page asks this waiting worker to take over; refuse while a second window is open
    e.waitUntil((async () => {
      const wins = await self.clients.matchAll({ type: 'window', includeUncontrolled: true });
      if (wins.length <= 1) self.skipWaiting();
    })());
  } else if (t === 'cleanup') {
    e.waitUntil(cleanup());
  } else if (t === 'prefetch') {
    e.waitUntil((async () => {
      const c = await caches.open(MEDIA); let done = 0;
      for (let i = 0; i < e.data.urls.length; i += 8) {
        await Promise.all(e.data.urls.slice(i, i + 8).map(async (p) => { const u = new URL(p, self.registration.scope).href; if (await c.match(u)) { done++; return; } try { const res = await fetch(u); if (res.ok) { await c.put(u, res); done++; } } catch { /* offline: retry next visit */ } }));
      }
      (await self.clients.matchAll()).forEach((cl) => cl.postMessage({ type: 'prefetched', n: done }));
    })());
  }
});
