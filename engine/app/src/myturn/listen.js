// The listener: Cactus Whistle running on this device, single-threaded WebAssembly in a Web Worker (GitHub Pages cannot send the headers threads need,
// and the engine build here uses no threads and no SharedArrayBuffer, so nothing special is required of the page).
// The worker is built from a string, so it works offline with no extra file to fetch. It receives the engine, the WASM and the weights as bytes read from
// the cache (model.js), and 16 kHz mono samples to transcribe. Used WITHOUT a keyword list: the spike measured that setting.
// A time limit protects slow devices: past it the worker is stopped and the turn falls back to "hear yourself and choose". Two slow turns in one visit
// switch the listener off for the rest of the visit.
import { model } from './model.js';
import { clip } from './match.js';

// runs inside the worker (no imports, nothing from the page)
function workerMain() {
  let M = null;
  const send = (m, tr) => self.postMessage(m, tr || []);
  self.onmessage = async (e) => {
    const d = e.data;
    try {
      if (d.type === 'init') {
        const t0 = Date.now();
        importScripts(URL.createObjectURL(new Blob([d.js], { type: 'text/javascript' })));
        M = await self.createCactus({ wasmBinary: d.wasm });
        const n = d.cact.byteLength, p = M._malloc(n);
        M.HEAPU8.set(new Uint8Array(d.cact), p);
        const r = M._cactus_load(p, BigInt(n));   // the engine keeps the weights: they are not freed
        if (r !== 0) throw new Error('cactus_load ' + r + ' ' + M.UTF8ToString(M._cactus_last_error()));
        M._cactus_set_threads(1);
        send({ id: d.id, type: 'ready', ms: Date.now() - t0 });
      } else if (d.type === 'run') {
        const t0 = Date.now(), pcm = d.pcm, n = pcm.length, cap = 65536;
        const pp = M._malloc(n * 4), out = M._malloc(cap);
        new Float32Array(M.HEAPU8.buffer, pp, n).set(pcm);   // read HEAPU8 after malloc: the heap may have moved
        M.ccall('cactus_transcribe', 'number', ['number', 'number', 'string', 'string', 'number', 'number', 'number'], [pp, n, 'en', null, 1, out, cap]);
        const txt = M.UTF8ToString(out);
        M._free(pp); M._free(out);
        let j = {}; try { j = JSON.parse(txt); } catch { /* an empty or odd answer is "nothing heard" */ }
        send({ id: d.id, type: 'result', text: j.text || '', words: j.words || [], ms: Date.now() - t0 });
      }
    } catch (err) { send({ id: d.id, type: 'error', message: String(err && err.message || err) }); }
  };
}
export const WORKER_SRC = '(' + workerMain.toString() + ')()';

export const limits = (search = globalThis.location ? location.search : '') => {
  const lim = { init: 20000, run: 6000 };   // ms
  if (import.meta.env.DEV || import.meta.env.VITE_SG_TEST === '1') {   // test builds only: the page flags make a device "slow"
    const q = new URLSearchParams(search), n = k => (q.has(k) && Number(q.get(k)) > 0 ? Number(q.get(k)) : null);
    lim.init = n('listeninit') || lim.init; lim.run = n('listenlimit') || lim.run;
  }
  return lim;
};

const S = { worker: null, ready: null, strikes: 0, fails: 0, off: false, seq: 0, pending: new Map(), idle: null, initMs: null };
export const state = () => ({ loaded: !!S.ready, off: S.off, strikes: S.strikes, initMs: S.initMs });

function kill(why) {
  if (S.worker) { try { S.worker.terminate(); } catch { /* gone */ } }
  for (const [, p] of S.pending) p.reject(new Error(why || 'stopped'));
  S.pending.clear(); S.worker = null; S.ready = null; clearTimeout(S.idle);
}
export const shutdown = () => kill('shutdown');

function call(msg, transfer, ms) {
  return new Promise((resolve, reject) => {
    const id = ++S.seq;
    const t = setTimeout(() => { S.pending.delete(id); const e = new Error('slow'); e.slow = true; reject(e); }, ms);
    S.pending.set(id, { resolve: v => { clearTimeout(t); resolve(v); }, reject: e => { clearTimeout(t); reject(e); } });
    S.worker.postMessage({ ...msg, id }, transfer);
  });
}

// start the worker and load the weights from the cache; resolves when the listener can hear. Rejects (and leaves nothing running) when it cannot.
export function ensure() {
  if (S.off) return Promise.reject(new Error('off'));
  if (S.ready) return S.ready;
  const lim = limits();
  S.ready = (async () => {
    const files = await model.read();   // rejects 'missing' when the files are not kept
    const src = URL.createObjectURL(new Blob([WORKER_SRC], { type: 'text/javascript' }));
    S.worker = new Worker(src);
    URL.revokeObjectURL(src);
    S.worker.onmessage = e => { const p = S.pending.get(e.data.id); if (!p) return; S.pending.delete(e.data.id); e.data.type === 'error' ? p.reject(new Error(e.data.message)) : p.resolve(e.data); };
    S.worker.onerror = ev => { for (const [, p] of S.pending) p.reject(new Error(ev && ev.message || 'worker error')); S.pending.clear(); };
    const r = await call({ type: 'init', js: files.js, wasm: files.wasm, cact: files.cact }, [files.wasm, files.cact], lim.init);
    S.initMs = r.ms;
    return true;
  })();
  S.ready.catch(e => {   // a listener that will not start twice in one visit is given up for the rest of it (the turns fall back to hear-yourself)
    if (e && e.slow) S.strikes++; else if (!(e && e.code === 'missing') && ++S.fails >= 2) S.off = true;
    if (S.strikes >= 2) S.off = true;
    kill('init failed');
  });
  return S.ready;
}

// transcribe 16 kHz mono samples. Resolves { text, words, ms }; rejects with .slow = true past the time limit (the worker is stopped).
export async function transcribe(pcm) {
  await ensure();
  clearTimeout(S.idle);
  const lim = limits(), samples = clip(pcm).slice();   // a copy: the buffer is handed to the worker
  try {
    const r = await call({ type: 'run', pcm: samples }, [samples.buffer], lim.run);
    S.idle = setTimeout(() => kill('idle'), 90000);   // free the memory a minute and a half after the last word
    return r;
  } catch (e) {
    if (e && e.slow) { S.strikes++; if (S.strikes >= 2) S.off = true; }
    kill(e && e.slow ? 'slow' : 'error');
    throw e;
  }
}

if (typeof addEventListener === 'function') addEventListener('pagehide', () => kill('pagehide'));
