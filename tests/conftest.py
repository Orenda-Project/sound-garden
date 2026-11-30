"""Shared test setup: builds of the site, a switchable static server that can hang chosen requests, a browser.

Builds: `a` and `b` are real `vite build`s of this checkout with SG_BUILD_ID set (a and b), `old` is build a with the service worker that shipped on master
before M1a (tests/fixtures/sw-old-v1.js, which keeps code and audio together in sg-v1). The 78 MB audio folder is linked, not copied.
"""
import http.server, os, pathlib, shutil, subprocess, sys, threading, time
import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools/engine-compat/tools'))   # engine_compat (goto -> #/play) and _onb (walk the first run to Home)


def build(out: pathlib.Path, build_id: str):
    env = dict(os.environ, SG_BUILD_ID=build_id)
    subprocess.run(['npx', 'vite', 'build', '--outDir', str(out), '--emptyOutDir'], cwd=ROOT, env=env, check=True, capture_output=True)
    shutil.rmtree(out / 'audio'); os.symlink(ROOT / 'public/audio', out / 'audio')


@pytest.fixture(scope='session')
def builds(tmp_path_factory):
    base = tmp_path_factory.mktemp('builds')
    a, b, old = base / 'a', base / 'b', base / 'old'
    build(a, 'a'); build(b, 'b')
    shutil.copytree(a, old, symlinks=True)
    shutil.copy(ROOT / 'tests/fixtures/sw-old-v1.js', old / 'sw.js')
    return {'a': a, 'b': b, 'old': old}


class Site:
    """Serves `root` (switchable) with GitHub-Pages-like caching headers; `hang` is a predicate on the path whose requests are accepted and never answered."""
    def __init__(self, root):
        self.root, self.hang = pathlib.Path(root), None
        site = self

        class H(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *a, **k): super().__init__(*a, directory=str(site.root), **k)
            def do_GET(self):
                if site.hang and site.hang(self.path.split('?')[0]): time.sleep(60); return
                del self.headers["If-Modified-Since"]   # always a full 200 (file times of the test builds are arbitrary)
                super().do_GET()
            def end_headers(self): self.send_header('Cache-Control', 'max-age=600'); super().end_headers()
            def log_message(self, *a): pass

        class S(http.server.ThreadingHTTPServer): daemon_threads = True
        self.srv = S(('127.0.0.1', 0), H)
        self.url = f'http://localhost:{self.srv.server_address[1]}/'
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()

    def close(self): self.srv.shutdown(); self.srv.server_close()


@pytest.fixture
def site(builds):
    s = Site(builds['a'])
    yield s
    s.close()


@pytest.fixture(scope='session')
def browser():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()


@pytest.fixture
def ctx(browser):
    c = browser.new_context(viewport={'width': 390, 'height': 844})
    yield c
    c.close()


def wait_until(fn, secs=30, msg='condition'):
    end = time.time() + secs
    while time.time() < end:
        v = fn()
        if v: return v
        time.sleep(0.25)
    raise AssertionError(f'timed out after {secs}s waiting for {msg}')


APP = '.splash-play, .whocard, .hatch-seed, .home'


def open_app(ctx, site, hash='#/play'):
    pg = ctx.new_page(); pg.goto(site.url + '?fast=1' + hash); pg.wait_for_selector(APP, timeout=30000)
    return pg


def cache_keys(pg, name=None):
    """All cache names, or the entry paths of one cache."""
    if name is None: return pg.evaluate('caches.keys()')
    return pg.evaluate("n => caches.open(n).then(c => c.keys()).then(k => k.map(r => new URL(r.url).pathname))", name)


def close_all_then_reopen(ctx, site, done, tries=4):
    """A user closes every Sound Garden window and opens the site again. Chromium hands over to a waiting worker only after the old windows are gone,
    so a page opened too soon still belongs to the old worker: wait, open, look, and close again if it has not happened yet."""
    for _ in range(tries):
        for p in ctx.pages: p.close()
        time.sleep(3)
        pg = ctx.new_page(); pg.goto(site.url + '?fast=1#/play')
        try:
            wait_until(lambda: done(pg), 10, 'new worker active')
            return pg
        except AssertionError:
            pass
    raise AssertionError('the waiting worker never took over after every window was closed')
