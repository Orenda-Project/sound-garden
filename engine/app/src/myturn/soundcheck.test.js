// The sound checker's page side and its switch, with a fake store and a fake worker (no browser): what it may load, when, and that its only output is "heard".
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { CHECKABLE, canCheck } from './sc-sounds.js';
import fs from 'node:fs';
import { thresholds, cfg } from '../../../../tests/js/sc-fixtures.js';

let dbStore = {};
vi.mock('../db.js', () => ({ setting: async (k, v) => (v === undefined ? dbStore[k] : (dbStore[k] = v)) }));
globalThis.location = { search: '', href: 'http://localhost/' };

const { makeChecker } = await import('./soundcheck.js');
const { soundCheckOn, listenOn, SETTING, SOUND_CHECK } = await import('./flag.js');

describe('the list of sounds', () => {
  it('is exactly the ten ROUND-2 confirmable sounds, and agrees with the thresholds file the numbers came from', () => {
    expect([...CHECKABLE].sort()).toEqual(['aw', 'ay', 'b', 'ey', 'h', 'p', 'sh', 'v', 'w', 'y']);
    const confirm = Object.entries(thresholds.sounds).filter(([, v]) => v.confirm).map(([k]) => k).sort();
    expect(confirm).toEqual([...CHECKABLE].sort());
    for (const k of CHECKABLE) { expect(cfg.keys).toContain(k); expect(thresholds.sounds[k].threshold).toBeGreaterThan(0); }
  });
  it('canCheck is false for every other sound the course teaches', () => {
    for (const k of cfg.keys.filter(k => !CHECKABLE.includes(k))) expect(canCheck(k)).toBe(false);
  });
});

describe('the switch', () => {
  beforeEach(() => { dbStore = {}; });
  it('is off on a fresh device', async () => { expect(await soundCheckOn()).toBe(false); });
  it('is off when only it is ticked and listening is not (a grown-up who turns listening off turns it off with it)', async () => {
    dbStore[SOUND_CHECK] = true; expect(await soundCheckOn()).toBe(false);
    dbStore[SETTING] = false; expect(await soundCheckOn()).toBe(false);
  });
  it('is on only with listening on AND its own box ticked', async () => {
    dbStore[SETTING] = true; expect(await soundCheckOn()).toBe(false);   // listening alone does not switch it on
    dbStore[SOUND_CHECK] = true; expect(await soundCheckOn()).toBe(true);
    expect(await listenOn()).toBe(true);
  });
});

function fakes(over = {}) {
  const calls = { install: 0, readAll: 0, spawn: 0, run: 0, marks: [], pcm: 0 };
  let kept = false;
  const store = { installed: async () => kept, install: async () => { calls.install++; kept = true; }, readAll: async () => { calls.readAll++; return { 'sound_checker.onnx': new ArrayBuffer(8), 'mel_config.json': new ArrayBuffer(8) }; } };
  const probs = over.probs || (() => { const p = new Array(43).fill(0.001); return p; });
  const spawn = () => {
    calls.spawn++;
    const w = { terminate() {}, postMessage(m) {
      if (m.type === 'init') return setTimeout(() => w.onmessage({ data: { id: m.id, type: 'ready', keys: cfg.keys } }));
      calls.run++; if (over.hang) return;
      setTimeout(() => w.onmessage({ data: { id: m.id, type: 'result', p: over.p === undefined ? probs() : over.p } }));
    } };
    return w;
  };
  const take = (n = 16000) => ({ pcm: async () => { calls.pcm++; return n ? new Float32Array(n) : null; } });
  const chk = makeChecker({ store, spawn, mark: (t, d) => calls.marks.push([t, d]), limits: () => over.limits || { init: 500, run: 500 } });
  return { calls, chk, take };
}
const withP = (key, v) => () => { const p = new Array(43).fill(0.001); p[cfg.keys.indexOf(key)] = v; return p; };

describe('check', () => {
  it('for a sound that is not on the list does nothing at all: no recording read, no file fetched, no worker', async () => {
    const f = fakes();
    for (const pid of ['s', 'a', 'o', 'm', 'n', 'ng', 'f', 'dh', 'j', 'ch', 'ow']) expect(await f.chk.check(f.take(), pid)).toBeNull();
    expect(f.calls).toMatchObject({ install: 0, readAll: 0, spawn: 0, run: 0, pcm: 0 });
  });
  it('says true ("heard it") when the probability of the asked sound reaches that sound\'s threshold, and notes it', async () => {
    const f = fakes({ probs: withP('sh', thresholds.sounds.sh.threshold + 0.01) });
    expect(await f.chk.check(f.take(), 'sh')).toBe(true);
    expect(f.calls.marks).toHaveLength(1); expect(f.calls.marks[0][1]).toMatchObject({ step: 'sound-heard', key: 'sh' });
  });
  it('says null (nothing, same as off) just under the threshold, and a miss leaves no trace', async () => {
    const f = fakes({ probs: withP('sh', thresholds.sounds.sh.threshold - 0.01) });
    expect(await f.chk.check(f.take(), 'sh')).toBeNull();
    expect(f.calls.marks).toEqual([]);
  });
  it('reads the probability of the sound asked, not the most likely sound', async () => {
    const f = fakes({ probs: () => { const p = new Array(43).fill(0.001); p[cfg.keys.indexOf('b')] = 0.99; return p; } });
    expect(await f.chk.check(f.take(), 'sh')).toBeNull();
  });
  it('its only possible answers are true and null: never false, never a number', async () => {
    const seen = new Set();
    for (const v of [0, 0.05, 0.3, 0.5, 0.9, 1]) { const f = fakes({ probs: withP('p', v) }); seen.add(await f.chk.check(f.take(), 'p')); }
    expect([...seen].every(x => x === true || x === null)).toBe(true);
  });
  it('a take under 100 ms, or one that cannot be decoded, is not checked and loads nothing', async () => {
    for (const n of [0, 800, 1599]) { const f = fakes(); expect(await f.chk.check(f.take(n), 'sh')).toBeNull(); expect(f.calls).toMatchObject({ install: 0, spawn: 0, run: 0 }); }
  });
  it('a silent take (the worker has nothing to check) is null', async () => {
    const f = fakes({ p: null }); expect(await f.chk.check(f.take(), 'h')).toBeNull();
  });
  it('loads on the first check, from the store (once), and keeps the worker for the next', async () => {
    const f = fakes({ probs: withP('v', 0.5) });
    expect(f.calls.install).toBe(0);   // nothing fetched at construction
    await f.chk.check(f.take(), 'v'); await f.chk.check(f.take(), 'v');
    expect(f.calls).toMatchObject({ install: 1, readAll: 1, spawn: 1, run: 2 });
  });
  it('never throws: a store that fails, a worker that cannot start, no pcm method', async () => {
    const bad = makeChecker({ store: { installed: async () => { throw new Error('x'); } }, spawn: () => { throw new Error('y'); }, mark() {} });
    expect(await bad.check({ pcm: async () => new Float32Array(16000) }, 'sh')).toBeNull();
    expect(await bad.check({}, 'sh')).toBeNull();
    expect(await bad.check(null, 'sh')).toBeNull();
  });
  it('two slow runs switch it off for the visit: the third check does not even read the recording', async () => {
    const f = fakes({ hang: true, limits: { init: 200, run: 30 } });
    expect(await f.chk.check(f.take(), 'sh')).toBeNull();
    expect(await f.chk.check(f.take(), 'sh')).toBeNull();
    expect(f.chk.state().off).toBe(true);
    const before = f.calls.pcm;
    expect(await f.chk.check(f.take(), 'sh')).toBeNull();
    expect(f.calls.pcm).toBe(before);
  });
  it('preload warms it without a recording, and never throws', async () => {
    const f = fakes(); await f.chk.preload(); expect(f.calls).toMatchObject({ install: 1, spawn: 1, run: 0 });
    const bad = makeChecker({ store: { installed: async () => { throw new Error('x'); } }, spawn() {}, mark() {} });
    await expect(bad.preload()).resolves.toBeUndefined();
  });
});

describe('a crashed worker', () => {
  it('is not asked again this visit: the next check returns at once and starts nothing', async () => {
    let spawned = 0;
    const spawn = () => { spawned++; const w = { terminate() {}, postMessage(m) { if (m.type === 'init') setTimeout(() => w.onmessage({ data: { id: m.id, type: 'ready', keys: cfg.keys } })); else setTimeout(() => w.onerror({ message: 'boom' })); } }; return w; };
    const store = { installed: async () => true, readAll: async () => ({ 'sound_checker.onnx': new ArrayBuffer(8), 'mel_config.json': new ArrayBuffer(8) }) };
    const chk = makeChecker({ store, spawn, mark() {}, limits: () => ({ init: 500, run: 5000 }) });
    const take = { pcm: async () => new Float32Array(16000) };
    const t0 = Date.now();
    expect(await chk.check(take, 'sh')).toBeNull();
    expect(Date.now() - t0).toBeLessThan(1000);   // not the 5 s run limit
    expect(chk.state()).toMatchObject({ off: true, loaded: false });
    expect(await chk.check(take, 'sh')).toBeNull();
    expect(spawned).toBe(1);
  });
});

describe('remove', () => {
  it('stops the worker and deletes the kept files', async () => {
    let removed = 0, terminated = 0;
    const store = { installed: async () => true, remove: async () => { removed++; }, readAll: async () => ({ 'sound_checker.onnx': new ArrayBuffer(8), 'mel_config.json': new ArrayBuffer(8) }) };
    const spawn = () => { const w = { terminate() { terminated++; }, postMessage(m) { setTimeout(() => w.onmessage({ data: { id: m.id, type: 'ready', keys: cfg.keys } })); } }; return w; };
    const chk = makeChecker({ store, spawn, mark() {} });
    await chk.preload(); expect(chk.state().loaded).toBe(true);
    await chk.remove();
    expect(removed).toBe(1); expect(terminated).toBe(1); expect(chk.state().loaded).toBe(false);
  });
});

describe('credits and pointers', () => {
  const notice = fs.readFileSync(new URL('../../../../NOTICE', import.meta.url), 'utf8');
  it('NOTICE credits speechocean762 with authors, citation, licence link and a statement of changes', () => {
    for (const must of ['Junbo Zhang', 'Daniel Povey', 'Interspeech 2021', 'openslr.org/101', 'creativecommons.org/licenses/by/4.0', 'Changes made']) expect(notice).toContain(must);
    expect(notice).toContain('teacher model is NOT confirmed');
  });
  it('every docs/sound-checker path named in the source exists in the repo', () => {
    const root = new URL('../../../../', import.meta.url);
    const srcs = ['NOTICE', 'engine/app/src/myturn/soundcheck.js', 'engine/app/src/myturn/sc-sounds.js', 'engine/app/src/myturn/flag.js', 'engine/app/src/myturn/sc-files.json'];
    let n = 0;
    for (const f of srcs) for (const m of fs.readFileSync(new URL(f, root), 'utf8').matchAll(/docs\/sound-checker\/[A-Za-z0-9_.-]+\.md/g)) { n++; expect(fs.existsSync(new URL(m[0], root)), m[0]).toBe(true); }
    expect(n).toBeGreaterThanOrEqual(4);
  });
  it('no source points at the untracked plan/falou-gauntlet/spike-checker folder for a document', () => {
    for (const f of ['NOTICE', 'engine/app/src/myturn/soundcheck.js', 'engine/app/src/myturn/sc-sounds.js', 'engine/app/src/myturn/flag.js'])
      expect(fs.readFileSync(new URL('../../../../' + f, import.meta.url), 'utf8')).not.toContain('spike-checker/ROUND-2');
  });
});
