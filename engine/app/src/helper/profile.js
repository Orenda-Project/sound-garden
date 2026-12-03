// The student profile, read for a grown-up and for the practice helper. PURE: events and records in, plain objects out (no DOM, no database, no clock).
// It folds the answer record with learner.js (same rules, same TUNING) after ONE filter: the provisional-evidence rule (PLAN-v6 3.5).
//   - a machine reading is an event with ev 'heard' and src 'machine'
//   - a machine RIGHT reading is positive evidence and is kept (unless the grown-up has turned machine hearing off for that sound: trust 0)
//   - a machine MISreading is a note. It is kept only for a sound the learner's own taps or tiles (or a person's ear) also missed, on enough days, and only for
//     those sounds. Otherwise it is dropped here, so it never makes a sound "still growing", never starts practice and never reaches the report.
//     (PLAN 3.5 also confirms a note when the same misreading is heard on another day. The stored event does not say which sound the model heard changed,
//     so a machine-only repeat is kept as a note: stricter than the plan, on purpose.)
import { foldEvents, classify, emptySkill, patternedSessions } from '../learner.js';

export const isMachine = e => e.ev === 'heard' && e.src === 'machine';
const idsOf = e => (e.sk || []).map(s => s[0]);

// skill -> Set of local days on which the learner's own answers (taps, tiles, a person's ear) missed that sound
export function ownMissDays(events) {
  const m = new Map(), add = (id, day) => { if (!m.has(id)) m.set(id, new Set()); m.get(id).add(day); };
  for (const e of events) {
    if (isMachine(e) || e.ev === 'self' || (e.n || 1) !== 1 || e.to || e.ok) continue;
    if (e.ev === 'heard') for (const id of idsOf(e)) add(id, e.day);
    else for (const [id] of e.mx || []) add(id, e.day);
  }
  return m;
}

// trust: { skillId: 1 | 0.5 | 0 } (missing = 1). Returns the events the profile is built from.
export function filterMachine(events, trust = {}) {
  const own = ownMissDays(events), out = [];
  for (const e of events) {
    if (!isMachine(e)) { out.push(e); continue; }
    const t = id => (trust[id] == null ? 1 : trust[id]);
    let keep = idsOf(e).filter(id => t(id) > 0);
    if (!e.ok) keep = keep.filter(id => (own.get(id)?.size || 0) >= (t(id) < 1 ? 2 : 1));
    if (!keep.length) continue;
    out.push(keep.length === (e.sk || []).length ? e : { ...e, sk: e.sk.filter(s => keep.includes(s[0])) });
  }
  return out;
}

// what the learner picked instead of a sound: [{ instead, mu ('g' letter | 'p' sound id), n, day }], most picks first, then newest. Taps and tiles only.
export function mixOf(events, skill) {
  const by = new Map();
  for (const e of events) {
    if (isMachine(e) || (e.n || 1) !== 1 || e.to || e.ok) continue;
    for (const [id, instead] of e.mx || []) {
      if (id !== skill || instead == null || instead === '') continue;
      const k = `${e.mu || 'g'}|${instead}`, m = by.get(k) || { instead, mu: e.mu || 'g', n: 0, day: e.day };
      m.n++; if (e.day > m.day) m.day = e.day; by.set(k, m);
    }
  }
  return [...by.values()].sort((a, b) => b.n - a.n || (a.day < b.day ? 1 : a.day > b.day ? -1 : 0));
}

export const splitSkill = id => { const i = id.indexOf(':'); return [id.slice(0, i), id.slice(i + 1)]; };
export const STATE_ORDER = ['knows', 'growing', 'notMet'];

// { events, rolled: {id: state}, taught: {skillId: day|null}, trust, order: [skillId] (lesson order, optional) } -> { sounds, tries }
export function buildProfile({ events = [], rolled = {}, taught = {}, trust = {}, order = [] } = {}) {
  const kept = filterMachine(events, trust);
  const sk = foldEvents(rolled, kept, patternedSessions(kept));
  const pid = events[0]?.pid ?? Object.values(rolled)[0]?.pid ?? 'p';
  for (const [skill, day] of Object.entries(taught)) {
    const key = Object.keys(sk).find(k => sk[k].skill === skill) || `${pid}|${skill}`;
    const rec = sk[key] || Object.assign(emptySkill(pid, skill), { migrated: true });
    if (day && (!rec.taughtDay || day < rec.taughtDay)) rec.taughtDay = day;
    sk[key] = rec;
  }
  const machineSkills = new Set(kept.filter(e => isMachine(e) && !e.ok).flatMap(idsOf));
  const rank = id => { const i = order.indexOf(id); return i < 0 ? 1e6 : i; };
  const sounds = [];
  for (const s of Object.values(sk)) {
    const c = classify(s);
    if (c.why === 'unseen') continue;
    const [g, p] = splitSkill(s.skill), t = s.by.tap, l = s.by.tile, h = s.by.heard;
    sounds.push({
      skill: s.skill, g, p, state: c.state, why: c.why, pL: s.pL,
      tries: t.n + l.n + h.n, right: t.k + l.k + h.k, days: s.days.length, real: { ...s.real }, madeUp: { ...s.madeUp },
      mix: mixOf(kept, s.skill), machine: machineSkills.has(s.skill), taughtDay: s.taughtDay,
    });
  }
  sounds.sort((a, b) => rank(a.skill) - rank(b.skill) || (a.skill < b.skill ? -1 : 1));
  return { sounds, tries: sounds.reduce((n, s) => n + s.tries, 0) };
}
export const groups = profile => Object.fromEntries(STATE_ORDER.map(st => [st, profile.sounds.filter(s => s.state === st)]));

// ---- kind words (one place, scanned by a test) ----
export const BANNED = /\b(weak|weakness|fail|failed|failing|poor|bad|wrong|behind|score|slow|struggl\w*)\b/i;
export const q = g => `‘${g}’`;
const list = a => a.length < 2 ? a.join('') : a.length === 2 ? `${a[0]} and ${a[1]}` : `${a.slice(0, -1).join(', ')} and ${a.at(-1)}`;
export const labelOf = (m, g2p) => {   // the letters a mix-up points at: a letter as it is, a sound id as a one-letter spelling that has it
  if (m.mu === 'g') return g2p[m.instead] ? m.instead : null;
  return Object.keys(g2p).filter(g => g2p[g] === m.instead && /^[a-z]$/.test(g))[0] || null;
};
export function reason(s, g2p = {}) {
  const m = s.mix.map(x => labelOf(x, g2p)).find(Boolean);
  switch (s.why) {
    case 'proof-on-a-later-day': return 'Right again on a later day, including a built or made-up word.';
    case 'low-estimate': return m ? `Often picked ${q(m)} instead. A little more practice will help.` : 'Some answers got mixed up. A little more practice will help.';
    case 'person-heard-misses': return 'Heard mixed up on two different days. A little more practice will help.';
    case 'taught-no-evidence-yet': return 'Taught. Answers will show here after the next lesson.';
    case 'few-tries': return 'Only a few tries so far, too few to tell.';
    case 'one-day-only': return 'All the tries were on one day. Another day will show more.';
    case 'no-made-up-or-tile-proof': return 'Going well. A built word or a made-up word will show it sticks.';
    case 'no-later-day-pass': return 'Going well. A right answer on a later day will show it sticks.';
    default: return 'Mostly right. A few more tries will make it clear.';
  }
}
export const countsLine = s => !s.tries ? 'No answers yet' : `right ${s.right} of ${s.tries}, on ${s.days} ${s.days === 1 ? 'day' : 'days'}`;
export function apartLine(s) {
  const bits = [];
  if (s.real.n) bits.push(`Real words ${s.real.k} of ${s.real.n}`);
  if (s.madeUp.n) bits.push(`Made-up words ${s.madeUp.k} of ${s.madeUp.n}`);
  return bits.join(' · ');
}
// two or three plain sentences at the top. stepBacks: { skillId: toSkillId } for sounds that are being practised through an earlier one.
export function topSentences(profile, name = 'This learner', g2p = {}, stepBacks = {}) {
  if (!profile.tries) return [`${name} has not answered any questions yet.`, 'After a lesson or two, their sounds will show here.'];
  const G = groups(profile), grow = G.growing;
  const out = [`${name} knows ${G.knows.length} ${G.knows.length === 1 ? 'sound' : 'sounds'} well. ${grow.length} ${grow.length === 1 ? 'is' : 'are'} still growing and ${G.notMet.length} ${G.notMet.length === 1 ? 'is' : 'are'} not met yet.`];
  if (!grow.length) { out.push('Nothing needs extra practice right now. Keep going with the next lesson.'); return out; }
  const names = grow.slice(0, 3).map(s => q(s.g));
  const m = grow.map(s => { const l = s.mix[0] && labelOf(s.mix[0], g2p); return l ? [s.g, l] : null; }).find(Boolean);
  out.push(`Next, practise ${list(names)}${grow.length > 3 ? ' and more' : ''}${m ? `: ${q(m[0])} and ${q(m[1])} are getting mixed up` : ''}.`);
  const sb = grow.find(s => stepBacks[s.skill]);
  out.push(sb ? `We went back to ${q(splitSkill(stepBacks[sb.skill])[0])} first, because ${q(sb.g)} is taking longer.` : 'The Practice my sounds button on Home builds a short round for them.');
  return out;
}
export const shareText = (name, profile, g2p, stepBacks = {}, examples = {}) => {
  const G = groups(profile), L = [`Sound Garden: ${name}`, '', ...topSentences(profile, name, g2p, stepBacks), ''];
  for (const [st, title] of [['knows', 'Knows it'], ['growing', 'Still growing'], ['notMet', 'Not met yet']]) {
    if (!G[st].length) continue;
    L.push(`${title}:`);
    for (const s of G[st]) L.push(`  ${s.g}${examples[s.skill] ? ` (${examples[s.skill]})` : ''}: ${countsLine(s)}. ${reason(s, g2p)}${stepBacks[s.skill] ? ` We went back to ${q(splitSkill(stepBacks[s.skill])[0])} first.` : ''}`);
    L.push('');
  }
  return L.join('\n').trim();
};
