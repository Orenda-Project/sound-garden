#!/usr/bin/env python3
"""Turn raw generated pictures into proposals and build the review page.

  python3 tools/img_proposals.py RAW_DIR [--keep word=seed,word=seed]

RAW_DIR holds <word>_<seed>.png on a plain white background (from ~/kamal/sound-garden-images/out on the GPU box). Each is cut out (white to transparent with a soft edge),
cropped to the object, centred on a 256x256 transparent canvas with the same margin the existing pictures have, and saved as WebP into
plan/falou-gauntlet/image-proposals/<word>_<seed>.webp. Writes index.html beside them: every proposal next to existing pictures (relative paths, no network).
With --keep, writes the chosen ones to public/img/words/<word>.webp too (used only after the critic passed them)."""
import sys, json, pathlib, collections
from PIL import Image, ImageFilter, ImageEnhance, ImageEnhance
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'plan/falou-gauntlet/image-proposals'
WORDS = ROOT / 'public/img/words'
EXISTING = ['cup', 'bell', 'bag', 'hat', 'boat', 'pen', 'bike', 'ball']


def cut(im):
    """White background and the pale floor shadow become transparent; the object keeps its own colours (no translucency). Only background that touches the border counts,
    so white highlights inside the object stay."""
    from scipy import ndimage
    a = np.asarray(im.convert('RGB')).astype(np.int16)
    pale = (a.min(axis=2) > 190) & ((a.max(axis=2) - a.min(axis=2)) < 46)      # white or light grey
    lab, n = ndimage.label(pale)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge))
    bg = ndimage.binary_dilation(bg, iterations=1)                              # eat the anti-aliased fringe
    alpha = ndimage.gaussian_filter((~bg).astype(np.float32), 0.9)
    alpha = np.where(bg & (alpha < 0.5), 0, np.clip(alpha * 1.25, 0, 1))
    rich = np.asarray(ImageEnhance.Color(Image.fromarray(a.astype(np.uint8))).enhance(1.35))   # the existing set is more saturated than the model's pastels
    rgba = np.dstack([rich, (alpha * 255).astype(np.uint8)])
    return Image.fromarray(rgba, 'RGBA')


def fit(im, size=256, fill=0.84):
    box = im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()
    im = im.crop(box); s = size * fill / max(im.size); im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
    c = Image.new('RGBA', (size, size), (0, 0, 0, 0)); c.alpha_composite(im, ((size - im.width) // 2, (size - im.height) // 2)); return c


def main():
    raw = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
    keep = dict(kv.split('=') for kv in sys.argv[sys.argv.index('--keep') + 1].split(',')) if '--keep' in sys.argv else {}
    by = collections.defaultdict(list)
    for f in sorted(raw.glob('*_*.png')):
        w, seed = f.stem.rsplit('_', 1)
        p = fit(cut(Image.open(f))); p.save(OUT / f'{w}_{seed}.webp', quality=82, method=6); by[w].append(seed)
    for w, seed in keep.items():
        Image.open(OUT / f'{w}_{seed}.webp').save(WORDS / f'{w}.webp', quality=82, method=6)
    crit = json.load(open(OUT / 'critic.json')) if (OUT / 'critic.json').exists() else {}
    wired = crit.get('wired', {}); rej = crit.get('rejected', {}); ok = crit.get('round2_pass', {})
    rows = ''.join(f'<section><h2>{w}' + (f' <small>wired in as {wired[w]}</small>' if w in wired else f' <small>not wired: {rej[w]}</small>' if w in rej else '') + '</h2><div class="r">' + ''.join(f'<figure><img src="{w}_{s}.webp" width="160" height="160"><figcaption>seed {s}' + (' (critic: pass)' if int(s) in ok.get(w, []) else '') + '</figcaption></figure>' for s in seeds) + '</div></section>' for w, seeds in by.items())
    ex = ''.join(f'<figure><img src="../../../public/img/words/{n}.webp" width="160" height="160"><figcaption>{n} (existing)</figcaption></figure>' for n in EXISTING)
    (OUT / 'index.html').write_text(f'''<!doctype html><meta charset="utf-8"><title>Picture proposals</title>
<style>body{{font:16px/1.4 system-ui;background:#FFF8EA;color:#12330F;margin:24px}}.r{{display:flex;flex-wrap:wrap;gap:12px}}figure{{margin:0;text-align:center}}img{{background:#fff;border-radius:16px}}h2{{margin:20px 0 6px}}</style>
<h1>Picture proposals for Sound Garden</h1><p>{crit.get('model', '')}. {crit.get('method', '')}</p>
<h2>Existing set (for comparison)</h2><div class="r">{ex}</div>{rows}''')
    print(sum(len(v) for v in by.values()), 'proposals,', len(keep), 'kept')


if __name__ == '__main__':
    main()
