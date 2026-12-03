"""UI polish (branch ui-polish): things that can regress and that a screenshot would not catch.
 - landing: nothing sticks out sideways, every nav control is at least 44 px, no text under 4.5:1 (3:1 large) at a phone and a desktop size
 - first run (both tracks) and Home at 360x640: no sideways overflow, no text under 12 px
 - Home's help card keeps its close button inside the screen
 - the three answer tiles tell themselves apart by colour AND dots, and none of them is red
 - the Library header sits in the flow, clear of the intro text and of the fixed ear button (both tracks, 360 and 412 px)
 - Track B hero words sit on a soft pill (4.5:1), the end card is 4.5:1, no brown in the practice hub, the landing eyebrow never leaves a lone "ups", lesson text one step larger
 - touch targets in the CSS that the audit found small: level chips, the Settings check boxes
 - the new word pictures: listed, on disk, small, 256 px, never marked ambiguous
Run against a production build (the `site` fixture serves it); the machine check is tools/ui_checks.py, the same one tools/ui_audit.py uses."""
import json, re, sys, pytest
from conftest import ROOT
from _onb import walk
sys.path.insert(0, str(ROOT / 'tools'))
from ui_checks import JS

NEW_PICTURES = ['flag', 'mop', 'rock', 'tape', 'twig']
DROPPED_PICTURES = ['mud', 'cape']        # the review found a mound that reads as chocolate and a cone that reads as a lampshade: no picture, as before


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


@pytest.mark.parametrize('width', [360, 412])
@pytest.mark.parametrize('track', ['A', 'B'])
def test_library_header_clear_of_intro_and_ear_button(browser, site, builds, track, width):
    site.root = builds['a']
    ctx = browser.new_context(viewport={'width': width, 'height': 700})
    pg = ctx.new_page(); pg.goto(site.url + '?fast=1#/play'); walk(pg, track); pg.wait_for_selector('.home'); pg.wait_for_timeout(400)
    pg.evaluate("window.__engine.practice.library()"); pg.wait_for_selector('.ss-library'); pg.wait_for_timeout(400)
    r = pg.evaluate("""() => { const q = s => document.querySelector(s).getBoundingClientRect(); const b = q('.ss-library .homehdr .btn'), p = q('.ss-library > p.muted'), t = q('.ss-library .homehdr .brand'), e = q('#ear');
      const hit = (a, c) => !(a.bottom <= c.top || a.top >= c.bottom || a.right <= c.left || a.left >= c.right);
      return { overIntro: hit(b, p), overEar: hit(b, e), brandOverEar: hit(t, e), brandW: t.width, btnH: b.height, home: [Math.round(b.left), Math.round(b.right)], ear: [Math.round(e.left), Math.round(e.right)] }; }""")
    assert not r['overIntro'], r
    assert not r['overEar'], r                  # the Home button must not sit under the fixed ear button (it did at 360 px)
    assert not r['brandOverEar'], r
    assert r['brandW'] > 20 and r['btnH'] >= 44, r        # the word "Library" is visible; the Home button is a real target
    ctx.close()


def test_track_b_hero_text_has_a_pill_not_a_scrim():
    css = (ROOT / 'engine/app/src/bhome.css').read_text()
    assert '.b-head::after' not in css, 'the dark scrim over the sky is gone'
    m = re.search(r'\.b-hero \.eyebrow, \.b-hero \.num\.soon[^{]*\{[^}]*background: rgba\((\d+), (\d+), (\d+), ([\d.]+)\)', css)
    assert m, 'the hero words sit on a soft pill'
    r, g, b, a = int(m[1]), int(m[2]), int(m[3]), float(m[4])
    assert contrast((255, 255, 255), mix((r, g, b), a, (207, 235, 250))) >= 4.5      # white words, pill over the palest sky in the scene


def test_end_card_and_ink_colours():
    cele = (ROOT / 'engine/app/src/celebrate-plus.css').read_text()
    m = re.search(r'\.cele-plus\.endscreen\.track-A \.score[^{]*\{[^}]*background: rgba\(18, 51, 15, ([\d.]+)\)', cele); assert m
    assert contrast((255, 255, 255), mix((18, 51, 15), float(m[1]), (255, 238, 150))) >= 4.5     # white over the palest yellow of the rays (it was 4.31)
    hub = (ROOT / 'engine/app/src/practice-hub.css').read_text(); land = (ROOT / 'src/ui/landing.css').read_text()
    for brown in ('#3A2619', '#9A5B13', '#6B5646', '#6F410C'): assert brown not in hub, brown          # house rule: no brown
    assert '--wood-d: #B87800' not in land and '--wood: #E9B872' not in land


def test_landing_eyebrow_does_not_leave_a_lone_ups(browser, site, builds):
    site.root = builds['a']
    for width in (360, 412):
        ctx = browser.new_context(viewport={'width': width, 'height': 800}, reduced_motion='reduce')
        pg = ctx.new_page(); pg.goto(site.url + '#/'); pg.wait_for_selector('.landing .eyebrow', timeout=15000); pg.wait_for_timeout(500)
        last = pg.evaluate("""() => { const n = document.querySelector('.landing .eyebrow').firstChild, r = document.createRange(), lines = {}; const t = n.textContent;
          for (let i = 0; i < t.length; i++) { r.setStart(n, i); r.setEnd(n, i + 1); const k = Math.round(r.getBoundingClientRect().top); lines[k] = (lines[k] || '') + t[i]; }
          const ks = Object.keys(lines).map(Number).sort((a, b) => a - b); return lines[ks[ks.length - 1]].trim(); }""")
        assert ' ' in last and len(last) >= 8, (width, last)        # the last line holds at least two words (it ended on a lone "grown-ups")
        ctx.close()


def test_sound_it_out_has_no_brown_and_keeps_contrast():
    css = (ROOT / 'engine/app/src/sayit.css').read_text()
    for brown in ('#3A2619', '#6B5646'): assert brown not in css, brown                       # house rule: no brown
    ink = re.search(r'--sy-ink:(#[0-9A-Fa-f]{6})', css)[1]; soft = re.search(r'--sy-soft:(#[0-9A-Fa-f]{6})', css)[1]
    rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
    for c in (ink, soft): assert contrast(rgb(c), (255, 251, 243)) >= 4.5, c                  # on the Sound it out paper


def test_lesson_text_one_step_larger():
    prem = (ROOT / 'engine/app/src/premium.css').read_text(); style = (ROOT / 'engine/app/src/style.css').read_text()
    b = re.search(r'\.track-A \.beat \.buddy-bubble \{[^}]*font-size: ([\d.]+)rem', prem); assert b and float(b[1]) >= 1.3     # the speech-bubble prompt (was 1.2rem)
    w = re.search(r'^\.pic-word \{ font-size: ([\d.]+)rem', style, re.M); assert w and float(w[1]) >= 1.1                           # the tile label under a picture (was 1rem)


def lum(c):
    f = lambda v: (v / 255 / 12.92) if v / 255 <= .03928 else ((v / 255 + .055) / 1.055) ** 2.4
    return .2126 * f(c[0]) + .7152 * f(c[1]) + .0722 * f(c[2])


def mix(top, a, bottom): return tuple(top[i] * a + bottom[i] * (1 - a) for i in range(3))


def contrast(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True); return (x + .05) / (y + .05)


def test_small_targets_in_css():
    garden = (ROOT / 'engine/app/src/garden.css').read_text(); style = (ROOT / 'engine/app/src/style.css').read_text()
    chip = re.search(r'\.lvchip \{ width: (\d+)px; height: (\d+)px', garden); assert chip and int(chip[1]) >= 44 and int(chip[2]) >= 44
    chk = re.search(r'\.chk \{ width: (\d+)px; height: (\d+)px', style); assert chk and int(chk[1]) >= 44 and int(chk[2]) >= 44
    tag = re.search(r'\.printed \.tag \{[^}]*font: \d+ ([\d.]+)rem', style); assert tag and float(tag[1]) * 16 >= 12   # the "alien word" label was 11.5 px


def test_dropped_pictures_stay_dropped():
    pics = json.load(open(ROOT / 'public/img/words/pictures.json')); meta = json.load(open(ROOT / 'public/img/words/pictures.meta.json'))
    for w in DROPPED_PICTURES:
        assert w not in pics and w not in meta and not (ROOT / 'public/img/words' / f'{w}.webp').exists(), w


def test_new_word_pictures():
    from PIL import Image
    pics = json.load(open(ROOT / 'public/img/words/pictures.json')); meta = json.load(open(ROOT / 'public/img/words/pictures.meta.json'))
    for w in NEW_PICTURES:
        f = ROOT / 'public/img/words' / f'{w}.webp'
        assert pics.get(w) == f'{w}.webp' and f.exists(), w
        assert f.stat().st_size < 12 * 1024, (w, f.stat().st_size)
        im = Image.open(f); assert im.size == (256, 256) and im.mode == 'RGBA', (w, im.size, im.mode)
        assert not meta[w]['ambiguous'], w
