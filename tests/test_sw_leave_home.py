"""Fix 2: the child leaves Home while the takeover is in flight. The page then holds old code under the new worker. It must keep working (old lazy
chunks still served), must not be reloaded in the middle of the lesson, and moves to the new code at the next Home."""
import _onb
from conftest import open_app, cache_keys, wait_until, SwWatch, APP, clear_http_cache


def test_takeover_while_in_a_lesson_keeps_old_chunks_until_next_home(ctx, site, builds):
    site.root = builds['alazy']                  # build a, plus a lazy chunk that build b does not have
    watch = SwWatch(ctx)
    pg = open_app(ctx, site)
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: 'sound-garden-code-a' in cache_keys(pg), 20, 'build a installed')
    pg.reload(); _onb.to_first_sitting(pg, 'B')  # a lesson is open under the worker of build a
    pg.evaluate("window.__marker = 42; window.__cc = 0; navigator.serviceWorker.addEventListener('controllerchange', () => window.__cc++)")

    site.root = builds['b']                      # deploy b: the new worker installs and waits (the page is not at Home)
    pg.evaluate('navigator.serviceWorker.getRegistration().then(r => r.update())')
    watch.wait(lambda w: w.has('installed'), 30, 'build b waiting')
    # the takeover message is already on its way when the child leaves Home: send it now, from inside the lesson
    pg.evaluate("navigator.serviceWorker.getRegistration().then(r => r.waiting.postMessage({ type: 'activate' }))")
    wait_until(lambda: pg.evaluate('window.__cc') == 1, 30, 'the new worker took over')

    assert pg.evaluate('window.__marker') == 42, 'no reload in the middle of the lesson'
    assert pg.locator('.sitting').count() == 1
    clear_http_cache(ctx, watch.page)            # so the answer can only come from the worker, not from the browser's own cache
    st = pg.evaluate("fetch('assets/zz-old-lazy.js').then(r => r.status)")
    assert st == 200, 'an old lazy chunk, gone from the server, is still served to the old page'

    pg.evaluate('window.__engine.app.home()')    # back to Home: now the page can safely load the new code
    wait_until(lambda: _marker_gone(pg), 30, 'reload at Home')
    pg.wait_for_selector(APP, timeout=20000)
    wait_until(lambda: 'sound-garden-code-a' not in cache_keys(pg) and not any('zz-old-lazy' in p for p in cache_keys(pg, 'sg-v1')), 30, 'old code cleared')
    assert 'sound-garden-code-b' in cache_keys(pg)


def _marker_gone(pg):
    try: return pg.evaluate('window.__marker') is None
    except Exception: return False
