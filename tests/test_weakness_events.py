"""The weakness record on the running page: play real sittings in Chromium and look at what is kept on the device.

(1) every graded answer mark in the engine's trace is one event, 1:1, retries included (tools/events_audit.py)
(2) what an event says: the wrong card picked, its kind and position, the sound it points at, the retry, the tile build, the local day
(3) the learner module on those events: a state per sound, from first tries only
(4) no new network call, and what the child sees and hears is unchanged by the record (the DOM of a sitting does not mention it)
(5) storage: bytes per event and the roll-up that keeps the event store bounded
"""
import json, pathlib, sys, time
import pytest
from conftest import wait_until, open_app
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'tools'))
import events_audit, play

ROOT = pathlib.Path(__file__).resolve().parent.parent
EVENTS = "async () => { const w = window.__engine.weakness; const d = await new Promise(r => { const q = indexedDB.open('sound-garden'); q.onsuccess = () => r(q.result); }); const pid = await new Promise(r => { const q = d.transaction('settings').objectStore('settings').get('active'); q.onsuccess = () => r(q.result.value); }); d.close(); return { pid, events: await w.events(pid), skills: await w.skills(pid), view: await w.view(pid) }; }"


def started(ctx, site, track='A'):
    pg = ctx.new_page(); pg.goto(site.url + '?fast=1#/play'); play.onboard(pg, track); pg.click('.close'); pg.wait_for_selector('.home', timeout=15000)
    return pg


def finish_sitting(pg):
    pg.click('.endscreen .btn.ghost'); pg.wait_for_selector('.home', timeout=15000)


@pytest.fixture(scope='module')
def played(browser, builds):
    """L1.02 sittings A (letters), B (warm-up + letters, one letter missed on purpose), X (the check: a gate missed once, tile builds, made-up words). Played once for the module."""
    from conftest import Site
    site = Site(builds['a']); c = browser.new_context(viewport={'width': 390, 'height': 844}, reduced_motion='reduce')   # as the engine drivers: no entrance animation to wait for
    try:
        pg = started(c, site)
        requests = []; pg.on('request', lambda r: requests.append(r.url))
        traces = {}
        for key, wrong, last in [('L1.02:A:A', (), False), ('L1.02:A:B', ('l:*',), False), ('L1.02:A:X', ('sat', 't:sat'), True)]:
            play.play_sitting(pg, key, wrong=wrong); traces[key] = pg.evaluate('window.__engine.trace')
            if not last: finish_sitting(pg)
        wait_until(lambda: pg.evaluate("typeof window.__engine.weakness === 'object'"), 20)
        data = pg.evaluate(EVENTS)
        yield pg, data, traces, requests, site
    finally:
        c.close(); site.close()


def test_every_graded_mark_is_one_event(played):
    _, data, traces, _, _ = played
    for key, trace in traces.items():     # each sitting's own trace against that sitting's events
        problems = events_audit.audit(trace, [e for e in data['events'] if e['sit'] == key], f'[{key}]')
        assert problems == [], problems
    assert {e['sit'] for e in data['events']} == set(traces)


def test_a_wrong_pick_is_kept_with_its_kind_position_and_the_sound_it_points_at(played):
    _, data, _, _, _ = played
    ev = data['events']
    gate_miss = [e for e in ev if e['it'] == 'sat' and e['n'] == 1]
    assert len(gate_miss) == 1 and gate_miss[0]['ok'] is False
    g = gate_miss[0]
    assert g['pw'] in ('onset', 'vowel', 'final', 'coda', 'onset+vowel', 'onset+final', 'vowel+coda', 'final+vowel', 'onset+coda') and g['pk'] != 'sat'
    assert 0 <= g['ps'] < g['nc'] and g['wk'] == 'real' and g['ev'] == 'tap' and g['rt'] >= 0
    assert [s[0] for s in g['sk']] == ['s:s', 'a:a', 't:t']
    retry = [e for e in ev if e['it'] == 'sat' and e['n'] == 2]
    assert len(retry) == 1 and retry[0]['ok'] is True and retry[0]['pw'] == 'target'
    letter_miss = [e for e in ev if e['it'].startswith('letter:') and e['n'] == 1 and not e['ok']]
    assert letter_miss and letter_miss[0]['pw'] == 'letter' and letter_miss[0]['mx'][0][0] == letter_miss[0]['sk'][0][0] and letter_miss[0]['pk'] != letter_miss[0]['it'][7:]
    tiles = [e for e in ev if e['it'] == 'spell:sat']
    assert [t['n'] for t in tiles] == [1, 2] and tiles[0]['ev'] == 'tile' and tiles[0]['ok'] is False and tiles[0]['pl'] != ['s', 'a', 't'] and tiles[1]['pl'] == ['s', 'a', 't']
    assert any(e['wk'] == 'pseudo' for e in ev if 'wk' in e), 'made-up words are kept apart'


def test_the_learner_state_comes_from_first_tries_only(played):
    _, data, _, _, _ = played
    by = {s['skill']: s for s in data['skills']}
    firsts = [e for e in data['events'] if e['n'] == 1 and e['ev'] != 'self']
    # every counted first try is in a skill; no retry was counted
    counted = sum(s['by']['tap']['n'] + s['by']['tile']['n'] for s in by.values())
    assert 0 < counted <= sum(len(e['sk']) for e in firsts)
    assert sum(s['retries'] for s in by.values()) >= 2
    assert {'s:s', 'a:a', 't:t'} <= set(by)
    assert all(v['state'] in ('knows', 'growing', 'notMet') for v in data['view'].values())
    # one sitting, one day: nothing is "still growing" or "knows it" yet
    assert all(v['state'] == 'notMet' for v in data['view'].values())


def test_no_new_network_call_and_the_page_never_mentions_the_record(played):
    pg, data, _, requests, site = played
    assert requests, 'the page made requests'
    assert not [u for u in requests if not u.startswith(site.url) and not u.startswith('data:') and not u.startswith('blob:')], 'a request left the site'
    assert not [u for u in requests if 'weakness' in u and not u.endswith('.js')], 'the record fetched something that is not its own code'
    assert sum('weakness' in u for u in requests) <= 1, 'the weakness chunk is fetched once'
    text = pg.evaluate("document.body.innerText").lower()
    assert 'weakness' not in text and 'skill' not in text and 'event' not in text, 'nothing about the record is on screen'


def test_bytes_per_event(played):
    _, data, _, _, _ = played
    sizes = [len(json.dumps(e, separators=(',', ':'))) for e in data['events']]
    avg = sum(sizes) / len(sizes)
    print(f'events {len(sizes)}  avg {avg:.0f} bytes  max {max(sizes)}')
    assert avg < 330 and max(sizes) < 600


def test_local_day_is_the_learners_day_not_utc(browser, site):
    """02:30 in Karachi on 2 December is still 1 December in UTC. Sitting, onboarding and event all say 2 December."""
    c = browser.new_context(viewport={'width': 390, 'height': 844}, timezone_id='Asia/Karachi', reduced_motion='reduce')
    try:
        pg = c.new_page(); pg.clock.set_fixed_time('2026-12-01T21:30:00Z')      # = 2026-12-02 02:30 in Karachi
        pg.goto(site.url + '?fast=1#/play'); play.onboard(pg, 'A'); pg.click('.close'); pg.wait_for_selector('.home')
        play.play_sitting(pg, 'L1.02:A:A')
        wait_until(lambda: pg.evaluate("typeof window.__engine.weakness === 'object'"), 20)
        data = pg.evaluate(EVENTS)
        assert data['events'] and {e['day'] for e in data['events']} == {'2026-12-02'}
        days = pg.evaluate("async (pid) => { const d = await new Promise(r => { const q = indexedDB.open('sound-garden'); q.onsuccess = () => r(q.result); }); return await new Promise(r => { const q = d.transaction('progress').objectStore('progress').get(pid); q.onsuccess = () => r(q.result.days); }); }", data['pid'])
        assert days == ['2026-12-02'], days    # onboarding's day and the sitting's day agree, both local
    finally:
        c.close()


def test_pruning_rolls_old_events_into_rolled_and_keeps_the_skills(browser, builds):
    from conftest import Site
    site = Site(builds['a']); ctx = browser.new_context(viewport={'width': 390, 'height': 844}, reduced_motion='reduce')
    pg = started(ctx, site)
    play.play_sitting(pg, 'L1.02:A:A'); finish_sitting(pg)
    wait_until(lambda: pg.evaluate("typeof window.__engine.weakness === 'object'"), 20)
    out = pg.evaluate("""async () => {
      const w = window.__engine.weakness, d = await new Promise(r => { const q = indexedDB.open('sound-garden'); q.onsuccess = () => r(q.result); });
      const pid = await new Promise(r => { const q = d.transaction('settings').objectStore('settings').get('active'); q.onsuccess = () => r(q.result.value); });
      const before = (await w.skills(pid)).find(s => s.skill === 's:s');
      // 2,300 more answers on s:s (KEEP 1,500 + BATCH 500 = 2,000 is the most one learner keeps)
      const evs = Array.from({ length: 2300 }, (_, i) => ({ pid, t: 1 + i, day: '2026-11-' + String(1 + (i % 28)).padStart(2, '0'), ss: 99, sit: 'x', st: 'x', it: 'letter:s', kd: 'letter', ev: 'tap', n: 1, ok: i % 3 !== 0, pk: 's', pw: 'target', ps: i % 3, nc: 3, sk: [['s:s', 1 / 3]], ...(i % 3 === 0 ? { mx: [['s:s', 't']], mu: 'g' } : {}) }));
      await new Promise(r => { const t = d.transaction('events', 'readwrite'); for (const e of evs) t.objectStore('events').add(e); t.oncomplete = r; });
      await w.rebuildSkills(pid);
      const full = (await w.skills(pid)).find(s => s.skill === 's:s');
      await w.afterSitting(pid);
      const left = (await w.events(pid)).length, rolled = await w.rolled(pid), after = (await w.skills(pid)).find(s => s.skill === 's:s');
      await w.rebuildSkills(pid);
      const rebuilt = (await w.skills(pid)).find(s => s.skill === 's:s');
      return { left, rolledN: rolled.length, full: full.by.tap.n, after: after.by.tap.n, rebuilt: rebuilt.by.tap.n, before: before.by.tap.n, keep: w.KEEP + w.BATCH };
    }""")
    ctx.close(); site.close()
    assert out['left'] <= out['keep'] and out['left'] > 1000
    assert out['rolledN'] >= 1
    assert out['full'] == out['before'] + 2300       # the skill counted everything before pruning
    assert out['rebuilt'] == out['full'], out        # and still does after: the pruned events live on in `rolled`, a rebuild reaches the same numbers
