#!/usr/bin/env python3
"""Gate for the not-yet-listed lessons (engine/content/pending/, built by tools/build_pending.py). Offline: needs no CMUdict (it is checked too when
nltk's copy is installed). Fails (exit 1) on:
  * isolation: a pending lesson id that exists live, a `placement.after` that does not exist, a pending file inside a folder the app globs
  * sound check: for every pending word, the pids (sounds) it lists spell the CMUdict pronunciation stored with it (`arpa`), and every letters->sound pair it
    uses was taught by then: gpc.json full.sequence (live course) or a pair a pending lesson declares, for that lesson or an earlier one
  * coverage: every word a learner is asked to read or spell (blend, spell, check, tricky list, sentences, story) has an entry, and is either decodable at that
    lesson (a regular entry first valid at or before it) or a tricky word taught by then
  * option sets: 4 spoken options, real with real and made-up with made-up, each cell differs from the target exactly where it says
  * the audio list: every listed clip is absent from audio_index.json, and every new word/foil/sentence/story clip the content needs is listed
(Made-up words that are real words and the letters-taught check live in tools/check_decodable.py, which reads the pending bundle too.)"""
import json, pathlib, re, sys, collections
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pending_align as A
ROOT, C = A.ROOT, A.C
P = C / 'pending'
bad = []
def fail(m): bad.append(m)

BUNDLE = pathlib.Path(sys.argv[sys.argv.index('--bundle') + 1]) if '--bundle' in sys.argv else P / 'pending.json'   # --bundle: check another copy (the tests plant faults)
try: bundle = json.load(open(BUNDLE))
except FileNotFoundError: print('no engine/content/pending/pending.json: nothing to check'); sys.exit(0)
opts = json.load(open(P / 'options_pending.json'))
audio_need = json.load(open(ROOT / 'plan/falou-gauntlet/audio-needed-new-content.json'))
audio = json.load(open(C / 'audio_index.json'))
live_ids = set()
for f in (C / 'lessons').glob('L*.json'): live_ids.add(json.load(open(f))['id'])
live_lex = json.load(open(C / 'lexicon.json'))
for f in (C / 'levels').glob('L*.json'):
    d = json.load(open(f)); live_ids.update(l['id'] for l in d['lessons']); live_lex.update({k: v for k, v in d['lexicon'].items() if k not in live_lex or v['kind'] == 'heart'})
live_heart_first = {k: min(v['lessons'], key=A.lkey) for k, v in live_lex.items() if v['kind'] == 'heart'}
lex = bundle['lexicon']
ids = [l['id'] for l in bundle['lessons']]

# --- isolation
for i in ids:
    if i in live_ids: fail(f'pending lesson {i} has the id of a live lesson')
for pl in bundle['placement']:
    if pl['after'] not in live_ids and pl['after'] not in ids: fail(f"{pl['id']}: placed after {pl['after']}, which does not exist")
    elif not A.lkey(pl['after']) < A.lkey(pl['id']): fail(f"{pl['id']} does not sort after {pl['after']}")
for f in ['levels', 'lessons', 'sessions']:
    if list((C / f).glob('*pending*')): fail(f'a pending file is inside engine/content/{f}/, which the app reads')

# --- sound check
INV1 = {v: list(k) for k, v in A.L1_PID.items()}
def phones(pids):
    out = []
    for x in pids:
        if x == '_': continue
        if x == A.SCHWA: out.append('AH'); continue
        if x in INV1: out += INV1[x]; continue
        for t in x.split('-'): out += INV1.get(t, [t.upper()])
    return out
def pids_of_row(ph):
    return A.pid_of(tuple(ph.split()))
rows = collections.defaultdict(list)   # (base grapheme, pid) -> lesson keys it was taught at
seq = json.load(open(C / 'gpc.json'))['full']['sequence']
for e in seq:
    g = e['g']
    if g == 'ə':
        for v in 'aeiouy': rows[(v, A.SCHWA)].append(A.lkey(e['lesson']))
        continue
    base = g[0] if '_' in g else g.rstrip('.')
    for m in e['main']: rows[(base, pids_of_row(m))].append(A.lkey(e['lesson']))
for pr in bundle['pairs']:
    base = pr['g'][0] if '_' in pr['g'] else pr['g']
    rows[(base, pr['pid'])].append(A.lkey(pr['lesson']))
    rows[(base, pids_of_row(pr['phones']))].append(A.lkey(pr['lesson']))
try:
    from nltk.corpus import cmudict
    CMU = cmudict.dict()
except Exception:
    CMU = None
n_checked = 0
ENGLISH = {l.strip().lower() for l in (ROOT / 'tools/data/english-words.txt').read_text().splitlines() if l.strip() and not l.startswith('#')}
for w, e in lex.items():
    if e['kind'] == 'heart':
        if e.get('manual') and e.get('arpa'):
            ph = [x.rstrip('012') for x in e['arpa'].split()]
            if phones(e['p']) != ph: fail(f'tricky word {w}: pids {e["p"]} do not spell {e["arpa"]}')
        continue
    n_checked += 1
    arpa = [x.rstrip('012') for x in e['arpa'].split()]
    spelled = phones(e['p'])
    if 'ih-r' in e['p']:   # CMUdict writes the /ear/ of hear and near two ways (IY R, IH R): both are pid ih-r
        arpa = [x for x in ' '.join(arpa).replace('IY R', 'IH R').split()]
    if spelled != arpa: fail(f'{w}: pids {e["p"]} spell {" ".join(spelled)}, not {e["arpa"]}')
    if ''.join(e['g']).replace('_', '') != w: fail(f'{w}: graphemes {e["g"]} do not spell the word')
    lk = A.lkey(e['lessons'][0])
    for i, (g, pid) in enumerate(zip(e['g'], e['p'])):
        if g == 'e' and pid == '_' and e.get('split'): continue
        if pid == '_': fail(f'{w}: silent {g} without a split digraph'); continue
        if not any(k <= lk for k in rows.get((g, pid), [])): fail(f'{w}: {g} -> {pid} was not taught by {e["lessons"][0]}')
    if CMU is not None and e['kind'] == 'real' and e['arpa'].split() not in [list(x) for x in CMU.get(w, [])]: fail(f'{w}: arpa {e["arpa"]} is not a CMUdict pronunciation')

# --- in context: every regular word is re-aligned offline, at the lesson where it is first used, with only the pairs taught by then and the open-syllable rule
# (a vowel saying its name needs an open syllable or a taught chunk: cold before L3.16, both, wind as the verb all fail), and a word with two readings that both
# decode there must be named in that lesson's `readings`.
default_pid = lambda ph: '-'.join(x.lower() for x in ph.split())
TBL = A.Table([(pr['g'], pr['phones'], pr['lesson'], f"{pr['g']}/{pr['phones']}", pr['pid'] if pr['pid'] != default_pid(pr['phones']) else None) for pr in bundle['pairs']])
lesson_readings = {l['id']: l.get('readings') or {} for l in bundle['lessons']}
norm = lambda ph: ' '.join(x.rstrip('012') for x in (ph.split() if isinstance(ph, str) else ph))
for w, e in lex.items():
    if e['kind'] == 'heart': continue
    lid = e['lessons'][0]; by = TBL.at(lid); lk = A.lkey(lid)
    prons = [x.split() for x in (e.get('prons') or ([' '.join(q) for q in CMU[w]] if CMU is not None and w in CMU else [e['arpa']]))]
    stored = e['arpa'].split()
    cands = [(al, pr) for pr in prons for al in [A.align(w, pr, by, True, lk)] if al]
    mine = [c for c in cands if c[1] == stored]
    if not mine: fail(f'{w}: not decodable in context at {lid} (only pairs taught by then, vowels saying their name only in open syllables or taught chunks)'); continue
    ent = A.entry_from(w, mine[0][0], stored, lid)
    if ent['g'] != e['g'] or ent['p'] != e['p']: fail(f'{w}: stored reading {"|".join(e["g"])} differs from the in-context reading {"|".join(ent["g"])}')
    d = A.distinct_readings(cands)
    if len(d) > 1:
        want = lesson_readings.get(lid, {}).get(w)
        if not want or norm(want) != norm(stored): fail(f'{w}: two readings both decode at {lid} ({" / ".join(" ".join(c[1]) for c in d)}); the lesson must say which one it means (`readings`)')

# --- coverage
tok = lambda t: [x.lower() for x in re.findall(r'[A-Za-z]+', t)]
def ok_at(w, lid):
    e = lex.get(w)
    if not e: return False
    lk = A.lkey(lid)
    if e['kind'] == 'heart':
        first = e['lessons'][0]
        return A.lkey(first) <= lk or (w in live_heart_first and A.lkey(live_heart_first[w]) <= lk)
    if A.lkey(e['lessons'][0]) <= lk: return True
    return bool(e.get('heartBefore')) and A.lkey(e['heartBefore']) <= lk   # a live tricky word, regular only from a later pending lesson
n_words = 0
for L in bundle['lessons']:
    lid = L['id']
    words = L['blendList']['real'] + L['blendList']['pseudo'] + L['check']['real'] + L['check']['pseudo'] + L['check']['dictation'] + [h['word'] for h in L['heart']]
    for s in L['sittings']: words += s['blend']['real'] + s['blend']['pseudo'] + s['spell']['words']
    for t in L['sentences'] + [L['read']['A']['text'], L['read']['B']['text']]: words += tok(t)
    for w in dict.fromkeys(words):
        n_words += 1
        if not ok_at(w, lid): fail(f'{lid}: "{w}" is neither decodable by this lesson nor a tricky word taught by then')
    if L['read']['A']['text'] != L['read']['B']['text']: fail(f'{lid}: the story differs between tracks (the clip list assumes the same text)')
    for u in L['units']:
        e = lex.get(u['example'])
        if not e: fail(f'{lid}: unit {u["g"]} example {u["example"]} has no entry')

# --- option sets
for w, o in opts.items():
    t = o['target']
    if t['w'] != w or w not in lex: fail(f'options {w}: target mismatch'); continue
    if len(o['foils']) != 3 or sorted(f['cell'] for f in o['foils']) != sorted(['onset', o['axes'][1], 'onset+' + o['axes'][1]]): fail(f'options {w}: needs 3 foils in 3 cells'); continue
    pos = o['pos']
    for f in o['foils']:
        if len(f['p']) != len(t['p']): fail(f'options {w}/{f["w"]}: foil is a different length'); continue
        diff = [i for i in range(len(t['p'])) if f['p'][i] != t['p'][i]]
        want = {'onset': [pos['onset']], o['axes'][1]: [pos[o['axes'][1]]], 'onset+' + o['axes'][1]: sorted([pos['onset'], pos[o['axes'][1]]])}[f['cell']]
        if o['axes'][1] == 'vowel' and f['cell'] != 'onset': want_ok = 0 not in diff and diff
        else: want_ok = diff == want
        if f['cell'] == 'onset+vowel': want_ok = 0 in diff and len(diff) >= 2
        if not want_ok: fail(f'options {w}/{f["w"]}: cell {f["cell"]} but the sounds differ at {diff}')
        known = (live_lex.get(f['w']) or lex.get(f['w']) or {}).get('kind')
        is_real = known in ('real', 'heart') or (known is None and (f['w'] in CMU if CMU is not None else f['w'] in ENGLISH))
        if (o['kind'] == 'real') != bool(is_real): fail(f'options {w}/{f["w"]}: real and made-up words are mixed')

# --- audio list
have = set(audio['clips'])
keys = [c['key'] for c in audio_need['clips']]
if len(keys) != len(set(keys)): fail('audio list: duplicate keys')
for c in audio_need['clips']:
    if c['key'] in have: fail(f'audio list: {c["key"]} already exists')
    if not c.get('text') or (c.get('ipa') is None and c['kind'] not in ('rule', 'teacher-intro')) or not c.get('lessons'): fail(f'audio list: {c["key"]} lacks text, ipa or lessons')
    for l in c['lessons']:
        if l not in ids: fail(f'audio list: {c["key"]} names unknown lesson {l}')
if sorted(keys) != bundle['audioKeys']: fail('audio list and bundle.audioKeys differ (run tools/build_pending.py)')
listed = set(keys)
for L in bundle['lessons']:
    for w in L['blendList']['real'] + L['blendList']['pseudo'] + L['check']['real'] + L['check']['pseudo'] + L['check']['dictation'] + [h['word'] for h in L['heart']]:
        if f'w:{w}' not in have and f'w:{w}' not in listed: fail(f'{L["id"]}: no clip w:{w} and it is not on the audio list')
    for k in ('rule', 'intro'):
        if f'{k}:{L["id"]}' not in listed: fail(f'{L["id"]}: {k} clip missing from the audio list')
for o in opts.values():
    for x in [o['target']] + o['foils']:
        if f"ipa:{x['ipa']}" not in have and f"ipa:{x['ipa']}" not in listed: fail(f'option clip ipa:{x["ipa"]} ({x["w"]}) is not on the audio list')
for pid in ('zh', 'ax', 'ih-r', 'uh-r'):
    for kind in ('pure', 'anchor'):
        if f'ph:{pid}:{kind}' not in listed and f'ph:{pid}:{kind}' not in have: fail(f'the new sound {pid} lacks {kind} on the audio list')

print(f'pending: {len(bundle["lessons"])} lessons, {len(lex)} words ({n_checked} regular words sound-checked, {n_words} word uses read), {len(opts)} option sets, '
      f'{len(keys)} clips listed; {len(bad)} problems' + ('' if CMU is not None else ' (CMUdict membership not re-checked: nltk absent)'))
for b in bad[:40]: print('PROBLEM', b)
sys.exit(1 if bad else 0)
