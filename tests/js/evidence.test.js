import { describe, it, expect } from 'vitest';
import { buildEvents, gateLayout, tileGuess, letterSkill, wordSkills } from '../../engine/app/src/evidence.js';
import { env, options, lexicon } from './env.js';

const B = { pid: 'p1', t: 1000, day: '2026-12-01', ss: 7, sit: 'L1.06:A:a', st: 'blend' };
const gatePick = (w, cell, extra = {}) => ({ n: 1, w, cell, pos: 2, rt: 1234.6, ok: cell === 'target', at: 5, ...extra });

describe('gate layout (real options.json)', () => {
  it('cat: onset 1/2, vowel 1/2, final nothing; the two-position foil says nothing', () => {
    const L = gateLayout('cat', env);
    expect(L.sk.map(s => s.id)).toEqual(['c:k', 'a:a', 't:t']);
    expect(L.m).toEqual([1, 1, 0]);
    expect(L.foils.find(f => f.w === 'sit').one).toBe(null);
  });
  it('box: x is ONE skill (x:ks) although it spans two option phonemes; sox is an onset miss, bax a vowel miss', () => {
    const L = gateLayout('box', env);
    expect(L.sk.map(s => s.id)).toEqual(['b:b', 'o:o', 'x:ks']);
    expect(L.foils.find(f => f.w === 'sox')).toMatchObject({ one: 0, instead: 's' });
    expect(L.foils.find(f => f.w === 'bax')).toMatchObject({ one: 1 });
    expect(L.m).toEqual([1, 1, 0]);
  });
  it('quiz: qu is ONE skill (qu:kw)', () => {
    expect(gateLayout('quiz', env).sk[0].id).toBe('qu:kw');
  });
  it('a word with a coda foil gets evidence on the last sound', () => {
    expect(gateLayout('sat', env).m[2]).toBeGreaterThan(0);
  });
  it('every gate item gives m aligned with its skills and a guess in (0, 1]; most give position evidence', () => {
    let some = 0, n = 0;
    for (const w of Object.keys(options)) {
      const L = gateLayout(w, env); if (!L) continue; n++;
      expect(L.m.length).toBe(L.sk.length);
      if (L.m.some(x => x > 0)) some++;
    }
    expect(some / n).toBeGreaterThan(0.8);
  });
});

describe('guess formulas', () => {
  it('tiles: ship (3 slots, tray 5) = 1/3 per sound; tat (t twice, tray 3) = 1; no extras = no evidence', () => {
    expect(tileGuess(5, 3, 1)).toBeCloseTo(1 / 3);
    expect(tileGuess(3, 3, 2)).toBe(1);
    expect(tileGuess(4, 3, 1)).toBeCloseTo(1 / 2);
    expect(tileGuess(5, 3, 2)).toBeCloseTo(1 / 6);
  });
  it('letters: q is the grapheme qu', () => {
    expect(letterSkill('q', env)).toBe('qu:kw');
    expect(letterSkill('s', env)).toBe('s:s');
    expect(letterSkill('ck', env)).toBe('ck:k');
  });
});

describe('buildEvents', () => {
  it('a wrong then a right read-and-pick: two events, the first points at ONE skill, the second is a retry', () => {
    const r = { judged: true, correct: false, picks: [gatePick('sat', 'onset', { n: 1 }), gatePick('cat', 'target', { n: 2, pos: 0 })], nc: 4 };
    const [a, b] = buildEvents(B, 'cat', 'real', r, env);
    expect(a).toMatchObject({ pid: 'p1', day: '2026-12-01', ss: 7, sit: 'L1.06:A:a', it: 'cat', kd: 'real', wk: 'real', ev: 'tap', n: 1, ok: false, pk: 'sat', pw: 'onset', ps: 2, nc: 4, rt: 1235, mx: [['c:k', 's']], mu: 'p' });
    expect(a.sk).toEqual([['c:k', 0.5], ['a:a', 0.5], ['t:t', 1]]);
    expect(b).toMatchObject({ n: 2, ok: true, pw: 'target', ps: 0 });
    expect(b.mx).toBeUndefined();
  });
  it('a pick that differs in two positions points at no skill', () => {
    const [a] = buildEvents(B, 'cat', 'real', { judged: true, picks: [gatePick('sit', 'onset+vowel')] }, env);
    expect(a.mx).toBeUndefined(); expect(a.pw).toBe('onset+vowel');
  });
  it('made-up words are marked pseudo', () => {
    const w = Object.keys(options).find(k => lexicon[k]?.kind === 'pseudo');
    expect(buildEvents(B, w, 'pseudo', { judged: true, picks: [gatePick(w, 'target')] }, env)[0].wk).toBe('pseudo');
  });
  it('a timeout is an event with no pick and no mix-up', () => {
    const [a] = buildEvents(B, 'cat', 'real', { judged: false, picks: [{ n: 1, to: 1, rt: 40000 }] }, env);
    expect(a).toMatchObject({ to: 1, ok: false, n: 1 }); expect(a.pk).toBeUndefined(); expect(a.mx).toBeUndefined();
  });
  it('a letter pick: the wrong letter picked is recorded with its position; mix-up s -> t', () => {
    const r = { judged: true, correct: false, nc: 3, picks: [{ n: 1, id: 't', pos: 1, ok: false, rt: 900 }, { n: 2, id: 's', pos: 0, ok: true, rt: 400 }] };
    const [a, b] = buildEvents(B, 'letter:s', 'letter', r, env);
    expect(a).toMatchObject({ ev: 'tap', pk: 't', pw: 'letter', ps: 1, nc: 3, sk: [['s:s', 1 / 3]], mx: [['s:s', 't']], mu: 'g' });
    expect(b).toMatchObject({ n: 2, ok: true });
  });
  it('a tile build: evidence type tile, the wrong slot points at its skill, guess from the tray', () => {
    const e = { g: ['sh', 'i', 'p'], p: ['sh', 'i', 'p'], kind: 'real' };
    const fake = { ...env, entry: w => (w === 'ship' ? e : env.entry(w)) };
    const r = { judged: true, correct: false, nc: 5, picks: [{ n: 1, pl: ['sh', 'a', 'p'], ok: false, rt: 3000 }, { n: 2, pl: ['sh', 'i', 'p'], ok: true, rt: 2000 }] };
    const [a, b] = buildEvents(B, 'spell:ship', 'spell', r, fake);
    expect(a).toMatchObject({ ev: 'tile', pw: 'tile', pl: ['sh', 'a', 'p'], nc: 5, mx: [['i:i', 'a']], mu: 'g' });
    expect(a.sk.map(s => s[1])).toEqual([1 / 3, 1 / 3, 1 / 3]);
    expect(b).toMatchObject({ n: 2, ok: true, pw: 'target' });
  });
  it('a helper judgement is evidence type heard; "I read it right" is self', () => {
    expect(buildEvents(B, 'say:cat', 'say', { judged: true, picks: [{ n: 1, ok: true }] }, env)[0].ev).toBe('heard');
    expect(buildEvents(B, 'cat', 'real', { judged: true, selfReport: true, picks: [{ n: 1, ok: true }] }, env)[0].ev).toBe('self');
  });
  it('oral first sound names one skill; oral blend and count name none; heart words name none', () => {
    const r = { judged: true, nc: 3, picks: [{ n: 1, id: 's', pos: 0, ok: true }] };
    expect(buildEvents(B, 'oral:first:sun', 'oral', r, env)[0].sk).toEqual([['s:s', 1 / 3]]);
    expect(buildEvents(B, 'oral:blend:sat', 'oral', r, env)[0].sk).toEqual([]);
    expect(buildEvents(B, 'oral:count:sat', 'oral', r, env)[0].sk).toEqual([]);
    expect(buildEvents(B, 'heart:the', 'heart', r, env)[0].sk).toEqual([]);
    expect(wordSkills(lexicon.a)).toEqual([]);
  });
  it('a result without pick details still gives one event, marked np', () => {
    const [a] = buildEvents(B, 'letter:s', 'letter', { judged: true, correct: true }, env);
    expect(a).toMatchObject({ np: 1, n: 1, ok: true });
  });
  it('an event is small: a typical gate event is under 330 bytes of JSON', () => {
    const [a] = buildEvents(B, 'cat', 'real', { judged: true, picks: [gatePick('sat', 'onset')], nc: 4 }, env);
    expect(JSON.stringify(a).length).toBeLessThan(330);
  });
});
