// The checker's maths: the ESM front end equals the reference featurize.cjs, the JS network equals onnxruntime (python) on real audio, trim behaves.
import { describe, it, expect } from 'vitest';
import fs from 'node:fs';
import { createRequire } from 'node:module';
import { makeFeaturizer, trimClip, loadNet, readInitializers, scorer, TF } from './sc-core.js';
import { wavSamples, fx, cfg, onnx } from '../../../../tests/js/sc-fixtures.js';

const require = createRequire(import.meta.url);
const ref = require('../../../../tests/js/sc-ref/featurize.cjs');

describe('front end', () => {
  it('is the reference featurize.cjs, number for number, on real clips', () => {
    const a = makeFeaturizer(cfg), b = ref.makeFeaturizer(cfg);
    for (const name of ['sh', 'sat']) {
      const [s, e] = fx.clips[name].tight, clip = wavSamples(name).slice(s, e), x = a(clip), y = b(clip);
      expect(x.valid).toEqual(y.valid);
      let d = 0; for (let i = 0; i < x.mel.length; i++) d = Math.max(d, Math.abs(x.mel[i] - y.mel[i]));
      expect(d).toBe(0);
    }
  });
});

describe('network', () => {
  it('reads the weights out of the .onnx file and refuses a file that is not this model', () => {
    const init = readInitializers(onnx);
    expect(init.get('m.cls.1.weight').dims).toEqual([43, 576]);
    expect(() => loadNet(Uint8Array.from(onnx.subarray(0, 20000)))).toThrow();   // cut short
    expect(() => loadNet(new Uint8Array(10))).toThrow();
  });
  it('gives the onnxruntime probabilities (max difference under 1e-4) on every fixture, on the tight clip with no trim', () => {
    const score = scorer(cfg, onnx);
    let worst = 0;
    for (const [name, m] of Object.entries(fx.clips)) {
      const [s, e] = m.tight, p = score(wavSamples(name).slice(s, e), { trim: false });
      expect(p.length).toBe(43);
      for (let k = 0; k < 43; k++) worst = Math.max(worst, Math.abs(p[k] - m.golden[k]));
      expect(p.indexOf(Math.max(...p))).toBe(m.golden.indexOf(Math.max(...m.golden)));
    }
    expect(worst).toBeLessThan(1e-4);
  }, 60000);
});

describe('trimClip', () => {
  const tone = (n, amp) => Float32Array.from({ length: n }, (_, i) => amp * Math.sin(i * 0.3));
  const join = (...a) => { const o = new Float32Array(a.reduce((n, x) => n + x.length, 0)); let p = 0; for (const x of a) { o.set(x, p); p += x.length; } return o; };
  it('cuts quiet lead-in and tail and keeps the sound', () => {
    const t = trimClip(join(tone(4000, 0.001), tone(8000, 0.5), tone(4000, 0.001)));
    expect(t.length).toBeGreaterThan(7500); expect(t.length).toBeLessThan(8500);
  });
  it('gives nothing to check for silence, or for under 100 ms of sound', () => {
    expect(trimClip(new Float32Array(16000))).toBeNull();
    expect(trimClip(join(new Float32Array(4000), tone(1200, 0.5), new Float32Array(4000)))).toBeNull();
    expect(trimClip(new Float32Array(0))).toBeNull();
  });
  it('leaves a clip with no silence around it alone', () => {
    const x = tone(6400, 0.4); expect(trimClip(x).length).toBe(6400);
  });
});

it('the validity mask is TF long', () => { expect(TF).toBe(101); expect(cfg.frames).toBe(101); });
