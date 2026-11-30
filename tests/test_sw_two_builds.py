"""Two real builds, a then b. The new worker waits; it never takes over under an open lesson; it takes over at Home, or when every window is closed;
the offline app then plays clips that were played on the old build."""
import time
from conftest import open_app, cache_keys, wait_until, close_all_and_take_over, SwWatch
import _onb

WAITING = 'navigator.serviceWorker.getRegistration().then(r => !!r.waiting)'
ACTIVE_SCRIPT = 'navigator.serviceWorker.getRegistration().then(r => r.active && r.active.state)'


def marker_gone(pg):
    try: return pg.evaluate('window.__marker') is None
    except Exception: return False   # mid-navigation


def deploy_b_and_wait(pg, site, builds):
    site.root = builds['b']
    pg.evaluate('navigator.serviceWorker.getRegistration().then(r => r.update())')
    wait_until(lambda: pg.evaluate(WAITING), 30, 'build b waiting')


def first_visit_on_a(ctx, site, builds):
    site.root = builds['a']
    pg = open_app(ctx, site)
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: 'sound-garden-code-a' in cache_keys(pg) and len([p for p in cache_keys(pg, 'sg-v1') if '/audio/' in p]) > 200, 30, 'build a installed and core clips cached')
    return pg


def test_open_lesson_keeps_old_code_then_close_all_updates(ctx, site, builds):
    watch = SwWatch(ctx)
    pg = first_visit_on_a(ctx, site, builds)
    # a lesson is open (first sitting, Track B)
    pg.reload(); _onb.to_first_sitting(pg, 'B')
    pg.evaluate('window.__marker = 42')
    deploy_b_and_wait(pg, site, builds)
    time.sleep(6)   # long enough for any wrongly eager takeover or reload
    assert pg.evaluate(WAITING), 'no takeover while a lesson is open'
    assert pg.evaluate('window.__marker') == 42, 'the open lesson was not reloaded'
    assert 'sound-garden-code-a' in cache_keys(pg), 'old code is still there under the open lesson'
    assert pg.locator('.sitting').count() == 1

    # clips played on build a (they are cached as played; first visit was uncontrolled, so play them again now via the worker)
    played = ['audio/' + p.split('/')[-1] for p in cache_keys(pg, 'sg-v1') if '/audio/' in p][:5]
    assert len(played) == 5

    pg = close_all_and_take_over(ctx, site, watch)   # every window closed: build b takes over
    wait_until(lambda: 'sound-garden-code-a' not in cache_keys(pg), 30, 'old code cache removed after the takeover')
    keys = cache_keys(pg)
    assert 'sound-garden-code-b' in keys and 'sg-v1' in keys
    ctx.set_offline(True)
    q = ctx.new_page(); q.goto(site.url + '?fast=1#/play'); q.wait_for_selector('.splash-play, .whocard, .hatch-seed, .home', timeout=20000)
    st = q.evaluate("(n) => Promise.all(n.map(u => fetch(u).then(r => r.status)))", played)
    assert st == [200] * 5, st


def test_home_takes_the_new_worker_live(ctx, site, builds):
    pg = first_visit_on_a(ctx, site, builds)
    pg.reload(); _onb.walk(pg, 'B')                 # ends at Home (.home .node.open)
    pg.evaluate('window.__marker = 42')
    site.root = builds['b']
    pg.evaluate('navigator.serviceWorker.getRegistration().then(r => r.update())')
    # Home asks the waiting worker to take over; the page then shows Home again with the new code (a reload: the marker is gone)
    wait_until(lambda: marker_gone(pg), 40, 'page reloaded at Home')
    pg.wait_for_selector('.splash-play, .whocard, .hatch-seed, .home', timeout=20000)
    wait_until(lambda: 'sound-garden-code-a' not in cache_keys(pg) and 'sound-garden-code-b' in cache_keys(pg), 20, 'only the new code cache is left')
    assert not pg.evaluate(WAITING)
