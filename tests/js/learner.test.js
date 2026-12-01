import { describe, it, expect } from 'vitest';
import { TUNING, emptySkill, applyEvent, foldEvents, classify, patternedSessions, updatesOf } from '../../engine/app/src/learner.js';

// small event factory: a first-try tap on the skill c:k with the given luck-guess
let seq = 0;
const ev = (o = {}) => ({ pid: 'p', t: ++seq, day: '2026-12-01', ss: 1, sit: 's', st: 'x', it: 'cat', kd: 'real', wk: 'real', ev: 'tap', n: 1, ok: true, sk: [['c:k', 0.5]], ps: 0, ...o });
const run = (events, start = {}) => foldEvents(start, events);
const sk = (s, id = 'c:k') => s[`p|${id}`];
const days = n => Array.from({ length: n }, (_, i) => `2026-12-0${i + 1}`);

describe('which answers count', () => {
  it('only a first try changes the estimate; a later try is a retry with weight 0', () => {
    const s = run([ev({ ok: false, mx: [['c:k', 's']] }), ev({ n: 2, ok: true })]);
    expect(sk(s).by.tap.n).toBe(1); expect(sk(s).by.tap.k).toBe(0); expect(sk(s).retries).toBe(1);
  });
  it('a timeout counts for nothing', () => { expect(run([ev({ to: 1, ok: false })])['p|c:k']).toBeUndefined(); });
  it('an item that cannot tell (guess 1) says nothing; tiles with guess 1/2 say nothing, tiles with 1/3 count', () => {
    expect(run([ev({ sk: [['c:k', 1]] })])['p|c:k']).toBeUndefined();
    expect(run([ev({ ev: 'tile', sk: [['c:k', 0.5]] })])['p|c:k']).toBeUndefined();
    expect(sk(run([ev({ ev: 'tile', sk: [['c:k', 1 / 3]] })])).by.tile.n).toBe(1);
  });
  it('self never moves a sound', () => {
    const s = run([ev({ ev: 'self' })]); expect(sk(s).self.n).toBe(1); expect(sk(s).pL).toBe(TUNING.prior); expect(sk(s).by.tap.n).toBe(0);
  });
  it('a wrong pick lowers only the skill it points at; a two-position miss lowers none', () => {
    const e = ev({ ok: false, sk: [['c:k', 0.5], ['a:a', 0.5]], mx: [['c:k', 's']] });
    const s = run([e]); expect(sk(s).pL).toBeLessThan(TUNING.prior + TUNING.learn); expect(sk(s, 'a:a')).toBeUndefined();
    expect(run([ev({ ok: false, sk: [['c:k', 0.5], ['a:a', 0.5]] })])).toEqual({});
  });
  it('a harder guess (1/3) moves the estimate more than an easier one (1/2)', () => {
    const hard = sk(run([ev({ sk: [['c:k', 1 / 3]] })])).pL, easy = sk(run([ev({ sk: [['c:k', 1 / 2]] })])).pL;
    expect(hard).toBeGreaterThan(easy);
  });
  it('a right answer after the app pointed at it, and the oral first-sound pick, count as nothing for now', () => {
    expect(run([ev({ hint: 1 })])['p|c:k']).toBeUndefined();
    expect(run([ev({ it: 'oral:first:cat' })])['p|c:k']).toBeUndefined();
  });
  it('a wrong first try remembers what was picked instead', () => {
    const s = run([ev({ ok: false, mx: [['c:k', 's']] }), ev({ ok: false, mx: [['c:k', 's']] }), ev({ ok: false, mx: [['c:k', 't']] })]);
    expect(sk(s).mix.s.n).toBe(2); expect(sk(s).mix.t.n).toBe(1);
  });
  it('real and made-up words are counted apart', () => {
    const s = run([ev({ wk: 'real' }), ev({ wk: 'pseudo', it: 'taf' }), ev({ wk: 'pseudo', it: 'nid', ok: false, mx: [['c:k', 'x']] })]);
    expect(sk(s).real).toEqual({ n: 1, k: 1 }); expect(sk(s).madeUp).toEqual({ n: 2, k: 1 });
  });
});

describe('the three states', () => {
  const wrong = (day, ss = 1) => ev({ ok: false, mx: [['c:k', 's']], day, ss });
  it('nothing seen = not met', () => { expect(classify(emptySkill('p', 'c:k'))).toMatchObject({ state: 'notMet', why: 'unseen' }); });
  it('four first tries are too few; five on one day are not enough; five on two days with a low estimate = still growing', () => {
    expect(classify(sk(run([1, 2, 3, 4].map(() => wrong('2026-12-01'))))).why).toBe('few-tries');
    expect(classify(sk(run([1, 2, 3, 4, 5].map(() => wrong('2026-12-01'))))).why).toBe('one-day-only');
    const s = sk(run([wrong('2026-12-01'), wrong('2026-12-01'), wrong('2026-12-01'), wrong('2026-12-02'), wrong('2026-12-02')]));
    expect(classify(s)).toMatchObject({ state: 'growing', n: 5, days: 2 });
  });
  it('real-word taps alone never make "knows it", however many and however many days', () => {
    const s = sk(run(days(4).flatMap(d => [1, 2, 3].map(() => ev({ day: d, wk: 'real' })))));
    expect(s.pL).toBeGreaterThan(0.9);
    expect(classify(s)).toMatchObject({ state: 'notMet', why: 'no-made-up-or-tile-proof' });
  });
  it('a right made-up word on a later day than it was taught = knows it; the same day is not enough', () => {
    const taught = e => { const s = run(e); sk(s).taughtDay = '2026-12-01'; return sk(s); };
    const base = [1, 2, 3].map(() => ev({ day: '2026-12-01' }));
    expect(classify(taught([...base, ev({ day: '2026-12-01', wk: 'pseudo' })])).state).toBe('notMet');
    expect(classify(taught([...base, ev({ day: '2026-12-02', wk: 'pseudo' })]))).toMatchObject({ state: 'knows' });
  });
  it('a tile build (guess 1/3) on a later day also proves it', () => {
    const s = run([ev({ day: '2026-12-01' }), ev({ day: '2026-12-01' }), ev({ day: '2026-12-02', ev: 'tile', wk: 'real', sk: [['c:k', 1 / 3]] })]);
    sk(s).taughtDay = '2026-12-01'; expect(classify(sk(s)).state).toBe('knows');
  });
  it('a person-heard miss on two different days makes it still growing even when the estimate is high', () => {
    const s = run([...days(2).flatMap(d => [1, 2, 3].map(() => ev({ day: d }))), ...days(2).map(d => ev({ day: d, ev: 'heard', ok: false, sk: [['c:k', 0.1]] }))]);
    expect(sk(s).heardMiss.length).toBe(2);
    expect(classify(sk(s)).state).toBe('growing');
  });
  it('growing wins over knows when the estimate has dropped again', () => {
    const s = run([ev({ day: '2026-12-01' }), ev({ day: '2026-12-02', wk: 'pseudo' }), ...[3, 4, 5, 6, 7, 8].map(d => ev({ day: `2026-12-0${d}`, ok: false, mx: [['c:k', 's']] }))]);
    sk(s).taughtDay = '2026-12-01'; expect(classify(sk(s)).state).toBe('growing');
  });
});

describe('patterned tapping', () => {
  const taps = (positions, rightEvery, ss) => positions.map((p, i) => ev({ ps: p, ss, ok: i % rightEvery === 0, mx: i % rightEvery === 0 ? undefined : [['c:k', 's']] }));
  it('14 of the last 20 taps in one place and under 60% right: that sitting counts nothing from taps', () => {
    const e = taps(Array(20).fill(0), 2, 1);   // all at position 0, 50% right
    expect([...patternedSessions(e)]).toEqual([1]);
    const s = run(e); expect(sk(s).by.tap.n).toBe(0); expect(sk(s).pL).toBe(TUNING.prior); expect(sk(s).mix.s.n).toBe(10);   // nothing counted or moved; what was picked instead is still noted
  });
  it('the same taps spread over positions, or right 60% of the time, are not flagged', () => {
    expect(patternedSessions(taps(Array.from({ length: 20 }, (_, i) => i % 4), 2, 1)).size).toBe(0);
    expect(patternedSessions(taps(Array(20).fill(0), 1, 1)).size).toBe(0);   // all right in one place: the guard misses this (it only catches inaccurate ones)
  });
  it('another sitting is not affected', () => {
    const e = [...taps(Array(20).fill(0), 2, 1), ev({ ss: 2 })];
    expect(sk(run(e)).by.tap.n).toBe(1);
  });
});

describe('folding', () => {
  it('folding all at once = folding one at a time (the skill record is a cache of the events)', () => {
    const e = Array.from({ length: 12 }, (_, i) => ev({ day: `2026-12-0${1 + (i % 3)}`, ok: i % 3 !== 0, mx: i % 3 === 0 ? [['c:k', 's']] : undefined, wk: i % 4 === 0 ? 'pseudo' : 'real' }));
    const inc = {}; for (const x of e) applyEvent(inc, x);
    expect(inc).toEqual(run(e));
  });
  it('folding does not change its input, and rolled-up history can be the starting point', () => {
    const first = [1, 2, 3].map(() => ev()), rest = [4, 5].map(() => ev({ day: '2026-12-02' }));
    const rolled = run(first), copy = structuredClone(rolled);
    const all = foldEvents(rolled, rest);
    expect(rolled).toEqual(copy);
    expect(all).toEqual(run([...first, ...rest]));
  });
  it('TUNING is frozen: no code can change a tuning number at run time', () => {
    expect(Object.isFrozen(TUNING)).toBe(true); expect(Object.isFrozen(TUNING.growing)).toBe(true);
    expect(() => { 'use strict'; TUNING.prior = 0.5; }).toThrow();
  });
  it('updatesOf is the single place an event becomes evidence', () => {
    expect(updatesOf(ev())).toEqual([{ id: 'c:k', correct: true, g: 0.5, w: 1, bucket: 'tap' }]);
    expect(updatesOf(ev({ n: 2 }))).toEqual([]);
  });
});
