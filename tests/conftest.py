"""Shared test setup: builds of the site, a switchable static server that can hang chosen requests, a browser.

Builds: `a` and `b` are real `vite build`s of this checkout with SG_BUILD_ID set (a and b), `old` is build a with the service worker that shipped on master
before M1a (tests/fixtures/sw-old-v1.js, which keeps code and audio together in sg-v1). The 78 MB audio folder is linked, not copied.
"""
import http.server, json, os, pathlib, shutil, subprocess, sys, threading, time
import pytest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools/engine-compat/tools'))   # engine_compat (goto -> #/play) and _onb (walk the first run to Home)


def build(out: pathlib.Path, build_id: str, test_hooks: bool = True):
    """test_hooks=True is a TEST build: the ?listen / ?listenhear / ?listenlimit / ?listeninit page flags work. False is what ships (myturn/flag.js)."""
    env = dict(os.environ, SG_BUILD_ID=build_id)
    if test_hooks: env['VITE_SG_TEST'] = '1'
    else: env.pop('VITE_SG_TEST', None)
    subprocess.run(['npx', 'vite', 'build', '--outDir', str(out), '--emptyOutDir'], cwd=ROOT, env=env, check=True, capture_output=True)
    shutil.rmtree(out / 'audio'); os.symlink(ROOT / 'public/audio', out / 'audio')
    shutil.rmtree(out / 'whistle'); os.symlink(ROOT / 'public/whistle', out / 'whistle')   # the 18 MB listening files: linked, not copied


@pytest.fixture(scope='session')
def prodbuild(tmp_path_factory):
    """A build exactly as the live site gets it: no test hooks."""
    out = tmp_path_factory.mktemp('prod') / 'dist'
    build(out, 'prod', test_hooks=False)
    return out


@pytest.fixture(scope='session')
def builds(tmp_path_factory):
    base = tmp_path_factory.mktemp('builds')
    a, b, old = base / 'a', base / 'b', base / 'old'
    build(a, 'a'); build(b, 'b')
    shutil.copytree(a, old, symlinks=True)
    shutil.copy(ROOT / 'tests/fixtures/sw-old-v1.js', old / 'sw.js')
    # a with one extra lazy chunk that a later build does not have (an old hashed chunk a page may still ask for after a takeover)
    alazy = base / 'alazy'; shutil.copytree(a, alazy, symlinks=True)
    (alazy / 'assets/zz-old-lazy.js').write_text('export default 1;')
    man = json.load(open(alazy / 'asset-manifest.json')); man['zz-old-lazy'] = {'file': 'assets/zz-old-lazy.js', 'isDynamicEntry': True}
    json.dump(man, open(alazy / 'asset-manifest.json', 'w'))
    # b plus a new lazy chunk that no device has fetched yet (so its install must really fetch it)
    bextra = base / 'bextra'; shutil.copytree(b, bextra, symlinks=True)
    (bextra / 'assets/zz-new-lazy.js').write_text('export default 2;')
    man = json.load(open(bextra / 'asset-manifest.json')); man['zz-new-lazy'] = {'file': 'assets/zz-new-lazy.js', 'isDynamicEntry': True}
    json.dump(man, open(bextra / 'asset-manifest.json', 'w'))
    # b with a marker in index.html (a changed page)
    bmark = base / 'bmark'; shutil.copytree(b, bmark, symlinks=True)
    html = (bmark / 'index.html').read_text(); (bmark / 'index.html').write_text(html.replace('</head>', '<script>window.__build = "bmark"</script></head>', 1))
    # a build whose app cannot start (the engine chunk throws), with its own build id
    broken = base / 'broken'; shutil.copytree(a, broken, symlinks=True)
    man = json.load(open(broken / 'asset-manifest.json')); eng = broken / man['engine/app/src/main.js']['file']
    eng.write_text('throw new Error("broken build");\n' + eng.read_text())
    rehash(broken, eng, 'broken'); set_build_id(broken, 'a', 'broken')
    # a new build whose entry chunk (and so every chunk that names it) has new hashed names, plus one new lazy file: a real "next deploy"
    bnew = base / 'bnew'; shutil.copytree(b, bnew, symlinks=True)
    man = json.load(open(bnew / 'asset-manifest.json')); entry = bnew / man['index.html']['file']
    entry.write_text(entry.read_text() + '\n/* next deploy */')
    (bnew / 'assets/zz-new-lazy.js').write_text('export default 2;')
    man['zz-new-lazy'] = {'file': 'assets/zz-new-lazy.js', 'isDynamicEntry': True}; json.dump(man, open(bnew / 'asset-manifest.json', 'w'))
    rehash(bnew, entry, 'bnew'); set_build_id(bnew, 'b', 'bnew')
    return {'a': a, 'b': b, 'old': old, 'alazy': alazy, 'bmark': bmark, 'bextra': bextra, 'broken': broken, 'bnew': bnew}


def rehash(dist, chunk, tag):
    """Different content must mean a different hashed name, as in a real build: rename `chunk` and every chunk that names it, until nothing else does."""
    todo, renamed = [chunk], {}
    while todo:
        f = todo.pop(); new = f.name.replace('-', f'-{tag}-', 1); renamed[f.name] = new; f.rename(f.with_name(new))
        for g in (dist / 'assets').glob('*.js'):
            t = g.read_text()
            if f.name in t:
                g.write_text(t.replace(f.name, new))
                if g.name not in renamed and f'-{tag}-' not in g.name and g not in todo: todo.append(g)
    for f in [dist / 'asset-manifest.json', dist / 'index.html']:
        t = f.read_text()
        for was, now in renamed.items(): t = t.replace(was, now)
        f.write_text(t)


def set_build_id(dist, was, now):
    sw = dist / 'sw.js'; sw.write_text(sw.read_text().replace(f"const BUILD = '{was}';", f"const BUILD = '{now}';"))


class Site:
    """Serves `root` (switchable) with GitHub-Pages-like caching headers; `hang` is a predicate on the path whose requests are accepted and never answered."""
    def __init__(self, root):
        self.root, self.hang, self.delay, self.fail = pathlib.Path(root), None, None, None
        site = self

        class H(http.server.SimpleHTTPRequestHandler):
            def __init__(self, *a, **k): super().__init__(*a, directory=str(site.root), **k)
            def do_GET(self):
                path = self.path.split('?')[0]
                if site.hang and site.hang(path): time.sleep(60); return            # accepted, never answered
                if site.delay and site.delay(path): time.sleep(site.delay(path))    # slow but alive
                if site.fail and site.fail(path): self.send_error(503); return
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
def pw():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope='session')
def browser(pw):
    b = pw.chromium.launch()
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


class SwWatch:
    """Watches every service worker version of the browser through the DevTools protocol, from a blank page that is not a client of the site.
    This is how a test waits for a worker to be installed (status 'installed' = waiting), activated or failed ('redundant') without opening a window
    of the site, which would itself change what the worker is waiting for."""
    def __init__(self, ctx):
        self.page = ctx.new_page(); self.versions = {}
        cdp = ctx.new_cdp_session(self.page)
        cdp.on('ServiceWorker.workerVersionUpdated', lambda e: [self.versions.__setitem__(v['versionId'], v) for v in e['versions']])
        cdp.send('ServiceWorker.enable')

    def status(self): return sorted(v['status'] for v in self.versions.values())
    def has(self, st): return st in self.status()
    def wait(self, cond, secs=30, msg='worker state'):
        end = time.time() + secs
        while time.time() < end:
            self.page.wait_for_timeout(200)      # lets the protocol events in
            if cond(self): return
        raise AssertionError(f'timed out after {secs}s waiting for {msg}; versions: {self.status()}')


def close_all_and_take_over(ctx, site, watch):
    """A person closes every Sound Garden window. A waiting worker takes over by itself once the old windows are gone: wait for that on the worker
    itself (watch), then open the site again."""
    for p in ctx.pages:
        if p is not watch.page: p.close()
    watch.wait(lambda w: not w.has('installed') and w.has('activated'), 30, 'the waiting worker to activate with every window closed')
    pg = ctx.new_page(); pg.goto(site.url + '?fast=1#/play')
    return pg


def clear_http_cache(ctx, pg):
    """Empty the browser's HTTP cache (a device a few minutes later: Pages sends max-age=600). Only the service worker caches are left."""
    ctx.new_cdp_session(pg).send('Network.clearBrowserCache')
