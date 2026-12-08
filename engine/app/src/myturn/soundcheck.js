// The sound checker, page side (round 2, docs/sound-checker/ROUND-2.md). Loaded with import() ONLY after soundCheckOn() (flag.js) said yes, which
// needs a grown-up to have ticked listening AND "I heard it". With either off nothing here is fetched, parsed or run.
//
// What it may do: for ONE of ten sounds (sc-sounds.js), tell the turn "yes, I heard that sound". That is its only output.
// What it never does: say a sound is wrong, return a score, block anything, or write to the learner's record. A miss, a quiet take, a slow phone, a failed
// download, a browser with no Worker all return the same thing: null, "no check", exactly as if the switch were off.
// Privacy: the take's samples go to a Web Worker made from this site's own code and nowhere else. The two files (about 0.5 MB) are fetched once, from this
// site only, into their own cache (sound-garden-soundcheck-v1: not sg-v1 and not sound-garden-code-*, and public/sw.js leaves /soundcheck/ alone).
import { make } from './model.js';
import SCFILES from './sc-files.json';
import TH from './sc-thresholds.json';
import { canCheck } from './sc-sounds.js';

export const limits = () => ({ init: 20000, run: 8000 });   // ms. Two slow runs in one visit switch the checker off for the rest of it (as listen.js does)
const MIN_SAMPLES = 1600;   // 100 ms: the same floor sc-core.js trims to

const defaultMark = (type, data) => import('../audio.js').then(m => m.mark(type, data), () => {});   // the session trace; audio.js is loaded by the page already
const defaultSpawn = () => new Worker(new URL('./sc-worker.js', import.meta.url), { type: 'module' });

export function makeChecker(dep = {}) {
  const store = dep.store || make({}, SCFILES), spawn = dep.spawn || defaultSpawn, note = dep.mark || defaultMark, lim = dep.limits || limits;
  const S = { worker: null, ready: null, keys: null, strikes: 0, fails: 0, off: false, seq: 0, pending: new Map(), idle: null, tried: false };

  function kill(why) {
    if (S.worker) { try { S.worker.terminate(); } catch { /* gone */ } }
    for (const [, p] of S.pending) p.reject(new Error(why || 'stopped'));
    S.pending.clear(); S.worker = null; S.ready = null; clearTimeout(S.idle);
  }
  function call(msg, transfer, ms) {
    return new Promise((resolve, reject) => {
      const id = ++S.seq, t = setTimeout(() => { S.pending.delete(id); const e = new Error('slow'); e.slow = true; reject(e); }, ms);
      S.pending.set(id, { resolve: v => { clearTimeout(t); resolve(v); }, reject: e => { clearTimeout(t); reject(e); } });
      S.worker.postMessage({ ...msg, id }, transfer);
    });
  }

  // get the two files into the cache (once per visit, from this site) and start the worker. Rejects, leaving nothing running, when it cannot.
  function ensure() {
    if (S.off) return Promise.reject(new Error('off'));
    if (S.ready) return S.ready;
    S.ready = (async () => {
      if (!(await store.installed())) {
        if (S.tried || (typeof navigator !== 'undefined' && navigator.onLine === false)) throw Object.assign(new Error('missing'), { code: 'missing' });
        S.tried = true;
        await store.install();
      }
      const f = await store.readAll();
      S.worker = spawn();
      S.worker.onmessage = e => { const p = S.pending.get(e.data.id); if (!p) return; S.pending.delete(e.data.id); e.data.type === 'error' ? p.reject(new Error(e.data.message)) : p.resolve(e.data); };
      S.worker.onerror = ev => { S.off = true; kill(ev && ev.message || 'worker error'); };   // a crashed worker is not asked again this visit: no later turn waits for it
      const r = await call({ type: 'init', onnx: f['sound_checker.onnx'], cfg: f['mel_config.json'] }, [f['sound_checker.onnx'], f['mel_config.json']], lim().init);
      S.keys = r.keys;
      return true;
    })();
    S.ready.catch(e => {
      if (e && e.slow) S.strikes++; else if (!(e && e.code === 'missing') && ++S.fails >= 2) S.off = true;
      if (S.strikes >= 2) S.off = true;
      kill('init failed');
    });
    return S.ready;
  }

  // warm up in the background (the grown-up has just ticked the switch): never throws, never shows anything
  async function preload() { try { await ensure(); } catch { /* no check later */ } }

  // pid: the sound being taught. take: the recorded take (rec.js: take.pcm() is 16 kHz mono). Resolves true ("heard it") or null (no check, for ANY other reason).
  async function check(take, pid) {
    try {
      const th = TH.sounds[pid];
      if (!canCheck(pid) || !th || th.confirm !== true || S.off) return null;   // an unlisted sound never loads anything
      const pcm = await take.pcm();
      if (!pcm || pcm.length < MIN_SAMPLES) return null;
      await ensure();
      clearTimeout(S.idle);
      const samples = pcm.slice();   // a copy: the buffer goes to the worker
      let r;
      try { r = await call({ type: 'run', pcm: samples.buffer }, [samples.buffer], lim().run); }
      catch (e) { if (e && e.slow) { S.strikes++; if (S.strikes >= 2) S.off = true; } kill(e && e.slow ? 'slow' : 'error'); return null; }
      S.idle = setTimeout(() => kill('idle'), 90000);   // free the memory a minute and a half after the last turn
      const i = S.keys ? S.keys.indexOf(pid) : -1;
      if (!r.p || i < 0) return null;
      if (r.p[i] >= th.threshold) { note('my-turn', { step: 'sound-heard', key: pid, p: Math.round(r.p[i] * 1000) / 1000 }); return true; }   // only a heard result is noted; a miss leaves no trace
      return null;
    } catch { return null; }
  }
  // the grown-up unticked the box (or listening): stop, and delete the kept files
  async function remove() { kill('removed'); S.off = false; S.tried = false; try { await store.remove(); } catch { /* nothing kept */ } }
  return { check, preload, remove, state: () => ({ loaded: !!S.ready, off: S.off, strikes: S.strikes }), shutdown: () => kill('shutdown') };
}

const shared = makeChecker();
export const check = shared.check, preload = shared.preload, remove = shared.remove, state = shared.state;
if (typeof addEventListener === 'function') addEventListener('pagehide', () => shared.shutdown());
