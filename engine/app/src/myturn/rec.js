// The microphone, for My turn. A take lives in memory only: samples (or a compressed Blob when that is all the browser has), to play back and to give the
// listener at 16 kHz mono. dispose() drops them. Nothing here writes to storage or the network. Every failure comes back as a named reason so the turn can
// fall back without a dead end.
//
// Capture: raw samples through the Web Audio API (an AudioWorklet, or a ScriptProcessor where there is none). Not MediaRecorder first, on purpose: it
// compresses with Opus, and in the build's own measurement a clean "cat" came back from the model as "CAPT" after an Opus round trip and as "CAT" from raw
// samples. MediaRecorder is the second choice for a browser that cannot capture samples.

// WhatsApp's and other apps' built-in browsers: they often refuse the microphone, so My turn does not even offer it there (the turn stays a self-tap).
// WhatsApp Android carries "WA4A/", iPhone "WhatsApp/"; other app browsers say FBAN/FBAV/Instagram, and an Android WebView has "; wv)".
export const IN_APP = /WA4A\/|WhatsApp\/|FBAN|FBAV|Instagram|; wv\)/;

const audioCtx = env => env.AudioContext || env.webkitAudioContext;

// { ok: true } or { ok: false, reason } with reason one of inapp | insecure | nomic | norecorder
export function micSupport(env = globalThis) {
  const nav = env.navigator || {};
  if (IN_APP.test(nav.userAgent || '')) return { ok: false, reason: 'inapp' };
  if (env.isSecureContext === false) return { ok: false, reason: 'insecure' };
  if (!nav.mediaDevices || typeof nav.mediaDevices.getUserMedia !== 'function') return { ok: false, reason: 'nomic' };
  if (!audioCtx(env) && typeof env.MediaRecorder === 'undefined') return { ok: false, reason: 'norecorder' };
  return { ok: true };
}

// what a getUserMedia / MediaRecorder error means for the turn: denied | nomic | error
export function reasonOf(e) {
  const n = e && e.name;
  if (n === 'NotAllowedError' || n === 'SecurityError' || n === 'PermissionDeniedError') return 'denied';
  if (n === 'NotFoundError' || n === 'OverconstrainedError' || n === 'DevicesNotFoundError' || n === 'NotReadableError') return 'nomic';
  return 'error';
}

// ---- samples -> 16 kHz mono, and samples -> a WAV file to play back

// linear box average: the fallback when there is no OfflineAudioContext
export function downsample(raw, rate, to = 16000) {
  if (rate === to) return raw;
  const ratio = rate / to, n = Math.floor(raw.length / ratio), out = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const a = Math.floor(i * ratio), b = Math.min(raw.length, Math.max(a + 1, Math.floor((i + 1) * ratio)));
    let s = 0; for (let j = a; j < b; j++) s += raw[j];
    out[i] = s / (b - a);
  }
  return out;
}

export async function resample(raw, rate, to = 16000) {
  if (rate === to) return raw;
  const OAC = globalThis.OfflineAudioContext || globalThis.webkitOfflineAudioContext;
  if (OAC) {
    try {
      const off = new OAC(1, Math.max(1, Math.ceil(raw.length * to / rate)), to);
      const buf = off.createBuffer(1, raw.length, rate); buf.copyToChannel(raw, 0);
      const src = off.createBufferSource(); src.buffer = buf; src.connect(off.destination); src.start();
      return (await off.startRendering()).getChannelData(0);
    } catch { /* fall through */ }
  }
  return downsample(raw, rate, to);
}

export function wavBlob(raw, rate) {
  const n = raw.length, v = new DataView(new ArrayBuffer(44 + n * 2));
  const s = (o, t) => { for (let i = 0; i < t.length; i++) v.setUint8(o + i, t.charCodeAt(i)); };
  s(0, 'RIFF'); v.setUint32(4, 36 + n * 2, true); s(8, 'WAVE'); s(12, 'fmt '); v.setUint32(16, 16, true); v.setUint16(20, 1, true); v.setUint16(22, 1, true);
  v.setUint32(24, rate, true); v.setUint32(28, rate * 2, true); v.setUint16(32, 2, true); v.setUint16(34, 16, true); s(36, 'data'); v.setUint32(40, n * 2, true);
  for (let i = 0; i < n; i++) v.setInt16(44 + i * 2, Math.max(-1, Math.min(1, raw[i])) * 0x7fff, true);
  return new Blob([v], { type: 'audio/wav' });
}

// ---- capture

const WORKLET = `class R extends AudioWorkletProcessor { constructor() { super(); this.b = []; this.n = 0; }
  process(inp) { const c = inp[0] && inp[0][0]; if (c) { this.b.push(c.slice(0)); this.n += c.length; if (this.n >= 2048) { this.port.postMessage(this.b); this.b = []; this.n = 0; } } return true; } }
registerProcessor('sg-rec', R);`;

// start(): asks for the microphone (the first time the browser shows its own prompt) and starts a take.
// Resolves { stop(): Promise<Take>, cancel(), done: Promise<Take> } or rejects with Error whose .reason is denied | nomic | error.
// The take ends by stop() or by itself after maxMs.
export async function start({ maxMs = 5000 } = {}) {
  let stream;
  // the call-quality filters (echo cancelling, noise suppression, automatic gain) are asked to stay off: they change the sound a speech model hears
  // (measured with a fake microphone: with them on, a clean 'sat' came back as 'stat'; off, as 'sat'). The model levels each clip itself.
  try { stream = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: false, noiseSuppression: false, autoGainControl: false } }); }
  catch (e) { const err = new Error('mic'); err.reason = reasonOf(e); throw err; }
  try {
    if (audioCtx(globalThis)) return guard(await startSamples(stream, maxMs));
  } catch { /* this browser cannot hand over samples: try the recorder */ }
  if (typeof MediaRecorder !== 'undefined') {
    try { return guard(startRecorder(stream, maxMs)); } catch { /* fall through */ }
  }
  stream.getTracks().forEach(t => t.stop());
  const err = new Error('recorder'); err.reason = 'error'; throw err;
}

// a hidden tab or a leaving page must not keep listening: stop at once (the take so far ends the turn and the microphone is released)
function guard(ctl) {
  const off = () => { document.removeEventListener('visibilitychange', onHide); removeEventListener('pagehide', onGone); };
  const onHide = () => { if (document.hidden) ctl.stop(); };
  const onGone = () => ctl.stop();
  document.addEventListener('visibilitychange', onHide); addEventListener('pagehide', onGone);
  const stop = ctl.stop, cancel = ctl.cancel;
  ctl.done.then(off, off);
  return { done: ctl.done, stop() { off(); return stop(); }, cancel() { off(); cancel(); } };
}

async function startSamples(stream, maxMs) {
  const ac = new (audioCtx(globalThis))();
  const closeCtx = () => { try { ac.close(); } catch { /* gone */ } };
  const closeAll = () => { stream.getTracks().forEach(t => t.stop()); closeCtx(); };
  try {
    if (ac.state === 'suspended') await ac.resume();
    const src = ac.createMediaStreamSource(stream), mute = ac.createGain(), chunks = []; mute.gain.value = 0; mute.connect(ac.destination);
    let node;
    if (ac.audioWorklet && typeof AudioWorkletNode !== 'undefined') {
      const url = URL.createObjectURL(new Blob([WORKLET], { type: 'text/javascript' }));
      try { await ac.audioWorklet.addModule(url); } finally { URL.revokeObjectURL(url); }
      node = new AudioWorkletNode(ac, 'sg-rec');
      node.port.onmessage = e => { for (const c of e.data) chunks.push(c); };
    } else {
      node = ac.createScriptProcessor(4096, 1, 1);
      node.onaudioprocess = e => chunks.push(new Float32Array(e.inputBuffer.getChannelData(0)));
    }
    src.connect(node); node.connect(mute);
    const rate = ac.sampleRate, t0 = performance.now();
    let finish; const finished = new Promise(r => { finish = r; });
    let stopped = false;
    const stop = () => {
      if (stopped) return finished; stopped = true; clearTimeout(timer);
      try { src.disconnect(); node.disconnect(); } catch { /* gone */ }
      setTimeout(() => {   // a moment for the last blocks to arrive from the worklet
        const total = chunks.reduce((n, c) => n + c.length, 0), raw = new Float32Array(total); let o = 0;
        for (const c of chunks) { raw.set(c, o); o += c.length; }
        chunks.length = 0; closeAll();
        finish(makeTake({ raw, rate, ms: performance.now() - t0 }));
      }, 60);
      return finished;
    };
    const timer = setTimeout(stop, maxMs);
    return { stop, done: finished, cancel() { stopped = true; clearTimeout(timer); try { src.disconnect(); node.disconnect(); } catch { /* gone */ } closeAll(); } };
  } catch (e) { closeCtx(); throw e; }   // the stream is left running: the recorder fallback uses it
}

const pickType = () => {
  const R = globalThis.MediaRecorder;
  if (!R || !R.isTypeSupported) return undefined;
  return ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4', 'audio/ogg;codecs=opus'].find(t => R.isTypeSupported(t));
};

function startRecorder(stream, maxMs) {
  const type = pickType();
  let mr;
  try { mr = new MediaRecorder(stream, type ? { mimeType: type } : undefined); } catch (e) { stream.getTracks().forEach(t => t.stop()); throw e; }
  const chunks = []; const t0 = performance.now();
  let finish; const finished = new Promise(r => { finish = r; });
  mr.ondataavailable = ev => { if (ev.data && ev.data.size) chunks.push(ev.data); };
  mr.onstop = () => { stream.getTracks().forEach(t => t.stop()); finish(makeTake({ blob: new Blob(chunks, { type: mr.mimeType || 'audio/webm' }), ms: performance.now() - t0 })); };
  mr.onerror = () => { try { mr.stop(); } catch { /* already stopped */ } };
  mr.start();
  const timer = setTimeout(() => { try { if (mr.state !== 'inactive') mr.stop(); } catch { /* gone */ } }, maxMs);
  return {
    stop() { clearTimeout(timer); try { if (mr.state !== 'inactive') mr.stop(); } catch { /* gone */ } return finished; },
    cancel() { clearTimeout(timer); mr.onstop = null; try { if (mr.state !== 'inactive') mr.stop(); } catch { /* gone */ } stream.getTracks().forEach(t => t.stop()); },
    done: finished,
  };
}

// a take: either raw samples { raw, rate } or a compressed { blob }
function makeTake({ raw, rate, blob, ms }) {
  let url = null, audio = null, dropped = false;
  const file = () => blob || (blob = wavBlob(raw, rate));
  return {
    ms, size: raw ? raw.length * 4 : blob.size, kind: raw ? 'samples' : 'recorder',
    // play the take once; resolves when it ends (or fails: a take that will not play must not block the turn)
    play() {
      if (dropped || !this.size) return Promise.resolve(false);
      return new Promise(res => {
        url = url || URL.createObjectURL(file());
        audio = new Audio(url);
        let done = false; const end = ok => { if (done) return; done = true; clearTimeout(t); res(ok); };
        const t = setTimeout(() => end(false), Math.max(3000, ms + 2500));
        audio.onended = () => end(true); audio.onerror = () => end(false);
        audio.play().catch(() => end(false));
      });
    },
    stopPlaying() { try { audio && audio.pause(); } catch { /* gone */ } },
    // 16 kHz mono Float32Array for the listener, or null when this browser cannot make it
    async pcm() {
      if (dropped) return null;
      try { return raw ? await resample(raw, rate) : await decode(blob); } catch { return null; }
    },
    dispose() { dropped = true; try { audio && audio.pause(); } catch { /* gone */ } audio = null; if (url) URL.revokeObjectURL(url); url = null; raw = null; blob = null; },
  };
}

// a compressed take (the MediaRecorder fallback) decoded to 16 kHz mono
export async function decode(blob) {
  const AC = audioCtx(globalThis), OAC = globalThis.OfflineAudioContext || globalThis.webkitOfflineAudioContext;
  if (!AC || !OAC) return null;
  const ab = await blob.arrayBuffer();
  const ac = new AC();
  try {
    // callback form too: older Safari has no promise form
    const buf = await new Promise((res, rej) => { const p = ac.decodeAudioData(ab, res, rej); if (p && p.then) p.then(res, rej); });
    const off = new OAC(1, Math.max(1, Math.ceil(buf.duration * 16000)), 16000);
    const s = off.createBufferSource(); s.buffer = buf; s.connect(off.destination); s.start();
    return (await off.startRendering()).getChannelData(0);
  } finally { try { ac.close(); } catch { /* gone */ } }
}
