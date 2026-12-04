// Shared by the sound-checker tests: the saved fixtures (tests/fixtures/sc, made by tools/make_sc_fixtures.py), the shipped model and its front-end config.
import fs from 'node:fs';
const R = new URL('../../', import.meta.url), P = f => new URL(f, R);
export const fx = JSON.parse(fs.readFileSync(P('tests/fixtures/sc/fixtures.json'), 'utf8'));
export const cfg = JSON.parse(fs.readFileSync(P('public/soundcheck/mel_config.json'), 'utf8'));
export const onnx = new Uint8Array(fs.readFileSync(P('public/soundcheck/sound_checker.onnx')));
export const thresholds = JSON.parse(fs.readFileSync(P('engine/app/src/myturn/sc-thresholds.json'), 'utf8'));

// 16 kHz mono 16-bit WAV (44-byte header) -> Float32Array in [-1, 1]
export function wavSamples(name) {
  const b = fs.readFileSync(P(`tests/fixtures/sc/${name}.wav`));
  let p = 12, at = -1, len = 0;   // walk the chunks: ffmpeg may put a LIST chunk before 'data'
  while (p + 8 <= b.length) { const id = b.toString('latin1', p, p + 4), n = b.readUInt32LE(p + 4); if (id === 'data') { at = p + 8; len = n; break; } p += 8 + n + (n & 1); }
  if (at < 0) throw new Error('no data chunk in ' + name);
  const n = len >> 1, o = new Float32Array(n);
  for (let i = 0; i < n; i++) o[i] = b.readInt16LE(at + 2 * i) / 32768;
  return o;
}
