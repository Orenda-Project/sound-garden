import { describe, it, expect } from 'vitest';
import { tokens, judgeHeard, rms, usable, clip, MAX_SECONDS } from './match.js';

describe('tokens', () => {
  it('lower-cases and strips punctuation', () => {
    expect(tokens({ text: 'Cat!' })).toEqual(['cat']);
    expect(tokens('"Pig."')).toEqual(['pig']);
    expect(tokens({ text: "It's a hat, Sam." })).toEqual(["it's", 'a', 'hat', 'sam']);
  });
  it('is empty for nothing', () => {
    expect(tokens(null)).toEqual([]);
    expect(tokens({ text: '' })).toEqual([]);
    expect(tokens({ text: ' ... ' })).toEqual([]);
  });
});

describe('judgeHeard', () => {
  it('confirms the expected word', () => {
    expect(judgeHeard({ text: 'Cat!' }, 'cat')).toBe('expected');
    expect(judgeHeard({ text: 'CAT.' }, 'cat')).toBe('expected');
    expect(judgeHeard({ text: 'I said cat' }, 'cat')).toBe('expected');
    expect(judgeHeard({ text: 'I.' }, 'I')).toBe('expected');
  });
  it('another word is "other", never anything worse', () => {
    expect(judgeHeard({ text: 'Dig.' }, 'dog')).toBe('other');
    expect(judgeHeard({ text: 'Cats' }, 'cat')).toBe('other');
  });
  it('no words is "nothing"', () => {
    expect(judgeHeard({ text: '' }, 'cat')).toBe('nothing');
    expect(judgeHeard(undefined, 'cat')).toBe('nothing');
  });
  it('has exactly three answers and none of them says wrong', () => {
    const all = new Set(['Cat', 'dig', '', 'x y z'].map(t => judgeHeard({ text: t }, 'cat')));
    for (const a of all) expect(['expected', 'other', 'nothing']).toContain(a);
  });
});

describe('usable audio', () => {
  it('silence is not sent to the model', () => {
    expect(usable(new Float32Array(16000))).toBe(false);
    expect(rms(new Float32Array(16000))).toBe(0);
  });
  it('a take with sound is', () => {
    const a = new Float32Array(16000).map((_, i) => Math.sin(i / 10) * 0.2);
    expect(usable(a)).toBe(true);
  });
  it('too short is not', () => {
    expect(usable(new Float32Array(100).fill(0.5))).toBe(false);
    expect(usable(null)).toBe(false);
  });
  it('is cut at the limit', () => {
    expect(clip(new Float32Array(16000 * (MAX_SECONDS + 3))).length).toBe(16000 * MAX_SECONDS);
    expect(clip(new Float32Array(16000)).length).toBe(16000);
  });
});
