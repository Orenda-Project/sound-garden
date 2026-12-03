"""PR 4 re-review blocker: the My turn controls (microphone, Done, "I said it right", "Try again", the listening status line) must be fully inside a short screen
(a phone held sideways: 640x360 and 800x360) at scroll 0. Drives a sound turn and a word turn in a TEST build with listening switched on (?listen=1) and Chromium's
fake microphone (the same setup as tests/test_myturn.py), and checks every state the learner sees: ready, listening, and the choice after a take that did not match."""
import pytest
from conftest import wait_until
from test_myturn import App, advance, to_word_turn, WORD_SITTING, SOUND_SITTING, FAKE, MIC, site, make  # noqa: F401

INSIDE = """() => { scrollTo(0, 0); const H = innerHeight, out = [];
  for (const e of document.querySelectorAll('.mt button, .mt .mt-status, .mt .mt-wave')) {
    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
    if (!r.width || !r.height || s.visibility === 'hidden' || e.closest('[hidden]') || s.display === 'none') continue;
    out.push({ c: e.className.toString().slice(0, 30), top: Math.round(r.top), bottom: Math.round(r.bottom), H });
  }
  return out; }"""


def assert_inside(pg, label):
    r = pg.evaluate(INSIDE)
    assert r, f'{label}: no My turn controls on screen'
    bad = [c for c in r if c['top'] < 0 or c['bottom'] > c['H']]
    assert not bad, f'{label}: outside the {r[0]["H"]} px screen: {bad}'


def to_turn(app, kind, wait_model=True):
    pg = app.pg; pg.set_viewport_size(app.vp); pg.goto(app.site.url + '?fast=1&' + app.flags + '#/play')
    from conftest import ROOT  # noqa: F401
    import _onb
    _onb.pass_splash(pg); pg.wait_for_selector('.whocard'); pg.evaluate("t => { window.__engine.quickStart(t); }", 'A'); pg.wait_for_selector('.sitting', timeout=25000)
    if kind == 'word':
        app.sitting(WORD_SITTING); advance(pg, '.mt, .saidit')
    else:
        app.sitting(SOUND_SITTING); advance(pg, '.mt, .saidit')
    assert pg.locator('.mt').count(), f'no My turn on the {kind} screen'
    if kind == 'word' and wait_model: app.wait_step('loaded', 90)     # a single sound has no model to load
    return pg


@pytest.mark.parametrize('kind', ['sound', 'word'])
@pytest.mark.parametrize('vp', [(640, 360), (800, 360)])
def test_my_turn_controls_fit_a_short_screen(make, kind, vp):
    app = make('rat.wav', flags='listen=1&listenhear=rat'); app.vp = {'width': vp[0], 'height': vp[1]}
    pg = to_turn(app, kind)
    pg.wait_for_selector('.mt[data-state=ready]'); assert_inside(pg, f'{kind} {vp} ready')
    pg.click('.mt-mic'); pg.wait_for_selector('.mt[data-state=listening]'); assert_inside(pg, f'{kind} {vp} listening')
    import time; time.sleep(2.2); pg.click('.mt-stop')
    pg.wait_for_selector('.mt[data-state=choose]', timeout=40000); assert_inside(pg, f'{kind} {vp} choose')
    assert pg.locator('.mt-right').is_visible()


@pytest.mark.parametrize('kind', ['sound', 'word'])
@pytest.mark.parametrize('vp', [(640, 360), (800, 360)])
def test_my_turn_on_by_default_fits_a_short_screen(make, kind, vp):
    """The default (no flags, My turn on, listening model off): the controls are in view at scroll 0 in every state."""
    app = make('rat.wav', flags=''); app.vp = {'width': vp[0], 'height': vp[1]}
    pg = to_turn(app, kind, wait_model=False)
    pg.wait_for_selector('.mt[data-state=ready]'); assert_inside(pg, f'default {kind} {vp} ready')
    pg.click('.mt-mic'); pg.wait_for_selector('.mt[data-state=listening]'); assert_inside(pg, f'default {kind} {vp} listening')
    import time; time.sleep(2.2); pg.click('.mt-stop')
    pg.wait_for_selector('.mt[data-state=choose]', timeout=40000); assert_inside(pg, f'default {kind} {vp} choose')
    assert pg.locator('.mt-right').is_visible()
