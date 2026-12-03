"""My turn with a microphone (engine/app/src/myturn/), in a real Chromium with its FAKE microphone fed from audio files.

What these tests prove: the WIRING. The fake microphone plays one of the course's own word clips (tests/fixtures/mic/sat.wav is the clip of "sat"; rat.wav is
the clip of "rat"), the app records it, decodes it, runs the real Whistle model on it in the browser, and the screens do what they should. They do NOT prove
accuracy on children: the input is clean text-to-speech, not a child. How well Whistle hears real children is measured elsewhere (the listening spike).

Screens used: sitting L1.04:A:C (warm-up, then "Blend it": the first word is "sat") and L1.02:A:A (hear the sound s: its "Your turn" beat).
"""
import json, time, pathlib
import pytest
from playwright.sync_api import Error as PWError
from conftest import ROOT, Site, wait_until
import _onb   # (not engine_compat: it patches Page.goto for every later test)

MIC = ROOT / 'tests/fixtures/mic'
FAKE = ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream']
WORD_SITTING, SOUND_SITTING = 'L1.04:A:C', 'L1.02:A:A'
CACHE = 'sound-garden-whistle-v1'


def fake_args(wav):
    return FAKE + (['--use-file-for-fake-audio-capture=' + str(MIC / wav) + '%noloop'] if wav else [])


class App:
    """One browser with a chosen fake microphone, one page, one first-run child profile."""
    def __init__(self, pw, site, wav='sat.wav', args=None, ctx_args=None, init_script=None, flags='listen=1'):
        self.b = pw.chromium.launch(args=args if args is not None else fake_args(wav))
        self.ctx = self.b.new_context(viewport={'width': 390, 'height': 844}, reduced_motion='reduce', **(ctx_args or {}))
        if init_script: self.ctx.add_init_script(init_script)
        self.site, self.flags = site, flags
        self.requests, self.errors = [], []
        self.pg = self.new_page()

    def new_page(self):
        pg = self.ctx.new_page(); pg.set_default_timeout(20000)
        pg.on('request', lambda r: self.requests.append((r.method, r.url)))
        pg.on('pageerror', lambda e: self.errors.append(str(e)))
        pg.on('console', lambda m: print('CONSOLE', m.type, m.text[:300]) if m.type in ('error', 'warning') else None)
        return pg

    def open(self, pg=None, first_run=True):
        pg = pg or self.pg
        pg.goto(self.site.url + '?fast=1' + ('&' + self.flags if self.flags else '') + '#/play')
        if first_run:
            _onb.pass_splash(pg)
            pg.wait_for_selector('.whocard')
            pg.evaluate("t => { window.__engine.quickStart(t); }", 'A')
            pg.wait_for_selector('.sitting', timeout=25000)
        else:                                   # a profile exists already: Home (after the splash, if there is one)
            pg.wait_for_selector('.home, .splash-play, .hatch-seed', timeout=25000)
            if pg.locator('.splash-play, .hatch-seed').count(): _onb.pass_splash(pg)
            pg.wait_for_selector('.home', timeout=25000)
        return pg

    def sitting(self, key, pg=None):
        (pg or self.pg).evaluate("k => { window.__engine.app.sitting(k); }", key)

    def close(self): self.b.close()

    def trace(self, *types, pg=None):
        return (pg or self.pg).evaluate("t => window.__engine.trace.filter(e => t.includes(e.type))", list(types))

    def turns(self, pg=None): return [e for e in self.trace('my-turn', pg=pg)]

    def steps(self, pg=None): return [e.get('step') for e in self.turns(pg)]

    def wait_step(self, step, secs=30, pg=None):
        try:
            return wait_until(lambda: next((e for e in self.turns(pg) if e.get('step') == step), None), secs, f"my-turn step {step}; got {self.steps(pg)}")
        except AssertionError:
            tail = (pg or self.pg).evaluate("window.__engine.trace.slice(-12).map(e => JSON.stringify(e))")
            print('TRACE TAIL', *tail, sep='\n  ')
            print('DOM', (pg or self.pg).evaluate("(document.querySelector('.mt')||document.body).outerHTML.slice(0, 600)"))
            raise


def advance(pg, until, secs=60):
    """Click through whatever is on screen (warm-up picks, Next arrows, the letter tiles of Blend it) until `until` (a selector) is on the page."""
    end = time.time() + secs
    while time.time() < end:
        if pg.locator(until).count(): return
        try:
            if pg.locator('.options.three .opt').count() and pg.locator('.lettercard.small').count():
                letter = pg.inner_text('.lettercard.small').strip()
                pg.locator(f".options.three .opt[data-sound='{letter}'] .opt-pick").first.click(timeout=3000)
            elif pg.locator('.printed.tiles .g.next').count(): pg.locator('.printed.tiles .g.next').first.click(timeout=3000)
            elif pg.locator('.foot .next:not([disabled])').count(): pg.locator('.foot .next:not([disabled])').first.click(timeout=3000)
        except PWError:
            pass                                   # the screen changed under the click (an animation, a re-render): look again
        time.sleep(0.25)
    raise AssertionError(f'never reached {until}; screen: {pg.evaluate("document.body.innerText.slice(0, 200)")!r}')


def say(pg, secs=2.4):
    """Tap the microphone, wait while the fake microphone plays its file, tap Done."""
    pg.click('.mt-mic'); pg.wait_for_selector('.mt[data-state=listening]')
    time.sleep(secs)
    pg.click('.mt-stop')


def to_word_turn(app, wait_listener=True):
    pg = app.open(); app.sitting(WORD_SITTING)
    advance(pg, '.mt, .saidit')
    if wait_listener and pg.locator('.mt').count():
        app.wait_step('loaded', 90)
    return pg


def audio_keys_after(app, step, pg=None):
    tr = (pg or app.pg).evaluate("window.__engine.trace")
    i = next(k for k, e in enumerate(tr) if e.get('type') == 'my-turn' and e.get('step') == step)
    return [e['key'] for e in tr[i:] if e.get('type') == 'audio']


def cache_names(pg): return pg.evaluate('caches.keys()')


@pytest.fixture
def site(builds):
    s = Site(builds['a']); yield s; s.close()


@pytest.fixture
def make(pw, site):
    apps = []
    def f(*a, **k):
        app = App(pw, site, *a, **k); apps.append(app); return app
    yield f
    for a in apps: a.close()


# ---------------------------------------------------------------------------------------------------------------- a whole word, with the listener

def test_real_model_answers_in_the_page(make):
    """The real Whistle runs in the page on the fake microphone's clip of "sat". Which word it picks varies from run to run through the fake device
    (seen: sat, stat, set), so only that it answered with a transcript is asserted. The confirmed path itself is tested below with the answer fixed."""
    app = make('sat.wav'); pg = to_word_turn(app)
    say(pg)
    wait_until(lambda: app.trace('heard'), 40, 'an answer')
    heard = app.trace('heard')[0]
    assert heard['result'] in ('expected', 'other') and heard['text'] and heard['ms'] is not None, heard
    print('listener load ms:', app.wait_step('loaded')['ms'], ' answered in ms:', heard['ms'], ' heard:', heard['text'])


def test_word_confirmed(make):
    app = make('sat.wav', flags='listen=1&listenhear=sat'); pg = to_word_turn(app)      # the model runs; its answer is fixed to "sat" (see turn.js)
    say(pg)
    end = app.wait_step('end')
    heard = app.trace('heard')[0]
    assert heard['result'] == 'expected' and heard['ms'] is not None, heard
    assert end['outcome'] == 'confirmed'
    # the order the learner experiences: the teacher's clip, then their own recording, then the verdict
    assert audio_keys_after(app, 'stop')[0] == 'w:sat'
    assert pg.evaluate("window.__engine.trace.some(e => e.type === 'praise')"), 'a warm close'
    pg.wait_for_selector('.options', timeout=20000)    # the lesson goes on to the next step by itself
    assert pg.locator('.mt').count() == 0
    # only this site was asked for anything, and nothing was posted anywhere
    from urllib.parse import urlparse
    assert {urlparse(u).hostname for _, u in app.requests if u.startswith('http')} == {'localhost'}
    assert not [r for r in app.requests if r[0] not in ('GET', 'HEAD', 'OPTIONS')]
    # the model sits in its own named cache; the recording is nowhere
    names = cache_names(pg)
    assert CACHE in names and 'sg-v1' in names and all(n in ('sg-v1', CACHE) or n.startswith('sound-garden-code-') for n in names), names
    assert sorted(p.rsplit('/', 1)[1] for p in pg.evaluate("n => caches.open(n).then(c => c.keys()).then(k => k.map(r => r.url))", CACHE)) == ['cactus.js', 'cactus.wasm', 'whistle.cact']
    assert not any('whistle' in p for p in pg.evaluate("caches.open('sg-v1').then(c => c.keys()).then(k => k.map(r => r.url))"))
    assert not any('whistle' in p for n in names if n.startswith('sound-garden-code-') for p in pg.evaluate("n => caches.open(n).then(c => c.keys()).then(k => k.map(r => r.url))", n))
    stores = pg.evaluate("""() => new Promise(res => { const r = indexedDB.open('sound-garden'); r.onsuccess = async () => { const d = r.result, out = {};
      for (const n of d.objectStoreNames) out[n] = await new Promise(ok => { const q = d.transaction(n).objectStore(n).getAll(); q.onsuccess = () => ok(JSON.stringify(q.result)); }); res(out); }; })""")
    assert 'blob' not in json.dumps(stores).lower() and 'audio/webm' not in json.dumps(stores).lower(), 'no recording in IndexedDB'
    assert not app.errors, app.errors


def test_word_not_confirmed_never_says_wrong(make):
    app = make('rat.wav', flags='listen=1&listenhear=rat'); pg = to_word_turn(app)                  # the learner says "rat" where "sat" was asked
    say(pg)
    app.wait_step('choose')
    heard = app.trace('heard')[0]
    assert heard['result'] == 'other' and 'rat' in heard['text'].lower(), heard
    assert pg.locator('.wrong, .oops, .miss, .x-mark').count() == 0
    text = pg.inner_text('.mt').lower()
    assert 'wrong' not in text and 'incorrect' not in text and 'not right' not in text and 'mistake' not in text
    assert pg.locator('.mt-right').is_visible() and pg.locator('.mt-again').is_visible()
    assert pg.inner_text('.mt-again').strip() == 'Try again'
    # the teacher says the word sound by sound (k, a, t), then the word
    keys = audio_keys_after(app, 'stop')
    assert keys[0] == 'w:sat' and keys[1:5] == ['ph:s', 'ph:a', 'ph:t', 'w:sat'], keys
    assert not [e for e in app.trace('praise') if e['t'] > heard['t']], 'no praise after a word that was not confirmed'
    # one more try is offered; "I said it right" closes the turn with a self-report, no machine mark
    pg.click('.mt-again'); pg.wait_for_selector('.mt[data-state=ready]')
    assert 'again' in app.steps()
    say(pg, 1.2)                                                       # the fake file has played out: silence now
    wait_until(lambda: len(app.trace('heard')) == 2, 30, 'second answer')
    pg.wait_for_selector('.mt[data-state=choose]')
    second = app.trace('heard')[1]['result']                           # the fake device may replay the file or stay silent
    assert second in ('nothing', 'other')
    assert pg.locator('.mt-right').is_visible()
    if second == 'nothing': assert pg.locator('.mt-again').is_visible()    # "I didn't hear you": the try is not used up
    else: assert pg.locator('.mt-again').is_hidden(), 'only one more try'
    pg.click('.mt-right')
    assert app.wait_step('end')['outcome'] == 'self'
    pg.wait_for_selector('.options')


def test_word_nothing_usable(make):
    app = make('silence.wav'); pg = to_word_turn(app)
    say(pg, 1.0)
    app.wait_step('choose')
    heard = app.trace('heard')[0]
    assert heard['result'] == 'nothing' and heard['why'] == 'quiet', heard      # silence is not even sent to the model
    assert pg.locator('.mt-right').is_visible()
    pg.click('.mt-right'); assert app.wait_step('end')['outcome'] == 'self'


# ---------------------------------------------------------------------------------------------------------------- fallbacks: never a dead end

def finish_with_self_tap(app, pg):
    """The old screen is back: its own "I said it" button finishes the word and the lesson goes on."""
    pg.wait_for_selector('.saidit', state='visible')
    pg.click('.saidit')
    pg.wait_for_selector('.options', timeout=20000)


def fallback_case(make, reason=None, **kw):
    app = make(**kw)
    pg = to_word_turn(app, wait_listener=False)
    pg.click('.mt-mic')
    got = app.wait_step('fallback', 40)
    if reason: assert got['reason'] == reason, got
    assert 'fine' in pg.inner_text('.mt').lower()
    finish_with_self_tap(app, pg)
    assert app.wait_step('end')['outcome'] == 'fallback'


def test_fallback_permission_refused_by_the_browser(make):
    fallback_case(make, args=['--use-fake-device-for-media-stream', '--deny-permission-prompts'])     # headless Chromium answers "not supported"


def test_fallback_permission_denied(make):
    fallback_case(make, 'denied', init_script="navigator.mediaDevices.getUserMedia = () => Promise.reject(new DOMException('no', 'NotAllowedError'));")


def test_fallback_no_microphone(make):
    fallback_case(make, 'nomic', init_script="navigator.mediaDevices.getUserMedia = () => Promise.reject(new DOMException('none', 'NotFoundError'));")


def test_fallback_permission_prompt_never_answered(make):
    fallback_case(make, 'nomic', init_script="navigator.mediaDevices.getUserMedia = () => new Promise(() => {});")      # the child is not left waiting


def test_no_mediarecorder_still_works_from_raw_samples(make):
    app = make('sat.wav', init_script='delete window.MediaRecorder;', flags='listen=1&listenhear=sat')
    pg = to_word_turn(app)
    say(pg)
    assert app.wait_step('end')['outcome'] == 'confirmed'
    assert app.wait_step('stop')['bytes'] > 0


def test_fallback_nothing_to_record_with(make):
    app = make('sat.wav', init_script='delete window.MediaRecorder; delete window.AudioContext; delete window.webkitAudioContext;')
    pg = app.open(); app.sitting(WORD_SITTING); advance(pg, '.saidit')
    assert pg.locator('.mt').count() == 0 and pg.locator('.saidit').is_visible()
    assert app.turns()[0]['step'] == 'unsupported' and app.turns()[0]['reason'] == 'norecorder'
    pg.click('.saidit'); pg.wait_for_selector('.options')


def test_old_recorder_path_still_hears_and_never_blocks(make):
    """A browser that cannot hand over samples but has MediaRecorder: a compressed take, decoded for the listener. The result may differ (Opus changes
    the sound: a clean word can come back as another one), so only the wiring is asserted: the turn reaches an answer and then a choice or a confirmation."""
    app = make('sat.wav', init_script="AudioContext.prototype.createMediaStreamSource = function () { throw new Error('no samples here'); };")
    pg = to_word_turn(app)
    say(pg)
    wait_until(lambda: app.trace('heard'), 30, 'an answer')
    assert app.trace('heard')[0]['result'] in ('expected', 'other', 'nothing', 'skipped')
    pg.wait_for_selector('.mt[data-state=choose], .mt[data-state=confirmed], .options')


def test_fallback_whatsapp_in_app_browser(make):
    ua = 'Mozilla/5.0 (Linux; Android 11; SM-A105F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Mobile Safari/537.36 WA4A/2.24.9.1'
    app = make('sat.wav', ctx_args={'user_agent': ua})
    pg = app.open(); app.sitting(WORD_SITTING); advance(pg, '.saidit')
    assert pg.locator('.mt').count() == 0
    assert app.turns()[0]['reason'] == 'inapp'
    pg.click('.saidit'); pg.wait_for_selector('.options')


def test_fallback_model_fails_to_load(make):
    app = make('sat.wav')
    app.ctx.route('**/whistle/whistle.cact', lambda r: r.fulfill(status=200, body=b'\0' * 5000))   # arrives, but is not the model
    pg = to_word_turn(app, wait_listener=False)
    app.wait_step('load-failed', 60)
    assert CACHE not in cache_names(pg) or pg.evaluate("n => caches.open(n).then(c => c.keys()).then(k => k.length)", CACHE) < 3
    say(pg)
    app.wait_step('choose')
    heard = app.trace('heard')[0]
    assert heard['result'] == 'skipped' and heard['why'] == 'nomodel', heard
    # "hear yourself and choose": own voice played after the teacher's clip, then I said it right / Again
    assert pg.locator('.mt-right').is_visible() and pg.locator('.mt-again').is_visible()
    pg.click('.mt-right'); assert app.wait_step('end')['outcome'] == 'self'
    pg.wait_for_selector('.options')


def test_fallback_device_too_slow(make):
    app = make('sat.wav', flags='listen=1&listenlimit=1')           # a 1 ms limit: any device is "too slow"
    pg = to_word_turn(app)
    say(pg)
    app.wait_step('choose')
    heard = app.trace('heard')[0]
    assert heard['result'] == 'skipped' and heard['why'] == 'slow', heard
    assert pg.locator('.mt-right').is_visible()
    pg.click('.mt-right'); assert app.wait_step('end')['outcome'] == 'self'


# ---------------------------------------------------------------------------------------------------------------- single sounds: hear yourself, no machine judgement

def test_sound_turn_hear_yourself_and_choose(make):
    app = make('sat.wav')
    pg = app.open(); app.sitting(SOUND_SITTING)
    pg.evaluate("""() => { window.__played = []; const p = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { window.__played.push(this.src.slice(0, 5)); return p.call(this); }; }""")
    advance(pg, '.mt')
    say(pg, 1.2)
    app.wait_step('choose')
    assert pg.locator('.mt-right').is_visible() and pg.locator('.mt-again').is_visible()
    assert 'blob:' in pg.evaluate('window.__played'), 'the learner hears their own recording'
    # after the teacher's own sound
    assert audio_keys_after(app, 'stop')[0].startswith('ph:s')
    # no machine judgement and no model for a single sound: nothing was asked of Whistle, nothing downloaded
    assert not app.trace('heard')
    assert not any('/whistle/' in u for _, u in app.requests)
    assert CACHE not in cache_names(pg)
    pg.click('.mt-right'); assert app.wait_step('end')['outcome'] == 'self'
    assert pg.evaluate("window.__engine.trace.some(e => e.type === 'say-tick')")
    pg.click('.foot .next')                                              # Next was on screen all the time; the lesson goes on to the next beat
    pg.wait_for_selector('.sm-pick, .sm-opt', timeout=20000)


def test_sound_turn_without_microphone_keeps_the_old_buttons(make):
    app = make(init_script="navigator.mediaDevices.getUserMedia = () => Promise.reject(new DOMException('none', 'NotFoundError'));")
    pg = app.open(); app.sitting(SOUND_SITTING); advance(pg, '.mt')
    pg.click('.mt-mic'); app.wait_step('fallback')
    assert pg.locator('.sm-tick').is_visible() and pg.locator('.sm-again').is_visible()
    pg.click('.sm-tick')
    pg.click('.foot .next')                                              # and Next was there all the time
    pg.wait_for_selector('.sm-pick, .sm-opt', timeout=20000)


# ---------------------------------------------------------------------------------------------------------------- the switch

def model_chunks(builds):
    """The built files that hold the listening model's code (hear, model, listen, match). They have no asset-manifest key of their own, so read the build output."""
    names = sorted(f.name for f in (builds['a'] / 'assets').glob('*.js') if f.name.split('-')[0] in ('hear', 'model', 'listen', 'match'))
    assert any(n.startswith('hear-') for n in names) and any(n.startswith('model-') for n in names), f'the model chunks were not found in the build: {names}'
    return names


def no_model_traffic(app, pg, builds):
    """Nothing of the listening model was asked for: no listening file, no model/listener/matcher code chunk, no listening cache."""
    urls = [u for _, u in app.requests]
    assert not [u for u in urls if '/whistle/' in u], 'no listening file was requested'
    loaded = [u for u in urls for n in model_chunks(builds) if u.endswith('/' + n)]
    assert not loaded, f'listening code was loaded: {loaded}'
    assert CACHE not in cache_names(pg)


def test_fresh_learner_sees_my_turn_and_no_model_download(make, builds):
    app = make('sat.wav', flags='')                                       # no flags, nothing stored: a fresh device
    pg = app.open(); app.sitting(SOUND_SITTING)
    advance(pg, '.mt')
    assert pg.locator('.mt-mic').is_visible() and not pg.locator('.sm-tick').is_visible(), 'My turn is there by default'
    assert pg.evaluate("navigator.permissions.query({name: 'microphone'}).then(s => s.state)") == 'prompt', 'the microphone is not asked for until the learner taps it'
    pg.evaluate("window.__engine.app.home()"); pg.wait_for_selector('.home')
    pg2 = pg; app.sitting(WORD_SITTING); advance(pg2, '.mt, .saidit')
    assert pg.locator('.mt').count() == 1
    say(pg)                                                               # a whole word with the model off: hear yourself and choose
    pg.wait_for_selector('.mt[data-state=choose]'); assert pg.locator('.mt-right').is_visible()
    assert not app.trace('heard'), 'no machine judgement without the model'
    pg.click('.mt-right'); pg.wait_for_selector('.options', timeout=20000)
    no_model_traffic(app, pg, builds)


def test_my_turn_switched_off_is_the_old_buttons(make, builds):
    app = make('sat.wav', flags='myturn=0')
    pg = app.open(); app.sitting(SOUND_SITTING)
    advance(pg, '.sm-pill')
    assert pg.locator('.mt').count() == 0 and pg.locator('.sm-tick').is_visible() and pg.locator('.sm-again').is_visible()
    pg.evaluate("window.__engine.app.home()"); pg.wait_for_selector('.home')
    app.sitting(WORD_SITTING); advance(pg, '.saidit')
    assert pg.locator('.mt').count() == 0 and pg.locator('.saidit').is_visible()
    pg.click('.saidit'); pg.wait_for_selector('.options')
    assert not app.turns() and not app.trace('heard'), 'the feature left no trace'
    no_model_traffic(app, pg, builds)
    assert pg.evaluate("navigator.permissions.query({name: 'microphone'}).then(s => s.state)") == 'prompt'


def test_stored_my_turn_off_is_kept(make):
    app = make('sat.wav', flags='')
    pg = app.open()
    pg.evaluate("""() => new Promise(res => { const r = indexedDB.open('sound-garden'); r.onsuccess = () => { const t = r.result.transaction('settings', 'readwrite'); t.objectStore('settings').put({ key: 'myTurn', value: false }); t.oncomplete = () => res(1); }; })""")
    app.sitting(WORD_SITTING); advance(pg, '.saidit')
    assert pg.locator('.mt').count() == 0


def test_listen_zero_keeps_my_turn_but_no_model(make, builds):
    app = make('sat.wav', flags='listen=0')
    pg = app.open()
    pg.evaluate("""() => new Promise(res => { const r = indexedDB.open('sound-garden'); r.onsuccess = () => { const t = r.result.transaction('settings', 'readwrite'); t.objectStore('settings').put({ key: 'myTurnListen', value: true }); t.oncomplete = () => res(1); }; })""")
    app.sitting(WORD_SITTING); advance(pg, '.mt, .saidit')
    assert pg.locator('.mt').count() == 1
    no_model_traffic(app, pg, builds)


def test_device_where_listening_was_already_on_keeps_it(make, builds):
    app = make('sat.wav', flags='')                                       # no ?listen flag: only the stored setting says so
    pg = app.open()
    pg.evaluate("""() => new Promise(res => { const r = indexedDB.open('sound-garden'); r.onsuccess = () => { const t = r.result.transaction('settings', 'readwrite'); t.objectStore('settings').put({ key: 'myTurnListen', value: true }); t.oncomplete = () => res(1); }; })""")
    app.sitting(WORD_SITTING); advance(pg, '.mt, .saidit')
    assert pg.locator('.mt').count() == 1
    app.wait_step('loaded', 90)                                           # the listening model was fetched and loaded, as before
    assert [u for _, u in app.requests if u.endswith('/' + next(n for n in model_chunks(builds) if n.startswith('hear-')))], 'hear.js was fetched'


def test_full_level_1_lesson_with_my_turn_and_one_turn_per_step_type(make, builds):
    """L1.04 end to end (sittings A, B, C) with the default My turn and a working microphone. Every sitting finishes; each sitting gives at most one
    My turn for a sound and one for a word, so it does not feel repetitive; the listening model is never touched."""
    import play
    app = make('sat.wav', flags='')
    pg = app.open(first_run=True)
    report = []
    for key in ('L1.04:A:A', 'L1.04:A:B', 'L1.04:A:C'):
        assert play.play_sitting(pg, key, secs=240)
        ends = [e for e in app.turns() if e.get('step') == 'end']
        per = {}
        for e in ends: per[e['kind']] = per.get(e['kind'], 0) + 1
        assert all(n <= 1 for n in per.values()), f'{key}: more than one My turn per step type in a sitting: {per}'
        tr = pg.evaluate("window.__engine.trace.filter(e => e.type === 'my-turn')")
        for e in ends:
            rec = next((r for r in tr if r.get('step') == 'record' and r.get('kind') == e['kind'] and r['t'] <= e['t']), None)
            report.append((key, e['kind'], e.get('outcome'), round((e['t'] - rec['t']) / 1000, 1) if rec else None))
    print('MY TURN ADDED TO L1.04 (sitting, kind, outcome, seconds from mic tap to done):', report)
    print('turns: sound', sum(1 for r in report if r[1] == 'sound'), 'word', sum(1 for r in report if r[1] == 'word'), 'seconds', sum(r[3] or 0 for r in report))
    no_model_traffic(app, pg, builds)


def test_my_turn_asks_for_the_microphone_only_on_the_tap(make):
    """A page load, a whole sitting's screens and the old buttons never ask; only the mic tap does (checked with a getUserMedia counter)."""
    app = make('sat.wav', flags='', init_script="window.__gum = 0; const g = navigator.mediaDevices.getUserMedia.bind(navigator.mediaDevices); navigator.mediaDevices.getUserMedia = (...a) => { window.__gum++; return g(...a); };")
    pg = app.open(); app.sitting(SOUND_SITTING); advance(pg, '.mt')
    assert pg.evaluate('window.__gum') == 0
    pg.click('.mt-mic'); pg.wait_for_selector('.mt[data-state=listening]')
    assert pg.evaluate('window.__gum') == 1


def test_grownup_switch_downloads_with_progress_and_can_be_deleted(make):
    app = make('sat.wav', flags='')
    pg = app.open(); pg.evaluate("window.__engine.app.home()"); pg.wait_for_selector('.home')
    pg.evaluate("() => { window.__engine.app.privacyInfo(); }"); pg.wait_for_selector('.privacy')
    assert 'does not use the internet' in pg.inner_text('.priv-notdo')
    assert not pg.locator('#listen-on').is_checked() and pg.locator('#myturn-on').is_checked(), 'My turn on, the model off, by default'
    assert CACHE not in cache_names(pg) and not [1 for _, u in app.requests if '/whistle/' in u]
    pg.evaluate("""() => { window.__prog = []; new MutationObserver(() => { const p = document.querySelector('.lis-box progress'); if (p) window.__prog.push(p.value); }).observe(document.body, { subtree: true, attributes: true, childList: true }); }""")
    pg.click('label[for=listen-on]')
    pg.wait_for_selector('.lis-box progress', timeout=10000)
    wait_until(lambda: 'kept on this device' in pg.inner_text('.lis-box'), 90, 'download to finish')
    assert pg.evaluate("n => caches.open(n).then(c => c.keys()).then(k => k.length)", CACHE) == 3
    assert 'Listening is on' in pg.inner_text('.priv-notdo') and 'does not use the internet' not in pg.inner_text('.priv-notdo')
    # stored: a new page (no flag) has listening on
    pg.click('label[for=listen-on]')
    wait_until(lambda: 'Listening is off' in pg.inner_text('.lis-box'), 10, 'off message')
    assert pg.evaluate("n => caches.open(n).then(c => c.keys()).then(k => k.length)", CACHE) == 3, 'turning it off keeps the files'
    pg.click('.lis-box .btn.ghost')                                       # Delete the download
    wait_until(lambda: CACHE not in cache_names(pg), 10, 'cache deleted')
    assert 'does not use the internet' in pg.inner_text('.priv-notdo')


def test_download_failure_is_clear_and_retry_works(make):
    app = make('sat.wav', flags='')
    pg = app.open(); pg.evaluate("window.__engine.app.home()"); pg.wait_for_selector('.home')
    app.ctx.route('**/whistle/whistle.cact', lambda r: r.abort())
    pg.evaluate("() => { window.__engine.app.privacyInfo(); }"); pg.wait_for_selector('.privacy')
    pg.click('label[for=listen-on]')
    pg.wait_for_selector('.lis-box .btn.primary', timeout=60000)
    assert 'try again' in pg.inner_text('.lis-box').lower() and 'internet' in pg.inner_text('.lis-box').lower()
    assert CACHE not in cache_names(pg) or pg.evaluate("n => caches.open(n).then(c => c.keys()).then(k => k.length)", CACHE) < 3
    app.ctx.unroute('**/whistle/whistle.cact')
    pg.click('.lis-box .btn.primary')
    wait_until(lambda: 'kept on this device' in pg.inner_text('.lis-box'), 90, 'retry to finish')


# ---------------------------------------------------------------------------------------------------------------- offline after the first load

def test_works_offline_after_first_load(make):
    app = make('sat.wav')
    pg = to_word_turn(app)                                               # online: the files are fetched once and the model loads
    pg.evaluate('navigator.serviceWorker.ready.then(() => 1)')
    wait_until(lambda: pg.evaluate("caches.keys().then(k => k.some(n => n.startsWith('sound-garden-code-')))"), 30, 'app code cached')
    assert pg.evaluate("n => caches.open(n).then(c => c.keys()).then(k => k.length)", CACHE) == 3
    app.ctx.set_offline(True)
    before = len(app.requests)
    q = app.new_page(); app.open(q, first_run=False)                     # a new page, no network at all
    app.sitting(WORD_SITTING, q); advance(q, '.mt')
    app.wait_step('loaded', 60, pg=q)                                    # the model came out of the cache
    say(q)
    wait_until(lambda: app.trace('heard', pg=q), 30, 'an answer from the model, offline')
    heard = app.trace('heard', pg=q)[0]
    # the model ran from the cache and returned a transcript. (Whether the fake microphone's copy of the clip is heard as exactly "sat" varies a little
    # from run to run, so this test checks that the model answered, not which word it chose; test_word_confirmed checks the word.)
    assert heard['result'] in ('expected', 'other') and heard['text'] and heard['ms'] is not None, heard
    assert not [1 for m, u in app.requests[before:] if '/whistle/' in u], 'offline: no request for the listening files was needed'
    assert not app.errors, app.errors


def test_grownup_can_turn_my_turn_off(make):
    app = make("sat.wav", flags="")
    pg = app.open(); pg.evaluate("window.__engine.app.home()"); pg.wait_for_selector(".home")
    pg.evaluate("() => { window.__engine.app.privacyInfo(); }"); pg.wait_for_selector(".privacy")
    wait_until(lambda: pg.locator("#myturn-on").is_checked(), 10, "My turn shows on by default")
    pg.click("label[for=myturn-on]")
    wait_until(lambda: "record or listen" in pg.inner_text(".priv-notdo"), 10, "privacy line back to does-not-record")
    pg.evaluate("window.__engine.app.home()"); pg.wait_for_selector(".home")
    app.sitting(SOUND_SITTING); advance(pg, ".sm-pill")
    assert pg.locator(".mt").count() == 0 and pg.locator(".sm-tick").is_visible()


def put_setting(pg, key, value):
    pg.evaluate("""([k, v]) => new Promise(res => { const r = indexedDB.open('sound-garden'); r.onsuccess = () => { const t = r.result.transaction('settings', 'readwrite'); t.objectStore('settings').put({ key: k, value: v }); t.oncomplete = () => res(1); }; })""", [key, value])


def get_setting(pg, key):
    return pg.evaluate("""k => new Promise(res => { const r = indexedDB.open('sound-garden'); r.onsuccess = () => { const q = r.result.transaction('settings').objectStore('settings').get(k); q.onsuccess = () => res(q.result ? q.result.value : null); }; })""", key)


@pytest.mark.parametrize('stored,my_turn_expected', [({'myTurnListen': False}, False), ({'myTurnListen': True}, True), ({}, True),
                                                      ({'myTurnListen': False, 'myTurn': True}, True)])
def test_migration_of_the_old_single_switch(make, stored, my_turn_expected):
    """Someone who explicitly unticked the old single switch keeps My turn off; true or unset: on; an explicit My turn value is never overridden."""
    app = make('sat.wav', flags='')
    pg = app.open()
    for k, v in stored.items(): put_setting(pg, k, v)
    app.sitting(WORD_SITTING); advance(pg, '.mt, .saidit')
    assert (pg.locator('.mt').count() == 1) == my_turn_expected
    if stored.get('myTurnListen') is False and 'myTurn' not in stored:
        assert get_setting(pg, 'myTurn') is False, 'the migration was written once'


def test_privacy_text_is_true_on_first_paint_and_says_shared_device(make):
    app = make('sat.wav', flags='')
    pg = app.open(); pg.evaluate("window.__engine.app.home()"); pg.wait_for_selector('.home')
    first = pg.evaluate("() => { window.__engine.app.privacyInfo(); const n = document.querySelector('.priv-notdo'); return [n.textContent, n.hidden]; }")
    assert first[0] == '' or first[1], f'the first paint of the privacy line must not say anything false: {first}'
    assert 'record or listen' not in first[0]
    wait_until(lambda: 'taps the microphone' in pg.inner_text('.priv-notdo'), 10, 'the privacy line for My turn on')
    txt = pg.inner_text('.priv-notdo')
    assert 'in memory only' in txt and 'drops it when the turn ends' in txt and 'never saved and never sent' in txt and 'only at that tap' in txt
    assert 'every learner who uses this device' in txt and 'record or listen' not in txt
    assert 'every learner who uses this device' in pg.inner_text('label[for=myturn-on] + p') and 'every learner who uses this device' in pg.inner_text('label[for=listen-on] + p')


def test_unticking_the_model_does_not_switch_my_turn_off(make):
    """The migration must not mistake 'model ticked then unticked on a fresh device' for the old single switch being off."""
    app = make('sat.wav', flags='')
    pg = app.open(); pg.evaluate("window.__engine.app.home()"); pg.wait_for_selector('.home')
    pg.evaluate("() => { window.__engine.app.privacyInfo(); }"); pg.wait_for_selector('.privacy')
    wait_until(lambda: pg.locator('#myturn-on').is_checked(), 10, 'My turn on')
    pg.click('label[for=listen-on]'); pg.wait_for_selector('.lis-box progress, .lis-box .lis-msg', timeout=10000)
    pg.click('label[for=listen-on]')
    wait_until(lambda: get_setting(pg, 'myTurnListen') is False, 10, 'model setting stored off')
    assert get_setting(pg, 'myTurn') is True
    pg.reload(); pg.wait_for_selector('.home, .splash-play, .hatch-seed', timeout=25000)
    app.sitting(WORD_SITTING); advance(pg, '.mt, .saidit')
    assert pg.locator('.mt').count() == 1
