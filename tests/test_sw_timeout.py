"""Fix 3: a returning child's first paint never waits for the network. The cached page is served at once and refreshed in the background.
Dead link (requests accepted, never answered), slow-but-alive link (2.5 s), offline: #/play renders from the cache in well under a second.
And a changed page reaches the device: one online visit refreshes the copy, the next load runs the new build."""
import time
from conftest import open_app, cache_keys, wait_until, APP


def hung(path): return path.endswith('/') or path.endswith('.html') or path.endswith('.json') or path.endswith('.webmanifest')


def returning_child(ctx, site, builds):
    site.root = builds['a']
    pg = open_app(ctx, site)
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: 'sound-garden-code-a' in cache_keys(pg), 20, 'code cached')
    pg.close()
    q = ctx.new_page(); q.goto(site.url + '?fast=1#/play'); q.wait_for_selector(APP); q.close()   # a controlled visit: the worker has the page copy


def timed_render(ctx, site):
    q = ctx.new_page(); t = time.time()
    q.goto(site.url + '?fast=1#/play', wait_until='commit')
    q.wait_for_selector(APP, timeout=5000)
    dt = time.time() - t; q.close(); return dt


def test_dead_link(ctx, site, builds):
    returning_child(ctx, site, builds)
    site.hang = hung
    assert timed_render(ctx, site) < 1.0


def test_slow_but_alive_link(ctx, site, builds):
    returning_child(ctx, site, builds)
    site.delay = lambda p: 2.5 if hung(p) else 0
    assert timed_render(ctx, site) < 1.0


def test_offline(ctx, site, builds):
    returning_child(ctx, site, builds)
    ctx.set_offline(True)
    assert timed_render(ctx, site) < 1.0


def test_a_changed_page_reaches_the_device_on_the_next_load(ctx, site, builds):
    returning_child(ctx, site, builds)
    site.root = builds['bmark']                  # deploy: index.html now carries window.__build
    q = ctx.new_page(); q.goto(site.url + '?fast=1#/play'); q.wait_for_selector(APP)   # this visit shows the copy and refreshes it
    wait_until(lambda: q.evaluate("caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('sound-garden-code-')).map(k => caches.open(k).then(c => c.matchAll()).then(rs => Promise.all(rs.map(r => r.url.endsWith('index.html') || r.url.includes('?fast=1') ? r.clone().text() : '')))))).then(x => JSON.stringify(x).includes('bmark'))"), 20, 'copy refreshed in the background')
    q.close()
    r = ctx.new_page(); r.goto(site.url + '?fast=1#/play'); r.wait_for_selector(APP)
    assert r.evaluate('window.__build') == 'bmark', 'the next load runs the new page'
