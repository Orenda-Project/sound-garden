"""tools/facts.py --check: clean on this checkout; a planted wrong number fails naming the line; a removed sentence fails naming the missing pattern."""
import os, shutil, subprocess, sys
from conftest import ROOT


def facts(root):
    return subprocess.run([sys.executable, str(ROOT / 'tools/facts.py'), '--check', '--root', str(root)], capture_output=True, text=True)


def scratch(tmp_path):
    for rel in ['README.md', 'index.html', 'src/ui/landing.js', 'src/ui/sounds.json', 'engine/content/audio_index.json']:
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True); shutil.copy(ROOT / rel, tmp_path / rel)
    (tmp_path / 'engine/content').mkdir(parents=True, exist_ok=True)
    os.symlink(ROOT / 'engine/content/lessons', tmp_path / 'engine/content/lessons')
    os.symlink(ROOT / 'public', tmp_path / 'public')
    return tmp_path


def test_clean_on_this_checkout():
    r = facts(ROOT)
    assert r.returncode == 0, r.stdout


def test_planted_number_fails_naming_the_line(tmp_path):
    root = scratch(tmp_path)
    t = (root / 'README.md').read_text(); assert '(108 lessons)' in t
    (root / 'README.md').write_text(t.replace('(108 lessons)', '(109 lessons)'))
    r = facts(root)
    assert r.returncode == 1 and 'README.md:' in r.stdout and 'says 109 for lessons' in r.stdout, r.stdout


def test_missing_sentence_fails_naming_the_pattern(tmp_path):
    root = scratch(tmp_path)
    t = (root / 'index.html').read_text(); assert '43 sounds, 7 levels, 108 lessons' in t
    (root / 'index.html').write_text(t.replace('43 sounds, 7 levels, 108 lessons', 'many sounds'))
    r = facts(root)
    assert r.returncode == 1 and 'index.html: pattern not found' in r.stdout, r.stdout
