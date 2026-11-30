"""Cleanup of old code (the worker deletes older code caches and old code in sg-v1 only when a page that runs the new code asks, and only when it is safe).
Each test here is built to fail when one specific guard is removed:
  - another window may still be on old code            -> test_second_window...      (worker: only one window open)
  - a page that lived through a takeover is on old code -> test_page_that_lived...     (page: the `!stale` condition in src/swupdate.js)
  - a newer build is waiting or installing              -> test_cleanup_never_deletes... (worker: registration.waiting || installing)
Every chunk fetch below follows an emptied browser HTTP cache, so the answer can only come from the worker's caches."""
import _onb
from conftest import open_app, cache_keys, wait_until, SwWatch, APP, clear_http_cache


def old_chunk_status(ctx, watch, pg):
    clear_http_cache(ctx, watch.page)
    return pg.evaluate("fetch('assets/zz-old-lazy.js').then(r => r.status)")


def lesson_on_old_code_then_takeover(ctx, site, builds, watch):
    """A window in a lesson on old code (alazy); build b takes over under it as the child leaves Home. The window is now stale (reload pending)."""
    site.root = builds['alazy']
    pg = open_app(ctx, site)
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: 'sound-garden-code-a' in cache_keys(pg), 20, 'build a installed')
    pg.reload(); _onb.to_first_sitting(pg, 'B')
    pg.evaluate("window.__marker = 42; window.__cc = 0; navigator.serviceWorker.addEventListener('controllerchange', () => window.__cc++)")
    site.root = builds['b']
    pg.evaluate('navigator.serviceWorker.getRegistration().then(r => r.update())')
    watch.wait(lambda w: w.has('installed'), 30, 'build b waiting')
    pg.evaluate("navigator.serviceWorker.getRegistration().then(r => r.waiting.postMessage({ type: 'activate' }))")
    wait_until(lambda: pg.evaluate('window.__cc') == 1, 30, 'the new worker took over')
    return pg


def test_second_window_on_new_code_does_not_clean_up_under_a_window_on_old_code(ctx, site, builds):
    watch = SwWatch(ctx)
    w1 = lesson_on_old_code_then_takeover(ctx, site, builds, watch)
    w2 = ctx.new_page(); w2.goto(site.url + '?fast=1#/teach'); w2.wait_for_selector('.teachpage')   # a window on the new code
    w2.wait_for_timeout(5500)                    # its cleanup request goes out 3 s after it starts
    assert old_chunk_status(ctx, watch, w1) == 200, 'the window still on old code keeps its chunks'
    assert w1.evaluate('window.__marker') == 42 and w1.locator('.sitting').count() == 1


def test_page_that_lived_through_a_takeover_does_not_ask_for_cleanup(ctx, site, builds):
    # the takeover happens within a second of the page starting, before the page's own 3 s cleanup request; that request must not go out
    site.root = builds['alazy']
    watch = SwWatch(ctx)
    pg = open_app(ctx, site)
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: 'sound-garden-code-a' in cache_keys(pg), 20, 'build a installed')
    pg.close()
    site.root = builds['b']
    pg = ctx.new_page(); pg.goto(site.url + '?fast=1#/play')      # controlled by a, in the app, not at a safe moment
    pg.evaluate("window.__cc = 0; navigator.serviceWorker.addEventListener('controllerchange', () => window.__cc++); navigator.serviceWorker.getRegistration().then(r => r.update())")
    watch.wait(lambda w: w.has('installed'), 30, 'build b waiting')
    pg.evaluate("navigator.serviceWorker.getRegistration().then(r => r.waiting.postMessage({ type: 'activate' }))")
    wait_until(lambda: pg.evaluate('window.__cc') == 1, 30, 'the new worker took over')
    pg.wait_for_timeout(5000)                    # past its own cleanup timer
    assert old_chunk_status(ctx, watch, pg) == 200, 'a page on old code never triggers the removal of old code'


def test_cleanup_never_deletes_the_cache_of_a_waiting_build(ctx, site, builds):
    site.root = builds['a']
    watch = SwWatch(ctx)
    pg = open_app(ctx, site)
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: 'sound-garden-code-a' in cache_keys(pg), 20, 'build a installed')
    pg.reload(); pg.wait_for_selector(APP)       # a page on build a, controlled by it
    site.root = builds['b']
    pg.evaluate('navigator.serviceWorker.getRegistration().then(r => r.update())')
    watch.wait(lambda w: w.has('installed'), 30, 'build b waiting')
    assert 'sound-garden-code-b' in cache_keys(pg)
    pg.evaluate("navigator.serviceWorker.controller.postMessage({ type: 'cleanup' })")   # what a page on build a sends 3 s after it starts
    pg.wait_for_timeout(2000)
    assert 'sound-garden-code-b' in cache_keys(pg), 'the waiting build keeps its cache'
