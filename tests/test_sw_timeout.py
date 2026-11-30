"""Network first must not hang the app: when the server accepts index.html and *.json requests and never answers (a bad mobile connection),
#/play still renders from the cache within 5 s (3.5 s wait, then the copy). Second case: offline."""
import time
from conftest import open_app, cache_keys, wait_until

APP = '.splash-play, .whocard, .hatch-seed, .home'


def hung(path): return path.endswith('/') or path.endswith('.html') or path.endswith('.json') or path.endswith('.webmanifest')


def test_play_renders_when_pages_and_json_hang(ctx, site, builds):
    site.root = builds['a']
    pg = open_app(ctx, site)
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: 'sg-code-a' in cache_keys(pg), 20, 'code cached')
    pg.close()
    site.hang = hung
    q = ctx.new_page(); t = time.time()
    q.goto(site.url + '?fast=1#/play', wait_until='commit')   # the page document is the hanging request: the worker answers from its copy after 3.5 s
    q.wait_for_selector(APP, timeout=5000)
    assert time.time() - t < 5, 'rendered within 5 s'
    q.close()
    ctx.set_offline(True); site.hang = None
    r = ctx.new_page(); r.goto(site.url + '?fast=1#/play'); r.wait_for_selector(APP, timeout=10000)
