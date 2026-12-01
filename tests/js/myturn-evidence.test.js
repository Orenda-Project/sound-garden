// My turn results in the weakness record: machine hearing is positive-only evidence and never proof of "knows it" or a reason to call a sound weak.
import { describe, it, expect } from 'vitest';
import { buildEvents } from '../../engine/app/src/evidence.js';
import { applyEvent, emptySkill } from '../../engine/app/src/learner.js';
import { env } from './env.js';

const B = { pid: 'p1', t: 1000, day: '2026-12-01', ss: 7, sit: 'L1.04:A:C', st: 'blend' };
const machine = { judged: true, correct: true, mode: 'machine', picks: [{ n: 1, ok: true, at: 5 }] };
const person = { judged: true, correct: true, mode: 'helper', picks: [{ n: 1, ok: true, at: 5 }] };

describe('a word the on-device listener confirmed', () => {
  it('is a heard event marked src machine, positive, on every sound of the word', () => {
    const [e] = buildEvents(B, 'say:sat', 'say', machine, env);
    expect(e).toMatchObject({ ev: 'heard', src: 'machine', ok: true, wk: 'real' });
    expect(e.sk.map(s => s[0])).toEqual(['s:s', 'a:a', 't:t']);
  });
  it('a person-heard event has no src', () => {
    expect(buildEvents(B, 'say:sat', 'say', person, env)[0].src).toBeUndefined();
  });
  it('moves the estimate up but is never proof of "knows it", and never a heard miss', () => {
    const sk = {};
    applyEvent(sk, buildEvents(B, 'say:sat', 'say', machine, env)[0]);
    const s = sk['p1|a:a'];
    expect(s.by.heard.n).toBe(1);
    expect(s.proof.heard).toBe(false);
    expect(s.heardMiss).toEqual([]);
    const p = {};
    applyEvent(p, buildEvents(B, 'say:sat', 'say', person, env)[0]);
    expect(p['p1|a:a'].proof.heard).toBe(true);
  });
});

describe('"I said it right"', () => {
  it('is a self event and never moves a sound', () => {
    const [e] = buildEvents(B, 'sat', 'say', { selfReport: true, judged: false, picks: [{ n: 1, ok: true, at: 5 }] }, env);
    expect(e.ev).toBe('self');
    const sk = {}; applyEvent(sk, e);
    const s = sk['p1|a:a'];
    expect(s.self.n).toBe(1); expect(s.by.heard.n + s.by.tap.n + s.by.tile.n).toBe(0); expect(s.pL).toBe(emptySkill('p1', 'a:a').pL);
  });
  it('for a single sound it is a self event with no skill', () => {
    const [e] = buildEvents(B, 'mine:s', 'say', { selfReport: true, judged: false, picks: [{ n: 1, ok: true, at: 5 }] }, env);
    expect(e.ev).toBe('self'); expect(e.sk).toEqual([]);
  });
});
