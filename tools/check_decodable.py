#!/usr/bin/env python3
"""Decodability gate (Levels 1-4): every word a learner is asked to blend or spell in a sitting is made only of graphemes already taught
by that sitting (taught = every earlier lesson + this lesson's sittings up to and including this one). Heart (tricky) words are exempt: they
are taught whole. Reads engine/content (the course data bundled in the app). Exit 1 on a miss; --warn prints without failing."""
import json, glob, pathlib, sys
C = pathlib.Path(__file__).resolve().parent.parent / 'engine/content'
lex = json.load(open(C / 'lexicon.json'))
lessons = [json.load(open(f)) for f in sorted(glob.glob(str(C / 'lessons/L1.*.json')))]
for f in sorted(glob.glob(str(C / 'levels/L*.json'))):
    b = json.load(open(f))
    for k, v in b['lexicon'].items():
        if k not in lex or (v['kind'] == 'heart' and lex[k]['kind'] != 'heart'): lex[k] = v
    lessons += b['lessons']
lessons.sort(key=lambda l: [int(x) for x in l['id'][1:].split('.')])
bad, taught, checked = [], set(), 0
OWN = {'L1.10': ['ff', 'll', 'ss', 'zz']}   # the FLOSS lesson teaches its doubled letters itself, so they count although z is only met as a letter in L1.12
def ok_cluster(x, seen):
    """A double ('ll', 'ff', 'zz') or a two-consonant cluster ('nt') is just its letters, taught earlier; digraphs and longer ('wr', 'ough', 'ion') are not."""
    return len(x) == 2 and all(c in seen for c in x) and (x[0] == x[1] or not any(c in 'aeiou' for c in x) and x not in ('wr', 'kn', 'gn', 'ph', 'wh', 'sh', 'ch', 'th', 'ck', 'ng', 'qu'))
def graphemes(w):
    e = lex.get(w) or lex.get(w.lower())
    return (e['g'], e['kind']) if e else (None, None)
for l in lessons:
    seen = set(taught)
    sit = l.get('sittings') or []
    for i, s in enumerate(sit):
        seen |= set(s.get('new') or [])
        words = list((s.get('blend') or {}).get('real', [])) + list((s.get('blend') or {}).get('pseudo', [])) + list((s.get('spell') or {}).get('words', []))
        if not s.get('blend') and i == len(sit) - 1:
            words += list((l.get('blendList') or {}).get('real', [])) + list((l.get('blendList') or {}).get('pseudo', []))
        for w in words:
            g, kind = graphemes(w); checked += 1
            if g is None or kind in ('heart', 'syllable'): continue
            miss = [x for x in g if x not in seen and not ok_cluster(x, seen)]
            if miss: bad.append(f"{l['id']}:{s['id']} word '{w}' uses untaught {miss}")
    if not sit:   # lessons without sittings (L1.01, L1.10, L1.13, L1.14): check their word lists against what earlier lessons taught plus what this lesson itself teaches
        c = l.get('check') or {}
        words = list((l.get('blendList') or {}).get('real', [])) + list((l.get('blendList') or {}).get('pseudo', [])) + list(c.get('real', [])) + list(c.get('pseudo', [])) + list(c.get('dictation', []))
        for comp in c.get('components', []): words += comp.get('items', []) if comp.get('kind') in ('real', 'pseudo') else []
        seen = set(taught) | set(OWN.get(l['id'], []))
        for w in dict.fromkeys(words):
            g, kind = graphemes(w); checked += 1
            if g is None or kind in ('heart', 'syllable'): continue
            miss = [x for x in g if x not in seen and not ok_cluster(x, seen)]
            if miss: bad.append(f"{l['id']}:lists word '{w}' uses untaught {miss}")
    for s in sit: taught |= set(s.get('new') or [])
    taught |= set(l.get('newToday') if isinstance(l.get('newToday'), list) else [])
KNOWN = pathlib.Path(__file__).resolve().parent.parent / 'plan/decodable-known.txt'   # misses inherited from the engine's content, reviewed once; new ones fail
known = set(KNOWN.read_text().split('\n')) if KNOWN.exists() else set()
if '--baseline' in sys.argv: KNOWN.write_text('\n'.join(sorted(bad)) + '\n'); print('baseline written', len(bad)); sys.exit(0)
new = [b for b in bad if b not in known]
for b in new[:60]: print('NEW MISS', b)
print(f'{checked} words checked in {len(lessons)} lessons; {len(bad)} untaught-grapheme uses, {len(known & set(bad))} known (plan/decodable-known.txt), {len(new)} new')


# --- made-up words must not be real words ---------------------------------------------------------------------------------------------
# Every word the course presents as made up (blend/check pseudo lists, mastery "Alien words", lexicon kind 'pseudo', option sets of kind
# 'pseudo') is looked up in tools/data/english-words.txt (CMUdict + a standard dictionary list, words up to 10 letters). A hit fails unless the word
# is in plan/madeup-allow.txt (one word per line, '#' starts a comment): names, abbreviations and rare words a child will not take for English,
# plus items waiting for a replacement clip (see the PENDING block there).
ROOT = pathlib.Path(__file__).resolve().parent.parent
def _words(path): return {l.split('#')[0].strip().lower() for l in path.read_text().splitlines() if l.split('#')[0].strip()}
REAL = _words(ROOT / 'tools/data/english-words.txt'); ALLOW = _words(ROOT / 'plan/madeup-allow.txt')
made_up = set()
def _collect(l):
    for s in l.get('sittings') or []: made_up.update((s.get('blend') or {}).get('pseudo', []))
    made_up.update((l.get('blendList') or {}).get('pseudo', []))
    c = l.get('check') or {}
    made_up.update(c.get('pseudo', []))
    for comp in c.get('components', []):
        if comp.get('kind') == 'pseudo': made_up.update(comp['items'])
for l in lessons: _collect(l)
made_up.update(k for k, v in lex.items() if v['kind'] == 'pseudo')
for f in sorted(C.glob('options*.json')):
    made_up.update(k for k, v in json.load(open(f)).items() if isinstance(v, dict) and v.get('kind') == 'pseudo')
real_hits = sorted(w for w in made_up if w.lower() in REAL and w.lower() not in ALLOW)
stale = sorted(w for w in ALLOW if w not in made_up)
for w in real_hits: print(f"REAL WORD USED AS MADE-UP '{w}' (replace it, or add it to plan/madeup-allow.txt with a reason)")
for w in stale: print(f"note: '{w}' is in plan/madeup-allow.txt but is no longer a made-up word in the course; remove it")
print(f'{len(made_up)} made-up words checked against {len(REAL)} English words; {len(real_hits)} real words used as made-up ({len(ALLOW)} allow-listed)')
if real_hits and '--warn' not in sys.argv: sys.exit(1)

# --- high-frequency words are heart words, never decoded --------------------------------------------------------------------------------
# plan/hf-words.txt lists them (one per line, '#' lines are not active). An active word must not be a blend, spell, check or example word in
# any lesson, nor the example word of a sound (audio_index soundsV2, src/ui/sounds.json). Heart lists, heart components, stories, sentences,
# listen passages and the spoken-only foil options are exempt. Delete a line's word from the active set (put a '#' in front) to let it back in.
HF = _words(ROOT / 'plan/hf-words.txt') if (ROOT / 'plan/hf-words.txt').exists() else set()
hf_hits = []
def _hf(where, ws):
    for w in ws:
        if isinstance(w, str) and w.lower() in HF: hf_hits.append(f'{where}: {w}')
for l in lessons:
    i = l['id']
    for k in ('real', 'pseudo'): _hf(f'{i} blendList.{k}', (l.get('blendList') or {}).get(k, []))
    _hf(f'{i} spell.words', (l.get('spell') or {}).get('words', []))
    c = l.get('check') or {}
    for k in ('real', 'pseudo', 'dictation'): _hf(f'{i} check.{k}', c.get(k, []))
    for comp in c.get('components', []):
        if comp.get('kind') != 'heart': _hf(f"{i} check.{comp['id']}", comp.get('items', []))
    for s in l.get('sittings') or []:
        for k in ('real', 'pseudo'): _hf(f"{i}:{s['id']} blend.{k}", (s.get('blend') or {}).get(k, []))
        _hf(f"{i}:{s['id']} spell", (s.get('spell') or {}).get('words', []))
    _hf(f'{i} units.example', [u.get('example') for u in l.get('units') or []])
    _hf(f'{i} rule.examples', (l.get('rule') or {}).get('examples') or [])
_hf('audio_index soundsV2 example word', [v.get(k) for v in json.load(open(C / 'audio_index.json'))['soundsV2'].values() for k in ('word', 'stretchWord')])
_hf('src/ui/sounds.json example word', [r[2] for r in json.load(open(ROOT / 'src/ui/sounds.json'))])
for h in hf_hits: print('HIGH-FREQUENCY WORD USED FOR DECODING', h, '(plan/hf-words.txt)')
print(f'{len(HF)} high-frequency words active; {len(hf_hits)} used for decoding')
if hf_hits and '--warn' not in sys.argv: sys.exit(1)
sys.exit(1 if new and '--warn' not in sys.argv else 0)
