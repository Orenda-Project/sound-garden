"""PR 4 review fixes, checked in a production build served under /sound-garden/ (fixture `sub` from test_first_seen).
Wrong marks on tiles, text contrast of the new token, focus rings, the landing heading and Install button at 360 px, the print address on a narrow screen,
the sitemap, and the offline note for the print pages."""
import re
import pytest
from conftest import ROOT
from test_first_seen import sub  # noqa: F401  (fixture)
from _onb import walk

LUM = """(rgb) => { const m = rgb.match(/\\d+(\\.\\d+)?/g).map(Number); const f = (c) => { c /= 255; return c <= .03928 ? c / 12.92 : Math.pow((c + .055) / 1.055, 2.4); }; return .2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]); }"""
CONTRAST = f"""(a, b) => {{ const L = {LUM}; const x = L(a), y = L(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }}"""


def ratio(pg, a, b): return pg.evaluate(f"([a, b]) => ({CONTRAST})(a, b)", [a, b])


@pytest.fixture()
def home(ctx, sub):
    url, _ = sub
    pg = ctx.new_page(); pg.goto(url + '?fast=1#/play')
    walk(pg, 'A'); pg.wait_for_selector('.home')
    yield pg
    pg.close()


def test_wrong_tiles_have_a_ring_and_a_mark(home):
    pg = home
    res = pg.evaluate("""() => {
      const out = {}; const host = document.querySelector('#app');
      for (const [tag, cls] of [['button', 'tilebtn'], ['button', 'ss-tile'], ['button', 'ss-chip'], ['button', 'slot'], ['div', 'opt']]) {
        const wrap = document.createElement('div'); wrap.style.cssText = 'padding:30px;background:' + getComputedStyle(document.body).backgroundColor;
        const e = document.createElement(tag); e.className = cls + ' wrong'; e.textContent = 'a'; if (cls === 'tilebtn') e.disabled = true; wrap.append(e); host.append(wrap);
        const s = getComputedStyle(e), a = getComputedStyle(e, '::after');
        const ring = (s.boxShadow.match(/rgba?\\([^)]*\\)/g) || [])[0], bgPage = getComputedStyle(wrap).backgroundColor;
        out[cls] = { ring, bgPage, bgSelf: s.backgroundColor, mark: a.content, markBg: a.backgroundColor, markFg: a.color, opacity: s.opacity, anim: s.animationName };
        wrap.remove();
      }
      return out; }""")
    for cls, r in res.items():
        assert r['ring'], (cls, r)
        assert ratio(pg, r['ring'], r['bgPage']) >= 3, (cls, 'ring vs page', r)
        assert ratio(pg, r['ring'], r['bgSelf']) >= 3, (cls, 'ring vs own tint', r)
        assert '✕' in r['mark'], (cls, 'no mark', r)                 # a cross: the state does not rest on colour
        assert ratio(pg, r['markFg'], r['markBg']) >= 4.5, (cls, r)
        assert float(r['opacity']) == 1 and r['anim'] == 'none', (cls, r)


def test_new_token_text_is_4_5_on_cream(home):
    pg = home
    res = pg.evaluate("""() => {
      const host = document.querySelector('#app'); const w = document.createElement('div'); w.style.background = getComputedStyle(document.body).backgroundColor;
      w.innerHTML = '<div class="comp miss"><b>x</b></div><table class="mastery"><tr class="unmet"><td>y</td></tr></table>'; host.append(w);
      const o = { comp: getComputedStyle(w.querySelector('.comp.miss b')).color, unmet: getComputedStyle(w.querySelector('td')).color, bg: getComputedStyle(w).backgroundColor }; w.remove(); return o; }""")
    for k in ('comp', 'unmet'):
        assert ratio(pg, res[k], res['bg']) >= 4.5, (k, res)


def focus_to(pg, sel, limit=80):
    for _ in range(limit):
        pg.keyboard.press('Tab')
        if pg.evaluate("(s) => document.activeElement && document.activeElement.matches(s)", sel): return
    raise AssertionError('never reached ' + sel + ' with the keyboard')


FIRE = "() => { const e = new Event('beforeinstallprompt', { cancelable: true }); e.prompt = async () => {}; e.userChoice = Promise.resolve({ outcome: 'dismissed' }); window.dispatchEvent(e); }"


@pytest.mark.parametrize('page,sel', [('#/teach', '.sg-install-btn'), ('#/teach', '.tp-card a[href$="start.html"]'), ('#/teach', '.tp-card a[href$="qr-card.html"]'), ('#/', '.landing .sg-install-btn')])
def test_focus_ring_is_visible(ctx, sub, page, sel):
    url, _ = sub
    pg = ctx.new_page(); pg.set_viewport_size({'width': 412, 'height': 915}); pg.goto(url + '?still=1' + page); pg.wait_for_selector('.tp-card, .hero'); pg.evaluate(FIRE)
    focus_to(pg, sel)
    s = pg.evaluate("(s) => { const c = getComputedStyle(document.querySelector(s)); return { w: parseFloat(c.outlineWidth), st: c.outlineStyle, col: c.outlineColor, off: parseFloat(c.outlineOffset) }; }", sel)
    assert s['st'] != 'none' and s['w'] >= 3, s
    assert ratio(pg, s['col'], 'rgb(255, 255, 255)') >= 7, s      # dark ring with a white halo: visible on the green button, the sky and the cream cards
    pg.close()


def test_landing_heading_and_install_at_360(ctx, sub):
    url, _ = sub
    for w, h in ((360, 640), (320, 640)):
        pg = ctx.new_page(); pg.set_viewport_size({'width': w, 'height': h}); pg.goto(url + '?fast=1&still=1#/'); pg.wait_for_selector('.hero'); pg.evaluate(FIRE); pg.wait_for_timeout(400)
        lines = pg.evaluate("""() => { const h = document.querySelector('.herocopy h1'), words = {};
          const wk = document.createTreeWalker(h, NodeFilter.SHOW_TEXT);
          for (let n; (n = wk.nextNode());) { const re = /\\S+/g; let m; while ((m = re.exec(n.data))) { const r = document.createRange(); r.setStart(n, m.index); r.setEnd(n, m.index + m[0].length); const t = Math.round(r.getBoundingClientRect().top / 4); (words[t] = words[t] || []).push(m[0]); } }
          return Object.keys(words).sort((a, b) => a - b).map((k) => words[k]); }""")
        assert len(lines[-1]) >= 2, (w, lines)      # no single word alone on the last line
        hit = pg.evaluate("""() => { const b = document.querySelector('.landing .sg-install-btn').getBoundingClientRect(), hits = [];
          for (const e of document.querySelectorAll('.landing .hero .fl, .landing .sprigwrap, .landing .hero .bfw')) { const r = e.getBoundingClientRect(); if (r.width && r.height && r.left < b.right && r.right > b.left && r.top < b.bottom && r.bottom > b.top) hits.push(e.className.toString()); }
          return hits; }""")
        assert hit == [], (w, hit)
        pg.close()


@pytest.mark.parametrize('w', [320, 360, 412])
def test_print_address_stays_in_one_piece(ctx, sub, w):
    url, _ = sub
    for name in ('start', 'qr-card'):
        pg = ctx.new_page(); pg.set_viewport_size({'width': w, 'height': 800}); pg.goto(url + f'print/{name}.html')
        r = pg.evaluate("""() => { const s = document.querySelector('.addr span'), rs = s.getClientRects(); return { lines: rs.length, h: s.getBoundingClientRect().height, fs: parseFloat(getComputedStyle(s).fontSize), sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth }; }""")
        assert r['lines'] == 1 and r['h'] < r['fs'] * 1.8, (name, w, r)      # one line: not broken in the middle of a word
        assert r['sw'] <= r['cw'], (name, w, r)
        pg.close()


def test_sitemap_has_no_print_pages_and_teach_page_says_printing_needs_a_connection(ctx, sub):
    url, root = sub
    assert 'print/' not in (root / 'sitemap.xml').read_text()
    pg = ctx.new_page(); pg.goto(url + '#/teach'); pg.wait_for_selector('.tp-card')
    assert re.search(r'Printing these needs an internet connection', pg.inner_text('main'))
    pg.close()
