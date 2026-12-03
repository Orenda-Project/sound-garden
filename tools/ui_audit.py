#!/usr/bin/env python3
"""UI audit: walk the real app with the course drivers at one viewport, save a screenshot of every new screen, and run a machine check on each.

  python3 tools/ui_audit.py --port 5390 --vp 360x640 [--out DIR] [--only nav,drive,levels,session,practice,sayit]

The drivers (tools/engine-compat/tools/*.py) take their own screenshots through Page.screenshot; this tool wraps that call so the picture lands in
DIR/<vp>/ (never in a tracked folder) and the page is measured at the same moment. Needs a built site served on --port (npm run build; npm run preview).
Machine check per screen (also used by tests/test_ui_checks.py through ui_checks.JS):
  overflow  : the page scrolls sideways, or a visible element sticks out of the right/left edge
  tiny      : visible text under 12 px
  targets   : visible button / link / input under 44 px on its short side
  contrast  : text under 4.5:1 (3:1 for large text) against the nearest solid background (a rough check; images and gradients are skipped)
Writes DIR/<vp>/report.json and prints a summary. Exit 1 when any screen has overflow."""
import sys, os, re, json, pathlib, runpy, time
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'engine-compat/tools')); sys.path.insert(0, str(HERE))
import engine_compat  # noqa: E402,F401  (the app is at #/play)
from playwright.sync_api import sync_playwright, Browser  # noqa: E402
from playwright.sync_api._generated import Page  # noqa: E402
from ui_checks import JS  # noqa: E402

ARG = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
PORT = int(ARG('--port', '5390')); VPS = ARG('--vp', '390x844'); W, H = map(int, VPS.split('x'))
OUT = pathlib.Path(ARG('--out', '/tmp/sg-ui-audit')) / VPS
ONLY = (ARG('--only') or 'nav,drive,levels,session,practice,sayit').split(',')
OUT.mkdir(parents=True, exist_ok=True)
report = {}
_cur = ['x']
_orig = Page.screenshot
_nc = Browser.new_context
_np = Browser.new_page


def new_context(self, *a, **k):
    k['viewport'] = {'width': W, 'height': H}; return _nc(self, *a, **k)


def new_page(self, *a, **k):
    k['viewport'] = {'width': W, 'height': H}; return _np(self, *a, **k)


Browser.new_context = new_context; Browser.new_page = new_page


def snap(self, *a, **k):
    path = k.pop('path', None) or (a[0] if a else None)
    try:
        r = self.evaluate(JS)
    except Exception:
        return b''
    name = re.sub(r'[^A-Za-z0-9_.-]+', '-', pathlib.Path(str(path)).stem if path else 'shot')[:70]
    key = f'{_cur[0]}__{name}'
    if key in report: key += f'-{len(report)}'
    k.pop('full_page', None)
    try:
        _orig(self, path=str(OUT / (key + '.png')))
    except Exception:
        pass
    report[key] = r
    return b''


Page.screenshot = snap


def go(name):
    _cur[0] = name
    sys.argv = [name, '--port', str(PORT), '--vp', VPS]


def script_mode(name):
    """Run one driver that starts its own browser (drive_practice, drive_sayit, check_nav) under the same screenshot hook."""
    _cur[0] = name
    sys.argv = [name, '--port', str(PORT), '--vp', VPS, '--shots', '/tmp/sg-ui-unused']
    try: runpy.run_path(str(HERE / f'engine-compat/tools/{name}.py'), run_name='__main__')
    except SystemExit: pass
    json.dump(report, open(OUT / f'report-{name}.json', 'w'), indent=1)


def main():
    if ARG('--script'): return script_mode(ARG('--script'))
    import drive
    drive.URL = f'http://localhost:{PORT}/?fast'; url = drive.URL
    with sync_playwright() as pw:
        br = pw.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        def guard(label, fn):
            t = time.time()
            try: fn()
            except BaseException as e: print(f'[{label}] stopped: {type(e).__name__} {str(e)[:120]}', flush=True)
            print(f'[{label}] {time.time() - t:.0f}s, {len(report)} screens so far', flush=True)
        if 'drive' in ONLY:
            for tr in ('A', 'B'):
                go(f'drive{tr}'); guard('drive' + tr, lambda: drive.run(br, tr, None, ARG('--until', 'L1.02')))
        if 'levels' in ONLY:
            import importlib
            for lesson in ('L2.06', 'L3.01', 'L4.01'):    # one lesson per level keeps a run short: blends, long vowels, longer words
                sys.argv = ['drive_levels', '--level', lesson[1], '--only', lesson, '--port', str(PORT)]   # the driver reads these when it is imported
                import drive_levels
                importlib.reload(drive_levels)
                drive_levels.URL = url
                for tr in ('A', 'B'):
                    go(f'{lesson}{tr}'); guard(f'{lesson}{tr}', lambda: drive_levels.run(br, tr))
        if 'session' in ONLY:
            import drive_session
            go('session'); guard('session', lambda: drive_session.run_all(br, [], url))
        br.close()
    json.dump(report, open(OUT / ('report-courses-' + '-'.join(ONLY) + '.json'), 'w'), indent=1)
    bad = {k: v for k, v in report.items() if v['overflow']}
    for k, v in sorted(report.items()):
        flags = [f"{n}:{len(v[n])}" for n in ('overflow', 'tiny', 'targets', 'contrast') if v[n]]
        if flags: print(f'{k}  ' + ' '.join(flags))
    print(f'{len(report)} screens, {len(bad)} with overflow')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
