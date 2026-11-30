#!/usr/bin/env python3
"""The build id must be stamped into dist/sw.js (vite.config.js, closeBundle): fails if the placeholder is still there or no BUILD constant exists.
Usage: tools/check_sw_stamp.py [dist-dir]"""
import pathlib, re, sys
dist = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / 'dist')
src = (dist / 'sw.js').read_text()
m = re.search(r"const BUILD = '([^']*)';", src)
bad = []
if '__SG_BUILD__' in src: bad.append('dist/sw.js still contains the placeholder __SG_BUILD__')
if not m: bad.append("dist/sw.js has no `const BUILD = '...';` line")
elif not re.fullmatch(r'[A-Za-z0-9_.-]{1,40}', m[1]): bad.append(f'build id {m[1]!r} is not a safe cache-name part')
print('SW STAMP', 'OK ' + (m[1] if m else '') if not bad else 'FAIL\n' + '\n'.join(bad)); sys.exit(1 if bad else 0)
