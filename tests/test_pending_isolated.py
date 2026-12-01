"""The not-yet-listed lessons (engine/content/pending/) must not be reachable: no audio exists for them yet and the owner approves it by ear first.
Proof, in three parts: the files the app reads hold no pending lesson; a real production build holds none of their words, ids or clip keys; and the
gates that police them (tools/check_pending.py, tools/check_decodable.py) pass. src/pending-isolation.test.js proves the same on the data the app loads."""
import json, pathlib, subprocess, sys
from conftest import ROOT

C = ROOT / 'engine/content'
PENDING = json.load(open(C / 'pending/pending.json'))


def live_words():
    """every word that appears anywhere in the live course data (lexicon, lessons, options and their foils, sessions)."""
    import re
    out = set()
    for f in list(C.glob('*.json')) + list((C / 'levels').glob('*.json')) + list((C / 'lessons').glob('*.json')) + list((C / 'sessions').glob('*.json')):
        out |= set(re.findall(r'[a-z]+', f.read_text()))
    return out


def test_live_files_hold_no_pending_lesson():
    ids = {l['id'] for l in PENDING['lessons']}
    live = {json.load(open(f))['id'] for f in (C / 'lessons').glob('L*.json')}
    for f in (C / 'levels').glob('L*.json'): live |= {l['id'] for l in json.load(open(f))['lessons']}
    assert len(live) == 62 + 46 and not (ids & live)   # the 62 Level 1-4 lessons + the 46 Level 5-7 sessions
    for f in (C / 'levels').glob('L*.json'): assert 'pending-audio' not in f.read_text()


def test_app_globs_do_not_match_pending():
    src = (ROOT / 'engine/app/src/levels.js').read_text()
    assert "import.meta.glob('../../content/levels/L*.json'" in src and "import.meta.glob('../../content/options_L*.json'" in src
    for f in (C / 'pending').iterdir():
        assert not f.match('*/levels/L*.json') and not f.name.startswith('options_L')
    assert not (C / 'levels/pending').exists()


def test_production_build_holds_nothing_from_pending(builds):
    import re
    live = live_words()
    # made-up words only the pending lessons have (a real word such as "button" is also ordinary code); matched as whole words
    only = sorted(w for w, e in PENDING['lexicon'].items() if e['kind'] == 'pseudo' and w not in live and len(w) >= 5)
    assert len(only) > 40
    words = re.compile(r'(?<![A-Za-z])(' + '|'.join(only) + r')(?![A-Za-z])')
    markers = ['pending-audio', 'pending_spec', 'L4.04.1', 'L4.12.1', 'L3.15.2', 'intro:L4', 'ph:zh:pure', 'options_pending']
    files = [f for f in list((builds['a'] / 'assets').glob('*')) + list(builds['a'].glob('*.json')) + list(builds['a'].glob('*.html')) if f.suffix in ('.js', '.json', '.html', '.css')]
    assert files
    for f in files:
        text = f.read_text(errors='ignore')
        for m in markers: assert m not in text, f'{m!r} found in the build: {f.name}'
        hit = words.search(text)
        assert not hit, f'pending made-up word {hit.group(1)!r} found in the build: {f.name}'


def test_pending_gates_pass():
    for tool in ('tools/check_pending.py', 'tools/check_decodable.py'):
        r = subprocess.run([sys.executable, str(ROOT / tool)], capture_output=True, text=True)
        assert r.returncode == 0, r.stdout


def test_a_wrong_sound_or_an_untaught_pair_fails_the_gate(tmp_path):
    """the gate bites: plant faults in a copy of the bundle and check_pending names each."""
    def run(mutate):
        bad = json.loads(json.dumps(PENDING)); mutate(bad)
        f = tmp_path / 'pending.json'; f.write_text(json.dumps(bad))
        return subprocess.run([sys.executable, str(ROOT / 'tools/check_pending.py'), '--bundle', str(f)], capture_output=True, text=True)
    r = run(lambda b: b['lexicon']['near'].update(p=['n', 'er']))                       # near spelled as /ner/: not what CMUdict says
    assert r.returncode == 1 and 'near' in r.stdout
    r = run(lambda b: b['lexicon']['touch'].update(p=['t', 'uw', 'ch'], arpa='T UW1 CH'))   # ou as /oo/ in touch is a pair that exists, but the sounds do not spell touch
    assert r.returncode == 1 and 'touch' in r.stdout
    r = run(lambda b: b['lexicon']['soup'].update(lessons=['L3.15.1']))                   # soup claimed at a lesson before ou /oo/ is taught
    assert r.returncode == 1 and 'soup' in r.stdout
    r = run(lambda b: b['lessons'][0].update(id='L1.01'))                                  # a pending lesson that takes a live id
    assert r.returncode == 1 and 'live lesson' in r.stdout


def test_the_gate_reads_words_in_context(tmp_path):
    """cold before -old is taught, both, wind as the verb, and a two-reading word the lesson does not name must all fail."""
    def run(mutate):
        bad = json.loads(json.dumps(PENDING)); mutate(bad)
        f = tmp_path / 'p.json'; f.write_text(json.dumps(bad))
        return subprocess.run([sys.executable, str(ROOT / 'tools/check_pending.py'), '--bundle', str(f)], capture_output=True, text=True)
    cold = {'w': 'cold', 'g': ['c', 'o', 'l', 'd'], 'p': ['k', 'ow', 'l', 'd'], 'ipa': 'koʊld', 'kind': 'real', 'lessons': ['L3.15.2'], 'arpa': 'K OW1 L D'}
    r = run(lambda b: b['lexicon'].update(cold=cold))
    assert r.returncode == 1 and 'cold: not decodable in context' in r.stdout
    both = dict(cold, w='both', g=['b', 'o', 'th'], p=['b', 'ow', 'th'], arpa='B OW1 TH', lessons=['L4.10.3'])
    r = run(lambda b: b['lexicon'].update(both=both))
    assert r.returncode == 1 and 'both: not decodable in context' in r.stdout
    wind = dict(cold, w='wind', g=['w', 'i', 'n', 'd'], p=['w', 'ay', 'n', 'd'], arpa='W AY1 N D')
    r = run(lambda b: b['lexicon'].update(wind=wind))
    assert r.returncode == 1 and 'wind' in r.stdout
    r = run(lambda b: b['lessons'][-1].update(readings={}))   # polish has two readings that decode; without `readings` the lesson does not say which
    assert r.returncode == 1 and 'two readings' in r.stdout
