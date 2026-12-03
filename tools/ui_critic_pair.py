#!/usr/bin/env python3
"""Make the two blind comparison images for the UI critic: python3 tools/ui_critic_pair.py AUDIT_DIR OUT_PREFIX [vp] [refdir]
Ours = four app screens from the audit (first-run lesson, Home, Practice hub, end of a sitting) at one viewport; reference = four in-app crops of Duolingo ABC and Khan Academy Kids
(store screenshots with the marketing captions cropped away, labels stripped, no file names or numbers in the picture).
Writes OUT_PREFIX-ab.png (ours left, reference right) and OUT_PREFIX-ba.png (reference left, ours right): the critic sees both orders."""
import sys, pathlib
from PIL import Image
d = pathlib.Path(sys.argv[1]); out = sys.argv[2]; vp = sys.argv[3] if len(sys.argv) > 3 else '412x915'
ref = pathlib.Path(sys.argv[4] if len(sys.argv) > 4 else '/tmp/sg-ref-ui')
ours = [d / vp / n for n in ('check_nav__A_05-mini-lesson.png', 'check_nav__A_07-home.png', 'drive_practice__A_2_hub.png', 'check_nav__A_13-end-pass.png')]
refs = [ref / f'ref{i}.png' for i in (1, 2, 3, 4)]


def row(files, h=520):
    ims = []
    for f in files:
        im = Image.open(f).convert('RGB'); ims.append(im.resize((round(im.width * h / im.height), h)))
    w = sum(i.width for i in ims) + 12 * (len(ims) - 1); r = Image.new('RGB', (w, h), 'white'); x = 0
    for i in ims: r.paste(i, (x, 0)); x += i.width + 12
    return r


a, b = row(ours), row(refs)
for name, (l, r) in {'ab': (a, b), 'ba': (b, a)}.items():
    s = Image.new('RGB', (max(l.width, r.width), l.height + r.height + 40), (120, 120, 120)); s.paste(l, (0, 0)); s.paste(r, (0, l.height + 40)); s.save(f'{out}-{name}.png')
print(out)
