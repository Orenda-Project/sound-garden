"""Fix 1: an install that cannot fetch every file must fail, so a half-filled code cache never goes live. The old worker and the old code stay in
charge, and the site still works offline."""
from conftest import open_app, cache_keys, wait_until, SwWatch, APP


def test_failed_install_leaves_the_old_worker_and_old_code_in_charge(ctx, site, builds):
    site.root = builds['old']                    # a device running the live (pre-M1a) worker: code and audio in sg-v1
    watch = SwWatch(ctx)
    pg = open_app(ctx, site)
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: any('/assets/' in p for p in cache_keys(pg, 'sg-v1')), 20, 'old code cached')
    before = cache_keys(pg, 'sg-v1')

    site.fail = lambda p: 'zz-new-lazy' in p    # the connection breaks partway through the new worker's install (one new file out of ~75 cannot be fetched)
    site.root = builds['bextra']
    pg.evaluate('navigator.serviceWorker.getRegistration().then(r => r.update())')
    watch.wait(lambda w: w.has('redundant'), 30, 'the new worker to fail its install')

    assert not watch.has('installed'), 'a failed install never becomes a waiting worker'
    assert not any(k.startswith('sound-garden-code-') for k in cache_keys(pg)), 'no half-filled code cache is left behind'
    assert all(p in cache_keys(pg, 'sg-v1') for p in before), 'the old code and audio are untouched'

    for p in ctx.pages:
        if p is not watch.page: p.close()
    ctx.set_offline(True)                        # offline, new window: still the old worker and the old code
    for h, sel in [('', '.landing'), ('#/play', APP)]:
        q = ctx.new_page(); q.goto(site.url + '?fast=1' + h); q.wait_for_selector(sel, timeout=20000)
