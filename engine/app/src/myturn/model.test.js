import { describe, it, expect, vi, beforeEach } from 'vitest';
import { createHash } from 'node:crypto';

const body = { 'whistle.cact': Buffer.from('w'.repeat(300)), 'cactus.wasm': Buffer.from('m'.repeat(120)), 'cactus.js': Buffer.from('var createCactus=1;') };
const sha = b => createHash('sha256').update(b).digest('hex');
vi.mock('./files.json', () => ({
  default: { cache: 'sound-garden-whistle-v1', folder: 'whistle/', files: Object.entries(body).map(([name, b]) => ({ name, size: b.length, sha256: createHash('sha256').update(b).digest('hex') })) },
}));
globalThis.location = { href: 'http://localhost:5390/sound-garden/' };

const { make, ModelError, TOTAL, CACHE } = await import('./model.js');

function fakeCaches() {
  const stores = new Map();
  const cache = name => {
    if (!stores.has(name)) stores.set(name, new Map());
    const m = stores.get(name);
    return { put: async (u, r) => { m.set(u, r.clone()); }, match: async u => (m.has(u) ? m.get(u).clone() : undefined), keys: async () => [...m.keys()] };
  };
  const opened = [];
  return { open: async n => { opened.push(n); return cache(n); }, has: async n => stores.has(n), delete: async n => stores.delete(n), stores, opened };
}
const ok = f => new Response(body[f]);
const fetchOf = (over = {}) => vi.fn(async (url) => {
  const f = String(url).split('/').pop();
  if (over[f]) return over[f]();
  return ok(f);
});

let caches;
beforeEach(() => { caches = fakeCaches(); });

describe('install', () => {
  it('fetches every file once, from this site, into its own cache, with progress', async () => {
    const fetch = fetchOf(); const m = make({ caches, fetch, base: './' });
    expect(await m.installed()).toBe(false);
    const seen = [];
    await m.install({ onProgress: p => seen.push(p) });
    expect(await m.installed()).toBe(true);
    expect(fetch).toHaveBeenCalledTimes(3);
    for (const [u] of fetch.mock.calls) expect(u.startsWith('http://localhost:5390/sound-garden/whistle/')).toBe(true);
    expect([...caches.stores.keys()]).toEqual([CACHE]);
    expect(CACHE.startsWith('sound-garden-')).toBe(true);
    expect(CACHE).not.toBe('sg-v1');
    expect(CACHE.startsWith('sound-garden-code-')).toBe(false);
    expect(seen[0]).toMatchObject({ loaded: 0, total: TOTAL });
    expect(seen.at(-1)).toMatchObject({ loaded: TOTAL, total: TOTAL });
    expect(seen.map(p => p.loaded)).toEqual([...seen.map(p => p.loaded)].sort((a, b) => a - b));
  });

  it('a second install downloads nothing', async () => {
    const fetch = fetchOf(); const m = make({ caches, fetch, base: './' });
    await m.install(); fetch.mockClear();
    await m.install();
    expect(fetch).not.toHaveBeenCalled();
  });

  it('a failed file leaves nothing half kept, and the retry fetches only what is missing', async () => {
    let fail = true;
    const fetch = fetchOf({ 'cactus.wasm': () => { if (fail) throw new TypeError('network down'); return ok('cactus.wasm'); } });
    const m = make({ caches, fetch, base: './' });
    await expect(m.install()).rejects.toMatchObject({ code: 'offline' });
    expect(await m.installed()).toBe(false);
    expect(await m.have()).toEqual(['whistle.cact']);   // the whole file that did arrive is kept
    fail = false; fetch.mockClear();
    await m.install();
    expect(await m.installed()).toBe(true);
    expect(fetch.mock.calls.map(([u]) => u.split('/').pop())).toEqual(['cactus.wasm', 'cactus.js']);
  });

  it('a short body is refused (size)', async () => {
    const fetch = fetchOf({ 'whistle.cact': () => new Response(body['whistle.cact'].subarray(0, 10)) });
    const m = make({ caches, fetch, base: './' });
    await expect(m.install()).rejects.toMatchObject({ code: 'size' });
    expect(await m.have()).toEqual([]);
  });

  it('a wrong body of the right size is refused (sha)', async () => {
    const fetch = fetchOf({ 'cactus.js': () => new Response(Buffer.from('x'.repeat(body['cactus.js'].length))) });
    const m = make({ caches, fetch, base: './' });
    await expect(m.install()).rejects.toMatchObject({ code: 'sha' });
    expect(await m.have()).toEqual(['whistle.cact', 'cactus.wasm']);
  });

  it('http errors and a missing Cache Storage are named', async () => {
    const m = make({ caches, fetch: fetchOf({ 'whistle.cact': () => new Response('no', { status: 404 }) }), base: './' });
    await expect(m.install()).rejects.toMatchObject({ code: 'http' });
    const n = make({ caches: undefined, fetch: fetchOf(), base: './' });
    await expect(n.install()).rejects.toBeInstanceOf(ModelError);
    expect(await n.installed()).toBe(false);
  });

  it('a full disk is named', async () => {
    const full = { open: async () => ({ match: async () => undefined, put: async () => { throw new DOMException('quota', 'QuotaExceededError'); } }) };
    const m = make({ caches: full, fetch: fetchOf(), base: './' });
    await expect(m.install()).rejects.toMatchObject({ code: 'storage' });
  });

  it('can be stopped', async () => {
    const ac = new AbortController();
    const fetch = vi.fn(async (u, o) => { ac.abort(); const e = new Error('x'); e.name = 'AbortError'; throw e; });
    const m = make({ caches, fetch, base: './' });
    await expect(m.install({ signal: ac.signal })).rejects.toMatchObject({ code: 'aborted' });
  });
});

describe('read and remove', () => {
  it('hands the worker the three files, only when all are kept', async () => {
    const m = make({ caches, fetch: fetchOf(), base: './' });
    await expect(m.read()).rejects.toMatchObject({ code: 'missing' });
    await m.install();
    const r = await m.read();
    expect(r.js).toBe(body['cactus.js'].toString());
    expect(Buffer.from(r.wasm).equals(body['cactus.wasm'])).toBe(true);
    expect(Buffer.from(r.cact).equals(body['whistle.cact'])).toBe(true);
  });
  it('remove deletes only its own cache', async () => {
    const m = make({ caches, fetch: fetchOf(), base: './' });
    await m.install();
    await (await caches.open('sg-v1')).put('x', new Response('clip'));
    await m.remove();
    expect([...caches.stores.keys()]).toEqual(['sg-v1']);
  });
  it('sha helper matches node', () => { expect(sha(body['cactus.js'])).toHaveLength(64); });
});

describe('looking never creates the cache', () => {
  it('installed() and have() on a device that holds nothing do not open (so do not create) the cache; after remove() the cache stays gone', async () => {
    const m = make({ caches, fetch: fetchOf(), base: './' });
    expect(await m.installed()).toBe(false); expect(await m.have()).toEqual([]);
    expect(caches.opened).toEqual([]); expect(caches.stores.has(CACHE)).toBe(false);
    await m.install(); expect(caches.stores.has(CACHE)).toBe(true);
    await m.remove(); expect(await m.installed()).toBe(false);
    expect(caches.stores.has(CACHE)).toBe(false);   // the old code reopened it here, so "Delete the download" left an empty cache behind
  });
});
