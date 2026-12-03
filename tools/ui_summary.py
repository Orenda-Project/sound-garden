#!/usr/bin/env python3
"""Summarise the audit reports of a run: python3 tools/ui_summary.py DIR [--examples]
Merges DIR/<vp>/report-*.json, counts screens per problem kind and per selector, and lists screens with overflow. Used for the before/after numbers in the PR."""
import sys, json, glob, pathlib, re, collections
d = pathlib.Path(sys.argv[1]); ex = '--examples' in sys.argv
tot = collections.Counter(); sel = {k: collections.Counter() for k in ('tiny', 'targets', 'contrast', 'overflow')}; screens = 0; ov = []
for vp in sorted(p for p in d.iterdir() if p.is_dir()):
    for f in glob.glob(str(vp / 'report-*.json')):
        for name, r in json.load(open(f)).items():
            screens += 1
            for k in sel:
                if r[k]:
                    tot[k] += 1
                    for s in r[k]: sel[k][(vp.name if k == 'overflow' else '') + re.sub(r'\s[\d.]+(px|x\d+)?.*$', '', s)] += 1
            if r['overflow']: ov.append((vp.name, name, r['overflow'][:2]))
for pat in glob.glob(str(d / 'report-extra.json')):
    for name, r in json.load(open(pat)).items():
        screens += 1
        for k in sel:
            if r[k]: tot[k] += 1; [sel[k].update([re.sub(r'\s[\d.]+(px|x\d+)?.*$', '', s)]) for s in r[k]]
print(f'{screens} screens; screens with overflow {tot["overflow"]}, tiny text {tot["tiny"]}, small targets {tot["targets"]}, low contrast {tot["contrast"]}')
for k in ('overflow', 'tiny', 'targets', 'contrast'):
    print(f'-- {k}: top selectors'); [print('  ', n, s) for s, n in sel[k].most_common(12)]
for o in ov[:12]: print('OVERFLOW', *o)
