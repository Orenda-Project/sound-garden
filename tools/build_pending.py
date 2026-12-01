#!/usr/bin/env python3
"""Builds the not-yet-listed lessons. SOURCE: tools/data/pending_spec.py (hand-written). GENERATED (never edit by hand):
  engine/content/pending/pending.json          the lessons, in the shape of a levels/L*.json bundle, plus their lexicon, tap-gate options and clip list
  engine/content/pending/options_pending.json  tap-gate option sets (same shape as options_L4.json)
  plan/falou-gauntlet/audio-needed-new-content.json  every clip the new content needs that is not in engine/content/audio_index.json
engine/app/src/levels.js only globs engine/content/levels/L*.json, so nothing in pending/ is bundled or reachable (tests/test_pending_isolated.py
and src/pending-isolation.test.js prove it). Needs CMUdict (nltk, or SG_CMUDICT=/path/cmudict.dict) to run; the gates need nothing extra.

  python3 tools/build_pending.py            # rebuild, exit 1 listing every word that cannot be aligned strictly
"""
import json, re, sys, pathlib, collections, itertools, importlib.util
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pending_align as A
spec_mod = importlib.util.spec_from_file_location('pending_spec', HERE / 'data/pending_spec.py')
S = importlib.util.module_from_spec(spec_mod); spec_mod.loader.exec_module(S)
ROOT, C = A.ROOT, A.C
OUT = C / 'pending'
AUDIO_OUT = ROOT / 'plan/falou-gauntlet/audio-needed-new-content.json'
WORD = re.compile(r"[A-Za-z]+")
cmu = A.load_cmu()
errors = []

# ---------------------------------------------------------------- live data (read only)
live = {}
for f in ['lexicon.json'] + sorted(p.name for p in (C / 'levels').glob('L*.json')):
    d = json.load(open(C / f if f == 'lexicon.json' else C / 'levels' / f)); d = d.get('lexicon', d)
    for k, v in d.items():
        if k not in live or (v['kind'] == 'heart' and live[k]['kind'] != 'heart'): live[k] = v
live_heart = {k: v for k, v in live.items() if v['kind'] == 'heart'}
audio = json.load(open(C / 'audio_index.json'))
HAVE = set(audio['clips'])
REAL = {l.split('#')[0].strip().lower() for l in (ROOT / 'tools/data/english-words.txt').read_text().splitlines() if l.split('#')[0].strip()}
by_pron = collections.defaultdict(set)
for w, ps in cmu.items():
    for p in ps: by_pron[tuple(x.rstrip('012') for x in p)].add(w)
BLOCK = []
for line in (ROOT / 'tools/data/blocklist.txt').read_text().splitlines():
    line = line.strip()
    if not line or line.startswith('#'): continue
    BLOCK.append(line)


EXACT_BLOCK = {x.lstrip('~').partition('=')[0] for x in BLOCK}


def rude(w, phones=None):
    """True if the spelling (or, for sound entries, the sound) is on tools/data/blocklist.txt."""
    for b in BLOCK:
        sp_only = b.startswith('~'); b = b.lstrip('~'); word, _, arpa = b.partition('=')
        hit = (w == word) if len(word) <= 3 else (word in w)
        if hit: return True
        if not sp_only and phones is not None:
            targets = [tuple(arpa.split())] if arpa else [tuple(x.rstrip('012') for x in p) for p in cmu.get(word, [])]
            if tuple(phones) in targets: return True
    return False


# ---------------------------------------------------------------- tables
lessons = sorted(S.LESSONS, key=lambda l: A.lkey(l['id']))
extra = [(pr[0], pr[1], l['id'], f'{pr[0]}/{pr[1]}', pr[2] if len(pr) > 2 else None) for l in lessons for pr in l['pairs']]
TABLE = A.Table(extra)
lex = {}


def add_entry(word, lid, kind='real', manual=None):
    """lexicon entry for `word`, first met in lesson `lid`; strict alignment at that point or an error."""
    w = word.lower()
    if w in lex:
        return lex[w]
    by = TABLE.at(lid)
    if manual:
        g, p, idx = manual
        stressed = cmu[w][0] if w in cmu else None
        e = {'w': w, 'g': g, 'p': p, 'ipa': '', 'kind': 'heart', 'heartIdx': list(idx), 'lessons': [lid], 'manual': True}
        # find the CMUdict pronunciation the pids spell
        pron = next((q for q in cmu.get(w, []) if pids_phones(p) == [x.rstrip('012') for x in q]), None)
        if pron is None: errors.append(f'{lid}: heart word {w}: pids {p} do not spell any CMUdict pronunciation {cmu.get(w)}'); return e
        e['arpa'] = ' '.join(pron); e['ipa'] = A.ipa_of(pron, weak_as_schwa=('ax' in p))
        lex[w] = e; return e
    if kind == 'heart':
        if w in live_heart:
            e = dict(live_heart[w]); e['lessons'] = [lid]
            if w in cmu: e['arpa'] = ' '.join(next((q for q in cmu[w] if A.ipa_of(q) == e['ipa'].replace('ˈ', 'ˈ')), cmu[w][0]))
            lex[w] = e; return e
        errors.append(f'{lid}: heart word {w} is not a live tricky word and has no manual alignment'); return None
    al, pron = A.best_alignment(w, cmu, by, True)
    if al is None:
        errors.append(f'{lid}: "{w}" cannot be aligned with only the sounds taught by then (CMUdict: {cmu.get(w)})'); return None
    e = A.entry_from(w, al, pron, lid)
    if w in EXACT_BLOCK: errors.append(f'{lid}: "{w}" is on the blocklist')
    lex[w] = e; return e


INV1 = {v: list(k) for k, v in A.L1_PID.items()}
def pids_phones(p):
    """the arpabet phones a list of pids spells (inverse of pid_of)."""
    out = []
    for x in p:
        if x == '_': continue
        if x == A.SCHWA: out.append('AH'); continue
        if x in INV1: out += INV1[x]; continue
        for t in x.split('-'): out += INV1.get(t, [t.upper()])
    return out


def compose(word, lid, override=None, prefer=None):
    """entry for a made-up word: fewest spellings, the FIRST sound of each spelling (the 'try this first' sound), stress on the first vowel."""
    w = word.lower()
    by = TABLE.at(lid)
    n = len(w)
    best = {}
    def go(i, need_e):
        key = (i, need_e)
        if key in best: return best[key]
        if i == n: res = (0, []) if not need_e else None
        else:
            res = None
            for L in range(min(max(len(g) for g in by), n - i), 0, -1):
                g = w[i:i + L]
                rows = by.get(g, [])
                pref = [x for x in rows if prefer and g in prefer and ' '.join(x[0]) == prefer[g]]
                for ph, tag, split in (pref or rows[:1] + [x for x in rows[1:] if x[2]][:1]):
                    if split and not (w.endswith('e') and i < n - 2): continue
                    if split and need_e: continue
                    sub = go(i + L, need_e or split)
                    if sub is None: continue
                    c = sub[0] + 1
                    if res is None or c < res[0]: res = (c, [(g, ph, tag, False)] + sub[1])
                if res is not None and L > 1: pass
            if need_e and i == n - 1 and w[i] == 'e':
                sub = go(n, False)
                if sub is not None and (res is None or sub[0] + 1 < res[0]): res = (sub[0] + 1, [('e', (), 'e(silent)', False)] + sub[1])
        best[key] = res; return res
    if override:
        pron = override.split()
        al = A.align(w, pron, by, True, A.lkey(lid))
        if al is None: errors.append(f'{lid}: made-up "{w}" does not spell {override}'); return None
    else:
        r = go(0, False)
        if r is None: errors.append(f'{lid}: made-up "{w}" cannot be spelled from taught pairs'); return None
        al = r[1]
        seen_v = False; pron = []
        for g, ph, tag, _ in al:
            for p in ph:
                if p in A.VOW and not seen_v: pron.append(p + '1'); seen_v = True
                elif p in A.VOW: pron.append(p + '0')
                else: pron.append(p)
    ph = tuple(x.rstrip('012') for x in pron)
    if w in REAL or w in cmu: errors.append(f'{lid}: made-up "{w}" is a real word'); return None
    homo = by_pron.get(ph)
    if homo: errors.append(f'{lid}: made-up "{w}" sounds like the real word(s) {sorted(homo)[:4]}'); return None
    if rude(w, ph): errors.append(f'{lid}: made-up "{w}" is on the blocklist'); return None
    e = A.entry_from(w, al, pron, lid, kind='pseudo')
    lex[w] = e; return e


def tokens(text):
    return [t.lower() for t in WORD.findall(text)]


def sentences_of(text):
    return [s.strip() for s in re.findall(r'[^.!?]+[.!?]+["”]?', text.replace('\n', ' '))]


def live_first(w): return min(live_heart[w]['lessons'], key=A.lkey)


READINGS = {}   # lesson id -> {word: 'ARPA'} for words with two readings that BOTH decode at that lesson (the lesson must say which one it means)


def PID(x): return A.PID_OVERRIDE.get(x[2]) or A.pid_of(x[1], x[3])


def strict_entry(w, lid):
    """the entry for `w` read in context at lesson `lid`: only pairs taught by then, open-syllable vowels only where allowed. If two CMUdict
    readings both decode here, the lesson must name the one it means (spec `readings`), else it is an error."""
    cands = A.all_alignments(w, cmu, TABLE.at(lid), True, A.lkey(lid))
    if not cands: return None
    chosen = A.distinct_readings(cands)
    if len(chosen) > 1:
        want = READINGS.get(lid, {}).get(w)
        norm = lambda ph: ' '.join(x.rstrip('012') for x in (ph.split() if isinstance(ph, str) else ph))
        pick = [c for c in chosen if want and norm(c[1]) == norm(want)]
        if not pick:
            errors.append(f'{lid}: "{w}" has two readings that both decode here ({" / ".join(" ".join(c[1]) for c in chosen)}): say which one the lesson means in `readings`')
            return None
        chosen = pick
    al, pron = chosen[0]
    e = A.entry_from(w, al, pron, lid)
    if len(cmu.get(w, [])) > 1: e['prons'] = [' '.join(q) for q in cmu[w]]
    return e


def use_word(w, lid, L, hearts_here, listed):
    """put `w` in the lexicon, read the way it is read at lesson `lid`. A word has ONE reading in the pending lexicon, the one valid where it is first used;
    a later lesson may only list it with the same reading, or (now_regular) turn a live tricky word into a regular one (the entry then says heartBefore)."""
    now_reg = L.get('now_regular') or []
    if w in hearts_here:
        if w not in lex: add_entry(w, lid, 'heart', manual=hearts_here[w] if isinstance(hearts_here[w], tuple) else None)
        return
    if w in lex:
        e = lex[w]
        if w in now_reg and e['kind'] == 'heart':
            new = strict_entry(w, lid)
            if new is None: errors.append(f'{lid}: "{w}" is listed as now regular but cannot be aligned with the sounds taught by then'); return
            new['heartBefore'] = live_first(w)
            lex[w] = new
        elif listed and e['kind'] != 'heart' and w not in LIVE_ONLY_OK:
            new = strict_entry(w, lid)
            if new is not None and (new['g'], new['p']) != (e['g'], e['p']):
                errors.append(f'{lid}: "{w}" is listed here as {"|".join(new["g"])} but was first used in {e["lessons"][0]} as {"|".join(e["g"])}: reword the earlier text')
        return
    if w in live_heart and A.lkey(live_first(w)) <= A.lkey(lid) and w not in now_reg:
        add_entry(w, lid, 'heart'); return
    e = strict_entry(w, lid)
    if e is None:
        errors.append(f'{lid}: "{w}" cannot be aligned with only the sounds taught by then (CMUdict: {cmu.get(w)})'); return
    if w in live_heart: e['heartBefore'] = live_first(w)
    if w in EXACT_BLOCK: errors.append(f'{lid}: "{w}" is on the blocklist')
    lex[w] = e


LIVE_ONLY_OK = set()


def build():
    out_lessons = []
    for L in lessons:
        lid = L['id']
        READINGS[lid] = L.get('readings') or {}
        hearts_here = dict(L.get('heart') or {})
        for hw in L.get('heart_words') or []:
            if hw not in hearts_here: hearts_here[hw] = True
        T_, D_ = L['groups']['T'], L['groups']['D']
        for hw in hearts_here: use_word(hw, lid, L, hearts_here, True)
        for grp in (T_, D_):
            for w in grp['real']: use_word(w, lid, L, hearts_here, True)
            for p in grp['pseudo']:
                word, ov = (p, None) if isinstance(p, str) else p
                if word.lower() not in lex: compose(word, lid, ov, L.get('prefer'))
            for w in grp['spell']: use_word(w, lid, L, hearts_here, True)
        for w in L['check']['real'] + L['check']['dictation']: use_word(w, lid, L, hearts_here, True)
        for p in L['check']['pseudo']:
            word, ov = (p, None) if isinstance(p, str) else p
            if word.lower() not in lex: compose(word, lid, ov, L.get('prefer'))
        for text in L['sentences'] + [L['story']['text']]:
            for w in tokens(text): use_word(w, lid, L, hearts_here, False)
        out_lessons.append(L)
    return out_lessons


# ---------------------------------------------------------------- options (tap-gate sets)
CONS = ['b', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p', 'r', 's', 't', 'v', 'w', 'z', 'sh', 'ch', 'th']
VOWEL_PLAIN = ['a', 'e', 'i', 'o', 'u', 'ee', 'oo', 'ai', 'oa', 'ie', 'oy']
VOWEL_R = ['ar', 'or', 'er', 'air', 'eer', 'ur', 'ir', 'ore']
VOWEL_OPEN = ['ay', 'ee', 'igh', 'ow', 'oo', 'oy']
LEGAL_ONSET2 = {('s', x) for x in 'tpcnmlw'} | {(a, b) for a in 'pbcgf' for b in 'lr'} | {('t', 'r'), ('d', 'r'), ('t', 'w'), ('k', 'w')}
lex_foils = {}
POOL = {}


def is_vowel_ph(p): return p in A.VOW


def phones_of(entry): return tuple(pids_phones(entry['p']))


def build_pool():
    """foil candidates for real targets: COURSE words only (so a learner has met them). tier 0 = a word whose `ipa:` clip already exists (no new clip),
    tier 1 = any other course word: live Levels 1-4, the pending lessons, and (if present beside this repo) the course's Level 1-7 word list."""
    out = {}
    for k, v in list(live.items()) + [(k, v) for k, v in lex.items() if v['kind'] == 'real']:
        if v['kind'] == 'real' and k.isalpha() and k in cmu and k not in out:
            out[k] = (phones_of(v), v['ipa'], 0 if ('ipa:' + v['ipa']) in HAVE else 1)
    for k in course_text_words():
        if k in out or k not in cmu or k not in REAL or len(cmu[k]) != 1 or k in EXACT_BLOCK or k in DENY or live.get(k, {}).get('kind') == 'pseudo': continue
        ph = strip(cmu[k][0])
        if not rude(k, ph): out[k] = (ph, A.ipa_of(cmu[k][0]), 0 if ('ipa:' + A.ipa_of(cmu[k][0])) in HAVE else 1)
    return out


DENY = {'blear', 'knarr', 'ure', 'pre', 'pro', 'vague', 'nasion'}   # rare or archaic words a learner has not met


def course_text_words():
    """lower-case words that appear (lower-case) anywhere in the course texts in this repo: lessons, level bundles, Level 5-7 sessions."""
    seen = set()
    def walk(x):
        if isinstance(x, str):
            seen.update(t for t in re.findall(r'(?<![A-Za-z])[a-z]{3,8}(?![A-Za-z])', x))
        elif isinstance(x, dict):
            for v in x.values(): walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
    for f in (C / 'lessons').glob('*.json'):
        d = json.load(open(f)); walk(d.get('read')); walk(d.get('listen'))
    for f in (C / 'sessions').glob('*.json'): walk(json.load(open(f)))
    for f in (C / 'levels').glob('L*.json'):
        d = json.load(open(f)); walk([l.get('read') for l in d['lessons']]); walk([l.get('listen') for l in d['lessons']])
    return sorted(seen)


def strip(pron): return tuple(x.rstrip('012') for x in pron)


def mk_opt(w, e, cell):
    return {'w': w, 'p': [x.lower() for x in phones_of(e)], 'ipa': e['ipa'], 'cell': cell}


def real_candidates(target_ph, positions, entry):
    """real words whose phones equal the target's except at `positions`, which must all differ (course words first)."""
    if not POOL: POOL.update(build_pool())
    out = []
    for k, (ph, ipa, tier) in POOL.items():
        if k == entry['w'] or len(ph) != len(target_ph): continue
        diff = [i for i in range(len(ph)) if ph[i] != target_ph[i]]
        if diff == sorted(positions) and all(is_vowel_ph(ph[i]) == is_vowel_ph(target_ph[i]) for i in diff):
            out.append((tier, k))
    return [k for _, k in sorted(out)]


def respell(entry, lid, cells, prefer):
    """made-up foils: change the onset letter and/or the vowel spelling; keep only those that compose to exactly the intended sounds."""
    g, p = entry['g'], entry['p']
    ph_per = [tuple(pids_phones([x])) for x in p]
    vi = next((i for i, x in enumerate(ph_per) if any(is_vowel_ph(y) for y in x)), None)
    if vi is None or any(is_vowel_ph(y) for y in ph_per[0]): return {}
    t = phones_of(entry)
    vowel_r = ph_per[vi][-1] == 'R' or (len(ph_per) > vi + 1 and ph_per[vi + 1] == ('R',))
    vowels = VOWEL_R if vowel_r else (VOWEL_OPEN if vi == len(g) - 1 else VOWEL_PLAIN)   # a word cannot end in a short vowel
    res = {}
    for cell in cells:
        outs = []
        if cell == 'onset': combos = [(c, None) for c in CONS]
        elif cell == 'vowel': combos = [(None, v) for v in vowels]
        else: combos = [(c, v) for c in CONS for v in vowels]
        for c, v in combos:
            ng = list(g)
            if c is not None:
                if c == g[0]: continue
                if vi >= 2 and (vi > 2 or (c, g[1]) not in LEGAL_ONSET2): continue   # a made-up cluster must be a legal English onset
                if vi == 1 and False: pass
                ng[0] = c
            if v is not None:
                if v == g[vi]: continue
                ng[vi] = v
            w2 = ''.join(ng)
            if w2 == entry['w'] or w2 in REAL or w2 in cmu or w2 in DENY: continue
            saved_err, backup = list(errors), dict(lex)
            e2 = compose(w2, lid, None, prefer)
            errors[:] = saved_err; lex.clear(); lex.update(backup)
            if e2 is None or e2['ipa'] == entry['ipa']: continue
            ph2 = phones_of(e2)
            if len(ph2) != len(t): continue
            diff = [i for i in range(len(t)) if ph2[i] != t[i]]
            ok = (cell == 'onset' and diff == [0]) or (cell == 'vowel' and diff and 0 not in diff and all(is_vowel_ph(t[i]) for i in diff)) \
                or (cell == 'onset+vowel' and 0 in diff and len(diff) >= 2 and all(is_vowel_ph(t[i]) for i in diff if i))
            if ok: outs.append((w2, e2))
        res[cell] = outs
    return res


def options_for(w, e, lid, prefer):
    """2x2 grid {target, onset, vowel, onset+vowel} of spoken options (real with real, made-up with made-up); else onset x final for real words; else None + reason."""
    t = phones_of(e)
    if e['kind'] == 'heart': return None, 'tricky word: no tap-gate set'
    if not t or is_vowel_ph(t[0]): return None, 'no consonant onset'
    vpos = next((i for i, x in enumerate(t) if is_vowel_ph(x)), None)
    for axes, posn in ((['onset', 'vowel'], {'onset': 0, 'vowel': vpos}), (['onset', 'final'], {'onset': 0, 'final': len(t) - 1})):
        if posn[axes[1]] in (None, 0): continue
        cells = {'onset': [0], axes[1]: [posn[axes[1]]], 'onset+' + axes[1]: [0, posn[axes[1]]]}
        if e['kind'] == 'real':
            foils = []
            for cell, positions in cells.items():
                c = [x for x in real_candidates(t, positions, e) if x not in [f['w'] for f in foils]]
                if not c: break
                foils.append({'w': c[0], 'p': [x.lower() for x in POOL[c[0]][0]], 'ipa': POOL[c[0]][1], 'cell': cell})
            else:
                return {'target': mk_opt(w, e, 'target'), 'foils': foils, 'kind': 'real', 'via': '2x2 ' + '+'.join(axes), 'lesson': lid, 'axes': axes, 'pos': posn, 'stress': 1}, None
        elif axes[1] == 'vowel':
            r = respell(e, lid, list(cells), prefer)
            if all(r.get(cell) for cell in cells):
                foils, used = [], set()
                for cell in cells:
                    for w2, e2 in r[cell]:
                        if w2 in used: continue
                        used.add(w2); foils.append({'w': w2, 'p': [x.lower() for x in phones_of(e2)], 'ipa': e2['ipa'], 'cell': cell, '_e': e2}); break
                return {'target': mk_opt(w, e, 'target'), 'foils': foils, 'kind': 'pseudo', 'via': '2x2 onset+vowel', 'lesson': lid, 'axes': axes, 'pos': posn, 'stress': 1}, None
    return None, ('no 2x2 (onset x vowel or onset x final) from real course words' if e['kind'] == 'real' else 'no made-up 2x2 respelling')


# ---------------------------------------------------------------- bundle
HEART_NOTES = {
    'who': 'wh says /h/ and o says /oo/. Learn the whole word.', 'two': 'the w is silent and o says /oo/. Learn the whole word.',
    'of': 'o says /u/ and f says /v/. Learn the whole word.', 'one': 'o says /w u/. Learn the whole word.',
    'sure': 'the s says /sh/, then ure says /ur/. Learn the whole word.', 'there': 'ere says /air/ here, not /ear/. Learn the whole word.',
    'where': 'ere says /air/ here, not /ear/. Learn the whole word.', 'earth': 'ear says /er/ here, the third sound of ear. Learn the whole word.',
    'garage': 'the first a is the weak /uh/, the ar says /er/, and ge says /zh/. Learn the whole word.',
    'enough': 'e says /i/ and ough says /uf/. Learn the whole word.', 'your': 'our says /or/ here. Learn the whole word.',
    'was': 'a says /u/ and s says /z/. Learn the whole word.', 'what': 'a says /u/ (or /o/). Learn the whole word.',
    'a': 'the weakest vowel: /uh/. Learn the whole word.', 'the': 'th says /th/ (voiced) and e says /uh/. Learn the whole word.', 'to': 'o says /oo/. Learn the whole word.',
}


def finish():
    out_lessons, gate_items, opts, unbuildable = [], {}, {}, {}
    built = build()
    if errors: return [], {}, {}, {}
    for L in built:
        lid = L['id']
        T_, D_ = L['groups']['T'], L['groups']['D']
        pn = lambda grp: [p if isinstance(p, str) else p[0] for p in grp['pseudo']]
        sittings = [
            {'id': 'T', 'new': T_['new'], 'blend': {'real': T_['real'], 'pseudo': pn(T_)}, 'spell': {'words': T_['spell']}},
            {'id': 'D', 'new': D_['new'], 'blend': {'real': D_['real'], 'pseudo': pn(D_)}, 'spell': {'words': D_['spell']}},
            {'id': 'TD', 'new': T_['new'], 'blend': {'real': T_['real'], 'pseudo': pn(T_)}, 'spell': {'words': list(dict.fromkeys(T_['spell'] + D_['spell']))[:3]}},
        ]
        real_all = list(dict.fromkeys(T_['real'] + D_['real'])); pseudo_all = list(dict.fromkeys(pn(T_) + pn(D_)))
        chk = L['check']; cps = [p if isinstance(p, str) else p[0] for p in chk['pseudo']]
        heart = [{'word': w, 'note': HEART_NOTES.get(w, 'Learn the whole word.')} for w in dict.fromkeys(list(L['heart']) + list(L['heart_words']))]
        label = ', '.join(dict.fromkeys(u['g'] for u in L['units']))
        tricky = ['tricky'] if heart else []
        story = L['story']['text']
        lesson = {
            'id': lid, 'level': 4, 'title': L['title'], 'goal': L['goal'], 'newToday': L['newToday'], 'review': L['review'], 'heartLine': L['heartLine'],
            'source': 'tools/data/pending_spec.py', 'status': 'pending-audio', 'placedAfter': L['after'],
            'intro': {'say': L['intro']['say'], 'mouth': L['intro']['mouth'], 'accentNote': L['intro'].get('note')},
            'read': {'A': {'text': story, 'title': L['story']['title']}, 'B': {'text': story, 'title': L['story']['title']}},
            'readings': L.get('readings') or {}, 'extends': L.get('extends'), 'sentences': L['sentences'], 'contentVersion': '2026.11.pending', 'heart': heart,
            'blendList': {'real': real_all, 'pseudo': pseudo_all},
            'check': {'real': chk['real'], 'pseudo': cps, 'dictation': chk['dictation'], 'bar': {'ratio': 0.9, 'source': 'lesson', 'raw': '≥90%'}, 'firstAttemptOnly': True},
            'sittings': sittings, 'units': L['units'], 'rule': L['rule'], 'attack': [],
            'appSittings': {
                'A': [{'id': 'T', 'new': T_['new'], 'steps': ['teach', 'rule', 'blend', 'spell'], 'mini': True, 'label': label},
                      {'id': 'D', 'new': [], 'steps': ['warm', 'blend'] + tricky + ['spell'], 'mini': True},
                      {'id': 'R', 'steps': ['read']}, {'id': 'X', 'steps': ['check']}],
                'B': [{'id': 'TD', 'new': T_['new'], 'steps': ['teach', 'rule', 'blend', 'spell'] + tricky, 'keepGoing': True, 'label': label},
                      {'id': 'D', 'steps': ['warm', 'read']}, {'id': 'X', 'steps': ['check']}]},
        }
        out_lessons.append(lesson)
        for w in real_all + pseudo_all + chk['real'] + cps + chk['dictation']:
            gate_items[w] = {'kind': lex[w]['kind'], 'lesson': lid}
            if w in opts or w in unbuildable: continue
            o, why = options_for(w, lex[w], lid, L.get('prefer'))
            if o:
                for f in o['foils']:
                    if '_e' in f: lex_foils[f['w']] = f.pop('_e')
                opts[w] = o
            else: unbuildable[w] = {'lesson': lid, 'reason': why}
    return out_lessons, gate_items, opts, unbuildable


def ipa_sentence(text):
    return ' '.join(lex[w]['ipa'] for w in tokens(text) if w in lex)


IPA_NOTE = 'spoken prose with sound names in /slashes/ that the voice must say as sounds: their IPA is in this lesson units[].ipa in engine/content/pending/pending.json'


def A_ipa(word):
    e = lex.get(word) or live.get(word)
    return e['ipa'] if e else ''


def audio_needed(lessons_json, opts):
    clips = []
    def add(key, kind, text, ipa, lid, **kw):
        if key in HAVE: return
        for c in clips:
            if c['key'] == key:
                if lid not in c['lessons']: c['lessons'].append(lid)
                return
        d = {'key': key, 'kind': kind, 'text': text, 'ipa': ipa, 'lessons': [lid]}; d.update(kw); clips.append(d)
    # 1. teacher sounds: the four missing sounds (v2 set: pure + anchor, held consonants also stretch) and every other new letter-sound chunk
    FOUR = {'zh': dict(ipa='ʒ', anchor='measure', stretch='vision', lesson='L4.11.1', say='zh'),
            'ax': dict(ipa='ə', anchor='about', stretch=None, lesson='L4.12.1', say='uh (the weak sound, very short and quiet)'),
            'ih-r': dict(ipa='ɪɹ', anchor='near', stretch=None, lesson='L4.04.1', say='ear (as in near: i then r)'),
            'uh-r': dict(ipa='ʊɹ', anchor='tour', stretch=None, lesson='L4.04.2', say='ure (as in tour: the short oo of book, then r)')}
    for pid, d in FOUR.items():
        add(f'ph:{pid}:pure', 'new-sound-pure', d['say'], d['ipa'], d['lesson'], sound=pid, note='isolated sound, rendered like the other 43 (tools/iso_sounds.py upstream); owner approves by ear')
        add(f'ph:{pid}:anchor', 'new-sound-anchor', d['anchor'], A_ipa(d['anchor']), d['lesson'], sound=pid, note='the key word that carries the sound')
        if d['stretch']: add(f'ph:{pid}:stretch', 'new-sound-stretch', d['stretch'], A_ipa(d['stretch']), d['lesson'], sound=pid, note='a word with the sound held long')
    pid_use = collections.defaultdict(list)
    for L in lessons_json:
        for u in L['units']:
            if u.get('pid'): pid_use[u['pid']].append((L['id'], u['ipa'], u['example']))
    for w, e in lex.items():
        for pid in e['p']:
            if pid != '_': pid_use[pid].append((e['lessons'][0], None, w))
    for pid, uses in sorted(pid_use.items()):
        if pid in FOUR or f'ph:{pid}' in HAVE: continue
        ipa = next((u[1] for u in uses if u[1]), None) or ''.join(A.IPA[x] for x in pids_phones([pid]))
        add(f'ph:{pid}', 'sound-chunk', ipa, ipa, uses[0][0], note='the sound chunk the teach and blend screens play for this spelling; example word: ' + uses[0][2])
    for L in lessons_json:
        lid = L['id']
        lw = list(dict.fromkeys(L['blendList']['real'] + L['blendList']['pseudo'] + L['check']['real'] + L['check']['pseudo'] + L['check']['dictation'] + [h['word'] for h in L['heart']]
                                + [w for s in L['sentences'] + [L['read']['A']['text']] for w in tokens(s)]))
        for w in lw:
            e = lex[w]; made = e['kind'] == 'pseudo'
            add(f'w:{w}', 'made-up-word' if made else 'word', w, e['ipa'], lid, **({'note': 'made-up word: check the render by ASR and by ear; it must not sound like a real word'} if made else {}))
    for w, o in opts.items():
        for x in [o['target']] + o['foils']:
            add(f"ipa:{x['ipa']}", 'option-foil', x['w'], x['ipa'], o['lesson'], **({'note': 'made-up foil: check by ASR and by ear'} if o['kind'] == 'pseudo' else {}))
    for L in lessons_json:
        lid = L['id']
        rt = L['rule']['title'] + '. ' + L['rule']['text']
        add(f'rule:{lid}', 'rule', rt, None, lid, ipaNote=IPA_NOTE)
        it = L['intro']['say'] + ' ' + L['intro']['mouth']
        add(f'intro:{lid}', 'teacher-intro', it, None, lid, ipaNote=IPA_NOTE, note='how the teacher introduces the sound (a new key kind: the app plays it on the teach card once the lesson is wired in)')
        for i, s in enumerate(L['sentences']):
            add(f'sen:{lid}:{i}', 'sentence', s, ipa_sentence(s), lid, note='read-aloud and dictation sentence (a new key kind)')
        for i, s in enumerate(sentences_of(L['read']['A']['text'])):
            add(f'read:{lid}:A:{i}', 'story-sentence', s, ipa_sentence(s), lid, note='story "' + L['read']['A']['title'] + '"; track B reads the same text: copy this clip to read:%s:B:%d' % (lid, i))
            add(f'read:{lid}:B:{i}', 'story-sentence', s, ipa_sentence(s), lid, duplicateOf=f'read:{lid}:A:{i}')
    return clips


if __name__ == '__main__':
    lessons_json, gate_items, opts, unbuildable = finish()
    for e in errors: print('ERROR', e)
    if errors: print(len(errors), 'errors'); sys.exit(1)
    for w, e in lex_foils.items(): lex.setdefault(w, e)   # made-up foils get entries too (spoken only, but the gates read them)
    pairs = [{'lesson': l, 'g': g, 'phones': ph, 'pid': pid or '-'.join(x.lower() for x in ph.split())} for g, ph, l, _, pid in extra]
    clips = audio_needed(lessons_json, opts)
    g2p = {}
    for L in lessons_json:
        for u in L['units']: g2p.setdefault(u['g'], u['pid'])
    bundle = {
        'level': 4, 'status': 'pending-audio',
        'note': 'NOT LIVE. Lessons waiting for audio the owner approves by ear. Not matched by engine/app/src/levels.js (it globs engine/content/levels/L*.json only). '
                'GENERATED by tools/build_pending.py from tools/data/pending_spec.py: edit the spec, not this file. To make a lesson live: give it a real id, move it into a '
                'levels bundle (upstream tools/build_levels.py), render its clips, and add its option sets to options_L4.json.',
        'placement': [{'id': L['id'], 'after': L['placedAfter']} for L in lessons_json],
        'lessons': lessons_json, 'lexicon': {k: lex[k] for k in sorted(lex)}, 'g2p': g2p, 'pairs': pairs, 'gateItems': gate_items,
        'ui': {}, 'problems': [], 'audioKeys': sorted(c['key'] for c in clips)}
    OUT.mkdir(exist_ok=True)
    (OUT / 'pending.json').write_text(json.dumps(bundle, ensure_ascii=False, indent=1) + '\n')
    (OUT / 'options_pending.json').write_text(json.dumps(opts, ensure_ascii=False, indent=1) + '\n')
    (OUT / 'options_unbuildable_pending.json').write_text(json.dumps(unbuildable, ensure_ascii=False, indent=1) + '\n')
    by_kind = collections.Counter(c['kind'] for c in clips)
    AUDIO_OUT.write_text(json.dumps({
        'note': 'Clips the NOT-YET-LISTED lessons (engine/content/pending/) need and that do not exist in engine/content/audio_index.json. NOTHING is rendered: the owner approves '
                'every clip by ear before any lesson is made live. Same voice as the course (ElevenLabs River, see audio_index.json). `text` is exactly what the voice must say; '
                '`ipa` is the sound it must make; `lessons` says which new lesson uses it. Keys follow the app (ph: w: ipa: rule: read:); `intro:` and `sen:` are new kinds. '
                'Generated by tools/build_pending.py.',
        'counts': {'total': len(clips), **dict(sorted(by_kind.items()))},
        'clips': sorted(clips, key=lambda c: (c['lessons'][0], c['kind'], c['key']))}, ensure_ascii=False, indent=1) + '\n')
    print(f'{len(lex)} lexicon entries; {len(opts)} option sets, {len(unbuildable)} unbuildable; clips {len(clips)}', dict(by_kind))
