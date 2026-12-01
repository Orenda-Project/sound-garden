// IndexedDB: profiles, per-profile progress, Leitner review cards, days practised, and the weakness record (events, skills, rolled).
// Nothing leaves the phone. The database version never goes down (tools/check_db_version.py): a bad deploy is fixed by deploying a newer page, never by going back.
const NAME = 'sound-garden', VERSION = 2;
let dbp;
export function open() {
  if (dbp) return dbp;
  dbp = new Promise((res, rej) => {
    const r = indexedDB.open(NAME, VERSION);
    r.onupgradeneeded = ev => {
      const d = r.result, old = ev.oldVersion;
      if (old < 1) {
        d.createObjectStore('settings', { keyPath: 'key' });
        d.createObjectStore('profiles', { keyPath: 'id' });
        d.createObjectStore('progress', { keyPath: 'id' });            // {id: profileId, sittings:{key:{done, mini, at}}, lessons:{id:{state, score}}, stickers, village, days:[]}
        const c = d.createObjectStore('cards', { keyPath: 'id' });       // {id: profileId+':'+item, profileId, item, kind, box, due}
        c.createIndex('profileId', 'profileId');
      }
      if (old < 2) {   // the weakness record (src evidence.js, learner.js, weakness.js); nothing above is touched
        const e = d.createObjectStore('events', { keyPath: 'id', autoIncrement: true });   // one judged answer or retry; append-only, the truth
        e.createIndex('pid', 'pid');
        const s = d.createObjectStore('skills', { keyPath: 'id' });      // one record per learner and letter-sound skill; a cache, rebuilt from rolled + events
        s.createIndex('pid', 'pid');
        const o = d.createObjectStore('rolled', { keyPath: 'id' });      // old events folded into per-skill state when the events are pruned (the only copy of that history)
        o.createIndex('pid', 'pid');
      }
    };
    r.onblocked = () => blockedNotice(true);   // another window still holds the old version open
    r.onsuccess = () => {
      blockedNotice(false);
      const d = r.result;
      // a newer page in another window wants to upgrade: let it, but never in the middle of a sitting (its progress save must land first)
      d.onversionchange = () => { const go = () => { if (document.querySelector('.sitting')) return setTimeout(go, 2000); d.close(); dbp = null; }; go(); };
      res(d);
    };
    r.onerror = () => {
      dbp = null; rej(r.error);
      if (r.error?.name === 'VersionError') { try { if (!sessionStorage.getItem('sg-db-reload')) { sessionStorage.setItem('sg-db-reload', '1'); location.reload(); } } catch { /* no storage: stay */ } }   // this page is older than the data: load the newer page once
    };
  });
  return dbp;
}
function blockedNotice(on) {
  try {
    let n = document.getElementById('db-blocked');
    if (!on) { n?.remove(); return; }
    if (n) return;
    n = document.createElement('div'); n.id = 'db-blocked'; n.setAttribute('role', 'alert');
    n.style.cssText = 'position:fixed;inset:0;z-index:99999;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;padding:24px;text-align:center;background:#fff;color:#111;font:20px/1.4 system-ui,sans-serif';
    n.innerHTML = '<p>Please close the other Sound Garden window.</p>';
    const b = document.createElement('button'); b.textContent = 'Try again'; b.style.cssText = 'min-height:48px;padding:0 24px;font:inherit'; b.onclick = () => location.reload();
    n.append(b); document.body.append(n);
  } catch { /* no DOM: nothing to show */ }
}
async function tx(store, mode, fn) {
  const d = await open();
  return new Promise((res, rej) => {
    const t = d.transaction(store, mode), st = t.objectStore(store);
    let out; const r = fn(st);
    if (r) r.onsuccess = () => { out = r.result; };
    t.oncomplete = () => res(out); t.onerror = () => rej(t.error);
  });
}
export const get = (s, k) => tx(s, 'readonly', st => st.get(k));
export const put = (s, v) => tx(s, 'readwrite', st => st.put(v));
export const del = (s, k) => tx(s, 'readwrite', st => st.delete(k));
export const all = s => tx(s, 'readonly', st => st.getAll());
export const byPid = (s, pid) => tx(s, 'readonly', st => st.index('pid').getAll(pid));              // oldest first (the index orders by pid, then by key)
export const byPidFirst = (s, pid, n) => tx(s, 'readonly', st => st.index('pid').getAll(pid, n));
export const countPid = (s, pid) => tx(s, 'readonly', st => st.index('pid').count(pid));
export const addMany = (s, list) => tx(s, 'readwrite', st => { for (const v of list) st.add(v); });
export const putMany = (s, list) => tx(s, 'readwrite', st => { for (const v of list) st.put(v); });
export async function write(stores, fn) {   // one transaction over several stores: fn(stores) must only issue requests (no awaiting), so it commits or fails as one
  const d = await open();
  return new Promise((res, rej) => { const t = d.transaction(stores, 'readwrite'); fn(Object.fromEntries(stores.map(n => [n, t.objectStore(n)]))); t.oncomplete = () => res(); t.onerror = () => rej(t.error); t.onabort = () => rej(t.error); });
}
export const byProfile = (s, pid) => tx(s, 'readonly', st => st.index('profileId').getAll(pid));
export async function setting(key, value) {
  if (value === undefined) return (await get('settings', key))?.value;
  return put('settings', { key, value });
}
export async function progress(pid) {
  return (await get('progress', pid)) || { id: pid, sittings: {}, lessons: {}, stickers: [], village: [], days: [], sittingCount: 0 };
}
export const saveProgress = p => put('progress', p);
