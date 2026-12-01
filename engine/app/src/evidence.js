// The weakness record, part 1: turn one finished item (what the learner tapped or built) into events. PURE: no DOM, no database,
// no imports; the caller hands in the app's own data as `env = { entry(word), options, g2p }` (content.js), so Node and tests can use it.
//
// A skill is one letter-sound pair taken from the lexicon, "<grapheme>:<sound>" (c:k, sh:sh, x:ks, qu:kw). x and qu are one skill each.
// An event is one judged answer or one retry. Shape (eventSchema 1; every field is kept short because a phone keeps thousands of them):
//   pid, t (ms), day (the learner's local day), ss (one sitting run), sit (sitting key), st (step), it (item), kd (kind the caller passed)
//   wk   'real' | 'pseudo' for a word item, else absent       ev   'tap' | 'tile' | 'heard' | 'self'
//   n    1 = first try, 2 = a later try (recorded, never counted)   ok   the answer was right     to  1 = the time ran out, no pick
//   hint 1 = the app pointed at the answer first                 rt   ms from "can tap" to the tap
//   pk   what was picked (word, letter, sound id, "name"/"sound", a count)   pw  what KIND of option it was: 'target' | the foil's cell
//        ('onset', 'vowel', 'final', 'onset+vowel', 'chain', ...) | 'letter' | 'tile' | 'phoneme' | 'word'
//   ps   0-based position of the picked card on screen          nc  how many cards (or tiles in the tray) were on screen
//   pl   the tiles in the slots, for a tile build               sk  [[skill, guess]] every skill the item tests, with the chance of being right
//                                                                  by luck on that skill (1 = this item says nothing about it)
//   mx   [[skill, instead]] a wrong pick that points at ONE skill: the sound/letter picked instead   mu  'p' (sound id) | 'g' (letter)
//   np   1 = the screen gave no pick details (only a right/wrong)
export const EVENT_SCHEMA = 1;

const parts = tok => (tok.includes('-') ? tok.split('-').length : ({ ks: 2, kw: 2 })[tok] || 1);   // lexicon sound token -> how many option phonemes it spans
const C = (a, b) => { let x = 1; for (let i = 1; i <= b; i++) x = x * (a - b + i) / i; return Math.round(x); };

export const skillId = (g, p) => `${g}:${p}`;
// the skills of a word: one per grapheme, from the lexicon entry (heart words are irregular on purpose: no skills)
export function wordSkills(e) {
  if (!e || !e.g || !e.p || e.kind === 'heart' || e.kind === 'syllable') return [];
  return e.g.map((g, i) => ({ g, p: e.p[i], id: skillId(g, e.p[i]) }));
}
// the skill of a single letter card ("letter:s", "bdpq:q"): q is the grapheme "qu"
export function letterSkill(l, env) {
  const g = env.g2p[l] ? l : env.g2p[l + 'u'] ? l + 'u' : null;
  return g ? skillId(g, env.g2p[g]) : null;
}
const uniq = pairs => { const seen = new Set(); return pairs.filter(([id]) => !seen.has(id) && seen.add(id)); };

// Read-and-pick layout: for each grapheme position, m = how many foils differ from the target in exactly that one position.
// g = 1 / (1 + m). m = 0 means the item cannot tell whether that sound is known (g = 1). Foils that differ in two positions say nothing.
// The grapheme -> option-phoneme alignment comes from the lexicon sound token (x = ks = 2 phonemes). A word that does not align gets no position evidence.
export function gateLayout(word, env) {
  const e = env.entry(word), o = env.options[word.toLowerCase()];
  if (!e || !o) return null;
  const sk = wordSkills(e), tp = o.target.p;
  const span = []; let at = 0;
  for (const tok of e.p || []) { const w = parts(tok); span.push([at, at + w]); at += w; }
  const aligned = at === tp.length && e.p?.length === e.g?.length && sk.length > 0;
  const gi = j => span.findIndex(([a, b]) => j >= a && j < b);   // option phoneme index -> grapheme index
  const foils = o.foils.map(f => {
    const d = f.p.length === tp.length ? tp.map((x, j) => (x !== f.p[j] ? j : -1)).filter(j => j >= 0) : [];
    const gs = aligned ? [...new Set(d.map(gi))] : [];
    return { w: f.w, cell: f.cell, one: gs.length === 1 ? gs[0] : null, instead: gs.length === 1 ? f.p[d.find(j => gi(j) === gs[0])] : null };
  });
  const m = sk.map((_, i) => foils.filter(f => f.one === i).length);
  return { sk, m, foils, cards: o.foils.length + 1 };
}
// Tiles: g = 1 / C(n - k + r, r); n = tiles in the tray, k = slots, r = how often that grapheme is used in the word. The tray adds at most 2 extras.
export const tileGuess = (n, k, r) => 1 / C(n - k + r, r);

const base = (b, o) => ({
  pid: b.pid, t: o.at || b.t, day: b.day, ss: b.ss, sit: b.sit, st: b.st, it: o.it, kd: o.kd, ...(o.wk ? { wk: o.wk } : {}), ev: o.ev, n: o.n || 1, ok: !!o.ok,
  ...(o.to ? { to: 1 } : {}), ...(o.hint ? { hint: 1 } : {}), ...(o.rt != null ? { rt: Math.round(o.rt) } : {}),
  ...(o.pk != null ? { pk: o.pk } : {}), ...(o.pw ? { pw: o.pw } : {}), ...(o.ps != null ? { ps: o.ps } : {}), ...(o.nc ? { nc: o.nc } : {}),
  ...(o.pl ? { pl: o.pl } : {}), ...(o.src ? { src: o.src } : {}), sk: o.sk || [], ...(o.mx?.length ? { mx: o.mx, mu: o.mu } : {}),
});

// b = { pid, t, day, ss, sit, st } (who/when/where); item, kind and r are exactly what ctx.record(item, kind, r) got.
// r.picks = [{ n, id|w|pl, cell, pos, rt, ok, to, at }], r.nc = cards or tiles shown, r.hint = the app pointed first.
// Returns one event per pick (and per timeout). A result without picks still gives one event (np: 1), so nothing is dropped silently.
export function buildEvents(b, item, kind, r, env) {
  const [head, a2, a3] = item.split(':');
  const picks = r.picks?.length ? r.picks : [{ n: 1, ok: !!r.correct, ...(r.judged ? {} : { to: 1 }), np: 1 }];
  const mk = (p, o) => ({ ...base(b, { it: item, kd: kind, hint: r.hint && (p.n || 1) === 1, rt: p.rt, at: p.at, n: p.n || 1, ok: p.ok, to: p.to, ...o }), ...(p.np ? { np: 1 } : {}) });
  const out = [];
  if (head === 'spell') {                                   // tiles: build the dictated word
    const e = env.entry(a2), sk = wordSkills(e), k = sk.length, n = r.nc || k;
    const sks = uniq(sk.map(s => [s.id, tileGuess(n, k, sk.filter(x => x.id === s.id).length)]));
    for (const p of picks) {
      const bad = !p.ok && !p.to && p.pl ? sk.map((s, i) => (p.pl[i] !== e.g[i] ? [s.id, p.pl[i] || ''] : null)).filter(Boolean) : [];
      out.push(mk(p, { ev: 'tile', wk: e?.kind, pw: p.to ? null : p.ok ? 'target' : 'tile', nc: n, pl: p.pl, sk: sks, mx: bad, mu: 'g' }));
    }
  } else if (head === 'say') {                              // a grown-up heard the child say the word (opt-in helper mode)
    const e = env.entry(a2), sk = uniq(wordSkills(e).map(s => [s.id, 0.1]));
    for (const p of picks) out.push(mk(p, { ev: 'heard', wk: e?.kind, sk, ...(r.mode === 'machine' ? { src: 'machine' } : {}) }));   // src 'machine': the on-device listener, not a person (learner.js keeps it provisional)
  } else if (head === 'letter' || head === 'bdpq' || head === 'mletter') {   // a letter or sound card for one letter-sound pair
    const s = letterSkill(a2, env), nc = r.nc || 3, sk = s ? [[s, 1 / nc]] : [];
    for (const p of picks) out.push(mk(p, { ev: 'tap', pk: p.id, pw: p.to ? null : p.ok ? 'target' : head === 'mletter' ? 'phoneme' : 'letter', ps: p.pos, nc, sk, mx: !p.ok && !p.to && s ? [[s, p.id]] : [], mu: head === 'mletter' ? 'p' : 'g' }));
  } else if (head === 'oral') {                             // sounds without print: only "first sound" names a letter-sound pair
    const e = env.entry(a3), nc = r.nc || 3;
    const sk = a2 === 'first' && e ? uniq(wordSkills(e).slice(0, 1).map(s => [s.id, 1 / nc])) : [];
    for (const p of picks) out.push(mk(p, { ev: 'tap', pk: p.id, pw: p.to ? null : p.ok ? 'target' : a2 === 'first' ? 'phoneme' : 'word', ps: p.pos, nc, sk, mx: !p.ok && !p.to && sk.length ? [[sk[0][0], p.id]] : [], mu: 'p' }));
  } else if (head === 'namesound' || head === 'heart' || head === 'context') {   // name-or-sound, tricky words: recorded, no letter-sound skill
    for (const p of picks) out.push(mk(p, { ev: 'tap', pk: p.id, pw: p.to ? null : p.ok ? 'target' : 'word', ps: p.pos, nc: r.nc, sk: [] }));
  } else if (r.selfReport) {                                // "I read it right": the learner's own word, never evidence
    const e = env.entry(item);
    for (const p of picks) out.push(mk(p, { ev: 'self', wk: e?.kind, sk: uniq(wordSkills(e).map(s => [s.id, 1])) }));
  } else {                                                  // a word item: the read-and-pick gate
    const e = env.entry(item), L = gateLayout(item, env);
    const sk = uniq(L ? L.sk.map((s, i) => [s.id, 1 / (1 + L.m[i])]) : wordSkills(e).map(s => [s.id, 1]));
    for (const p of picks) {
      const f = !p.ok && !p.to && L ? L.foils.find(x => x.w === p.w) : null;
      out.push(mk(p, { ev: 'tap', wk: e?.kind, pk: p.w, pw: p.to ? null : p.ok ? 'target' : p.cell || null, ps: p.pos, nc: L?.cards || r.nc, sk,
        mx: f && f.one != null ? [[L.sk[f.one].id, f.instead]] : [], mu: 'p' }));
    }
  }
  return out;
}
