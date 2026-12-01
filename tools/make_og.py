#!/usr/bin/env python3
"""Share image -> public/og.png (1200x630, under 300 KB). Built only from the site's own art: the seed-and-sprout icon, the sky and the green hill, Fredoka and Nunito.
No new mascot art. Run: python3 tools/make_og.py   (needs playwright + chromium, pillow)"""
import base64, pathlib, io
from playwright.sync_api import sync_playwright
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = ROOT / 'engine/app/src/fonts'
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
HTML = f"""<!doctype html><meta charset=utf-8><style>
@font-face {{ font-family: Fredoka; font-weight: 400 700; src: url(data:font/woff2;base64,{b64(F / 'Fredoka-var.woff2')}) format('woff2'); }}
@font-face {{ font-family: Nunito; font-weight: 400 800; src: url(data:font/woff2;base64,{b64(F / 'Nunito-var.woff2')}) format('woff2'); }}
html,body {{ margin:0; width:1200px; height:630px; overflow:hidden; background:#8ED2F5; }}
.hill {{ position:absolute; left:-200px; right:-200px; bottom:-330px; height:520px; border-radius:50%; background:#4CB82B; }}
.icon {{ position:absolute; right:60px; top:85px; width:440px; height:440px; border-radius:64px; border:10px solid #2F7D32; box-shadow:0 14px 0 #1F5C24; }}
.t {{ position:absolute; left:80px; top:150px; width:540px; font-family:Fredoka; color:#12330F; }}
.t h1 {{ margin:0; font-size:112px; line-height:1; font-weight:700; text-shadow:0 4px 0 rgba(255,255,255,.55); }}
.t p {{ margin:26px 0 0; font:800 34px/1.25 Nunito; color:#12330F; }}
.t b {{ display:inline-block; margin-top:30px; padding:10px 26px; border-radius:99px; background:#FFFDF6; font:800 28px Nunito; color:#12330F; }}
</style><div class=hill></div>
<img class=icon src="data:image/png;base64,{b64(ROOT / 'public/icon-512.png')}">
<div class=t><h1>Sound Garden</h1><p>Learn to read English, one sound at a time.</p><b>Free. No account. No ads.</b></div>"""

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1200, 'height': 630})
    pg.set_content(HTML); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    png = pg.screenshot(); b.close()
im = Image.open(io.BytesIO(png)).convert('RGB').quantize(128).convert('RGB')
out = ROOT / 'public/og.png'; im.save(out, optimize=True)
print(out, out.stat().st_size // 1024, 'KB')
