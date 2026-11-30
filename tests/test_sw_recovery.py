"""Fix 4 and the second-window case (fix 6).
A build that never reaches Home (its app crashes on start) is replaced by a fixed build on the next online visit, without the child closing every window:
the boot watchdog in the entry code (src/swupdate.js, started by src/main.js) offers the takeover. And with a second window open the takeover waits and
nothing is reloaded under either window."""
from conftest import open_app, cache_keys, wait_until, SwWatch, APP

FAST_WATCHDOG = 'window.__sgWatchdogMs = 2500'   # the real value is 15 s


def test_broken_build_is_replaced_without_closing_windows(ctx, site, builds):
    ctx.add_init_script(FAST_WATCHDOG)
    site.root = builds['broken']
    watch = SwWatch(ctx)
    pg = ctx.new_page(); pg.goto(site.url + '?fast=1#/play')
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: 'sound-garden-code-broken' in cache_keys(pg), 20, 'broken build installed')
    pg.reload()                                  # now controlled by the broken worker
    pg.wait_for_timeout(1500)
    assert pg.locator('#app .home, #app .whocard, #app .splash-play, #app .hatch-seed').count() == 0, 'the broken build really does not start'
    pg.evaluate('window.__marker = 1')

    site.root = builds['b']                      # the fixed build, with its own fixed worker
    pg.evaluate('navigator.serviceWorker.getRegistration().then(r => r.update())')
    watch.wait(lambda w: w.has('installed'), 30, 'fixed build waiting')
    wait_until(lambda: marker_gone(pg), 30, 'the watchdog took the fixed worker live (page reloaded)')   # one window, never closed
    pg.wait_for_selector(APP, timeout=20000)
    wait_until(lambda: 'sound-garden-code-broken' not in cache_keys(pg) and 'sound-garden-code-b' in cache_keys(pg), 20, 'only the fixed build remains')


def test_second_window_blocks_the_takeover_and_nothing_reloads(ctx, site, builds):
    site.root = builds['a']
    watch = SwWatch(ctx)
    w1 = open_app(ctx, site)
    w1.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: 'sound-garden-code-a' in cache_keys(w1), 20, 'build a installed')
    w1.reload(); w1.wait_for_selector(APP)
    w2 = ctx.new_page(); w2.goto(site.url + '?fast=1#/teach'); w2.wait_for_selector('.teachpage')
    w1.evaluate('window.__marker = 1'); w2.evaluate('window.__marker = 2')

    site.root = builds['b']
    w1.evaluate('navigator.serviceWorker.getRegistration().then(r => r.update())')
    watch.wait(lambda w: w.has('installed'), 30, 'build b waiting')
    w1.evaluate("navigator.serviceWorker.getRegistration().then(r => r.waiting.postMessage({ type: 'activate' }))")   # what Home / the watchdog would send
    w1.wait_for_timeout(4000)
    assert watch.has('installed') and not watch.has('redundant'), 'two windows: the new worker keeps waiting'
    assert w1.evaluate('window.__marker') == 1 and w2.evaluate('window.__marker') == 2, 'neither window was reloaded'

    pg = close_all(ctx, site, watch)             # closing every window still gets the update through
    wait_until(lambda: 'sound-garden-code-a' not in cache_keys(pg), 30, 'old code cache removed after the takeover')


def close_all(ctx, site, watch):
    from conftest import close_all_and_take_over
    return close_all_and_take_over(ctx, site, watch)


def marker_gone(pg):
    try: return pg.evaluate('window.__marker') is None
    except Exception: return False
