// The not-yet-listed lessons (engine/content/pending/, built by tools/build_pending.py) have no audio yet, so no learner may reach them.
// This proves the live lesson path is exactly the 62 Level 1-4 lessons it was, and that nothing from pending/ leaked into the app's data.
import { describe, it, expect } from 'vitest';
import { readFileSync, readdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { join } from 'node:path';
import { LESSONS, lexicon, options } from '../engine/app/src/content.js';
import { COMING, LEVELS, LEVEL_LESSONS } from '../engine/app/src/levels.js';

const C = fileURLToPath(new URL('../engine/content/', import.meta.url));
const json = (...p) => JSON.parse(readFileSync(join(C, ...p), 'utf8'));
const pending = json('pending', 'pending.json');
const range = (n, k) => Array.from({ length: n }, (_, i) => `L${k}.${String(i + 1).padStart(2, '0')}`);
const LIVE_IDS = [...range(14, 1), ...range(14, 2), ...range(18, 3), ...range(16, 4)];

describe('live lesson path is unchanged by the pending lessons', () => {
  it('serves exactly Levels 1-4: 62 lessons, with the ids they always had', () => {
    expect(LESSONS.map((l) => l.id)).toEqual(LIVE_IDS);
    expect(LEVELS).toEqual([2, 3, 4]);
    expect(LEVEL_LESSONS.length).toBe(48);
  });
  it('has no pending lesson id', () => {
    const ids = new Set(LESSONS.map((l) => l.id));
    for (const l of pending.lessons) expect(ids.has(l.id), l.id).toBe(false);
    expect(pending.lessons.length).toBeGreaterThan(0);
    expect(pending.status).toBe('pending-audio');
  });
  it('reads no file from engine/content/pending/: the level bundles are only engine/content/levels/L*.json', () => {
    const bundles = readdirSync(join(C, 'levels'));
    expect(bundles.sort()).toEqual(['L2.json', 'L3.json', 'L4.json']);
    for (const f of bundles) expect(readFileSync(join(C, 'levels', f), 'utf8')).not.toContain('pending-audio');
  });
  it('has none of the words only the pending lessons have, in the lexicon or the tap-gate options', () => {
    const live = new Set();
    for (const f of ['lexicon.json', 'levels/L2.json', 'levels/L3.json', 'levels/L4.json']) {
      const d = json(...f.split('/'));
      Object.keys(d.lexicon || d).forEach((w) => live.add(w));
    }
    const only = Object.keys(pending.lexicon).filter((w) => !live.has(w));
    expect(only.length).toBeGreaterThan(100);
    for (const w of only) {
      expect(lexicon[w], `lexicon ${w}`).toBeUndefined();
      expect(options[w], `options ${w}`).toBeUndefined();
    }
  });
  it('lists none of the pending audio keys as clips the live screens wait for', () => {
    const live = new Set(COMING);
    const own = pending.audioKeys.filter((k) => /^(intro|sen|rule|read):L\d\.\d\d\.\d/.test(k) || k.startsWith('ph:zh:') || k.startsWith('ph:ax:') || k.startsWith('ph:uh-r:'));
    expect(own.length).toBeGreaterThan(50);
    for (const k of own) expect(live.has(k), k).toBe(false);
  });
});
