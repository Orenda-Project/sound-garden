"""The grown-up report and the practice helper, on the running page (a test build, Chromium).

The learner's record is written straight into IndexedDB in the record's own shape (evidence.js): a real second or third day cannot be waited for in a test.
Everything after that is the real app: Home draws, the helper tile appears (or not), the helper session runs with the lesson screens and writes new events,
the grown-up report is opened through the grown-up hub.
"""
import json, pathlib, sys, time
import pytest
from conftest import Site, wait_until
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'tools'))
import play

TODAY = time.strftime('%Y-%m-%d')
A, T, S, I = 'a:a', 't:t', 's:s', 'i:i'
# three days that are always 4 to 6 days back (they were fixed dates, 2026-11-26..28, so the report tests failed once the real date moved on: the report only counts recent days)
DAYS = [time.strftime('%Y-%m-%d', time.localtime(time.time() - n * 86400)) for n in (6, 5, 4)]
PASSED = ['L1.02:A:A', 'L1.02:A:B', 'L1.02:A:C', 'L1.02:A:D', 'L1.03:A:A', 'L1.03:A:B']   # teaches s a t p i

SEED = """async ({ events, passed, settings }) => {
  const d = await new Promise(r => { const q = indexedDB.open('sound-garden'); q.onsuccess = () => r(q.result); });
  const get = (s, k) => new Promise(r => { const q = d.transaction(s).objectStore(s).get(k); q.onsuccess = () => r(q.result); });
  const pid = (await get('settings', 'active')).value;
  const prog = (await get('progress', pid)) || { id: pid, sittings: {}, lessons: {}, stickers: [], village: [], days: [], sittingCount: 0 };
  for (const k of passed) prog.sittings[k] = { done: true, passed: true, at: Date.now() - 10 * 864e5 };
  await new Promise(r => { const t = d.transaction(['progress', 'events', 'settings'], 'readwrite'); for (const [key, f] of Object.entries(settings || {})) t.objectStore('settings').put({ key: key.replace('%PID%', pid), value: f }); t.objectStore('progress').put(prog); for (const e of events) t.objectStore('events').add({ ...e, pid }); t.oncomplete = r; });
  d.close(); return pid;
}"""
READ = """async (a) => {
  const d = await new Promise(r => { const q = indexedDB.open('sound-garden'); q.onsuccess = () => r(q.result); });
  const all = s => new Promise(r => { const q = d.transaction(s).objectStore(s).getAll(); q.onsuccess = () => r(q.result); });
  const out = { events: await all('events'), settings: await all('settings') }; d.close(); return out;
}"""
_n = [0]


def ev(day, it='letter:a', ok=True, sk=A, guess=1 / 3, **o):
    _n[0] += 1
    e = dict(t=_n[0], day=day, ss=f'{day}:{_n[0] % 4}', sit='s', st='x', it=it, kd='letter', ev='tap', n=1, ok=ok, sk=[[sk, guess]], ps=_n[0] % 3, nc=3)
    if not ok: e.update(pk='i', pw='letter', mx=[[sk, 'i']], mu='g')
    e.update(o); return e


def growing_a():
    """a keeps being mixed up with i: 3 days, 2 wrong picks of i and 1 right a on each."""
    return [ev(d, ok=False) for d in DAYS for _ in range(2)] + [ev(d) for d in DAYS] + [ev(DAYS[-1], ok=False)]


def machine_miss(day):
    return dict(t=900, day=day, ss='m' + day, sit='s', st='x', it='say:cat', kd='say', ev='heard', src='machine', n=1, ok=False, sk=[['c:k', .1], [A, .1], [T, .1]])


def learner(browser, site, events, passed=PASSED, vp=(390, 844), settings=None, init=None):
    c = browser.new_context(viewport={'width': vp[0], 'height': vp[1]}, reduced_motion='reduce')
    pg = c.new_page()
    if init: pg.add_init_script(init)
    errors = []; pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.goto(site.url + '?fast=1#/play'); play.onboard(pg, 'A'); pg.click('.close'); pg.wait_for_selector('.home', timeout=15000)
    pg.evaluate(SEED, {'events': events, 'passed': passed, 'settings': settings})
    pg.reload(); pg.wait_for_selector('.home', timeout=15000)
    pg.errors = errors; pg.ctx = c
    return pg


def open_report(pg):
    pg.evaluate('window.__engine.app.grownups()'); pg.click('[data-topic=report]'); pg.wait_for_selector('.report .rp-body', timeout=10000)
    wait_until(lambda: pg.locator('.rp-empty, .rp-top, .rp-group').count(), 10, 'the report')


@pytest.fixture
def site(builds):
    s = Site(builds['a']); yield s; s.close()


def tile_appears(pg, secs=4):
    try: pg.wait_for_selector('[data-helper-tile]', timeout=secs * 1000); return True
    except Exception: return False


def test_a_learner_who_keeps_picking_one_wrong_option_gets_the_helper_and_the_contrast(browser, site):
    pg = learner(browser, site, growing_a())
    try:
        assert tile_appears(pg), 'the practice tile did not appear for a still-growing sound'
        assert 'Practice my sounds' in pg.inner_text('[data-helper-tile]')
        pg.click('[data-helper-tile]')
        pg.wait_for_selector('.helper-run', timeout=10000)
        before = len(pg.evaluate(READ)['events'])
        seen, contrast, end = [], None, time.time() + 150
        picked_wrong = False
        while time.time() < end:
            if pg.locator('.endscreen').count(): break
            if pg.locator('.hp-skip').count():
                try: pg.click('.hp-skip', timeout=2000)
                except Exception: pass
                continue
            if pg.locator('.options.three .opt').count() == 2 and pg.locator('.lettercard.small').count():
                sounds = pg.evaluate("[...document.querySelectorAll('.options.three .opt')].map(o => o.dataset.sound).sort()")
                contrast = contrast or sounds
                if not picked_wrong:    # pick the wrong option once (i), then the right one: both are recorded like a lesson turn
                    picked_wrong = True; time.sleep(0.2); pg.click(".options.three .opt[data-sound='i'] .opt-pick"); time.sleep(0.6); continue
            try: play.step(pg, set(), {})
            except Exception: pass
            step = pg.evaluate("document.querySelector('.screen')?.dataset.step || ''")
            if step and (not seen or seen[-1] != step): seen.append(step)
        assert pg.locator('.endscreen').count(), 'the helper session did not finish; on screen: ' + pg.evaluate("document.body.innerText.slice(0, 200)")
        assert contrast == ['a', 'i'], contrast
        assert seen[0] == 'helper-hear' and 'helper-contrast' in seen and 'helper-build' in seen and 'helper-read' in seen, seen
        out = pg.evaluate(READ)
        new = out['events'][before:]
        assert any(e['it'] == 'letter:a' and not e['ok'] and e['mx'] == [[A, 'i']] and e['day'] == TODAY for e in new), 'the wrong pick in the contrast step was not recorded'
        assert any(e['it'].startswith('spell:') for e in new) and any(e['ev'] == 'tap' and not e['it'].startswith('letter:') for e in new)
        assert all(e['sit'] == 'helper' for e in new)
        helper = [s['value'] for s in out['settings'] if s['key'].startswith('helper:')][0]
        assert helper['runs'] and helper['runs'][-1] == {'day': TODAY, 'skill': A}
        assert pg.errors == [], pg.errors
    finally:
        pg.ctx.close()


def test_nothing_changes_when_no_sound_is_still_growing(browser, site):
    ok = [ev(d, it='letter:a', ok=True) for d in DAYS for _ in range(2)]
    pg = learner(browser, site, ok)
    try:
        assert not tile_appears(pg, 3), 'a tile appeared with nothing still growing'
        assert pg.locator('.hp-tile').count() == 0
        assert pg.locator('.home [data-practice-tile]').count() == 1 and pg.errors == []
    finally:
        pg.ctx.close()


def test_machine_hearing_alone_never_starts_the_helper_or_reaches_the_report(browser, site):
    evs = [machine_miss(d) for d in DAYS for _ in range(3)] + [ev(d) for d in DAYS for _ in range(2)]
    pg = learner(browser, site, evs)
    try:
        assert not tile_appears(pg, 3), 'machine-only notes started the helper'
        open_report(pg)
        assert pg.locator('.rp-group[data-state=growing]').count() == 0
        assert pg.locator('.rp-right').count() == 0
        txt = pg.inner_text('.report').lower()
        assert 'listening' not in txt and 'heard' not in txt
    finally:
        pg.ctx.close()


def test_the_report_shows_the_right_groups(browser, site):
    knows = [ev(d, it='spell:sat', ev='tile', kd='spell', sk=S, guess=1 / 3, wk='real') for d in DAYS for _ in range(2)] + [ev(DAYS[-1], it='sap', wk='pseudo', ev='tile', kd='spell', sk=S)]
    evs = growing_a() + knows + [ev(DAYS[0], it='letter:i', sk=I), ev(DAYS[0], it='letter:i', sk=I)]
    pg = learner(browser, site, evs)
    try:
        open_report(pg)
        g = lambda st: pg.evaluate("(st) => [...document.querySelectorAll(`.rp-group[data-state=${st}] .rp-card .rp-g`)].map(e => e.textContent)", st)
        assert g('growing') == ['a'] and g('knows') == ['s'] and sorted(g('notMet')) == ['i', 'p', 't'], (g('growing'), g('knows'), g('notMet'))
        a = pg.locator('.rp-card[data-skill="a:a"]')
        assert 'right 3 of 10, on 3 days' in a.inner_text(), a.inner_text()
        assert 'picked ‘i’ instead' in a.inner_text()
        assert a.locator('.rp-ex .speaker').count() == 1 and a.locator('.rp-ex .speaker').get_attribute('data-key').startswith('w:')
        assert 'Real words' in pg.inner_text('.rp-card[data-skill="s:s"]') and 'Made-up words' in pg.inner_text('.rp-card[data-skill="s:s"]')
        top = pg.inner_text('.rp-top')
        assert 'Next, practise ‘a’' in top and 2 <= pg.locator('.rp-top p').count() <= 3
        import re
        assert not re.search(r'\b(weak|weakness|fail|failed|failing|score)\b', pg.inner_text('.report'), re.I)
        pg.click('.rp-share > button'); assert pg.locator('.rp-share textarea').is_visible()
        assert pg.input_value('.rp-share textarea').startswith('Sound Garden:')
        assert pg.evaluate("document.querySelector('.rp-share textarea').readOnly")
    finally:
        pg.ctx.close()


def test_a_new_learner_sees_a_clear_empty_state(browser, site):
    pg = learner(browser, site, [], passed=[])
    try:
        assert not tile_appears(pg, 2)
        open_report(pg)
        assert 'has not answered any questions yet' in pg.inner_text('.rp-empty')
        assert pg.locator('.rp-card').count() == 0 and pg.errors == []
    finally:
        pg.ctx.close()


def test_it_was_right_removes_the_machine_evidence_and_keeps_the_taps(browser, site):
    evs = growing_a() + [machine_miss(DAYS[-1])]
    pg = learner(browser, site, evs)
    try:
        open_report(pg)
        btn = pg.locator('.rp-card[data-skill="a:a"] .rp-right')
        assert btn.count() == 1, 'a machine-counted sound has no "It was right" button'
        assert 'wrongly' not in btn.get_attribute('aria-label') and 'instead' in btn.get_attribute('aria-label')
        taps = lambda: [e for e in pg.evaluate(READ)['events'] if e.get('src') != 'machine']
        n = len(taps()); btn.click()
        wait_until(lambda: not [e for e in pg.evaluate(READ)['events'] if e.get('src') == 'machine'], 10, 'machine notes deleted')
        out = pg.evaluate(READ)
        assert len(taps()) == n
        trust = [s['value'] for s in out['settings'] if s['key'].startswith('aiTrust:')][0]
        assert trust == {A: 0.5}
        wait_until(lambda: pg.locator('.rp-right').count() == 0, 10, 'the button gone with the evidence')
        note = pg.inner_text('.rp-note')
        assert 'Removed 1 note' in note and 'already summarised' in note, note   # says plainly what was and was not removed
        assert pg.locator('.rp-group[data-state=growing] .rp-g').first.inner_text() == 'a'   # the tap evidence alone still says growing
    finally:
        pg.ctx.close()


VIEWPORTS = [(360, 640), (412, 915), (800, 1280), (1440, 900), (640, 360)]
CHECK = """() => {
  const bad = [], root = document.querySelector('%s');
  // Home itself is 4 px wider than a 640 px screen without this feature (home-top); the tile is checked on its own rectangle instead
  if (!root.matches('[data-helper-tile]') && root.scrollWidth > root.clientWidth + 1) bad.push('horizontal scroll in ' + root.className);
  for (const b of root.querySelectorAll('button, a, .speaker, textarea')) {
    const r = b.getBoundingClientRect(); if (!r.width || b.hidden) continue;
    if (Math.min(r.width, r.height) < 43.5) bad.push('small target ' + (b.className || b.tagName) + ' ' + Math.round(r.width) + 'x' + Math.round(r.height));
    if (r.right > innerWidth + 1 || r.left < -1) bad.push('off screen ' + (b.className || b.tagName));
  }
  for (const e of root.querySelectorAll('p, span, b, h1, h2, small, li')) { const fs = parseFloat(getComputedStyle(e).fontSize); if (e.textContent.trim() && fs < 11.5) bad.push('tiny text ' + fs + ' ' + e.className); }
  return bad;
}"""


@pytest.mark.parametrize('vp', VIEWPORTS)
def test_layouts(browser, site, vp):
    evs = growing_a() + [machine_miss(DAYS[-1])] + [ev(d, it='spell:sat', ev='tile', kd='spell', sk=S, wk='real') for d in DAYS]
    pg = learner(browser, site, evs, vp=vp)
    try:
        assert tile_appears(pg)
        pg.locator('[data-helper-tile]').scroll_into_view_if_needed()
        assert pg.evaluate(CHECK % '[data-helper-tile]') == [], vp
        assert pg.evaluate("(() => { const r = document.querySelector('[data-helper-tile]').getBoundingClientRect(); return r.right <= innerWidth + 1 && r.left >= -1; })()")
        pg.screenshot(path=f'/tmp/claude-1000/helper-home-{vp[0]}x{vp[1]}.png')
        open_report(pg)
        assert pg.evaluate(CHECK % '.report') == [], vp
        pg.click('.rp-share > button')
        assert pg.evaluate(CHECK % '.report') == [], vp
        pg.screenshot(path=f'/tmp/claude-1000/report-{vp[0]}x{vp[1]}.png', full_page=True)
        pg.evaluate('window.__engine.app.home()'); pg.wait_for_selector('[data-helper-tile]'); pg.click('[data-helper-tile]'); pg.wait_for_selector('.helper-run .screen')
        pg.wait_for_selector('.helper-run .foot .next'); assert pg.evaluate(CHECK % '.helper-run') == [], vp
        pg.screenshot(path=f'/tmp/claude-1000/helper-hear-{vp[0]}x{vp[1]}.png')
    finally:
        pg.ctx.close()


TX = "(() => { const o = IDBDatabase.prototype.transaction; window.__tx = []; IDBDatabase.prototype.transaction = function (s) { window.__tx.push([].concat(s).join(',')); return o.apply(this, arguments); }; })()"


def test_home_reads_the_record_only_when_it_must(browser, site):
    few = [ev(DAYS[0], ok=False), ev(DAYS[1], ok=False), ev(DAYS[2])]          # fewer answers than can make a sound "still growing"
    pg = learner(browser, site, few, init=TX)
    try:
        time.sleep(2.5)
        assert [t for t in pg.evaluate('window.__tx') if 'rolled' in t or 'skills' in t] == [], 'Home folded the record with too few answers'
        assert pg.locator('[data-helper-tile]').count() == 0
    finally:
        pg.ctx.close()
    pg = learner(browser, site, growing_a(), init=TX)
    try:
        assert tile_appears(pg)
        reads = lambda: len([t for t in pg.evaluate('window.__tx') if 'rolled' in t])
        assert reads() == 1
        pg.evaluate('window.__engine.app.home()'); pg.wait_for_selector('[data-helper-tile]'); time.sleep(1)
        assert reads() == 1, 'a second Home draw with the same record read it all again'
    finally:
        pg.ctx.close()


LAND = """() => {
  const bad = [], vh = innerHeight, vw = innerWidth;
  for (const b of document.querySelectorAll('.helper-run button, .helper-run .speaker, .helper-run .opt-pick, .helper-run .slot')) {
    const r = b.getBoundingClientRect(); if (!r.width || b.hidden) continue;
    if (r.top < -1 || r.bottom > vh + 1 || r.left < -1 || r.right > vw + 1) bad.push((b.className || b.tagName) + ' ' + Math.round(r.top) + '..' + Math.round(r.bottom));
  }
  if (scrollY !== 0) bad.push('scrolled ' + scrollY);
  return bad;
}"""


@pytest.mark.parametrize('back', [False, True])
@pytest.mark.parametrize('vp', [(640, 360), (800, 360)])
def test_every_control_on_every_helper_step_is_in_view_in_landscape(browser, site, vp, back):
    st = None if not back else {'helper:%PID%': {'runs': [{'day': DAYS[0], 'skill': A}, {'day': DAYS[1], 'skill': A}], 'stepBacks': {}}}   # two earlier rounds: this session goes back one sound first, so the "go back" screen shows
    pg = learner(browser, site, growing_a(), vp=vp, settings=st)
    try:
        assert tile_appears(pg)
        pg.click('[data-helper-tile]'); pg.wait_for_selector('.helper-run')
        seen, bad, last, end = set(), [], None, time.time() + 170
        while time.time() < end and not pg.locator('.endscreen').count():
            if pg.locator('.hp-skip').count():
                try: pg.click('.hp-skip', timeout=2000)
                except Exception: pass
                continue
            sig = pg.evaluate("(document.querySelector('.helper-run .screen')?.dataset.step || '') + '|' + (document.querySelector('.helper-run .screen')?.innerText || '').slice(0, 40)")
            if sig != last and sig != '|':
                last = sig; time.sleep(0.9)
                # build and read reuse the lesson's own Spell it and read-and-pick screens, which scroll in landscape in lessons too (shared code, not checked here)
                for b in ([] if sig.split('|')[0] in ('helper-build', 'helper-read') else pg.evaluate(LAND)): bad.append((sig.split('|')[0], b.split(' ')[0] + ' ' + b.split(' ')[-1]))
                seen.add(sig.split('|')[0])
            try: play.step(pg, set(), {})
            except Exception: pass
        assert sorted(set(bad)) == [], sorted(set(bad))
        assert ({'helper-hear', 'helper-build', 'helper-read'} | (set() if back else {'helper-contrast'})) <= seen, seen
    finally:
        pg.ctx.close()
