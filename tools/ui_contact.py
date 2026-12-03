#!/usr/bin/env python3
"""Contact sheet of audit screenshots: python3 tools/ui_contact.py OUT.png "glob" [cols] [width-per-cell]
Every cell is labelled with its file name (the label is for the human; strip it before showing a picture to a critic: --nolabel)."""
import sys, glob, pathlib
from PIL import Image, ImageDraw
out, pat = sys.argv[1], sys.argv[2]
cols = int(sys.argv[3]) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 5
cw = int(sys.argv[4]) if len(sys.argv) > 4 else 300
label = '--nolabel' not in sys.argv
fs = sorted(glob.glob(pat))
ims = []
for f in fs:
    im = Image.open(f).convert('RGB'); r = cw / im.width; ims.append((f, im.resize((cw, int(im.height * r)))))
ch = max(i.height for _, i in ims) + (14 if label else 0)
rows = (len(ims) + cols - 1) // cols
sheet = Image.new('RGB', (cols * cw, rows * ch), 'white'); d = ImageDraw.Draw(sheet)
for n, (f, im) in enumerate(ims):
    x, y = (n % cols) * cw, (n // cols) * ch; sheet.paste(im, (x, y + (14 if label else 0)))
    if label: d.text((x + 2, y + 1), pathlib.Path(f).stem.split('__')[-1][:48], fill='black')
sheet.save(out); print(len(ims), 'screens ->', out)
