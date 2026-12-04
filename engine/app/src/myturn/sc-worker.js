// The sound checker's worker: the 100 ms-class front end and the network run here, never on the page's thread. It is given the two kept files as bytes (read from
// the cache by soundcheck.js) and 16 kHz mono samples; it answers with the 43 probabilities. It touches no network, no storage and no page.
import { scorer } from './sc-core.js';

let score = null, keys = null;
const send = (m, tr) => self.postMessage(m, tr || []);
self.onmessage = e => {
  const d = e.data;
  try {
    if (d.type === 'init') {
      const t0 = Date.now(), cfg = JSON.parse(new TextDecoder().decode(d.cfg));
      score = scorer(cfg, new Uint8Array(d.onnx)); keys = cfg.keys;
      send({ id: d.id, type: 'ready', keys, ms: Date.now() - t0 });
    } else if (d.type === 'run') {
      const t0 = Date.now(), p = score(new Float32Array(d.pcm));   // trim, front end, network; null = nothing to check
      send({ id: d.id, type: 'result', p: p ? Array.from(p) : null, ms: Date.now() - t0 });
    }
  } catch (err) { send({ id: d.id, type: 'error', message: String(err && err.message || err) }); }
};
