import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import { env as base, lexicon, options, g2p } from './env.js';
import { makeSplitter } from '../../engine/app/src/sayit-split.js';
import { buildProfile, filterMachine, mixOf, groups, reason, topSentences, shareText, countsLine, apartLine, BANNED, labelOf } from '../../engine/app/src/helper/profile.js';
import { pickSounds, contrastFor, wordsFor, storyFor, planSession, stepBackFor, noteRun, activeStepBacks } from '../../engine/app/src/helper/plan.js';

const clips = JSON.parse(fs.readFileSync(new URL('../../engine/content/audio_index.json', import.meta.url), 'utf8')).clips;
const hasClip = k => !!clips[k];
const entry = w => lexicon[w] || lexicon[w.toLowerCase()];
const S = makeSplitter({ entry, g2p, hasClip });
const ORDER = ['s', 'a', 't', 'p', 'i', 'n', 'm', 'd'].map(g => `${g}:${g2p[g]}`);
const mkEnv = (taught, extra = {}) => { const set = new Set(taught); return { g2p, lexicon, options, hasClip, taught: set, order: ORDER, annotate: w => S.annotate(S.fromWord(w), set), stories: [], ...extra }; };

// ---- hand-built events (the record's own shape; see evidence.js) ----
let seq = 0;
const ev = (o = {}) => { const e = { pid: 'p', t: ++seq, day: '2026-12-01', sit: 's', st: 'x', it: 'letter:a', kd: 'letter', ev: 'tap', n: 1, ok: true, sk: [['a:' + g2p.a, 1 / 3]], ps: seq % 3, nc: 3, ...o }; return { ss: e.day + ':' + (seq % 4), ...e }; };   // positions and sittings vary, so the tapping-pattern guard stays quiet
const A = `a:${g2p.a}`, I = `i:${g2p.i}`;
// a learner who keeps picking "i" for the sound of a, over three days; and gets i right
const missA = day => ev({ day, ok: false, pk: 'i', pw: 'letter', mx: [[A, 'i']], mu: 'g' });
const okA = day => ev({ day });
const day3 = ['2026-11-28', '2026-11-29', '2026-11-30'];
const growingA = () => [...day3.flatMap(d => [missA(d), missA(d), okA(d)]), ev({ day: '2026-12-01', ok: false, pk: 'i', pw: 'letter', mx: [[A, 'i']], mu: 'g' })];
const machine = (o = {}) => ev({ it: 'say:cat', kd: 'say', ev: 'heard', src: 'machine', sk: [[`c:${g2p.c}`, 0.1], [A, 0.1], [`t:${g2p.t}`, 0.1]], ...o });
const taught = { [A]: '2026-11-20', [I]: '2026-11-22', [`t:${g2p.t}`]: '2026-11-20' };
const prof = (events, extra = {}) => buildProfile({ events, taught, order: ORDER, ...extra });
const by = (p, id) => p.sounds.find(s => s.skill === id);

describe('the profile: three groups and plain counts', () => {
  it('puts a sound that keeps getting mixed up in "still growing", with its counts, days and wrong option', () => {
    const p = prof(growingA()), s = by(p, A);
    expect(s.state).toBe('growing');
    expect(s.tries).toBe(10); expect(s.right).toBe(3); expect(s.days).toBe(4);
    expect(countsLine(s)).toBe('right 3 of 10, on 4 days');
    expect(s.mix[0]).toMatchObject({ instead: 'i', mu: 'g', n: 7 });
    expect(reason(s, g2p)).toContain('‘i’');
  });
  it('a taught sound with no answers is "not met yet", not hidden; a sound never taught nor seen is not listed', () => {
    const p = prof(growingA()), s = by(p, I);
    expect(s.state).toBe('notMet'); expect(s.why).toBe('taught-no-evidence-yet');
    expect(p.sounds.find(x => x.skill === `z:${g2p.z}`)).toBeUndefined();
  });
  it('"knows it" needs a made-up word, a built word or a person, on a later day', () => {
    const evs = [ev({ day: '2026-11-21', ev: 'tile', sk: [[A, 1 / 3]], it: 'spell:sat', wk: 'real' }), ...[21, 22, 23, 24, 25].map(d => ev({ day: `2026-11-${d}`, ev: 'tile', it: 'spell:pat', wk: 'real', sk: [[A, 1 / 3]] }))];
    const s = by(prof(evs), A);
    expect(s.state).toBe('knows'); expect(s.why).toBe('proof-on-a-later-day');
  });
  it('real and made-up words are counted apart', () => {
    const evs = [ev({ wk: 'real', it: 'sat', sk: [[A, 0.5]] }), ev({ wk: 'pseudo', it: 'sap', sk: [[A, 0.5]], day: '2026-12-02' }), ev({ wk: 'pseudo', it: 'sab', sk: [[A, 0.5]], ok: false, mx: [[A, 'e']], mu: 'p' })];
    const s = by(prof(evs), A);
    expect(apartLine(s)).toBe('Real words 1 of 1 · Made-up words 1 of 2');
  });
  it('a new learner has no tries and gets the empty-state sentences', () => {
    const p = prof([], { taught: {} });
    expect(p.tries).toBe(0);
    expect(topSentences(p, 'Amna', g2p)[0]).toBe('Amna has not answered any questions yet.');
  });
  it('the top sentences say what to practise next, in two or three plain sentences', () => {
    const t = topSentences(prof(growingA()), 'Amna', g2p);
    expect(t.length).toBeGreaterThanOrEqual(2); expect(t.length).toBeLessThanOrEqual(3);
    expect(t.join(' ')).toContain('Next, practise ‘a’');
    expect(t.join(' ')).toContain('‘a’ and ‘i’ are getting mixed up');
  });
  it('when nothing is growing the top says nothing needs extra practice', () => {
    expect(topSentences(prof([ev(), ev({ day: '2026-12-02' })]), 'Amna', g2p).join(' ')).toContain('Nothing needs extra practice');
  });
});

describe('kind words only', () => {
  it('no template, reason or shared text uses a banned word', () => {
    const p = prof(growingA());
    const all = ['proof-on-a-later-day', 'low-estimate', 'person-heard-misses', 'taught-no-evidence-yet', 'few-tries', 'one-day-only', 'no-made-up-or-tile-proof', 'no-later-day-pass', 'not-yet-sure', 'x']
      .map(why => reason({ why, mix: by(p, A).mix }, g2p)).concat(reason({ why: 'low-estimate', mix: [] }, g2p), topSentences(p, 'Amna', g2p, { [A]: `s:${g2p.s}` }), topSentences(prof([], { taught: {} }), 'Amna', g2p), [shareText('Amna', p, g2p, { [A]: `s:${g2p.s}` }, { [A]: 'cat' })]);
    for (const t of all) expect(t, t).not.toMatch(BANNED);
  });
});

describe('machine hearing is provisional (PLAN-v6 3.5)', () => {
  it('a machine-only misreading note changes nothing: no still-growing sound, no mix-up, no machine flag', () => {
    const evs = [...[1, 2, 3, 4, 5].map(i => machine({ day: `2026-11-0${i}`, ok: false })), okA('2026-11-01'), okA('2026-11-02')];
    const clean = prof([okA('2026-11-01'), okA('2026-11-02')]);
    const p = prof(evs);
    expect(p.sounds.filter(s => s.state === 'growing')).toEqual([]);
    expect(by(p, A).machine).toBe(false); expect(by(p, A).pL).toBeCloseTo(by(clean, A).pL, 10);
    expect(filterMachine(evs).filter(e => e.src === 'machine')).toEqual([]);
  });
  it('a machine misreading is kept only with a miss from the learner\'s own taps on the same sound, and only for that sound', () => {
    const evs = [missA('2026-11-30'), machine({ day: '2026-12-01', ok: false })];
    const kept = filterMachine(evs).filter(e => e.src === 'machine');
    expect(kept).toHaveLength(1); expect(kept[0].sk.map(s => s[0])).toEqual([A]);
  });
  it('a machine right reading is positive evidence and is kept', () => {
    expect(filterMachine([machine({ ok: true })])).toHaveLength(1);
  });
  it('after "It was right" twice (trust 0) the machine evidence for that sound is ignored, taps stay', () => {
    const evs = [missA('2026-11-30'), machine({ ok: false }), machine({ ok: true })];
    const out = filterMachine(evs, { [A]: 0 });
    expect(out.filter(e => e.src === 'machine' && e.sk.some(x => x[0] === A))).toEqual([]); expect(out.filter(e => !e.src)).toHaveLength(1);
  });
  it('trust 0.5 needs the learner\'s own misses on two different days', () => {
    const one = [missA('2026-11-30'), machine({ ok: false })], two = [missA('2026-11-29'), missA('2026-11-30'), machine({ ok: false })];
    expect(filterMachine(one, { [A]: 0.5 }).some(e => e.src === 'machine')).toBe(false);
    expect(filterMachine(two, { [A]: 0.5 }).some(e => e.src === 'machine')).toBe(true);
  });
  it('mix-ups come from taps and tiles only', () => { expect(mixOf([machine({ ok: false, mx: [[A, 'e']], mu: 'p' })], A)).toEqual([]); });
  it('a confirmed machine note flags the sound so the report can offer "It was right"', () => {
    const p = prof([...growingA(), machine({ day: '2026-12-01', ok: false })]);
    expect(by(p, A).machine).toBe(true);
  });
});

describe('picking the sounds', () => {
  it('only still-growing sounds; the one with the most recorded wrong picks first; at most two', () => {
    const T = `t:${g2p.t}`;
    const evs = [...growingA(), ...day3.flatMap(d => [1, 2].map(() => ev({ day: d, it: 'letter:t', ok: false, sk: [[T, 1 / 3]], mx: [[T, 'p']], mu: 'g' }))), ...[1, 2, 3].map(() => ev({ day: '2026-12-01', it: 'letter:t', ok: false, sk: [[T, 1 / 3]], mx: [[T, 'p']], mu: 'g' })), ev({ day: '2026-12-01', ok: true, it: 'letter:i', sk: [[I, 1 / 3]] }), ev({ day: '2026-12-02', ok: true, it: 'letter:i', sk: [[I, 1 / 3]] })];
    const p = prof(evs); const picks = pickSounds(p, null, '2026-12-03', mkEnv(['s', 'a', 't', 'i', 'p']));
    expect(picks.map(x => x.skill)).toEqual([T, A]);   // t: 9 recorded wrong picks, a: 7; i (right) is not growing
    expect(picks.every(x => p.sounds.find(s => s.skill === x.skill).state === 'growing')).toBe(true);
    expect(pickSounds(prof([ev(), ev({ day: '2026-12-02' })]), null, '2026-12-03', mkEnv(['s', 'a', 't']))).toEqual([]);
  });
  it('steps back to the sound taught just before it when helper rounds on two earlier days did not land', () => {
    const e = mkEnv(['s', 'a', 't', 'p', 'i']), st = { runs: [{ day: '2026-11-30', skill: `i:${g2p.i}` }, { day: '2026-12-01', skill: `i:${g2p.i}` }] };
    expect(stepBackFor(`i:${g2p.i}`, st, '2026-12-02', ORDER, e.taught)).toBe(`p:${g2p.p}`);
    expect(stepBackFor(`i:${g2p.i}`, st, '2026-12-01', ORDER, e.taught)).toBeNull();   // today's round does not count as an earlier day
    expect(stepBackFor(`i:${g2p.i}`, { runs: [st.runs[0]] }, '2026-12-02', ORDER, e.taught)).toBeNull();
  });
  it('records a round and reports the step-back only while the sound is still growing', () => {
    const s = noteRun(null, '2026-12-02', [{ skill: `p:${g2p.p}`, forSkill: A, stepBack: true }]);
    expect(s.runs).toEqual([{ day: '2026-12-02', skill: A, back: true }]); expect(s.stepBacks).toEqual({ [A]: `p:${g2p.p}` });
    expect(Object.keys(activeStepBacks(s, prof(growingA())))).toEqual([A]);
    expect(Object.keys(activeStepBacks(s, prof([ev(), ev({ day: '2026-12-02' })])))).toEqual([]);
  });
});

describe('review fixes', () => {
  const L105 = mkEnv(['s', 'a', 't', 'p', 'i', 'n', 'm', 'd']);   // a learner at L1.05: c, z and g are not taught yet
  it('a contrast is offered only from taught letters: a recorded /k/ must not offer c, a recorded z must not offer z', () => {
    expect(contrastFor(A, [{ instead: g2p.c, mu: 'p', n: 3, day: 'd' }], L105)).toBeNull();
    expect(contrastFor(A, [{ instead: 'z', mu: 'g', n: 3, day: 'd' }], L105)).toBeNull();
    expect(contrastFor(A, [{ instead: 'z', mu: 'g', n: 3, day: 'd' }, { instead: 'i', mu: 'g', n: 1, day: 'd' }], L105)).toEqual({ a: 'a', b: 'i' });
  });
  it('a step-back lasts one session: the next session is the sound itself, with its contrast, and the note clears', () => {
    const e = mkEnv(['s', 'a', 't', 'p', 'i', 'n']), p = prof(growingA());
    let st = { runs: [{ day: '2026-11-30', skill: A }, { day: '2026-12-01', skill: A }], stepBacks: {} };
    const s1 = planSession(p, st, '2026-12-02', e);
    expect(s1.picks[0]).toMatchObject({ skill: `s:${g2p.s}`, forSkill: A, stepBack: true });
    st = noteRun(st, '2026-12-02', s1.picks);
    expect(Object.keys(activeStepBacks(st, p))).toEqual([A]);              // the report still says it between the two sessions
    const s2 = planSession(p, st, '2026-12-03', e);
    expect(s2.picks[0]).toMatchObject({ skill: A, forSkill: A, stepBack: false });
    expect(s2.steps.some(x => x.type === 'contrast' && x.skill === A)).toBe(true);
    st = noteRun(st, '2026-12-03', s2.picks);
    expect(Object.keys(activeStepBacks(st, p))).toEqual([]);               // cleared once the learner has done it
    expect(planSession(p, st, '2026-12-04', e).picks[0].stepBack).toBe(false);   // and it does not slide back at once
  });
});

describe('the steps', () => {
  const E = mkEnv(['s', 'a', 't', 'p', 'i', 'n']);
  it('contrast pair = the sound and the option the learner actually picked instead', () => {
    expect(contrastFor(A, by(prof(growingA()), A).mix, E)).toEqual({ a: 'a', b: 'i' });
  });
  it('a recorded sound id (read-and-pick) is mapped to a letter that has that sound; no recorded wrong option means no contrast', () => {
    const m = [{ instead: g2p.i, mu: 'p', n: 2, day: 'd' }];
    expect(labelOf(m[0], g2p)).toBe('i'); expect(contrastFor(A, m, E)).toEqual({ a: 'a', b: 'i' });
    expect(contrastFor(A, [], E)).toBeNull();
  });
  it('words use the sound, only taught sounds, and have a whole-word clip; real words first', () => {
    const w = wordsFor(A, E);
    expect(w.length).toBeGreaterThan(3);
    for (const x of w) { expect(hasClip(`w:${x.w}`)).toBe(true); expect(entry(x.w).g.every(g => E.taught.has(g))).toBe(true); expect(entry(x.w).g).toContain('a'); }
    expect(w[0].kind).toBe('real');
    expect(w.some(x => entry(x.w).g.includes('o'))).toBe(false);
  });
  it('a word with a sound that is not taught yet is never offered', () => {
    expect(wordsFor(A, mkEnv(['s', 'a'])).every(x => entry(x.w).g.every(g => g === 's' || g === 'a'))).toBe(true);
  });
  it('a story is offered only if it uses the sound, every word is a taught pattern, and it has audio', () => {
    const ok = { lid: 'L1.x', text: 'Pat sat. A pin sat.', clips: ['read:L1.05:A:0'], hearts: new Set(['a']) };
    const usesOther = { lid: 'L1.y', text: 'Pip sits. Nin nips.', clips: ['read:L1.05:A:0'], hearts: new Set() };
    const noAudio = { ...ok, lid: 'L1.z', clips: ['read:none'] };
    const bad = { ...ok, lid: 'L1.w', text: 'The dog sat.' };
    expect(storyFor(A, { ...E, stories: [bad, noAudio, usesOther, ok] })).toEqual({ lid: 'L1.x' });
    expect(storyFor(A, { ...E, stories: [bad, noAudio, usesOther] })).toBeNull();
  });
  it('a hand-built profile gives a session: hear, contrast, build 3, read 2, then the story offer', () => {
    const story = { lid: 'L1.x', text: 'Pat sat. A pin sat.', clips: ['read:L1.05:A:0'], hearts: new Set(['a']) };
    const plan = planSession(prof(growingA()), null, '2026-12-02', { ...E, stories: [story] });
    const kinds = plan.steps.map(s => s.type);
    expect(kinds.slice(0, 2)).toEqual(['hear', 'contrast']);
    expect(kinds.filter(k => k === 'build')).toHaveLength(3); expect(kinds.filter(k => k === 'read')).toHaveLength(2);
    expect(plan.story).toEqual({ lid: 'L1.x' });
    expect(plan.steps.every(s => s.skill === A)).toBe(true);
    for (const s of plan.steps.filter(s => s.type === 'read')) expect(options[s.word]).toBeTruthy();
  });
  it('two sounds share the session: one build and one read each', () => {
    const T = `t:${g2p.t}`;
    const evs = [...growingA(), ...day3.flatMap(d => [1, 2].map(() => ev({ day: d, it: 'letter:t', ok: false, sk: [[T, 1 / 3]], mx: [[T, 'p']], mu: 'g' }))), ...[1, 2, 3].map(() => ev({ day: '2026-12-01', it: 'letter:t', ok: false, sk: [[T, 1 / 3]], mx: [[T, 'p']], mu: 'g' }))];
    const plan = planSession(prof(evs), null, '2026-12-02', E), k = plan.steps.map(s => s.type);
    expect(plan.picks).toHaveLength(2); expect(k.filter(x => x === 'build')).toHaveLength(2); expect(k.filter(x => x === 'read')).toHaveLength(2);
  });
  it('a step with no clip is skipped, not invented', () => {
    const none = planSession(prof(growingA()), null, '2026-12-02', { ...E, hasClip: () => false });
    expect(none.steps).toEqual([]);
    const noSound = planSession(prof(growingA()), null, '2026-12-02', { ...E, hasClip: k => k.startsWith('w:') });
    expect(noSound.steps.some(s => s.type === 'hear' || s.type === 'contrast')).toBe(false); expect(noSound.steps.some(s => s.type === 'build')).toBe(true);
  });
  it('a stepped-back session practises the earlier sound and does not borrow the later sound\'s mix-up', () => {
    const st = { runs: [{ day: '2026-11-30', skill: A }, { day: '2026-12-01', skill: A }] };
    const plan = planSession(prof(growingA()), st, '2026-12-02', E);
    expect(plan.picks[0]).toMatchObject({ skill: `s:${g2p.s}`, forSkill: A, stepBack: true });
    expect(plan.steps.some(s => s.type === 'contrast')).toBe(false);
  });
  it('the groups helper keeps the three groups in order', () => { expect(Object.keys(groups(prof(growingA())))).toEqual(['knows', 'growing', 'notMet']); });
});
