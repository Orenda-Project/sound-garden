// Front end for sound_checker.onnx (round 2, fixed 1.0 s window). Input: Float32Array of mono 16 kHz audio of ONE tight clip (any length >= 0).
// Output {mel: Float32Array(40*101) layout [40][101], valid: Float32Array(101), frames: 101}. Feed ONNX inputs logmel=[1,40,101], valid=[1,101].
// Steps (must equal training/eval exactly): pad the clip with zeros to >= 1600 samples; if longer than 16000 keep the centre 16000; place it centred in a 16000-sample window of zeros
// (offset = floor((16000-n)/2)); log-mel of the whole window (torchaudio MelSpectrogram 400/160/40 bins, 60-7600 Hz, htk, power 2, center reflect) -> log(x+1e-5) -> subtract max -> clamp -9;
// valid[t] = 1 where frame centre t*160 lies inside [offset, offset+n) (at least one frame).
const W = 16000, TF = 101;
function makeFeaturizer(cfg) {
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
    let a = audio; if (a.length < 1600) { const b = new Float32Array(1600); b.set(a); a = b; }
    if (a.length > W) { const s0 = Math.floor((a.length - W) / 2); a = a.subarray(s0, s0 + W); }
    const n = a.length, off = Math.floor((W - n) / 2), win_ = new Float32Array(W); win_.set(a, off);
    const valid = new Float32Array(TF); let any = false;
    for (let t = 0; t < TF; t++) if (t * 160 >= off && t * 160 < off + n) { valid[t] = 1; any = true; }
    if (!any) valid[Math.min(TF - 1, Math.floor(off / 160))] = 1;
    return { mel: melOfWindow(win_), valid, frames: TF };
  };
}
if (typeof module !== 'undefined') module.exports = { makeFeaturizer };
