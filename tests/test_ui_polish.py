"""UI polish (branch ui-polish): things that can regress and that a screenshot would not catch.
 - landing: nothing sticks out sideways, every nav control is at least 44 px, no text under 4.5:1 (3:1 large) at a phone and a desktop size
 - first run (both tracks) and Home at 360x640: no sideways overflow, no text under 12 px
 - Home's help card keeps its close button inside the screen
 - the three answer tiles tell themselves apart by colour AND dots, and none of them is red
 - the Library header sits in the flow and does not cover the intro text
 - touch targets in the CSS that the audit found small: level chips, the Settings check boxes
 - the new word pictures: listed, on disk, small, 256 px, never marked ambiguous
Run against a production build (the `site` fixture serves it); the machine check is tools/ui_checks.py, the same one tools/ui_audit.py uses."""
import json, re, sys, pytest
from conftest import ROOT
from _onb import walk
sys.path.insert(0, str(ROOT / 'tools'))
from ui_checks import JS

NEW_PICTURES = ['cape', 'flag', 'mop', 'mud', 'rock', 'tape', 'twig']


@pytest.mark.parametrize('vp', [(360, 640), (1440, 900)])
def test_landing(browser, site, builds, vp):
    site.root = builds['a']
    ctx = browser.new_context(viewport={'width': vp[0], 'height': vp[1]}, reduced_motion='reduce')
    pg = ctx.new_page(); pg.goto(site.url + '#/'); pg.wait_for_selector('.landing .start', timeout=15000); pg.wait_for_timeout(800)
    r = pg.evaluate(JS)
    assert r['overflow'] == [], r['overflow']
    assert r['targets'] == [], r['targets']
    assert r['contrast'] == [], r['contrast']
    ctx.close()


@pytest.mark.parametrize('vp', [(360, 640), (640, 360)])   # a small phone upright, and held sideways (the sideways one used to scroll 8 px to the side)
@pytest.mark.parametrize('track', ['A', 'B'])
def test_first_run_and_home_fit_a_small_phone(browser, site, builds, track, vp):
    site.root = builds['a']
    ctx = browser.new_context(viewport={'width': vp[0], 'height': vp[1]})
    pg = ctx.new_page(); pg.goto(site.url + '?fast=1#/play')
    seen = {}

    def at(name):
        seen[name] = pg.evaluate(JS)
        if name == 'round2' and track == 'A' and vp == (360, 640):
            seen['tiles'] = pg.evaluate("""() => [...document.querySelectorAll('.options .opt > .opt-play:not(.pic-play)')].map(e => getComputedStyle(e).backgroundImage + ' ' + getComputedStyle(e).backgroundColor)""")
    walk(pg, track, shot=at)
    pg.wait_for_selector('.home'); pg.wait_for_timeout(600)
    seen['home'] = pg.evaluate(JS)
    for name, r in seen.items():
        if name == 'tiles': continue
        assert r['overflow'] == [], (name, r['overflow'])
        assert r['tiny'] == [], (name, r['tiny'])
    if track == 'A' and vp == (360, 640):
        for t in seen['tiles']:                   # the colours of every answer tile: red channel never clearly ahead of blue and green
            for m in re.findall(r'rgb\((\d+), (\d+), (\d+)\)', t):
                red, green, blue = map(int, m)
                assert red - max(green, blue) < 40, ('a red answer tile', t)
        assert len(seen['tiles']) >= 3
    ctx.close()


def test_help_card_close_button_stays_on_screen(browser, site, builds):
    site.root = builds['a']
    ctx = browser.new_context(viewport={'width': 360, 'height': 640})
    pg = ctx.new_page(); pg.goto(site.url + '?fast=1#/play'); walk(pg, 'A'); pg.wait_for_selector('.home'); pg.wait_for_timeout(500)
    box = pg.evaluate("""() => { const e = document.querySelector('.helpcard .x'); if (!e) return null; const r = e.getBoundingClientRect(); return { right: r.right, w: r.width, h: r.height, vw: document.documentElement.clientWidth }; }""")
    assert box, 'the help card is not on Home'
    assert box['right'] <= box['vw'] + 0.5 and box['w'] >= 44 and box['h'] >= 44, box
    ctx.close()


def test_library_header_does_not_cover_the_intro(browser, site, builds):
    site.root = builds['a']
    ctx = browser.new_context(viewport={'width': 360, 'height': 640})
    pg = ctx.new_page(); pg.goto(site.url + '?fast=1#/play'); walk(pg, 'A'); pg.wait_for_selector('.home'); pg.wait_for_timeout(400)
    pg.evaluate("window.__engine.practice.library()"); pg.wait_for_selector('.ss-library'); pg.wait_for_timeout(400)
    r = pg.evaluate("""() => { const q = s => document.querySelector(s).getBoundingClientRect(); const b = q('.ss-library .homehdr .btn'), p = q('.ss-library > p.muted'), t = q('.ss-library .homehdr .brand');
      return { overlap: !(b.bottom <= p.top || b.top >= p.bottom || b.right <= p.left || b.left >= p.right), brandW: t.width, btnW: b.width, btnH: b.height }; }""")
    assert not r['overlap'], r
    assert r['brandW'] > 20 and r['btnH'] >= 44, r        # the word "Library" is visible; the Home button is a real target
    ctx.close()


def test_small_targets_in_css():
    garden = (ROOT / 'engine/app/src/garden.css').read_text(); style = (ROOT / 'engine/app/src/style.css').read_text()
    chip = re.search(r'\.lvchip \{ width: (\d+)px; height: (\d+)px', garden); assert chip and int(chip[1]) >= 44 and int(chip[2]) >= 44
    chk = re.search(r'\.chk \{ width: (\d+)px; height: (\d+)px', style); assert chk and int(chk[1]) >= 44 and int(chk[2]) >= 44
    tag = re.search(r'\.printed \.tag \{[^}]*font: \d+ ([\d.]+)rem', style); assert tag and float(tag[1]) * 16 >= 12   # the "alien word" label was 11.5 px


def test_new_word_pictures():
    from PIL import Image
    pics = json.load(open(ROOT / 'public/img/words/pictures.json')); meta = json.load(open(ROOT / 'public/img/words/pictures.meta.json'))
    for w in NEW_PICTURES:
        f = ROOT / 'public/img/words' / f'{w}.webp'
        assert pics.get(w) == f'{w}.webp' and f.exists(), w
        assert f.stat().st_size < 12 * 1024, (w, f.stat().st_size)
        im = Image.open(f); assert im.size == (256, 256) and im.mode == 'RGBA', (w, im.size, im.mode)
        assert not meta[w]['ambiguous'], w
