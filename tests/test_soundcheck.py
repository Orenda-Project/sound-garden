"""The round-2 sound checker inside My turn (engine/app/src/myturn/soundcheck.js), in a real Chromium with its FAKE microphone.

Fake microphone input is tests/fixtures/sc/<sound>.wav: the course's own teacher clip of one sound, NOT a child. These tests prove the WIRING and the rules:
off by default, nothing fetched until it is switched on, only ten sounds, only a quiet "I heard that one" (never "wrong", never a blocked button), the
recording stays on this device, the new cache does not disturb sg-v1 or the code caches. They do NOT prove the checker works on children or phones.
Sittings: L1.12:A:B teaches the letter y (sound "y": checkable; the teacher clip scores 0.51 against a 0.26 bar). L1.02:A:A teaches s (not checkable).
"""
import json, pathlib, time
import pytest
from conftest import ROOT, Site, wait_until
from test_myturn import App, FAKE, advance, say, cache_names, get_setting

SC = ROOT / 'tests/fixtures/sc'
SCCACHE = 'sound-garden-soundcheck-v1'
Y_SITTING, S_SITTING = 'L1.12:A:B', 'L1.02:A:A'


def mic(name): return FAKE + ['--use-file-for-fake-audio-capture=' + str(SC / (name + '.wav')) + '%noloop']


@pytest.fixture
def site(builds):
    s = Site(builds['a']); yield s; s.close()


@pytest.fixture
def make(pw, site):
    apps = []
    def f(sound='y', **k):
        app = App(pw, site, args=mic(sound), **k); apps.append(app); return app
    yield f
    for a in apps: a.close()


def sound_turn(app, sitting):
    # the whistle files are never wanted here: a sound turn must not ask for them, and a test build with listen=1 must not start the 17 MB download by itself
    app.ctx.route('**/whistle/**', lambda r: r.abort())
    pg = app.open(); app.sitting(sitting); advance(pg, '.mt', 90)
    return pg


def asked(app, part): return [u for _, u in app.requests if part in u]


def cache_files(pg, name):
    return sorted(p.rsplit('/', 1)[1] for p in pg.evaluate("n => caches.open(n).then(c => c.keys()).then(k => k.map(r => r.url))", name))


def test_off_by_default_nothing_is_fetched_and_the_turn_is_exactly_as_before(make):
    app = make('y', flags='listen=1')                                  # listening on, "I heard it" never ticked
    pg = sound_turn(app, Y_SITTING)
    say(pg, 2.2); app.wait_step('choose')
    time.sleep(1.0)
    assert pg.inner_text('.mt-status').strip() == 'Did you say it right?'
    assert pg.evaluate("document.querySelector('.mt').dataset.heard") is None
    assert not asked(app, '/soundcheck/') and SCCACHE not in cache_names(pg)
    assert not [e for e in app.turns() if e.get('step') == 'sound-heard']
    assert pg.locator('.mt-right').is_visible() and pg.locator('.mt-again').is_visible()
    pg.click('.mt-right'); assert app.wait_step('end')['outcome'] == 'self'


def test_on_it_says_a_quiet_I_heard_that_one_and_nothing_else_changes(make):
    app = make('y', flags='listen=1&soundcheck=1')
    pg = sound_turn(app, Y_SITTING)
    say(pg, 2.2)
    got = app.wait_step('sound-heard', 60)
    assert got['key'] == 'y' and 0.26 <= got['p'] <= 1
    app.wait_step('choose')
    wait_until(lambda: 'I heard that one' in pg.inner_text('.mt-status'), 10, 'the quiet line')
    assert pg.inner_text('.mt-status').strip() == 'I heard that one. Did you say it right?'
    # the same two buttons as ever; nothing is hidden, nothing new is offered, no red, no "wrong"
    assert pg.locator('.mt-right').is_visible() and pg.locator('.mt-again').is_visible() and pg.inner_text('.mt-again').strip() == 'Again'
    low = pg.inner_text('.mt').lower()
    assert 'wrong' not in low and 'incorrect' not in low and 'mistake' not in low and 'score' not in low and '%' not in low
    assert pg.locator('.wrong, .oops, .miss, .x-mark').count() == 0
    # the checker is not a learner event: the turn closes as a self-report, as it always did
    pg.click('.mt-right'); assert app.wait_step('end')['outcome'] == 'self'
    assert not app.trace('heard'), 'no word-model mark: this is not the word listener'
    assert pg.evaluate("window.__engine.trace.some(e => e.type === 'say-tick')")
    # privacy: only this site was asked, nothing posted; the files sit in their own cache and nowhere else; no recording is stored
    from urllib.parse import urlparse
    assert {urlparse(u).hostname for _, u in app.requests if u.startswith('http')} == {'localhost'}
    assert not [r for r in app.requests if r[0] not in ('GET', 'HEAD', 'OPTIONS')]
    names = cache_names(pg)
    assert SCCACHE in names and all(n in ('sg-v1', SCCACHE) or n.startswith('sound-garden-code-') for n in names), names
    assert cache_files(pg, SCCACHE) == ['mel_config.json', 'sound_checker.onnx']
    for n in names:
        if n != SCCACHE: assert not any('/soundcheck/' in u for u in pg.evaluate("n => caches.open(n).then(c => c.keys()).then(k => k.map(r => r.url))", n)), n
    assert sorted(set(u.rsplit('/', 1)[1] for u in asked(app, '/soundcheck/'))) == ['mel_config.json', 'sound_checker.onnx']
    stores = pg.evaluate("""() => new Promise(res => { const r = indexedDB.open('sound-garden'); r.onsuccess = async () => { const d = r.result, out = {};
      for (const n of d.objectStoreNames) out[n] = await new Promise(ok => { const q = d.transaction(n).objectStore(n).getAll(); q.onsuccess = () => ok(JSON.stringify(q.result)); }); res(out); }; })""")
    assert 'blob' not in json.dumps(stores).lower() and 'audio/webm' not in json.dumps(stores).lower()
    assert not app.errors, app.errors


def test_a_sound_that_is_not_on_the_list_never_loads_it(make):
    app = make('sat', flags='listen=1&soundcheck=1')                   # the learner says a sound the checker does not cover (s)
    pg = sound_turn(app, S_SITTING)
    say(pg, 1.2); app.wait_step('choose')
    time.sleep(1.0)
    assert pg.inner_text('.mt-status').strip() == 'Did you say it right?'
    assert not asked(app, '/soundcheck/') and SCCACHE not in cache_names(pg)
    assert not [e for e in app.turns() if e.get('step') == 'sound-heard']


def test_ticked_but_listening_off_does_nothing(make):
    app = make('y', flags='listen=0&soundcheck=1')
    pg = sound_turn(app, Y_SITTING)
    say(pg, 2.2); app.wait_step('choose')
    time.sleep(1.0)
    assert pg.inner_text('.mt-status').strip() == 'Did you say it right?'
    assert not asked(app, '/soundcheck/') and SCCACHE not in cache_names(pg)


def test_a_failed_download_is_the_same_as_off(make):
    app = make('y', flags='listen=1&soundcheck=1')
    app.ctx.route('**/soundcheck/sound_checker.onnx', lambda r: r.fulfill(status=200, body=b'\0' * 5000))     # arrives, but is not the model
    pg = sound_turn(app, Y_SITTING)
    say(pg, 2.2); app.wait_step('choose')
    time.sleep(1.5)
    assert pg.inner_text('.mt-status').strip() == 'Did you say it right?'
    assert SCCACHE not in cache_names(pg) or cache_files(pg, SCCACHE) == []
    assert pg.locator('.mt-right').is_visible() and pg.locator('.mt-again').is_visible()
    pg.click('.mt-right'); assert app.wait_step('end')['outcome'] == 'self'


def test_the_grown_up_box_is_off_by_default_hidden_without_listening_and_warms_the_files_when_ticked(make):
    app = make('y', flags='listen=1')
    app.ctx.route('**/whistle/**', lambda r: r.abort())
    pg = app.open(); pg.evaluate("window.__engine.app.home()"); pg.wait_for_selector('.home')
    pg.evaluate("() => { window.__engine.app.privacyInfo(); }"); pg.wait_for_selector('.privacy')
    wait_until(lambda: pg.locator('#soundcheck-on').is_visible(), 10, 'the box, with listening on')
    assert not pg.locator('#soundcheck-on').is_checked()
    assert '0.5 MB' not in pg.inner_text('.priv-notdo') and not asked(app, '/soundcheck/')
    pg.click('label[for=soundcheck-on]')
    wait_until(lambda: get_setting(pg, 'myTurnSoundCheck') is True, 10, 'stored')
    txt = pg.inner_text('.priv-notdo')
    assert '0.5 MB' in txt and 'never says a sound is wrong' in txt and 'nothing is saved or sent' in txt and 'nowhere else' in txt
    wait_until(lambda: SCCACHE in cache_names(pg) and len(cache_files(pg, SCCACHE)) == 2, 30, 'the two files kept')
    pg.click('label[for=soundcheck-on]')
    wait_until(lambda: get_setting(pg, 'myTurnSoundCheck') is False, 10, 'stored off')
    assert '0.5 MB' not in pg.inner_text('.priv-notdo')
    wait_until(lambda: SCCACHE not in cache_names(pg), 10, 'unticking deletes the kept files')
    # tick again, then turn LISTENING off: the sound check goes off with it, its files go, and re-ticking listening does not bring it back
    pg.click('label[for=soundcheck-on]'); wait_until(lambda: SCCACHE in cache_names(pg), 30, 'kept again')
    pg.click('label[for=listen-on]')
    wait_until(lambda: get_setting(pg, 'myTurnSoundCheck') is False, 10, 'cleared with listening')
    wait_until(lambda: SCCACHE not in cache_names(pg), 10, 'files deleted with listening')
    pg.click('label[for=listen-on]')
    assert not pg.locator('#soundcheck-on').is_checked(), 're-ticking listening must not bring the sound check back'
    # without listening the box is not offered
    app2 = make('y', flags='listen=0')
    pg2 = app2.open(); pg2.evaluate("window.__engine.app.home()"); pg2.wait_for_selector('.home')
    pg2.evaluate("() => { window.__engine.app.privacyInfo(); }"); pg2.wait_for_selector('.privacy')
    wait_until(lambda: pg2.locator('#myturn-on').is_checked(), 10, 'page ready')
    assert pg2.locator('#soundcheck-on').is_hidden()


def test_prod_build_ignores_the_page_flag(prodbuild, pw):
    """A link with ?soundcheck=1 does nothing on the build that ships."""
    s = Site(prodbuild)
    try:
        app = App(pw, s, args=mic('y'), flags='listen=1&soundcheck=1')
        app.ctx.route('**/whistle/**', lambda r: r.abort())
        pg = app.open(); app.sitting(Y_SITTING); advance(pg, '.mt', 90)
        say(pg, 2.2); app.wait_step('choose'); time.sleep(1.0)
        assert not asked(app, '/soundcheck/') and pg.inner_text('.mt-status').strip() == 'Did you say it right?'
        app.close()
    finally:
        s.close()
