"""Letters-to-sounds aligner for the not-yet-listed lessons (engine/content/pending/). Used by tools/build_pending.py (builds the data)
and tools/check_pending.py (re-checks it). Nothing here runs in the app.

A word is aligned to a CMUdict pronunciation using ONLY letter-sound pairs the course has taught by a given lesson: the pairs in
engine/content/gpc.json full.sequence (main sounds, cost 0, every `alt` sound is refused) plus the pairs a pending lesson adds for itself.
A word that cannot be aligned that way is NOT decodable at that point (it must then be a tricky word, which is taught whole).
"""
import json, pathlib, re, collections, itertools

ROOT = pathlib.Path(__file__).resolve().parent.parent
C = ROOT / 'engine/content'
VOW = {'AA', 'AE', 'AH', 'AO', 'AW', 'AY', 'EH', 'ER', 'EY', 'IH', 'IY', 'OW', 'OY', 'UH', 'UW'}
IPA = {'AA': 'ɑ', 'AE': 'æ', 'AH': 'ʌ', 'AO': 'ɔ', 'EH': 'ɛ', 'IH': 'ɪ', 'IY': 'i', 'UH': 'ʊ', 'UW': 'u', 'ER': 'ɝ', 'EY': 'eɪ', 'AY': 'aɪ',
       'OW': 'oʊ', 'AW': 'aʊ', 'OY': 'ɔɪ', 'S': 's', 'T': 't', 'P': 'p', 'N': 'n', 'M': 'm', 'D': 'd', 'G': 'ɡ', 'K': 'k', 'R': 'ɹ', 'HH': 'h',
       'B': 'b', 'F': 'f', 'L': 'l', 'JH': 'ʤ', 'V': 'v', 'W': 'w', 'Y': 'j', 'Z': 'z', 'NG': 'ŋ', 'CH': 'ʧ', 'SH': 'ʃ', 'ZH': 'ʒ', 'TH': 'θ', 'DH': 'ð'}
L1_PID = {('S',): 's', ('AE',): 'a', ('T',): 't', ('P',): 'p', ('IH',): 'i', ('N',): 'n', ('M',): 'm', ('D',): 'd', ('G',): 'g', ('AA',): 'o',
          ('K',): 'k', ('EH',): 'e', ('AH',): 'u', ('R',): 'r', ('HH',): 'h', ('B',): 'b', ('F',): 'f', ('L',): 'l', ('JH',): 'j', ('V',): 'v',
          ('W',): 'w', ('K', 'S'): 'ks', ('Y',): 'y', ('Z',): 'z', ('K', 'W'): 'kw'}
SCHWA = 'ax'   # pid of the weak vowel (CMUdict AH0); arpabet side: AH with stress 0
PID_OVERRIDE = {}   # pair tag -> pid (set by Table)


def lkey(lid): return tuple(int(x) for x in lid[1:].split('.'))


def load_cmu():
    """word -> list of pronunciations (each a list of arpabet phones WITH stress digits). nltk's CMUdict, else cmudict.dict beside the course data."""
    try:
        from nltk.corpus import cmudict
        return {w: [list(p) for p in v] for w, v in cmudict.dict().items()}
    except Exception:
        pass
    import os
    for p in [os.environ.get('SG_CMUDICT', ''), str(pathlib.Path.home() / 'Documents/free_work/sound-out/content/cmudict/cmudict.dict')]:
        if p and pathlib.Path(p).exists():
            d = collections.defaultdict(list)
            for line in pathlib.Path(p).read_text(encoding='utf-8').splitlines():
                if not line or line.startswith(';'): continue
                w, _, rest = line.partition(' ')
                d[re.sub(r'\(\d+\)$', '', w)].append(rest.split('#')[0].split())
            return dict(d)
    raise SystemExit('no CMUdict: pip install nltk && python -m nltk.downloader cmudict, or set SG_CMUDICT=/path/cmudict.dict')


def pid_of(phones, schwa=False):
    """pid for a grapheme's phone tuple (stress stripped)."""
    t = tuple(phones)
    if not t: return '_'
    if schwa: return SCHWA
    return L1_PID.get(t) or '-'.join(x.lower() for x in t)


def ipa_of(stressed_phones, weak_as_schwa=False):
    out = ''
    for x in stressed_phones:
        b = x.rstrip('012')
        if x.endswith('1'): out += 'ˈ'
        out += 'ə' if (weak_as_schwa and b == 'AH' and x.endswith('0')) else IPA[b]
    return out


class Table:
    """The pairs usable at lesson `lid`: gpc.json full.sequence entries taught by then, plus `extra` = [(grapheme, 'PH PH', lesson, tag)]."""

    def __init__(self, extra=()):
        seq = json.load(open(C / 'gpc.json'))['full']['sequence']
        self.rows = []   # (grapheme, phones tuple, lesson key, tag, split)
        for e in seq:
            g = e['g']
            if g == 'ə':
                for v in 'aeiouy':
                    self.rows.append((v, ('AH',), lkey(e['lesson']), 'schwa', False))
                continue
            split = '_' in g
            base = g[0] if split else g.rstrip('.')
            for m in e['main']:
                self.rows.append((base, tuple(m.split()), lkey(e['lesson']), g, split))
        for item in extra:
            g, ph, lid, tag = item[:4]
            if len(item) > 4 and item[4]: PID_OVERRIDE[tag] = item[4]   # a pair whose CMUdict spelling differs from the sound it teaches (hear = IY R, near = IH R: both /ear/)
            split = '_' in g
            self.rows.append((g[0] if split else g, tuple(ph.split()) if ph else (), lkey(lid), tag or g, split))
        self.maxg = max(len(r[0]) for r in self.rows)

    def at(self, lid):
        k = lkey(lid)
        by = collections.defaultdict(list)
        for g, ph, lk, tag, split in self.rows:
            if lk <= k: by[g].append((ph, tag, split))
        return by


def align(word, pron, by, schwa_ok, lk=None):
    """Fewest-graphemes alignment of `word` to the stressed pronunciation `pron`, or None.
    returns [(grapheme, phones tuple, tag, is_schwa)] ; split-digraph vowels carry tag 'a_e' etc and the final silent e is its own ('e', ())."""
    P = [x.rstrip('012') for x in pron]; S = [x[-1] if x[-1] in '012' else '' for x in pron]
    n, m = len(word), len(P)
    best = {}
    def go(i, j, need_e):
        key = (i, j, need_e)
        if key in best: return best[key]
        if i == n and j == m: res = (0, []) if not need_e else None
        else:
            res = None
            cands = []
            if i < n:
                for L in range(min(by_maxg, n - i), 0, -1):
                    g = word[i:i + L]
                    for ph, tag, split in by.get(g, ()):
                        if tuple(P[j:j + len(ph)]) != ph or j + len(ph) > m: continue
                        weak = tag == 'schwa'
                        if weak and not (S[j] == '0' and schwa_ok): continue
                        if split and need_e: continue
                        if lk is not None and not split and len(g) == 1 and ph in LONGNAME.get(g, ()) and not open_ok(word, i, lk): continue   # a vowel saying its name needs an open syllable or a taught pattern
                        if split and not (word.endswith('e') and i < n - 2): continue
                        cands.append((g, ph, tag, split, weak, i + L, j + len(ph), need_e or split))
                if need_e and i == n - 1 and word[i] == 'e':
                    cands.append(('e', (), 'e(silent)', False, False, n, j, False))
            for g, ph, tag, split, weak, i2, j2, ne in cands:
                if need_e and tag == 'e(silent)': pass
                sub = go(i2, j2, ne)
                if sub is None: continue
                # a weak vowel (CMUdict AH0) is read as the weak /uh/ (schwa) once that is taught, not as the full short u
                pen = 1.0 if (len(ph) == 1 and ph[0] == 'AH' and S[j] == '0' and tag != 'schwa') else 0
                cost = sub[0] + 1 + (0.5 if weak else 0) + pen
                if res is None or cost < res[0]: res = (cost, [(g, ph, tag, weak)] + sub[1])
        best[key] = res
        return res
    by_maxg = max(len(g) for g in by) if by else 1
    r = go(0, 0, False)
    return r[1] if r else None


LONGNAME = {'a': [('EY',)], 'e': [('IY',)], 'i': [('AY',)], 'o': [('OW',)], 'u': [('UW',), ('Y', 'UW')]}
CONS_G = r'(?:sh|th|ch|ph|wh|ck|qu|[b-df-hj-np-tv-xz])'


def open_ok(word, i, lk):
    """may the single vowel letter at word[i] say its NAME (a=ay, e=ee, i=eye, o=oh, u=oo)? Only at the end of a word, before one consonant and a vowel
    (ti-ger), before an ending that drops a silent e (tasted), and, from L3.16, in the chunks -ild -ind -old -olt -ost (child, kind, cold, most).
    A closed syllable (cold before L3.16, both, wind as the verb) is not decodable by that sound."""
    rest = word[i + 1:]
    if rest == '' or re.match(r'^[aeiouy]', rest): return True
    if re.match('^' + CONS_G + '[aeiouy]', rest): return True
    if lk >= (3, 4) and re.match('^' + CONS_G + '+(ed|ing|er|est|es)$', rest): return True
    if lk >= (3, 16) and ((word[i] == 'i' and re.match(r'^(ld|nd)', rest)) or (word[i] == 'o' and re.match(r'^(ld|lt|st)', rest))): return True
    return False


def reading_key(pron):
    """what makes two CMUdict pronunciations of one spelling DIFFERENT words to a reader: the stressed vowels (cot, caught and cut count as one; read /reed/ and
    /red/, wind /wind/ and /wined/ do not). Unstressed vowels and consonant variants (th voiced or not) are accent noise."""
    merge = {'AA': 'A', 'AO': 'A', 'AH': 'A'}
    return tuple(merge.get(x.rstrip('012'), x.rstrip('012')) for x in pron if x[-1] in '12')


def distinct_readings(cands):
    """collapse [(alignment, pron)] to the readings a reader would take as different words; a reduced form with no stressed vowel (to, in, his) is the weak spoken form
    of the same word and is dropped when a stressed reading exists."""
    distinct = {}
    for al, pron in cands: distinct.setdefault(reading_key(pron), (al, pron))
    if any(k for k in distinct): return [v for k, v in distinct.items() if k]
    return list(distinct.values())


def all_alignments(word, cmu, by, schwa_ok, lk=None):
    """every CMUdict pronunciation of `word` that aligns, as [(alignment, pron)], fewest graphemes first."""
    out = []
    for pron in cmu.get(word.lower(), []):
        a = align(word.lower(), pron, by, schwa_ok, lk)
        if a is not None: out.append((a, pron))
    out.sort(key=lambda x: len(x[0]))
    return out


def best_alignment(word, cmu, by, schwa_ok, lk=None):
    """the alignment with the fewest graphemes over every CMUdict pronunciation, or (None, None)."""
    r = all_alignments(word, cmu, by, schwa_ok, lk)
    return r[0] if r else (None, None)


def entry_from(word, al, pron, lid, kind='real'):
    """lexicon entry in the shape of engine/content/levels/L*.json `lexicon` (+ `arpa`, the CMUdict pronunciation it was checked against)."""
    g = [x[0] for x in al]; ph = [x[1] for x in al]
    pids = [PID_OVERRIDE.get(x[2]) or pid_of(x[1], x[3]) for x in al]
    split = []
    for idx, (gr, _, tag, _) in enumerate(al):
        if tag.split('/')[0].endswith('_e') and '_' in tag: split.append([idx, len(al) - 1])
    stressed = list(pron)
    e = {'w': word, 'g': g, 'p': pids, 'ipa': ipa_of(stressed, weak_as_schwa=any(x[3] for x in al)), 'kind': kind, 'lessons': [lid],
         'arpa': ' '.join(pron)}
    vow = [i for i, x in enumerate(ph) if any(p in VOW for p in x)]
    if vow: e['vow'] = vow
    if split: e['split'] = split
    return e
