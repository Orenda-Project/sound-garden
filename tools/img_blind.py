#!/usr/bin/env python3
"""Blind sheets for the picture critic. python3 tools/img_blind.py OUTDIR [words...]

For each word: one sheet with the proposals (plan/falou-gauntlet/image-proposals/<word>_<seed>.webp) mixed with the same number of existing pictures
(public/img/words), shuffled, on the cream page colour, labelled only 1..N. OUTDIR/key.json says which number is which; it is never shown to the critic.
Also `python3 tools/img_blind.py --score OUTDIR answers.json` where answers.json = {word: {"1": {"object": "...", "same_set": true}, ...}}:
a proposal passes when the critic named the object (the word, or a close synonym listed in SYN) AND did not single it out as being from another set."""
import sys, json, random, pathlib
from PIL import Image, ImageDraw
ROOT = pathlib.Path(__file__).resolve().parent.parent
PROP = ROOT / 'plan/falou-gauntlet/image-proposals'; WORDS = ROOT / 'public/img/words'
SYN = {'mop': ['mop', 'broom', 'duster'], 'mud': ['mud', 'dirt', 'puddle', 'soil'], 'fog': ['fog', 'mist', 'cloud'], 'van': ['van', 'truck', 'minivan', 'delivery'], 'mug': ['mug', 'cup'],
       'flag': ['flag'], 'rock': ['rock', 'stone', 'boulder'], 'twig': ['twig', 'branch', 'stick'], 'cape': ['cape', 'cloak'], 'tape': ['tape', 'roll'],
       'smoke': ['smoke', 'chimney', 'cloud', 'steam'], 'wax': ['wax', 'candle', 'butter', 'soap']}


def cell(path):
    im = Image.open(path).convert('RGBA'); bg = Image.new('RGBA', im.size, (255, 248, 234, 255)); bg.alpha_composite(im); return bg.convert('RGB').resize((256, 256))


def make(out, words):
    out.mkdir(parents=True, exist_ok=True); key = {}; pool = sorted(p for p in WORDS.glob('*.webp') if p.stem not in words)
    rnd = random.Random(7)
    for w in words:
        props = sorted(PROP.glob(f'{w}_*.webp')); ex = rnd.sample(pool, len(props)); items = [('p', p) for p in props] + [('e', p) for p in ex]; rnd.shuffle(items)
        cols = 4; rows = (len(items) + cols - 1) // cols; sheet = Image.new('RGB', (cols * 256, rows * 276), (255, 248, 234)); d = ImageDraw.Draw(sheet)
        key[w] = {}
        for i, (kind, p) in enumerate(items):
            x, y = (i % cols) * 256, (i // cols) * 276; sheet.paste(cell(p), (x, y)); d.text((x + 120, y + 258), str(i + 1), fill=(0, 0, 0))
            key[w][str(i + 1)] = {'kind': kind, 'file': p.name}
        sheet.save(out / f'{w}.png')
    json.dump(key, open(out / 'key.json', 'w'), indent=1); print(len(words), 'sheets in', out)


def score(out, answers):
    key = json.load(open(out / 'key.json')); ans = json.load(open(answers)); passed = {}
    for w, cells in key.items():
        for n, k in cells.items():
            a = ans.get(w, {}).get(n)
            if k['kind'] != 'p' or not a: continue
            named = any(s in a.get('object', '').lower() for s in SYN.get(w, [w]))
            ok = named and a.get('same_set', False)
            passed.setdefault(w, {})[k['file']] = ok
    print(json.dumps(passed, indent=1)); return passed


if __name__ == '__main__':
    if sys.argv[1] == '--score': score(pathlib.Path(sys.argv[2]), sys.argv[3])
    else: make(pathlib.Path(sys.argv[1]), sys.argv[2:] or list(SYN))
