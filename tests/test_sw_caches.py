"""A device that holds the OLD worker's sg-v1 cache (code and audio mixed) is updated to the new worker.
(a) its audio is still there afterwards, (b) the site works offline after the update, (c) caches with other names are untouched.
The old worker is the one that shipped before M1a (tests/fixtures/sw-old-v1.js)."""
from conftest import open_app, cache_keys, wait_until, close_all_and_take_over, SwWatch

SEED_AUDIO = ['audio/zz-seed-1.ogg', 'audio/zz-seed-2.ogg', 'img/zz-seed-3.webp']


def test_old_cache_audio_kept_offline_works_other_caches_untouched(ctx, site, builds):
    site.root = builds['old']
    watch = SwWatch(ctx)
    pg = open_app(ctx, site)
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    # the old worker has cached the page's code and, once idle, the core clips, all in sg-v1
    wait_until(lambda: len([p for p in cache_keys(pg, 'sg-v1') if '/audio/' in p]) > 200, 30, 'old worker prefetch')
    before = [p for p in cache_keys(pg, 'sg-v1') if '/audio/' in p]
    assert any('/assets/' in p for p in cache_keys(pg, 'sg-v1')), 'old cache holds code too'
    pg.evaluate("""async (names) => {
      const c = await caches.open('sg-v1');
      for (const n of names) await c.put(new URL(n, location.href).href, new Response('seeded ' + n, { headers: { 'content-type': 'audio/ogg' } }));
      await c.put(new URL('assets/old-chunk-zz.js', location.href).href, new Response('old code'));
      const o = await caches.open('other-site-cache'); await o.put(location.origin + '/other-site/', new Response('theirs'));
    }""", SEED_AUDIO)

    site.root = builds['b']                      # deploy the new build
    pg.evaluate('navigator.serviceWorker.getRegistration().then(r => r.update())')
    wait_until(lambda: pg.evaluate('navigator.serviceWorker.getRegistration().then(r => !!r.waiting)'), 30, 'new worker waiting')
    assert any(k.startswith('sound-garden-code-b') for k in cache_keys(pg)), 'new code cache is filled at install'
    assert any('/assets/old-chunk-zz.js' in p for p in cache_keys(pg, 'sg-v1')), 'nothing is deleted while the new worker only waits'

    # every window closed: the waiting worker takes over; the first page it serves tells it to clear the old code out of sg-v1
    pg = close_all_and_take_over(ctx, site, watch)
    wait_until(lambda: not any('old-chunk-zz' in p for p in cache_keys(pg, 'sg-v1')), 30, 'old code removed from sg-v1 after the takeover')
    pg.wait_for_selector('.splash-play, .whocard, .hatch-seed, .home', timeout=30000)

    keys, media = cache_keys(pg), cache_keys(pg, 'sg-v1')
    assert 'other-site-cache' in keys and cache_keys(pg, 'other-site-cache') == ['/other-site/'], '(c) another site\'s cache is untouched'
    assert 'sound-garden-code-b' in keys and 'sg-v1' in keys
    for n in SEED_AUDIO: assert any(p.endswith('/' + n) for p in media), f'(a) {n} kept'
    assert all(p in media for p in before), '(a) every clip the old worker had cached is still there'
    assert not any('/assets/' in p or p.endswith('index.html') or p.endswith('/') for p in media), 'old code is out of the media cache'
    assert pg.evaluate("caches.open('sound-garden-code-b').then(c => c.match('/__sg/precache-failures')).then(r => r.text())") == '0'

    ctx.set_offline(True)                        # (b) offline after the update: the app opens, and kept audio plays from the cache
    for h, sel in [('', '.landing'), ('#/play', '.splash-play, .whocard, .hatch-seed, .home'), ('#/teach', '.teachpage')]:
        q = ctx.new_page(); q.goto(site.url + '?fast=1' + h); q.wait_for_selector(sel, timeout=20000)
    got = q.evaluate("(n) => Promise.all(n.map(u => fetch(u).then(r => r.status + ':' + r.headers.get('content-type'))))", SEED_AUDIO[:2] + [before[0].split('/')[-2] + '/' + before[0].split('/')[-1]])
    assert got[0].startswith('200') and got[1].startswith('200') and got[2].startswith('200'), got
