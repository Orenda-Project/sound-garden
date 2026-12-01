#!/usr/bin/env python3
"""Printable pages -> public/print/qr-card.html and public/print/start.html (real pages of the site, not PDFs).
The QR code is made here, locally, from the `qrcode` package, and written into the page as inline SVG: nothing is fetched from any other site, when building or when reading.
Black on white only, so it prints on any black-and-white printer. One A4 page each. Run: python3 tools/make_print.py  (pip install qrcode)"""
import pathlib, qrcode
from qrcode.constants import ERROR_CORRECT_M

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://orenda-project.github.io/sound-garden/'
PLAY = BASE + '#/play'
SHOW = 'orenda-project.github.io/sound-garden'


def qr_svg(url):
    q = qrcode.QRCode(error_correction=ERROR_CORRECT_M, border=0, box_size=1); q.add_data(url); q.make(fit=True)
    m = q.get_matrix(); n = len(m); pad = 4   # 4 modules of white all round: the quiet zone a scanner needs
    d = []
    for y, row in enumerate(m):
        x = 0
        while x < n:
            if row[x]:
                s = x
                while x < n and row[x]: x += 1
                d.append(f'M{s + pad} {y + pad}h{x - s}v1h-{x - s}z')
            else: x += 1
    side = n + 2 * pad
    return (f'<svg class="qr" viewBox="0 0 {side} {side}" role="img" aria-label="QR code for {SHOW}" shape-rendering="crispEdges" xmlns="http://www.w3.org/2000/svg">'
            f'<rect width="{side}" height="{side}" fill="#fff"/><path fill="#000" d="{"".join(d)}"/></svg>')


CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; background: #fff; color: #000; font: 18px/1.45 system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif; }
.bar { display: flex; flex-wrap: wrap; gap: 12px; align-items: center; justify-content: center; padding: 14px 16px; background: #f2f2f2; border-bottom: 2px solid #000; }
.bar a, .bar button { font-weight: 700; font-size: 17px; font-family: inherit; min-height: 48px; padding: 0 20px; border: 3px solid #000; border-radius: 12px; background: #fff; color: #000; text-decoration: none; display: inline-flex; align-items: center; cursor: pointer; }
.sheet { width: 210mm; height: 297mm; margin: 0 auto; padding: 16mm 18mm; background: #fff; overflow: hidden; display: flex; flex-direction: column; }
h1 { font-size: 38px; line-height: 1.1; margin: 0 0 6px; }
.sub { font-size: 21px; margin: 0 0 14px; }
.qr { display: block; width: 100%; height: auto; }
.addr { font: 700 22px/1.3 ui-monospace, Menlo, Consolas, monospace; text-align: center; word-break: normal; margin: 10px 0 0; }
.addr span { white-space: nowrap; }
.fine { text-align: center; font-weight: 700; margin-top: auto; padding-top: 12px; border-top: 2px solid #000; }
/* QR card */
.card { border: 3px dashed #000; border-radius: 6mm; padding: 12mm; text-align: center; margin-top: 8mm; }
.card .qrbox { width: 120mm; margin: 6mm auto 0; border: 3px solid #000; }
.card h1 { font-size: 54px; } .card .sub { font-size: 26px; }
.card .scan { font-size: 28px; font-weight: 800; margin: 8mm 0 0; }
.cut { text-align: center; font-size: 14px; margin-top: 6mm; }
/* how to start */
ol.steps { list-style: none; margin: 4mm 0 0; padding: 0; counter-reset: s; }
ol.steps li { counter-increment: s; display: grid; grid-template-columns: 17mm 1fr; gap: 5mm; align-items: start; padding: 4mm 0; border-bottom: 2px solid #000; font-size: 20px; }
ol.steps li::before { content: counter(s); width: 14mm; height: 14mm; border: 3px solid #000; border-radius: 50%; display: grid; place-items: center; font: 800 26px/1 system-ui, Arial, sans-serif; }
ol.steps b { display: block; font-size: 23px; }
.start-qr { display: grid; grid-template-columns: 46mm 1fr; gap: 8mm; align-items: center; margin: 5mm 0 0; }
.start-qr .addr { text-align: left; font-size: 17px; margin: 0; }
@media print { .bar { display: none; } .sheet { margin: 0; } html, body { background: #fff; } }
@media (max-width: 820px) { .sheet { width: auto; height: auto; padding: 18px 16px; overflow: visible; } .card .qrbox { width: min(100%, 360px); } .card { padding: 18px 10px; } .card h1 { font-size: 40px; } .start-qr { grid-template-columns: 1fr; justify-items: center; } .start-qr > div { width: min(60vw, 240px); } .start-qr .addr { text-align: center; } .addr, .start-qr .addr { font-size: min(17px, 3.9vw); } }
"""


def page(title, body):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} - Sound Garden</title><meta name="robots" content="noindex"><link rel="icon" type="image/png" href="../icon-192.png">
<style>{CSS}</style></head><body>
<div class="bar"><button type="button" onclick="window.print()">Print this page</button><a href="../">Back to Sound Garden</a></div>
{body}
</body></html>
"""


def build():
    svg = qr_svg(PLAY)
    card = page('QR card', f"""<main class="sheet"><div class="card"><h1>Sound Garden</h1><p class="sub">Learn to read English. Free.</p>
<div class="qrbox">{svg}</div><p class="scan">Scan with your phone camera</p><p class="addr"><span>{SHOW}</span></p></div>
<p class="cut">Cut along the dashed line. Give the card to a child or a grown-up.</p>
<p class="fine">Free. No account. No ads. Works without internet after the first visit.</p></main>""")
    start = page('How to start', f"""<main class="sheet"><h1>How to start</h1><p class="sub">Sound Garden teaches reading, one sound at a time.</p>
<div class="start-qr"><div>{svg}</div><p class="addr">Scan the square, or type<br><span>{SHOW}</span></p></div>
<ol class="steps">
<li><span><b>Open it.</b>Scan the square with the phone camera and tap the link. Or type the address in the browser.</span></li>
<li><span><b>Wait once.</b>Let it load with internet on. After that it works without internet.</span></li>
<li><span><b>Sit together.</b>Tap Play. Let the voice teach. You listen, smile and point. Five minutes is enough.</span></li>
<li><span><b>Come back tomorrow.</b>Nothing is lost and there is no timer. To keep it on the phone, open the browser menu and choose Install app or Add to Home screen.</span></li>
</ol>
<p class="fine">Free. No account. No ads.</p></main>""")
    out = ROOT / 'public/print'; out.mkdir(exist_ok=True)
    (out / 'qr-card.html').write_text(card); (out / 'start.html').write_text(start)
    print('wrote', out / 'qr-card.html', out / 'start.html')


if __name__ == '__main__':
    build()
