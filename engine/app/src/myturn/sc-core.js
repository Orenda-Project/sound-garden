// The round-2 sound checker, as plain functions with no browser in them (so node tests can run them and the worker can import them).
//   front end : makeFeaturizer(cfg) is a line-for-line port of tests/js/sc-ref/featurize.cjs (a copy of export2/featurize.cjs) (the file the parity proof, repro_200.py, ran).
//               Do not change a step: parity with training depends on all of them. sc-core.test.js runs it against that file's saved output.
//   trim      : trimClip(pcm) is what the browser does BEFORE the front end (INTEGRATION.md step 4: trim leading and trailing silence, no check under 100 ms).
//               The scorer never saw this step: its clips were forced-aligner cuts. tests/js/sc-preprocess.test.js measures what it changes.
//   network   : loadNet(onnxBytes) reads the weights out of sound_checker.onnx (a small protobuf reader, initialisers only) and runs the SAME graph in
//               JavaScript: 4 x (3x3 conv + ReLU), 3 x max-pool on frequency, three frequency bands, masked mean and max over time, one linear layer, softmax.
//               It stands in for onnxruntime-web (about 11 MB of WebAssembly) on purpose; sc-core.test.js checks it against onnxruntime outputs saved from python.
// No network, no storage, no globals: bytes in, numbers out.

export const W = 16000, TF = 101, MIN_SAMPLES = 1600, FRAME = 160;

// ---------- front end (port of featurize.cjs)
export function makeFeaturizer(cfg) {
  const N = cfg.n_fft, H = cfg.hop, NB = N / 2 + 1, M = cfg.n_mels, win = Float32Array.from(cfg.window), fb = cfg.fb;
  const cosT = new Float32Array(NB * N), sinT = new Float32Array(NB * N);
  for (let k = 0; k < NB; k++) for (let n = 0; n < N; n++) { const a = 2 * Math.PI * k * n / N; cosT[k * N + n] = Math.cos(a); sinT[k * N + n] = Math.sin(a); }
  function melOfWindow(x) {
    const L = x.length, P = N / 2, padded = new Float32Array(L + 2 * P);
    for (let i = 0; i < L; i++) padded[P + i] = x[i];
    for (let i = 1; i <= P; i++) { padded[P - i] = x[Math.min(i, L - 1)]; padded[P + L - 1 + i] = x[Math.max(L - 1 - i, 0)]; }
    const T = 1 + Math.floor(L / H), out = new Float32Array(M * T), frame = new Float32Array(N), pw = new Float32Array(NB); let mx = -1e9;
    for (let t = 0; t < T; t++) {
      for (let n = 0; n < N; n++) frame[n] = padded[t * H + n] * win[n];
      for (let k = 0; k < NB; k++) { let re = 0, im = 0; const o = k * N; for (let n = 0; n < N; n++) { re += frame[n] * cosT[o + n]; im -= frame[n] * sinT[o + n]; } pw[k] = re * re + im * im; }
      for (let m = 0; m < M; m++) { let s = 0; for (let k = 0; k < NB; k++) s += pw[k] * fb[k][m]; const v = Math.log(s + cfg.log_eps); out[m * T + t] = v; if (v > mx) mx = v; }
    }
    for (let i = 0; i < out.length; i++) out[i] = Math.max(out[i] - mx, cfg.clamp_min);
    return out;
  }
  return function (audio) {
    let a = audio; if (a.length < MIN_SAMPLES) { const b = new Float32Array(MIN_SAMPLES); b.set(a); a = b; }
    if (a.length > W) { const s0 = Math.floor((a.length - W) / 2); a = a.subarray(s0, s0 + W); }
    const n = a.length, off = Math.floor((W - n) / 2), win_ = new Float32Array(W); win_.set(a, off);
    const valid = new Float32Array(TF); let any = false;
    for (let t = 0; t < TF; t++) if (t * 160 >= off && t * 160 < off + n) { valid[t] = 1; any = true; }
    if (!any) valid[Math.min(TF - 1, Math.floor(off / 160))] = 1;
    return { mel: melOfWindow(win_), valid, frames: TF };
  };
}

// ---------- trim (what the browser adds in front of the front end)
// 10 ms frames; the loudest frame sets the level. Keep from the first to the last frame that is at least 10% of it (-20 dB), at least 3 times the room
// (the quieter of the first 50 ms and the last 50 ms, so a noisy low-gain phone is not mistaken for sound; never asked to be more than 30% of the peak, so
// a child who starts speaking at once is not cut) and not under 0.002. null = nothing to check: no sound at all, or under 100 ms (INTEGRATION.md step 4).
// The scorer's clips are never trimmed, so what this changes is measured, not assumed: tests/js/sc-preprocess.test.js and tools/sc_preprocess_report.mjs.
export const TRIM = { rel: 0.1, room: 3, floor: 0.002 };
export function trimClip(pcm, { rel = TRIM.rel, room = TRIM.room, floor = TRIM.floor } = {}) {
  const nf = Math.floor(pcm.length / FRAME), rms = new Float32Array(nf); let peak = 0;
  for (let f = 0; f < nf; f++) { let s = 0; for (let i = f * FRAME, e = i + FRAME; i < e; i++) s += pcm[i] * pcm[i]; rms[f] = Math.sqrt(s / FRAME); if (rms[f] > peak) peak = rms[f]; }
  if (!nf) return null;
  const med = (a, b) => { const m = Float32Array.from(rms.subarray(a, b)).sort(); return m[m.length >> 1]; };
  const edge = nf >= 10 ? Math.min(med(0, 5), med(nf - 5, nf)) : 0, thr = Math.max(peak * rel, Math.min(room * edge, peak * 0.3), floor);
  let a = -1, b = -1;
  for (let f = 0; f < nf; f++) if (rms[f] >= thr) { if (a < 0) a = f; b = f; }
  if (a < 0) return null;
  const clip = pcm.subarray(a * FRAME, (b + 1) * FRAME);
  return clip.length < MIN_SAMPLES ? null : clip;
}

// ---------- weights out of the .onnx file (initialisers only)
function reader(buf) {
  const u = buf instanceof Uint8Array ? buf : new Uint8Array(buf); let p = 0;
  const varint = () => { let r = 0, s = 0, b; do { b = u[p++]; r += (b & 0x7f) * 2 ** s; s += 7; } while (b & 0x80); return r; };
  return { u, get p() { return p; }, set p(v) { p = v; }, varint, more: e => p < e };
}
function fields(buf, from, to, on) {   // calls on(fieldNo, wireType, start, end|value)
  const r = reader(buf); r.p = from;
  while (r.p < to) {
    const tag = r.varint(), no = tag >>> 3, wt = tag & 7;
    if (wt === 0) on(no, 0, r.varint());
    else if (wt === 2) { const n = r.varint(), s = r.p; r.p += n; on(no, 2, s, s + n); }
    else if (wt === 5) { on(no, 5, r.p, r.p + 4); r.p += 4; }
    else if (wt === 1) { on(no, 1, r.p, r.p + 8); r.p += 8; }
    else throw new Error('onnx: odd wire type ' + wt);
  }
}
export function readInitializers(bytes) {
  const u = bytes instanceof Uint8Array ? bytes : new Uint8Array(bytes), out = new Map();
  fields(u, 0, u.length, (no, wt, s, e) => {
    if (no !== 7 || wt !== 2) return;   // ModelProto.graph
    fields(u, s, e, (gno, gwt, gs, ge) => {
      if (gno !== 5 || gwt !== 2) return;   // GraphProto.initializer
      const t = { name: '', dims: [], type: 0, raw: null, floats: null };
      fields(u, gs, ge, (tno, twt, a, b) => {
        if (tno === 1) { if (twt === 0) t.dims.push(a); else { const r = reader(u); r.p = a; while (r.p < b) t.dims.push(r.varint()); } }   // dims: plain or packed
        else if (tno === 2) t.type = a;
        else if (tno === 4 && twt === 2) t.floats = u.slice(a, b);
        else if (tno === 8) t.name = new TextDecoder().decode(u.subarray(a, b));
        else if (tno === 9) t.raw = u.slice(a, b);
      });
      const bytesOf = t.raw || t.floats;
      if (t.type !== 1 || !bytesOf) throw new Error('onnx: initialiser ' + t.name + ' is not float32');
      out.set(t.name, { dims: t.dims, data: new Float32Array(bytesOf.buffer, 0, bytesOf.length / 4) });
    });
  });
  return out;
}

// ---------- the network
const CONVS = [['onnx::Conv_127', 'onnx::Conv_128', 32, 1], ['onnx::Conv_130', 'onnx::Conv_131', 48, 32], ['onnx::Conv_133', 'onnx::Conv_134', 64, 48], ['onnx::Conv_136', 'onnx::Conv_137', 96, 64]];
const BANDS = [[0, 2], [1, 4], [3, 5]];   // frequency rows of the last map (height 5) that each get a mean over frequency
const NCLS = 43, FEAT = 576;

function conv3relu(x, I, H, Wd, w, b, O) {
  const out = new Float32Array(O * H * Wd);
  for (let o = 0; o < O; o++) {
    const ob = o * H * Wd; out.fill(b[o], ob, ob + H * Wd);
    for (let i = 0; i < I; i++) for (let ky = 0; ky < 3; ky++) for (let kx = 0; kx < 3; kx++) {
      const wv = w[((o * I + i) * 3 + ky) * 3 + kx], dy = ky - 1, dx = kx - 1, x0 = Math.max(0, -dx), x1 = Math.min(Wd, Wd - dx);
      for (let y = 0; y < H; y++) {
        const yy = y + dy; if (yy < 0 || yy >= H) continue;
        const xr = (i * H + yy) * Wd + dx, or = ob + y * Wd;
        for (let c = x0; c < x1; c++) out[or + c] += wv * x[xr + c];
      }
    }
    for (let k = ob; k < ob + H * Wd; k++) if (out[k] < 0) out[k] = 0;
  }
  return out;
}
function poolH(x, C, H, Wd) {   // max over pairs of rows, stride 2 (kernel [2,1]); an odd last row is dropped, as the graph does
  const H2 = H >> 1, out = new Float32Array(C * H2 * Wd);
  for (let c = 0; c < C; c++) for (let y = 0; y < H2; y++) for (let k = 0; k < Wd; k++) out[(c * H2 + y) * Wd + k] = Math.max(x[(c * H + 2 * y) * Wd + k], x[(c * H + 2 * y + 1) * Wd + k]);
  return out;
}

export function loadNet(onnxBytes) {
  const init = readInitializers(onnxBytes), get = (n, dims) => {
    const t = init.get(n);
    if (!t || t.dims.join() !== dims.join()) throw new Error('onnx: ' + n + ' is not ' + dims.join('x') + ' (this is not the round-2 checker)');
    return t.data;
  };
  const layers = CONVS.map(([w, b, O, I]) => ({ w: get(w, [O, I, 3, 3]), b: get(b, [O]), O, I }));
  const gw = get('m.cls.1.weight', [NCLS, FEAT]), gb = get('m.cls.1.bias', [NCLS]);
  // logmel: Float32Array(40*101) laid out [40][101]; valid: Float32Array(101) of 0/1. Returns Float32Array(43) softmax probabilities.
  return function probs(logmel, valid) {
    let x = logmel, H = 40, C = 1;
    for (let l = 0; l < 4; l++) {
      x = conv3relu(x, layers[l].I, H, TF, layers[l].w, layers[l].b, layers[l].O); C = layers[l].O;
      if (l < 3) { x = poolH(x, C, H, TF); H >>= 1; }
    }   // x: [96][5][101]
    const feat = new Float32Array(FEAT);
    let cnt = 0; for (let t = 0; t < TF; t++) if (valid[t] !== 0) cnt++;
    const denom = Math.max(cnt, 1);
    const band = new Float32Array(TF);
    for (let c = 0; c < C; c++) for (let q = 0; q < 3; q++) {
      const [a, b] = BANDS[q];
      for (let t = 0; t < TF; t++) { let s = 0; for (let y = a; y < b; y++) s += x[(c * H + y) * TF + t]; band[t] = s / (b - a); }
      let sum = 0, mx = -10000;
      for (let t = 0; t < TF; t++) { if (valid[t] !== 0) sum += band[t]; mx = Math.max(mx, valid[t] === 0 ? -10000 : band[t]); }
      feat[c * 3 + q] = sum / denom; feat[FEAT / 2 + c * 3 + q] = mx;
    }
    const z = new Float32Array(NCLS); let zmax = -Infinity;
    for (let k = 0; k < NCLS; k++) { let s = gb[k]; for (let j = 0; j < FEAT; j++) s += gw[k * FEAT + j] * feat[j]; z[k] = s; if (s > zmax) zmax = s; }
    let tot = 0; for (let k = 0; k < NCLS; k++) { z[k] = Math.exp(z[k] - zmax); tot += z[k]; }
    for (let k = 0; k < NCLS; k++) z[k] /= tot;
    return z;
  };
}

// one clip, start to finish: pcm (16 kHz mono) -> trim -> front end -> network -> probabilities, or null when there is nothing to check.
// `trim: false` skips the browser's trim (the scorer's path); the parity tests use it.
export function scorer(cfg, onnxBytes) {
  const feat = makeFeaturizer(cfg), net = loadNet(onnxBytes);
  return (pcm, { trim = true } = {}) => {
    const clip = trim ? trimClip(pcm) : pcm;
    if (!clip) return null;
    const f = feat(clip);
    return net(f.mel, f.valid);
  };
}
