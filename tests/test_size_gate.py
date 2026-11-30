"""tools/size_budget.mjs on a scratch copy of a build: untouched it passes and prints both numbers; 120 KB of random bytes added to the content
chunk (part of the play page's first load, not the landing's) makes it fail."""
import json, os, shutil, subprocess
from conftest import ROOT


def run(dist):
    return subprocess.run(['node', str(ROOT / 'tools/size_budget.mjs'), str(dist)], cwd=ROOT, capture_output=True, text=True)


def test_gate(builds, tmp_path):
    scratch = tmp_path / 'dist'
    shutil.copytree(builds['a'], scratch, ignore=shutil.ignore_patterns('audio', 'practice', 'img'))
    ok = run(scratch)
    assert ok.returncode == 0, ok.stdout + ok.stderr
    assert 'landing:' in ok.stdout and 'play:' in ok.stdout and 'size numbers:' in ok.stdout
    man = json.load(open(scratch / 'asset-manifest.json'))
    chunk = scratch / next(v['file'] for k, v in man.items() if k.startswith('_content-') and v['file'].endswith('.js'))
    with open(chunk, 'ab') as f: f.write(b'\n/*' + os.urandom(120 * 1024) + b'*/')   # random bytes do not compress
    bad = run(scratch)
    assert bad.returncode == 1 and 'FAIL play' in bad.stderr, bad.stdout + bad.stderr
