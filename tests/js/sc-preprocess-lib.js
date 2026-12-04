// CRITIC-1 gap #1: INTEGRATION.md step 4 adds "trim leading and trailing silence, no check under 100 ms" in the browser, a step the scorer never ran.
// This runs the EXACT in-browser preprocessing (sc-core.js scorer(): trimClip -> front end -> network) on real recorded fixtures and compares it with the
// scored path (the tight, untrimmed clip -> front end -> the same weights, which equal onnxruntime to 1e-4: see sc-core.test.js).
// What it measures: how much the probability of the asked sound moves, whether the "heard" decision (probability >= the sound's threshold) flips, and how much
// of the tight clip the trim kept. What it does NOT measure: children, phones, rooms. The fixtures are the course's own teacher clips (held 1 to 2.5 s sounds)
// and one word, with synthetic padding. A difference here says the trim is or is not a hazard on THESE clips; it proves nothing about real learners.
import { scorer, trimClip } from '../../engine/app/src/myturn/sc-core.js';
import { fx, cfg, onnx, thresholds, wavSamples } from './sc-fixtures.js';

// deterministic noise, so the report is the same every run
function noise(n, rms, seed) {
  let s = seed >>> 0; const out = new Float32Array(n);
  for (let i = 0; i < n; i++) { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; const u1 = (s + 1) / 4294967297; s = (Math.imul(s, 1664525) + 1013904223) >>> 0; const u2 = s / 4294967296; out[i] = rms * Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2); }
  return out;
}
const cat = (...a) => { const o = new Float32Array(a.reduce((n, x) => n + x.length, 0)); let p = 0; for (const x of a) { o.set(x, p); p += x.length; } return o; };

// the takes a learner's phone might hand over, built from one fixture
export function variants(name) {
  const all = wavSamples(name), [s, e] = fx.clips[name].tight, tight = all.slice(s, e), pad = 8000;   // 0.5 s each side
  const room = (g, rms, seed) => cat(noise(pad, rms, seed), tight.map(v => v * g), noise(pad, rms, seed + 1));
  return {
    scored: tight,                         // the scorer's clip: tight, no trim (reference)
    asRecorded: all,                       // the fixture file as it is, with whatever silence the recording has
    quietRoom: room(1, 0.0005, 11),        // a quiet room
    noisyRoom: room(1, 0.004, 21),         // a noisy room at the same level
    cheapMic: room(0.15, 0.004, 31),       // a low-gain phone in a noisy room: the sound is 16 dB quieter, the room is not
  };
}

export function compare(opts = {}) {
  const score = scorer(cfg, onnx), rows = [];
  for (const name of Object.keys(fx.clips)) {
    const key = fx.clips[name].sound, v = variants(name), ref = score(v.scored, { trim: false });
    const ki = key ? fx.keys.indexOf(key) : ref.indexOf(Math.max(...ref)), th = key && thresholds.sounds[key] && thresholds.sounds[key].confirm ? thresholds.sounds[key].threshold : null;
    const [ts, te] = fx.clips[name].tight;
    for (const [vn, take] of Object.entries(v)) {
      if (vn === 'scored') continue;
      const t = trimClip(take, opts), p = t ? score(take, opts) : null;
      // where the kept part sits against the tight clip, in the take's own samples
      const lead = vn === 'asRecorded' ? 0 : 8000, tStart = lead + (vn === 'asRecorded' ? ts : 0), tEnd = tStart + (te - ts);
      const kept = t ? { start: t.byteOffset / 4 - (take.byteOffset / 4), len: t.length } : null;
      let overlap = null;
      if (kept) { const a = Math.max(kept.start, tStart), b = Math.min(kept.start + kept.len, tEnd); overlap = Math.max(0, b - a) / (te - ts); }
      rows.push({
        clip: name, sound: key, take: vn, tightMs: Math.round((te - ts) / 16), keptMs: t ? Math.round(t.length / 16) : null, overlap,
        pScored: ref[ki], pBrowser: p ? p[ki] : null, diff: p ? Math.abs(p[ki] - ref[ki]) : null,
        threshold: th, heardScored: th == null ? null : ref[ki] >= th, heardBrowser: p && th != null ? p[ki] >= th : null,
        top1Same: p ? p.indexOf(Math.max(...p)) === ref.indexOf(Math.max(...ref)) : null,
      });
    }
  }
  return rows;
}

export function table(rows) {
  const f = (x, d = 3) => (x == null ? '  -  ' : x.toFixed(d));
  const out = ['clip  take         tight  kept   overlap  p(scored)  p(browser)  |diff|  thr    heard scored -> browser  top-1 same'];
  for (const r of rows) out.push(`${r.clip.padEnd(5)} ${r.take.padEnd(12)} ${String(r.tightMs).padStart(4)}ms ${r.keptMs == null ? '  none' : (String(r.keptMs) + 'ms').padStart(6)}  ${f(r.overlap, 2).padStart(6)}   ${f(r.pScored).padStart(8)}   ${f(r.pBrowser).padStart(9)}   ${f(r.diff).padStart(6)}  ${f(r.threshold).padStart(5)}  ${(r.heardScored == null ? '-' : r.heardScored) + ' -> ' + (r.heardBrowser == null ? '-' : r.heardBrowser)}`.padEnd(24) + `   ${r.top1Same == null ? '-' : r.top1Same}`);
  return out.join('\n');
}
