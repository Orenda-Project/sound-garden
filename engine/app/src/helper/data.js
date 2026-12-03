// Glue for the report and the helper: read the answer record from the device, build the profile (profile.js) and the content environment (plan.js).
// Nothing here leaves the device. Extra values live in the existing `settings` store: `aiTrust:<pid>` and `helper:<pid>`.
import * as db from '../db.js';
import { LESSONS, lexicon, options, g2p, entry, audioIndex, sittingsFor } from '../content.js';
import { allSittings } from '../path.js';
import { makeSplitter } from '../sayit-split.js';
import { buildProfile, isMachine } from './profile.js';
import { TUNING } from '../learner.js';
import { planSession } from './plan.js';
import { localDay } from '../localday.js';

const hasClip = k => !!audioIndex.clips[k];
const S = makeSplitter({ entry, g2p, hasClip });
const weakness = () => import('../weakness.js');

export const trustKey = pid => `aiTrust:${pid}`;
export const helperKey = pid => `helper:${pid}`;
export const loadTrust = async pid => (await db.setting(trustKey(pid))) || {};
export const loadHelper = async pid => (await db.setting(helperKey(pid))) || { runs: [], stepBacks: {} };

// the graphemes the learner's passed sittings taught, in lesson order
export function taughtOrder(prog, track) {
  const order = [];
  for (const l of LESSONS) for (const s of sittingsFor(l, track)) if (prog.sittings?.[s.key]?.passed) for (const g of s.new || []) if (!order.includes(g)) order.push(g);
  return order;
}
// the whole lesson order of letter sounds (for stepping back)
export const lessonOrder = track => [...new Set(allSittings(track).flatMap(s => s.new || []))].filter(g => g2p[g]).map(g => `${g}:${g2p[g]}`);

export function contentEnv(prog, track) {
  const taught = new Set(taughtOrder(prog, track));
  const begun = new Set(LESSONS.filter(l => sittingsFor(l, track).some(s => prog.sittings?.[s.key]?.passed)).map(l => l.id));
  const hearts = new Set(LESSONS.filter(l => begun.has(l.id)).flatMap(l => (l.heart || []).map(x => String(x.word).toLowerCase())));
  const stories = LESSONS.filter(l => begun.has(l.id) && l.read).map(l => {
    const r = l.read, tr = track === 'B' && r.B && !r.B.sameAsA ? 'B' : 'A';
    return { lid: l.id, text: r[tr]?.text || '', clips: (r[tr]?.clips || [...Array(20).keys()]).map(i => `read:${l.id}:${tr}:${i}`), hearts };
  }).filter(s => s.text);
  return { g2p, lexicon, options, hasClip, taught, order: lessonOrder(track), annotate: w => S.annotate(S.fromWord(w), taught), stories };
}

// everything the report and the helper need for one learner
export async function loadLearner(pid) {
  const w = await weakness(); await w.flush();
  const [events, rolled, prog, trust, helper, profileRec] = await Promise.all([db.byPid('events', pid), db.byPid('rolled', pid), db.progress(pid), loadTrust(pid), loadHelper(pid), db.get('profiles', pid)]);
  const track = profileRec?.track || 'A', env = contentEnv(prog, track);
  const profile = buildProfile({ events, rolled: Object.fromEntries(rolled.map(r => [r.id, r.state])), taught: w.taughtDays(prog), trust, order: env.order });
  return { pid, name: profileRec?.name || 'This learner', track, profile, helper, env, prog, events, trust };
}

// Should Home offer "Practice my sounds"? Cheap first: one count, and no work at all below the fewest answers that can make a sound "still growing".
// The full read (6 reads and a fold) runs only past that, and its answer is kept for the session until the learner's events change (count or day).
let cache = null;
export const invalidate = () => { cache = null; };
export async function helperWanted(pid) {
  const w = await weakness(); await w.flush();   // the chunk is already loaded once any sitting has run; this waits for a pending write
  const n = await db.countPid('events', pid), key = `${pid}|${n}|${localDay()}`;
  if (n < TUNING.growing.minTries) return false;
  if (cache?.key === key) return cache.v;
  const L = await loadLearner(pid);
  const v = L.profile.sounds.some(s => s.state === 'growing') && planSession(L.profile, L.helper, localDay(), L.env).steps.length > 0;
  cache = { key, v };
  return v;
}

// "It was right": delete the machine misreading notes for this sound, halve the trust in machine hearing for it (1 to 0.5, then 0), fold the records again.
// Taps and tiles are never touched.
export async function itWasRight(pid, skill) {
  const w = await weakness(); await w.flush();
  const events = await db.byPid('events', pid);
  let removed = 0;
  for (const e of events) if (isMachine(e) && !e.ok && (e.sk || []).some(s => s[0] === skill)) { await db.del('events', e.id); removed++; }
  const trust = await loadTrust(pid), t = trust[skill] == null ? 1 : trust[skill];
  trust[skill] = t > 0.5 ? 0.5 : 0;
  await db.setting(trustKey(pid), trust);
  await w.rebuildSkills(pid);
  invalidate();
  return { removed };   // notes already folded into `rolled` (old events) cannot be taken out: the caller says so
}
