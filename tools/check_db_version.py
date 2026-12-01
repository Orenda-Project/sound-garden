#!/usr/bin/env python3
"""The IndexedDB version in engine/app/src/db.js must never go down.

A child's phone keeps its database across deploys. A browser refuses to open a database with an older version number than the one it holds, so a
page that lowers VERSION leaves every child who already upgraded with a page that cannot read its own data. A bad change is fixed by deploying a
newer page with a HIGHER version (or no change), never by going back.

  python3 tools/check_db_version.py                 # compares with origin/master (the released page); warns if that ref is missing
  python3 tools/check_db_version.py --require       # CI: a missing ref is a failure
  python3 tools/check_db_version.py --base REF      # compare with another ref
"""
import pathlib, re, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILE = 'engine/app/src/db.js'
PAT = re.compile(r"\bVERSION\s*=\s*(\d+)")


def version(text):
    m = PAT.search(text)
    if not m: raise SystemExit(f'check_db_version: no "VERSION = <n>" found in {FILE}')
    return int(m.group(1))


def main(argv):
    base = argv[argv.index('--base') + 1] if '--base' in argv else 'origin/master'
    mine = version((ROOT / FILE).read_text())
    r = subprocess.run(['git', 'show', f'{base}:{FILE}'], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        msg = f'check_db_version: cannot read {FILE} at {base} ({r.stderr.strip()[:120]})'
        if '--require' in argv: print(msg); return 2
        print(msg + ' (skipped; use --require in CI)'); return 0
    was = version(r.stdout)
    if mine < was:
        print(f'check_db_version: FAIL. VERSION is {mine} here and {was} on {base}. The database version never goes down.'); return 1
    print(f'check_db_version: OK (VERSION {mine}, {base} has {was})'); return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
