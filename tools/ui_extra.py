#!/usr/bin/env python3
"""Pages outside the course drivers: landing, Teach, the print pages, the install help, offline.  python3 tools/ui_extra.py --port 5390 --out DIR
Takes a screenshot at all six sizes and runs the machine check from tools/ui_checks.py. Writes DIR/<vp>/extra__<page>.png and DIR/report-extra.json."""
import sys, json, pathlib, time
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HERE))
from ui_checks import JS
ARG = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
PORT = int(ARG('--port', '5390')); OUT = pathlib.Path(ARG('--out', '/tmp/sg-ui-audit'))
SIZES = ['360x640', '412x915', '600x960', '800x1280', '1440x900', '640x360']
PAGES = {'landing': '#/', 'teach': '#/teach', 'start-print': 'print/start.html', 'qr-print': 'print/qr-card.html'}


def run(sizes=SIZES, pages=PAGES, shots=True):
    rep = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for vp in sizes:
            w, h = map(int, vp.split('x')); (OUT / vp).mkdir(parents=True, exist_ok=True)
            ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, reduced_motion='reduce')
            for name, path in pages.items():
                pg = ctx.new_page(); pg.goto(f'http://localhost:{PORT}/' + path); time.sleep(1.2)
                r = pg.evaluate(JS); rep[f'{vp}__{name}'] = r
                if shots: pg.screenshot(path=str(OUT / vp / f'extra__{name}.png'), full_page=(name != 'landing'))
                pg.close()
            ctx.close()
        br.close()
    return rep


if __name__ == '__main__':
    rep = run(); json.dump(rep, open(OUT / 'report-extra.json', 'w'), indent=1)
    for k, v in rep.items():
        f = [f'{n}:{len(v[n])}' for n in ('overflow', 'tiny', 'targets', 'contrast') if v[n]]
        if f: print(k, ' '.join(f))
    print(len(rep), 'pages checked')
