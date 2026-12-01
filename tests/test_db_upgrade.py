"""The IndexedDB upgrade 1 -> 2 (the weakness record) on a REAL version-1 database (tests/fixtures/db-v1-live.json, captured by tools/make_db_v1_fixture.py
from a play-through of the page that shipped before this change).

A child who already has a garden opens the new page: the four old stores come through untouched, Home shows the same garden, the new stores are
there, the backfill makes zero-count skill records from progress and is rebuildable, an old window that still holds version 1 open does not
corrupt anything (the new page shows a plain "close the other window" notice until it is closed), and the version never goes down.
"""
import copy, json, pathlib, subprocess, sys
from conftest import wait_until, APP

ROOT = pathlib.Path(__file__).resolve().parent.parent
FIX = json.loads((ROOT / 'tests/fixtures/db-v1-live.json').read_text())

# the stores exist at version 1 exactly as the fixture's schema says; made without any app code, so the page that loads next finds a real old database
SEED = """async ({ schema, stores }) => {
  await new Promise((res, rej) => { const q = indexedDB.deleteDatabase('sound-garden'); q.onsuccess = res; q.onerror = () => rej(q.error); q.onblocked = res; });
  const d = await new Promise((res, rej) => {
    const q = indexedDB.open('sound-garden', 1);
    q.onupgradeneeded = () => { for (const [n, s] of Object.entries(schema)) { const o = q.result.createObjectStore(n, { keyPath: s.keyPath, autoIncrement: s.autoIncrement }); for (const i of s.indexes) o.createIndex(i.name, i.keyPath, { unique: i.unique }); } };
    q.onsuccess = () => res(q.result); q.onerror = () => rej(q.error);
  });
  await new Promise((res, rej) => { const t = d.transaction(Object.keys(stores), 'readwrite'); for (const [n, rows] of Object.entries(stores)) for (const r of rows) t.objectStore(n).put(r); t.oncomplete = res; t.onerror = () => rej(t.error); });
  window.__oldConn = d;   // keep the old connection open when asked to
  return true;
}"""
DUMP = (ROOT / 'tools/make_db_v1_fixture.py').read_text().split('DUMP = """')[1].split('"""')[0]


def seed(pg, fix, keep_open=False):
    pg.evaluate(SEED, {'schema': fix['schema'], 'stores': fix['stores']})
    if not keep_open: pg.evaluate('window.__oldConn.close()')


def blank_page(ctx, site):
    pg = ctx.new_page(); pg.goto(site.url + 'manifest.webmanifest'); return pg   # same origin, no app code, so nothing opens the database


def upgraded(ctx, site, fix):
    pg = blank_page(ctx, site); seed(pg, fix)
    app = ctx.new_page(); app.goto(site.url + '?fast=1#/play'); app.wait_for_selector('.home', timeout=30000)
    wait_until(lambda: app.evaluate("typeof window.__engine.weakness === 'object'"), 20, 'weakness chunk')
    return app


def dump(pg): return pg.evaluate(DUMP)


def test_fixture_is_a_real_version_1_database():
    assert FIX['version'] == 1
    assert set(FIX['schema']) == {'settings', 'profiles', 'progress', 'cards'}
    assert FIX['stores']['profiles'] and FIX['stores']['progress'] and FIX['stores']['cards']
    prog = FIX['stores']['progress'][0]
    assert any(s.get('passed') for s in prog['sittings'].values()), 'the captured child has passed sittings'
    assert prog['days'] and prog['village'] and prog['stickers']


def test_upgrade_keeps_the_garden_and_progress(ctx, site):
    app = upgraded(ctx, site, FIX)
    d = dump(app)
    assert d['version'] == 2
    assert {'events', 'skills', 'rolled'} <= set(d['schema']), d['schema'].keys()
    assert d['schema']['events']['keyPath'] == 'id' and d['schema']['events']['autoIncrement'] is True
    for store in ('profiles', 'progress', 'cards'):
        assert d['stores'][store] == FIX['stores'][store], f'{store} changed in the upgrade'
    settings = [s for s in d['stores']['settings'] if s['key'] != 'skillSchema']
    assert settings == FIX['stores']['settings']
    for n in ('settings', 'profiles', 'progress', 'cards'):   # the old schema is untouched too
        assert d['schema'][n] == FIX['schema'][n]
    prog = FIX['stores']['progress'][0]
    nodes = app.evaluate("[...document.querySelectorAll('.home .node')].map(n => [n.dataset.key, n.className])")
    passed = {k for k, s in prog['sittings'].items() if s.get('passed')}
    assert passed, 'fixture has passed sittings'
    assert not [k for k, cls in nodes if k in passed and 'locked' in cls], 'a sitting the child had passed is locked after the upgrade'
    assert app.evaluate("document.querySelector('.home').innerText").strip(), 'Home draws'


def test_backfill_makes_zero_count_skills_from_progress_and_is_rebuildable(ctx, site):
    app = upgraded(ctx, site, FIX)
    pid = FIX['stores']['profiles'][0]['id']
    wait_until(lambda: app.evaluate('(p) => window.__engine.weakness.skills(p).then(s => s.length)', pid) > 0, 20, 'backfill')
    first = app.evaluate('(p) => window.__engine.weakness.skills(p)', pid)
    ids = {s['skill'] for s in first}
    passed = FIX['stores']['progress'][0]['sittings']
    assert passed['L1.02:A:A']['passed'] and passed['L1.02:A:C']['passed'] and not passed['L1.02:A:B']['passed']   # the captured child met s and t; the sitting that teaches a was missed on purpose
    assert ids == {'s:s', 't:t'}, ids
    for s in first:
        assert s['migrated'] is True and s['by']['tap']['n'] == 0 and s['skillSchema'] == 1
        assert s['taughtDay'] and len(s['taughtDay']) == 10
    app.evaluate('(p) => window.__engine.weakness.rebuildSkills(p)', pid)
    again = app.evaluate('(p) => window.__engine.weakness.skills(p)', pid)
    assert sorted(again, key=lambda s: s['id']) == sorted(first, key=lambda s: s['id']), 'rebuilding twice gives the same skills'
    # and the rebuild really is a rebuild: deleting the records and rebuilding brings them back
    app.evaluate("""async (p) => { const w = window.__engine.weakness, d = await new Promise(r => { const q = indexedDB.open('sound-garden'); q.onsuccess = () => r(q.result); });
      await new Promise(r => { const t = d.transaction('skills', 'readwrite'); t.objectStore('skills').clear(); t.oncomplete = r; }); d.close(); await w.rebuildSkills(p); }""", pid)
    assert sorted(app.evaluate('(p) => window.__engine.weakness.skills(p)', pid), key=lambda s: s['id']) == sorted(first, key=lambda s: s['id'])


def test_a_sitting_without_a_time_stamp_does_not_break_the_backfill(ctx, site):
    fix = copy.deepcopy(FIX)
    prog = fix['stores']['progress'][0]
    key = next(k for k, s in prog['sittings'].items() if s.get('passed'))
    del prog['sittings'][key]['at']
    app = upgraded(ctx, site, fix)
    pid = fix['stores']['profiles'][0]['id']
    wait_until(lambda: app.evaluate('(p) => window.__engine.weakness.skills(p).then(s => s.length)', pid) > 0, 20, 'backfill')
    sk = app.evaluate('(p) => window.__engine.weakness.skills(p)', pid)
    assert any(s['taughtDay'] is None for s in sk), 'the sound taught by the sitting with no time stamp has no taught day'
    assert dump(app)['stores']['progress'] == fix['stores']['progress']


def test_an_old_window_holding_version_1_blocks_the_upgrade_politely_and_nothing_is_lost(ctx, site):
    old = blank_page(ctx, site); seed(old, FIX, keep_open=True)          # a window (an old page) still holds version 1 open
    app = ctx.new_page(); app.goto(site.url + '?fast=1#/play')
    app.wait_for_selector('#db-blocked', timeout=20000)
    assert 'close the other Sound Garden window' in app.inner_text('#db-blocked')
    assert old.evaluate("(() => { const s = window.__oldConn.objectStoreNames; return [...s].sort().join(); })()") == 'cards,profiles,progress,settings'   # the old page changed nothing
    old.evaluate('window.__oldConn.close()')                              # the grown-up closes it: the upgrade goes through
    app.wait_for_selector('.home', timeout=30000)
    assert not app.locator('#db-blocked').count()
    d = dump(app)
    assert d['version'] == 2 and d['stores']['progress'] == FIX['stores']['progress']


def test_a_newer_window_can_upgrade_while_a_sitting_is_open_without_losing_the_save(ctx, site):
    """versionchange: this page keeps its connection while a sitting is on screen, so the sitting's own save lands; the other window waits."""
    app = upgraded(ctx, site, FIX)
    app.evaluate("() => { const d = document.createElement('div'); d.className = 'sitting'; d.id = 'fake-sitting'; document.body.append(d); }")
    other = ctx.new_page(); other.goto(site.url + 'manifest.webmanifest')
    other.evaluate("() => { window.__up = new Promise((res, rej) => { const q = indexedDB.open('sound-garden', 3); q.onupgradeneeded = () => q.result.createObjectStore('future'); q.onsuccess = () => res('upgraded'); q.onblocked = () => { window.__blocked = true; }; q.onerror = () => rej(q.error); }); }")
    wait_until(lambda: other.evaluate('window.__blocked === true'), 10, 'upgrade held back while a sitting is open')
    app.evaluate("document.getElementById('fake-sitting').remove()")      # the sitting ends: the held-back upgrade goes through
    assert other.evaluate('window.__up') == 'upgraded'


def test_the_version_never_goes_down():
    r = subprocess.run([sys.executable, str(ROOT / 'tools/check_db_version.py'), '--base', 'HEAD'], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr                              # this tree is not below its own HEAD
    low = subprocess.run([sys.executable, '-c', "import importlib.util as u, sys; s = u.spec_from_file_location('c', 'tools/check_db_version.py'); m = u.module_from_spec(s); s.loader.exec_module(m); assert m.version('const VERSION = 7') == 7"], cwd=ROOT, capture_output=True, text=True)
    assert low.returncode == 0, low.stderr
    # the real guard: pretend the released page has VERSION 99; this tree must fail against it
    import tempfile, shutil
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        (pathlib.Path(t) / 'tools').mkdir(); shutil.copy(ROOT / 'tools/check_db_version.py', pathlib.Path(t) / 'tools'); (pathlib.Path(t) / 'engine/app/src').mkdir(parents=True)
        (pathlib.Path(t) / 'engine/app/src/db.js').write_text('const NAME = "x", VERSION = 1;')
        run = lambda *a: subprocess.run(a, cwd=t, capture_output=True, text=True)
        run('git', 'init', '-q'); run('git', 'add', '-A'); run('git', '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'v1')
        (pathlib.Path(t) / 'engine/app/src/db.js').write_text('const NAME = "x", VERSION = 2;'); run('git', '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qam', 'v2')
        (pathlib.Path(t) / 'engine/app/src/db.js').write_text('const NAME = "x", VERSION = 1;')                  # a change that lowers the version
        assert run(sys.executable, 'tools/check_db_version.py', '--base', 'HEAD').returncode == 1
        (pathlib.Path(t) / 'engine/app/src/db.js').write_text('const NAME = "x", VERSION = 3;')
        assert run(sys.executable, 'tools/check_db_version.py', '--base', 'HEAD').returncode == 0
