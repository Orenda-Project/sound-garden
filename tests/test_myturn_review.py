"""Review fixes for PR 6 (My turn with a microphone). Each test names the finding it covers."""
import json, shutil, time
from conftest import ROOT, Site, wait_until
from test_myturn import App, advance, say, to_word_turn, audio_keys_after, WORD_SITTING, CACHE, cache_names, site, make   # noqa: F401  (fixtures)

HOOKS = ('listenhear', 'listenlimit', 'listeninit')
TRACK = "(() => { const g = navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices); window.__streams = []; navigator.mediaDevices.getUserMedia = async c => { const s = await g(c); window.__streams.push(s); return s; }; })();"
LIVE = "window.__streams.flatMap(s => s.getTracks()).map(t => t.readyState)"


# 1. (My turn is now on by default; the flag still must not touch the model) a shared link must not switch listening on or start a download on the live site
def test_live_build_ignores_the_listen_flag(prodbuild, pw):
    s = Site(prodbuild)
    try:
        app = App(pw, s, 'sat.wav', flags='listen=1&listenhear=sat&listenlimit=1')
        pg = app.open(); app.sitting(WORD_SITTING); advance(pg, '.mt, .saidit')
        assert pg.locator('.mt').count() == 1, 'My turn is on by default in the live build, flag or no flag'
        time.sleep(1)
        assert not [u for _, u in app.requests if '/whistle/' in u], 'nothing was downloaded'
        assert CACHE not in cache_names(pg) and not app.turns()
        app.close()
    finally:
        s.close()


# 2. the test hooks are not in the live bundle (and are in the test bundle, so the check means something)
def test_live_bundle_has_no_test_hooks(prodbuild, builds):
    def js(d): return ''.join(p.read_text(errors='ignore') for p in (d / 'assets').glob('*.js'))
    live, test = js(prodbuild), js(builds['a'])
    for h in HOOKS:
        assert h not in live, f'{h} is in the live bundle'
        assert h in test, f'{h} should be in the test bundle'


# 3. the worker leaves only OUR /whistle/ folder alone, not any path that contains the word
def test_service_worker_leaves_only_its_own_whistle_folder_alone(builds, tmp_path, ctx):
    root = tmp_path / 'site'; shutil.copytree(builds['a'], root, symlinks=True)
    (root / 'zz/whistle').mkdir(parents=True); (root / 'zz/whistle/a.json').write_text('{"x":1}')
    s = Site(root)
    try:
        pg = ctx.new_page(); pg.goto(s.url + '?fast=1')
        pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
        wait_until(lambda: pg.evaluate("caches.keys().then(k => k.some(n => n.startsWith('sound-garden-code-')))"), 30, 'code cache')
        pg2 = ctx.new_page(); pg2.goto(s.url + '?fast=1')          # a page the worker controls
        wait_until(lambda: pg2.evaluate('!!navigator.serviceWorker.controller'), 20, 'controlled page')
        pg2.evaluate("fetch('zz/whistle/a.json').then(r => r.text())")
        got = lambda: pg2.evaluate("caches.keys().then(async ks => { for (const k of ks) { const c = await caches.open(k); if ((await c.keys()).some(r => r.url.endsWith('zz/whistle/a.json'))) return k; } return null; })")
        wait_until(got, 10, 'the worker handled a /whistle/ path outside its own folder')
    finally:
        s.close()


# 4. the microphone is released: after a turn, after leaving mid-recording, and the moment the tab is hidden
def tracks(pg): return pg.evaluate(LIVE)


def test_tracks_stopped_after_a_turn_ends(make):
    app = make('sat.wav', init_script=TRACK, flags='listen=1&listenhear=sat'); pg = to_word_turn(app)
    say(pg); app.wait_step('end')
    assert tracks(pg) and set(tracks(pg)) == {'ended'}


def test_tracks_stopped_when_the_learner_leaves_mid_recording(make):
    app = make('sat.wav', init_script=TRACK); pg = to_word_turn(app)
    pg.click('.mt-mic'); pg.wait_for_selector('.mt[data-state=listening]')
    assert 'live' in tracks(pg)
    pg.evaluate("window.__engine.app.home()")
    wait_until(lambda: set(tracks(pg)) == {'ended'}, 5, 'tracks ended after leaving')


def test_recording_stops_and_mic_is_released_when_the_tab_is_hidden(make):
    app = make('sat.wav', init_script=TRACK); pg = to_word_turn(app)
    pg.click('.mt-mic'); pg.wait_for_selector('.mt[data-state=listening]')
    assert 'live' in tracks(pg)
    pg.evaluate("() => { Object.defineProperty(document, 'hidden', { configurable: true, get: () => true }); document.dispatchEvent(new Event('visibilitychange')); }")
    wait_until(lambda: set(tracks(pg)) == {'ended'}, 3, 'tracks ended when hidden')
    assert pg.locator('.mt[data-state=listening]').count() == 0


# 5. every new button speaks (hold to hear), with an existing clip or a line listed as still needed
def test_new_buttons_have_spoken_labels(make):
    app = make('rat.wav', flags='listen=1&listenhear=rat'); pg = to_word_turn(app)
    clips = json.load(open(ROOT / 'engine/content/audio_index.json'))['clips']
    needed = json.load(open(ROOT / 'plan/falou-gauntlet/audio-needed-myturn.json'))['lines']
    say(pg); app.wait_step('choose')
    seen = pg.evaluate("[...document.querySelectorAll('.mt button')].map(b => [b.className, b.dataset.say || ''])")
    assert seen, seen
    spoken = {cls.split()[-1]: key for cls, key in seen}
    for cls, key in seen:
        if key: assert all(k in clips for k in key.split(',')), (cls, key, 'no such clip')
    for k in ('mt-mic', 'mt-right', 'mt-again'): assert spoken[k], f'{k} has no data-say'
    assert spoken['mt-stop'] or any(v['text'] == 'Done' for v in needed.values()), 'Done: a clip or a listed need'
    for key, v in needed.items(): assert key.startswith('myturn') and v['text'] and key not in clips, key


# 6. a take below the floor is "I didn't hear you": no repair, no hint of correction
def test_quiet_take_is_not_corrected(make):
    app = make('silence.wav'); pg = to_word_turn(app)
    say(pg, 1.0); app.wait_step('choose')
    assert app.trace('heard')[0]['why'] == 'quiet'
    after = audio_keys_after(app, 'stop')
    assert not [k for k in after if k.startswith('ph:')], after
    txt = pg.inner_text('.mt').lower()
    assert "didn't hear" in txt and 'sound' not in txt
    assert pg.locator('.mt-right').is_visible() and pg.locator('.mt-again').is_visible()
    assert pg.inner_text('.mt-again').strip() == 'Try again'


# PR 7 weakness record: My turn results are written through ctx.log
EVENTS = """async () => {
  const pid = await new Promise(res => { const q = indexedDB.open('sound-garden'); q.onsuccess = () => { const g = q.result.transaction('settings').objectStore('settings').get('active'); g.onsuccess = () => res(g.result.value); }; });
  await window.__engine.weakness.flush();
  const ev = await window.__engine.weakness.events(pid), sk = await window.__engine.weakness.skills(pid);
  return { ev: ev.filter(e => /^(say:)?sat$|^mine:/.test(e.it)).map(e => [e.it, e.ev, e.src || null, e.ok]), proof: sk.filter(s => s.proof && s.proof.heard).length, miss: sk.filter(s => s.heardMiss && s.heardMiss.length).length };
}"""


def test_confirmed_word_is_machine_heard_evidence_never_proof(make):
    app = make('sat.wav', flags='listen=1&listenhear=sat'); pg = to_word_turn(app)
    say(pg); app.wait_step('end')
    r = pg.evaluate(EVENTS)
    assert r['ev'] == [['say:sat', 'heard', 'machine', True]], r
    assert r['proof'] == 0 and r['miss'] == 0, 'machine hearing proves nothing and marks nothing weak'


def test_i_said_it_right_is_a_self_event_and_a_word_not_confirmed_writes_nothing(make):
    app = make('rat.wav', flags='listen=1&listenhear=rat'); pg = to_word_turn(app)
    say(pg); app.wait_step('choose')
    assert pg.evaluate(EVENTS)['ev'] == []
    pg.click('.mt-right'); app.wait_step('end')
    r = pg.evaluate(EVENTS)
    assert r['ev'] == [['sat', 'self', None, True]], r
    assert r['proof'] == 0 and r['miss'] == 0


def test_quiet_take_writes_no_event(make):
    app = make('silence.wav'); pg = to_word_turn(app)
    say(pg, 1.0); app.wait_step('choose')
    assert pg.evaluate(EVENTS)['ev'] == []
