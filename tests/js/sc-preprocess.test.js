// CRITIC-1 gap #1, as a test: the in-browser preprocessing (trim, 100 ms floor) versus the scorer's path, on real recordings with synthetic room and gain.
// The numbers asserted are what tools/sc_preprocess_report.mjs printed when this was written. They are bounds on THESE 6 sound clips and 1 word; they are not
// a claim about children, phones or rooms. Run `node tools/sc_preprocess_report.mjs` for the table.
import { describe, it, expect } from 'vitest';
import { compare } from './sc-preprocess-lib.js';

const rows = compare();
const sounds = rows.filter(r => r.sound), word = rows.filter(r => !r.sound);

describe('in-browser preprocessing against the scored path', () => {
  it('compares every take of every fixture, and every take has something to check', () => {
    expect(rows.length).toBe(44);   // 11 clips x 4 kinds of take
    expect(rows.every(r => r.keptMs !== null)).toBe(true);
  });
  it('moves the probability of the asked sound by at most 0.2 on the sound clips (it does move it: the trim is a real change, not a no-op)', () => {
    const d = sounds.map(r => r.diff);
    expect(Math.max(...d)).toBeLessThan(0.2);
    expect(Math.max(...d)).toBeGreaterThan(0.05);   // the largest case (a held "ay" cropped at a different place) is visible, so this test cannot pass on a no-op
  });
  it('flips the "heard" decision on 5 of the 40 sound-clip takes, all within 0.07 of the sound\'s threshold (3 "b" takes at 0.01, "p" on a low-gain phone at 0.065)', () => {
    const flips = sounds.filter(r => r.heardScored !== null && r.heardBrowser !== r.heardScored);
    expect(flips.length).toBe(5);   // there are flips: reported, not hidden. They are heard -> not heard here; the other direction would be a false "I heard it"
    for (const r of flips) { expect(Math.abs(r.pScored - r.threshold)).toBeLessThan(0.07); expect(r.heardScored).toBe(true); }
  });
  it('keeps most of the sounding part of a sound clip (at least half) and never makes the top-1 sound different on these 10 clips', () => {
    for (const r of sounds) { expect(r.overlap).toBeGreaterThanOrEqual(0.5); expect(r.top1Same).toBe(true); }
  });
  it('is NOT safe for a whole word: the trim keeps under a third of "sat" and the answer changes. The checker is only ever used for single sounds', () => {
    for (const r of word.filter(r => r.take !== 'cheapMic')) { expect(r.overlap).toBeLessThan(0.35); expect(r.top1Same).toBe(false); }
  });
});
