"""A returning child, then a deploy whose install keeps failing (weak data). The next online visit must not put the new page into the cache of the
build that is running: its entry chunks would never be cached, and once the browser's HTTP cache has expired the play page is blank offline."""
from conftest import open_app, cache_keys, wait_until, SwWatch, APP, clear_http_cache


def test_failed_install_deploy_does_not_blank_the_offline_play_page(ctx, site, builds):
    site.root = builds['a']
    watch = SwWatch(ctx)
    pg = open_app(ctx, site)
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: 'sound-garden-code-a' in cache_keys(pg), 20, 'build a installed')
    pg.reload(); pg.wait_for_selector(APP); pg.close()          # a controlled visit

    site.fail = lambda p: 'zz-new-lazy' in p                     # the next deploy: new chunk names, and its install cannot finish
    site.root = builds['bnew']
    q = ctx.new_page(); q.goto(site.url + '?fast=1#/play'); q.wait_for_selector(APP)      # one online visit
    watch.wait(lambda w: w.has('redundant'), 30, 'the new worker to fail its install')
    q.wait_for_timeout(1500)                                     # time for any background refresh of the page copy
    q.close()
    clear_http_cache(ctx, watch.page)                            # ten minutes later: the browser's own copies have expired
    ctx.set_offline(True)
    r = ctx.new_page(); r.goto(site.url + '?fast=1#/play')
    r.wait_for_selector(APP, timeout=15000)                      # blank page = this times out
