// The weakness record, part 3: keep it on the device. Glue between the pure parts (evidence.js, learner.js) and IndexedDB (db.js).
// Nothing here is shown to the learner, nothing leaves the phone, and a lesson never waits for a write here or breaks if one fails.
//
//   events   append-only, one per judged answer or retry (the truth)
//   skills   per learner and letter-sound skill: counters + estimate (a cache: rebuildSkills() makes it again from rolled + events + progress)
//   rolled   old events folded into per-skill state when events are pruned (the only copy of that history)
import * as db from './db.js';
import { entry, options, g2p, lessonById, sittingsFor } from './content.js';
import { buildEvents, skillId } from './evidence.js';
import { SKILL_SCHEMA, TUNING, emptySkill, applyEvent, foldEvents, patternedSessions, patternHit, classifyAll } from './learner.js';
import { localDay } from './localday.js';

// Storage bound. One event is about 300 bytes (measured, M3-build-spec.md); 1,500 events is about 0.45 MB per learner. Older events fold into `rolled`
// 500 at a time, so a learner never holds more than KEEP + BATCH events.
export const KEEP = 1500, BATCH = 500;
const env = { entry, options, g2p };
let chain = Promise.resolve();
const queue = fn => (chain = chain.then(fn).catch(e => { console.warn('weakness:', e); }));
export const flush = () => chain;

const sessions = new Map();   // sitting run -> { taps: [[position, right]], flagged }
function guard(ev) {          // the tapping-pattern guard, one sitting at a time; true the moment a sitting first looks patterned
  if (ev.ev !== 'tap' || (ev.n || 1) !== 1 || ev.to || ev.ps == null) return false;
  const s = sessions.get(ev.ss) || sessions.set(ev.ss, { taps: [], flagged: false }).get(ev.ss);
  s.taps.push([ev.ps, !!ev.ok]); if (s.taps.length > TUNING.pattern.window) s.taps.shift();
  if (!s.flagged && patternHit(s.taps)) { s.flagged = true; return true; }
  return false;
}

// Called for every finished item (session.js ctx.log / ctx.record). Never throws, never waits for the database.
export function log(pid, where, item, kind, r) {
  try {
    const evs = buildEvents({ pid, t: Date.now(), day: localDay(), ss: where.ss, sit: where.sit, st: where.st }, item, kind, r || {}, env);
    if (!evs.length) return chain;
    return queue(async () => {
      await db.addMany('events', evs);
      if (evs.map(guard).some(Boolean)) return rebuildNow(pid);          // a sitting just looked patterned: its taps count for nothing, so fold everything again
      const flagged = new Set([...sessions].filter(([, v]) => v.flagged).map(([k]) => k));
      const need = new Set(evs.flatMap(e => [...(e.sk || []).map(s => s[0]), ...(e.mx || []).map(m => m[0])]));
      const sk = {};
      for (const id of need) { const rec = await db.get('skills', `${pid}|${id}`); if (rec) sk[rec.id] = rec; }
      const touched = new Set();
      for (const e of evs) for (const id of applyEvent(sk, e, flagged)) touched.add(`${pid}|${id}`);
      await db.putMany('skills', [...touched].map(k => sk[k]));
    });
  } catch (e) { console.warn('weakness:', e); return chain; }
}

// which skills a passed sitting taught, and on which local day (the day of its last run: progress keeps one `at` per sitting)
export function taughtDays(prog) {
  const out = {};
  for (const [key, rec] of Object.entries(prog.sittings || {})) {
    if (!rec.passed) continue;
    const [lid, track] = key.split(':'), lesson = lessonById(lid), sit = lesson && sittingsFor(lesson, track).find(s => s.key === key);
    const day = rec.at ? localDay(new Date(rec.at)) : null;
    for (const g of sit?.new || []) {
      if (!g2p[g]) continue;
      const id = skillId(g, g2p[g]);
      if (!(id in out) || (day && (!out[id] || day < out[id]))) out[id] = day;
    }
  }
  return out;
}

// Rebuild every skill record of one learner from rolled + events + progress. Same input, same output (no clock, no randomness).
const rebuildNow = async pid => {
    const [events, rolled, prog, old] = await Promise.all([db.byPid('events', pid), db.byPid('rolled', pid), db.progress(pid), db.byPid('skills', pid)]);
    const start = Object.fromEntries(rolled.map(r => [r.id, r.state]));
    const sk = foldEvents(start, events, patternedSessions(events));
    for (const [skill, day] of Object.entries(taughtDays(prog))) {
      const key = `${pid}|${skill}`, rec = sk[key] || Object.assign(emptySkill(pid, skill), { migrated: true });
      if (day && (!rec.taughtDay || day < rec.taughtDay)) rec.taughtDay = day;
      sk[key] = rec;
    }
    await db.write(['skills'], s => { for (const o of old) s.skills.delete(o.id); for (const rec of Object.values(sk)) s.skills.put(rec); });
};
export const rebuildSkills = pid => queue(() => rebuildNow(pid));
// after a sitting: record the sound(s) it taught, and keep the event store small
export function afterSitting(pid) {
  return queue(async () => {
    const prog = await db.progress(pid), taught = taughtDays(prog), put = [];
    for (const [skill, day] of Object.entries(taught)) {
      let rec = await db.get('skills', `${pid}|${skill}`), changed = false;
      if (!rec) { rec = Object.assign(emptySkill(pid, skill), { migrated: true }); changed = true; }   // made from progress, not from answers
      if (day && (!rec.taughtDay || day < rec.taughtDay)) { rec.taughtDay = day; changed = true; }
      if (changed) put.push(rec);
    }
    if (put.length) await db.putMany('skills', put);
    while ((await db.countPid('events', pid)) > KEEP + BATCH) await rollUp(pid, BATCH);
  });
}
// fold the oldest `n` events into `rolled` and delete them, in one transaction (all or nothing)
async function rollUp(pid, n) {
  const oldest = await db.byPidFirst('events', pid, n);
  if (!oldest.length) return;
  const rolled = await db.byPid('rolled', pid), start = Object.fromEntries(rolled.map(r => [r.id, r.state]));
  const sk = foldEvents(start, oldest, patternedSessions(oldest));
  await db.write(['rolled', 'events'], s => { for (const [id, state] of Object.entries(sk)) s.rolled.put({ id, pid, state }); for (const e of oldest) s.events.delete(e.id); });
}

// after an upgrade or a change of the skill rules: rebuild everyone once (idle). The marker lives in settings.
export async function init() {
  try {
    const want = `${SKILL_SCHEMA}.${TUNING.version}`;
    if ((await db.setting('skillSchema')) === want) return;
    for (const p of await db.all('profiles')) await rebuildSkills(p.id);
    await db.setting('skillSchema', want);
  } catch (e) { console.warn('weakness init:', e); }
}
export async function view(pid) { await chain; return classifyAll(Object.fromEntries((await db.byPid('skills', pid)).map(s => [s.id, s]))); }

// test and review hooks (window.__engine.weakness)
window.__engine = window.__engine || { trace: [], missing: [] };
window.__engine.weakness = { flush, rebuildSkills, init, view, events: async pid => { await chain; return db.byPid('events', pid); }, skills: async pid => { await chain; return db.byPid('skills', pid); }, rolled: pid => db.byPid('rolled', pid), afterSitting, KEEP, BATCH };
