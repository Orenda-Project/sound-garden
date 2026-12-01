#!/usr/bin/env python3
"""Capture a REAL version-1 database: tests/fixtures/db-v1-live.json.

Builds the page that shipped before the weakness record (origin/master at the time: IndexedDB VERSION 1, four stores), plays a child through the
first sittings in Chromium, and exports the schema and every record of the four stores. tests/test_db_upgrade.py loads this file into a fresh
version-1 database and opens it with the new page: the garden and progress must survive.

  git archive <pre-M3 commit> | tar -x -C /tmp/old-src && ln -s $PWD/node_modules /tmp/old-src/node_modules
  (cd /tmp/old-src && SG_BUILD_ID=old npx vite build --outDir /tmp/dist-old && ln -sf $PWD/public/audio /tmp/dist-old/audio)
  python3 tools/make_db_v1_fixture.py --dist /tmp/dist-old [--out tests/fixtures/db-v1-live.json]

Needs Playwright + Chromium. Writes only the fixture (and a short note on stdout).
"""
import argparse, functools, http.server, json, pathlib, sys, threading, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tests')); sys.path.insert(0, str(ROOT / 'tools/engine-compat/tools'))
import engine_compat  # noqa: F401  (the app lives at #/play)
import play
from playwright.sync_api import sync_playwright

DUMP = """async () => {
  const d = await new Promise((res, rej) => { const r = indexedDB.open('sound-garden'); r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error); });
  const out = { version: d.version, schema: {}, stores: {} };
  for (const n of d.objectStoreNames) {
    const t = d.transaction(n), s = t.objectStore(n);
    out.schema[n] = { keyPath: s.keyPath, autoIncrement: s.autoIncrement, indexes: [...s.indexNames].map(i => ({ name: i, keyPath: s.index(i).keyPath, unique: s.index(i).unique })) };
    out.stores[n] = await new Promise(res => { const r = s.getAll(); r.onsuccess = () => res(r.result); });
  }
  return out;
}"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dist', required=True); ap.add_argument('--out', default=str(ROOT / 'tests/fixtures/db-v1-live.json')); ap.add_argument('--note', default='')
    a = ap.parse_args()

    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *x): pass
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=a.dist))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = f'http://localhost:{srv.server_address[1]}/'
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, reduced_motion='reduce'); pg = ctx.new_page()
        pg.goto(url + '?fast=1')
        play.onboard(pg, 'A'); pg.click('.close')
        for key, wrong in [('L1.02:A:A', ()), ('L1.02:A:B', ('l:*',)), ('L1.02:A:C', ()), ('L1.02:A:D', ()), ('L1.02:A:X', ('sat', 't:sat'))]:
            play.play_sitting(pg, key, wrong=wrong); time.sleep(0.3)
            pg.click('.endscreen .btn.ghost'); pg.wait_for_selector('.home', timeout=15000)
        time.sleep(0.5)
        dump = pg.evaluate(DUMP); b.close()
    assert dump['version'] == 1, f"this build is not a version-1 database build (version {dump['version']})"
    dump['note'] = a.note or 'captured from a real play-through (onboarding, then L1.02 sittings A B C D X with a few deliberate misses) on the page that shipped before the weakness record'
    pathlib.Path(a.out).write_text(json.dumps(dump, indent=1, sort_keys=True) + '\n')
    print('wrote', a.out, {k: len(v) for k, v in dump['stores'].items()})


if __name__ == '__main__':
    main()
