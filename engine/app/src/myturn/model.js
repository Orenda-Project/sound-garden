// The listening files (Cactus Whistle and its engine): fetched from THIS site only, after a grown-up (or the ?listen=1 test flag) turns listening on,
// checked against files.json (size and SHA-256), and kept in their own cache so they work offline. Nothing is fetched before that.
//   cache name: sound-garden-whistle-v1. It starts with "sound-garden-" and not with the service worker's "sound-garden-code-", so the worker never deletes
//   it, and it is not "sg-v1" (the clips). The service worker does not touch /whistle/ requests at all (public/sw.js), so nothing is cached twice.
//   A file goes into the cache only when it arrived whole and matched; a half download leaves nothing behind and the next try starts that file again.
import FILES from './files.json';

export const CACHE = FILES.cache;
export const TOTAL = FILES.files.reduce((n, f) => n + f.size, 0);
export const mb = n => (n / 1048576).toFixed(1);

const absIn = (name, base, files) => new URL(`${base}${files.folder}${name}`, location.href).href;
const defaults = () => ({ caches: globalThis.caches, fetch: globalThis.fetch.bind(globalThis), base: import.meta.env.BASE_URL || './' });

export class ModelError extends Error {
  constructor(code, msg) { super(msg || code); this.code = code; }
}

// a short sentence for a grown-up, per failure code
export const WHY = {
  offline: 'The download did not start. Check the internet and try again.',
  http: 'The files could not be found on the server. Try again later.',
  size: 'The download arrived damaged. Try again.',
  sha: 'The download arrived damaged. Try again.',
  storage: 'There is not enough space on this device to keep the files.',
  unsupported: 'This browser cannot keep the files for offline use.',
  aborted: 'The download was stopped.',
};

// `files` is the list this store keeps: the listening files by default; soundcheck.js passes sc-files.json (its own cache, its own folder)
export function make(dep = {}, files = FILES) {
  const d = { ...defaults(), ...dep };
  const abs = (name, base) => absIn(name, base, files);
  const open = () => d.caches.open(files.cache);

  // which files are already kept (a file counts only if its stored size and SHA-256 headers match files.json)
  async function have() {
    if (!d.caches) return [];
    if (d.caches.has && !(await d.caches.has(files.cache))) return [];   // looking must not create the cache: after "Delete the download" an empty one would reappear at once
    const c = await open(), out = [];
    for (const f of files.files) {
      const r = await c.match(abs(f.name, d.base));
      if (r && r.headers.get('x-sg-sha256') === f.sha256 && Number(r.headers.get('x-sg-size')) === f.size) out.push(f.name);
    }
    return out;
  }
  const installed = async () => (await have()).length === files.files.length;

  async function sha256(buf) {
    const subtle = globalThis.crypto && globalThis.crypto.subtle;
    if (!subtle) return null;   // an insecure context has no digest: the size check still runs
    return [...new Uint8Array(await subtle.digest('SHA-256', buf))].map(b => b.toString(16).padStart(2, '0')).join('');
  }

  // fetch one file whole, counting bytes as they arrive
  async function one(f, signal, onBytes) {
    let res;
    try { res = await d.fetch(abs(f.name, d.base), { cache: 'no-store', credentials: 'omit', signal }); }
    catch (e) { throw new ModelError(e && e.name === 'AbortError' ? 'aborted' : 'offline', e && e.message); }
    if (!res.ok) throw new ModelError('http', `${res.status} ${f.name}`);
    const parts = []; let got = 0;
    try {
      if (res.body && res.body.getReader) {
        const rd = res.body.getReader();
        for (;;) { const { done, value } = await rd.read(); if (done) break; parts.push(value); got += value.length; onBytes(value.length); }
      } else { const b = new Uint8Array(await res.arrayBuffer()); parts.push(b); got = b.length; onBytes(b.length); }
    } catch (e) { throw new ModelError(e && e.name === 'AbortError' ? 'aborted' : 'offline', e && e.message); }
    if (got !== f.size) throw new ModelError('size', `${f.name}: ${got} of ${f.size} bytes`);
    const blob = new Blob(parts);
    const sum = await sha256(await blob.arrayBuffer());
    if (sum && sum !== f.sha256) throw new ModelError('sha', f.name);
    return blob;
  }

  // download every missing file; onProgress({loaded, total, file}) counts bytes of the files still missing; resolves when all are kept
  async function install({ onProgress = () => {}, signal } = {}) {
    if (!d.caches) throw new ModelError('unsupported');
    const have0 = new Set(await have());
    const todo = files.files.filter(f => !have0.has(f.name));
    const total = todo.reduce((n, f) => n + f.size, 0);
    let loaded = 0;
    onProgress({ loaded, total, file: null });
    for (const f of todo) {
      const blob = await one(f, signal, n => { loaded += n; onProgress({ loaded, total, file: f.name }); });
      try {
        const c = await open();
        await c.put(abs(f.name, d.base), new Response(blob, { headers: { 'x-sg-sha256': f.sha256, 'x-sg-size': String(f.size), 'content-type': 'application/octet-stream' } }));
      } catch (e) { throw new ModelError('storage', e && e.message); }
    }
    return true;
  }

  // the three files as the worker wants them: { js: string, wasm: ArrayBuffer, cact: ArrayBuffer }
  async function read() {
    if (!(await installed())) throw new ModelError('missing');
    const c = await open(), get = n => c.match(abs(n, d.base));
    const [js, wasm, cact] = await Promise.all([get('cactus.js').then(r => r.text()), get('cactus.wasm').then(r => r.arrayBuffer()), get('whistle.cact').then(r => r.arrayBuffer())]);
    return { js, wasm, cact };
  }

  // every file this store keeps, as bytes: { [name]: ArrayBuffer } (the sound checker's two files; read() above is the listener's three)
  async function readAll() {
    if (!(await installed())) throw new ModelError('missing');
    const c = await open(), out = {};
    for (const f of files.files) out[f.name] = await (await c.match(abs(f.name, d.base))).arrayBuffer();
    return out;
  }

  async function remove() { if (d.caches) await d.caches.delete(files.cache); }

  return { have, installed, install, read, readAll, remove };
}

export const model = make();
