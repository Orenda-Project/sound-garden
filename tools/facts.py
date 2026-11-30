#!/usr/bin/env python3
"""Facts check: the numbers the README, the landing page and index.html print must equal what the repo holds.

  python3 tools/facts.py [--check] [--root DIR]

Facts are computed from files: sounds = length of src/ui/sounds.json; lessons = files in engine/content/lessons/; levels = distinct `level`
values in them; clips = distinct clip `id` values in engine/content/audio_index.json; audio MB = sum of bytes of public/audio/*.ogg / 1,048,576, rounded.
Each pattern below must match at least once, and every group it captures must equal its fact. A pattern that matches nothing fails and names the
file and the pattern. Not matched on purpose: README "about 105 MB" (size of dist/) and landing.js "14 lessons" (Level 1 only).
"""
import json, pathlib, re, sys

args = sys.argv[1:]
ROOT = pathlib.Path(args[args.index('--root') + 1] if '--root' in args else pathlib.Path(__file__).resolve().parent.parent)


def facts():
    clips = json.load(open(ROOT / 'engine/content/audio_index.json'))['clips']
    lessons = sorted((ROOT / 'engine/content/lessons').glob('*.json'))
    return {
        'sounds': len(json.load(open(ROOT / 'src/ui/sounds.json'))),
        'lessons': len(lessons),
        'levels': len({json.load(open(f))['level'] for f in lessons}),
        'clips': len({c['id'] for c in clips.values()}),
        'audio_mb': round(sum(f.stat().st_size for f in (ROOT / 'public/audio').glob('*.ogg')) / 1048576),
    }


# file -> [(regex, [fact name per capture group])]
PATTERNS = {
    'README.md': [
        (r'(\d+) letter sounds', ['sounds']),
        (r'Levels 1-(\d+) \((\d+) lessons\)', ['levels', 'lessons']),
        (r'([\d,]+) voiced clips \(about (\d+) MB', ['clips', 'audio_mb']),
        (r'the ([\d,]+) voice clips \((\d+) MB\)', ['clips', 'audio_mb']),
    ],
    'index.html': [(r'(\d+) sounds, (\d+) levels, (\d+) lessons', ['sounds', 'levels', 'lessons'])],
    'src/ui/landing.js': [
        (r'levels, (\d+) lessons', ['lessons']),
        (r'The (\d+) sounds', ['sounds']),
        (r'English has (\d+) sounds', ['sounds']),
    ],
}


def check():
    f = facts(); bad = []
    for rel, pats in PATTERNS.items():
        text = (ROOT / rel).read_text()
        for pat, names in pats:
            ms = list(re.finditer(pat, text))
            if not ms:
                bad.append(f'{rel}: pattern not found: {pat}'); continue
            for m in ms:
                line = text.count('\n', 0, m.start()) + 1
                for g, n in zip(m.groups(), names):
                    if int(g.replace(',', '')) != f[n]:
                        bad.append(f'{rel}:{line}: says {g} for {n}, the repo has {f[n]:,}')
    return f, bad


if __name__ == '__main__':
    f, bad = check()
    print('facts:', ', '.join(f'{k}={v:,}' for k, v in f.items()))
    if '--check' in args:
        print('FACTS OK' if not bad else 'FACTS FAIL\n' + '\n'.join(bad))
        sys.exit(1 if bad else 0)
