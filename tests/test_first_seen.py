"""M1b parts 1, 3 and 4 against a production build served under a /sound-garden/ sub-path (as on GitHub Pages):
manifest and icons, the install button and its fallback, share tags and sitemap, and the two printable pages (one A4 page, QR decodes to the play link)."""
import io, json, re, pathlib, threading, http.server, functools
import pytest
from conftest import ROOT, build

BASE = 'https://orenda-project.github.io/sound-garden/'


@pytest.fixture(scope='module')
def sub(tmp_path_factory, builds):
    """The build 'a' served under /sound-garden/, so any absolute path (which would 404 there) shows up as a failure."""
    root = builds['a']
    class H(http.server.SimpleHTTPRequestHandler):
        def translate_path(self, path):
            p = path.split('?')[0].split('#')[0]
            if not p.startswith('/sound-garden/'): return str(root / '__nope__')
            return str(root / p[len('/sound-garden/'):])
        def log_message(self, *a): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f'http://127.0.0.1:{srv.server_address[1]}/sound-garden/', root
    srv.shutdown()


def test_manifest(sub):
    url, root = sub
    m = json.loads((root / 'manifest.webmanifest').read_text())
    assert m['orientation'] == 'any'
    assert m['id'] == './' and m['scope'] == './' and m['start_url'].startswith('./') and not m['start_url'].startswith('/')
    assert m['display'] == 'standalone'
    from PIL import Image
    seen = {}
    for i in m['icons']:
        assert not i['src'].startswith('/'), i
        f = root / i['src']; assert f.exists(), i
        assert Image.open(f).size == tuple(int(x) for x in i['sizes'].split('x')), i
        seen.setdefault(i['purpose'], set()).add(i['sizes'])
    assert seen == {'any': {'192x192', '512x512'}, 'maskable': {'192x192', '512x512'}}, seen
    # maskable safety: the picture sits inside the central 80% circle, the corners are plain background
    im = Image.open(root / 'icon-maskable-512.png').convert('RGB'); bg = im.getpixel((2, 2))
    assert im.getpixel((509, 2)) == bg


def test_share_tags_and_sitemap(sub):
    url, root = sub
    html = (root / 'index.html').read_text()
    for pat in (rf'<link rel="canonical" href="{BASE}">', rf'property="og:url" content="{BASE}"', rf'property="og:image" content="{BASE}og.png"', r'name="twitter:card" content="summary_large_image"', rf'name="twitter:image" content="{BASE}og.png"', r'property="og:title"', r'property="og:description"'):
        assert re.search(pat, html), pat
    from PIL import Image
    og = root / 'og.png'; assert Image.open(og).size == (1200, 630) and og.stat().st_size < 300 * 1024
    sm = (root / 'sitemap.xml').read_text(); locs = re.findall(r'<loc>([^<]+)</loc>', sm)
    assert locs[0] == BASE
    for l in locs:
        assert l.startswith(BASE)
        rel = l[len(BASE):]; assert (root / (rel or 'index.html')).exists(), l


def test_install_button_only_when_offered(ctx, sub):
    url, _ = sub
    pg = ctx.new_page(); pg.goto(url + '#/teach'); pg.wait_for_selector('.tp-card')
    assert pg.locator('.sg-install-btn').is_hidden()
    assert 'Install app or Add to Home screen' in pg.locator('.sg-install-note').inner_text() and pg.locator('.sg-install-note').is_visible()
    pg.evaluate("""() => { const e = new Event('beforeinstallprompt', { cancelable: true }); e.prompt = async () => { window.__prompted = 1; }; e.userChoice = Promise.resolve({ outcome: 'accepted' }); window.dispatchEvent(e); }""")
    assert pg.locator('.sg-install-btn').is_visible() and pg.locator('.sg-install-note').is_hidden()
    pg.click('.sg-install-btn'); pg.wait_for_function('window.__prompted === 1')
    assert pg.locator('.sg-install-btn').is_hidden()
    pg.close()
    # the landing page: the button shows only after the event, and nothing is said before
    q = ctx.new_page(); q.goto(url + '#/'); q.wait_for_selector('.hero')
    assert q.locator('.landing .sg-install-btn').is_hidden()
    q.evaluate("""() => { const e = new Event('beforeinstallprompt', { cancelable: true }); e.prompt = async () => {}; e.userChoice = Promise.resolve({ outcome: 'dismissed' }); window.dispatchEvent(e); }""")
    assert q.locator('.landing .sg-install-btn').is_visible()
    q.close()


@pytest.mark.parametrize('name', ['qr-card', 'start'])
def test_print_page_one_a4_page_and_qr_decodes(ctx, sub, name):
    url, root = sub
    pg = ctx.new_page(); pg.goto(url + f'print/{name}.html')
    pdf = pg.pdf(format='A4', print_background=False, prefer_css_page_size=True)
    pages = len(re.findall(rb'/Type\s*/Page[^s]', pdf)); assert pages == 1, pages
    html = (root / f'print/{name}.html').read_text()
    assert 'http' not in re.sub(r'https://orenda-project\.github\.io/sound-garden/#/play|xmlns="http://www\.w3\.org/2000/svg"', '', html).replace('aria-label', '')   # no other site is called
    assert not re.search(r'<(script|link|img)[^>]+(src|href)="https?://', html)
    cv2 = pytest.importorskip('cv2'); np = pytest.importorskip('numpy'); from PIL import Image
    png = pg.locator('svg.qr').first.screenshot()
    im = Image.open(io.BytesIO(png)).convert('L'); im = im.resize((im.width * 2, im.height * 2))
    txt, _, _ = cv2.QRCodeDetector().detectAndDecode(np.array(im))
    assert txt == BASE + '#/play', txt
    pg.close()
