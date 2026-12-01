#!/usr/bin/env python3
"""Short-viewport check (a phone or Chromebook held sideways: 640x360, 800x360). Walks the real first run and the first lessons with the course driver
(tools/engine-compat/tools/drive.py) and, on every new screen it reaches, asks the page: is every PRIMARY answer control inside the viewport at scroll 0?
Primary = the buttons a learner taps to answer or to go on. A screen that cannot fit must still keep its control reachable: reported as PINNED when the control is
sticky/fixed (always in view while scrolling), as FAIL when neither.

  python3 tools/check_short_viewport.py --port 5390 --vp 640x360 [--until L1.03] [--track A]     (a built site already served on the port)
Exit 1 on any FAIL. Used by tests/test_short_viewport.py."""
import sys, pathlib, os, re
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent / 'engine-compat/tools'))
import drive
from playwright.sync_api import sync_playwright
from playwright.sync_api._generated import Page

PRIMARY = '.opt-pick, .btn.primary:not(.home .btn), .home .b-up, .foot .next, .btn.next, .startplay, .lq-card, .answer, .options .opt-play, .tray .tilebtn, .slot, .saidit, .demo-go, .startbtn, .whocard, .avatars .skip-pic, .meet-next, .promise .btn.primary, .home .play-big'
JS = """(sel) => {
  const H = innerHeight, out = [];
  window.scrollTo(0, 0);
  for (const e of document.querySelectorAll(sel)) {
    const r = e.getBoundingClientRect(); const s = getComputedStyle(e);
    if (!r.width || !r.height || s.visibility === 'hidden' || e.closest('[hidden]') || e.disabled) continue;
    let pinned = false; for (let p = e; p && p !== document.body; p = p.parentElement) { const ps = getComputedStyle(p).position; if (ps === 'fixed' || ps === 'sticky') pinned = true; }
    out.push({ c: (e.className || e.tagName).toString().slice(0, 40), top: Math.round(r.top), bottom: Math.round(r.bottom), pinned });
  }
  const sc = document.querySelector('.screen,.home,.onb-lesson,.endscreen,.onboard,.whocard') ;
  return { H, doc: document.documentElement.scrollHeight, cls: (sc && sc.className || '').toString().slice(0, 40), step: (document.querySelector('.screen') || {dataset: {}}).dataset.step || '', ctl: out };
}"""
results = {}
_orig = Page.screenshot


def measure(self, *a, **k):
    try:
        r = self.evaluate(JS, PRIMARY)
    except Exception:
        return b''
    key = (r['step'] or r['cls'])
    if os.environ.get('SVP_SHOTS') and key not in results:
        d = pathlib.Path(os.environ['SVP_SHOTS']); d.mkdir(parents=True, exist_ok=True)
        _orig(self, path=str(d / ((re.sub(r'[^a-z0-9]+', '-', key.lower()).strip('-')[:50] or 'screen') + '-' + str(len(results)) + '.png')))   # unscrolled: the page is at scroll 0 here
    bad = [c for c in r['ctl'] if c['top'] >= r['H'] - 8 and not c['pinned']]   # not visible without scrolling
    cut = [c for c in r['ctl'] if c['top'] < r['H'] - 8 and c['bottom'] > r['H'] + 2 and not c['pinned']]   # starts in view, runs off the bottom
    cut += [dict(c, c='PINNED ' + c['c']) for c in r['ctl'] if c['top'] >= r['H'] - 8 and c['pinned']]
    if key not in results or (bad and not results[key][0]): results[key] = (bad, cut, r['doc'], r['H'])
    return b''


Page.screenshot = measure
if __name__ == '__main__':
    drive.URL = f"http://localhost:{drive.PORT}/?fast"
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        for track in drive.TRACKS: drive.run(br, track, drive.FROM, drive.UNTIL)
        br.close()
    for pr in drive.problems: print('driver:', pr)
    fails = 0
    for k, (bad, cut, doc, H) in sorted(results.items()):
        status = 'FAIL' if bad else ('PIN' if any(c['c'].startswith('PINNED') for c in cut) else 'ok')
        fails += bool(bad)
        print(f'{status:5} {k or "(screen)"}: viewport {H}, page {doc}' + (f'; below the fold: {[(c["c"], c["top"]) for c in bad][:4]}' if bad else '') + (f'; cut off: {[c["c"] for c in cut][:3]}' if cut else ''))
    print('SHORT VIEWPORT', 'RED' if fails else 'GREEN', len(results), 'screens')
    sys.exit(1 if fails else 0)
