// The weakness record, part 2: turn events (evidence.js) into one state per letter-sound skill: knows it / still growing / not met.
// PURE: no DOM, no database, no imports. Events in, skill records out. A skill record is a cache: it can always be rebuilt by folding the events again.
//
// Rules (PLAN-v6 5.2 and 5.3, checked against the running code; where they differ the code wins and M3-build-spec.md says so):
//  - only FIRST tries carry evidence; a later try is recorded and counted as a retry, weight 0 (the wrong cards are already shown on a second try)
//  - each answer is weighed by the guess rate stored in the event (a pick among 3 cards is right by luck 1/3 of the time); an item that cannot tell
//    (guess at or above TUNING.noEvidenceAtOrAbove) says nothing
//  - a wrong pick lowers only the skill it points at (event.mx); a pick that points at two skills at once lowers none
//  - "still growing": enough first tries on enough different local days, and the Bayesian estimate pL still low (or a person heard a miss on 2 days)
//  - "knows it": a right first try on a made-up word, a tile build or a person-heard read (real-word taps alone never), on a later local day than the sound
//    was taught (or first seen), and pL not low
//  - real words and made-up words are counted apart; patterned tapping in one sitting zeroes that sitting's taps; "self" never moves a sound
export const SKILL_SCHEMA = 1;

// EVERY NUMBER THAT SHAPES A DECISION IS HERE, and every one is an UNTUNED ASSUMPTION (marked [assumed]) until it is replayed on real children's logs.
// Changing any value changes what a stored skill record means: bump TUNING.version (and SKILL_SCHEMA), and the records are rebuilt from the events.
const freeze = o => { for (const v of Object.values(o)) if (v && typeof v === 'object') freeze(v); return Object.freeze(o); };
export const TUNING = freeze({
  version: 'p1',
  prior: 0.2,                                        // [assumed] chance a skill is known before any evidence (pL0)
  learn: 0.1,                                        // [assumed] chance of learning between two answers (pT)
  slip: { tap: 0.1, tile: 0.1, heard: 0.15 },        // [assumed] chance a child who knows the sound still answers wrong
  heardGuess: 0.1,                                   // [assumed] a word a person heard the child say is right by luck about 1 time in 10
  noEvidenceAtOrAbove: { tap: 1, tile: 0.5, heard: 1 },   // [assumed] an item whose luck-guess rate is at or above this says nothing about the skill (tiles: PLAN-v6 4.2; taps: only "cannot tell" = 1)
  weight: {                                          // multiplies the strength of one answer; 0 = recorded, never counted
    retry: 0,                                        // a later try is informed: PLAN-v6 5.2 (rule, not a guess)
    self: 0,                                         // "I said it right" never moves a sound (rule)
    hintedRight: 0,                                  // [assumed] a right answer after the app pointed at it is not independent evidence
    oralTask: 0,                                     // [assumed] "which first sound" with no print tests hearing, not letter-sound: counted at 0 until replayed
    heardWrong: 0.25,                                // [assumed] a person-heard miss is a quarter-weight note against the whole word (PLAN-v6 4.4)
    patternedTap: 0,                                 // rule: a patterned-tapping sitting counts nothing from taps
  },
  growing: { minTries: 5, minDays: 2, belowPL: 0.6, heardMissDays: 2 },   // minTries, minDays: rule (PLAN-v6 5.3.1); belowPL: [assumed] 0.6 as the plan states
  knows: { atLeastPL: 0.6 },                         // [assumed] not in the plan: "knows it" also needs pL not low, so one lucky made-up-word tap cannot do it
  pattern: { window: 20, samePosition: 14, accuracyBelow: 0.6 },   // rule (PLAN-v6 5.2): 14 of the last 20 taps in one place and under 60% right
  keep: { days: 10, rts: 9, mixups: 8 },             // how much each skill record remembers (bounds its size)
});

const KINDS = ['tap', 'tile', 'heard', 'heardWeak'];
export function emptySkill(pid, skill) {
  return {
    id: `${pid}|${skill}`, pid, skill, skillSchema: SKILL_SCHEMA, prior: TUNING.version, pL: TUNING.prior,
    by: Object.fromEntries(KINDS.map(k => [k, { n: 0, k: 0 }])),   // first tries with evidence, by evidence type (n = tries, k = right)
    real: { n: 0, k: 0 }, madeUp: { n: 0, k: 0 },                   // the same tries, split by real word / made-up word (letters and tiles count in neither)
    self: { n: 0 }, retries: 0,
    days: [], firstDay: null, lastOkDay: null,                       // local days with evidence (last TUNING.keep.days), first day seen, latest day with a right answer
    proof: { madeUp: false, tile: false, heard: false },             // has a right first try of a kind that can prove "knows it" ever happened
    heardMiss: [], mix: {}, rts: [],                                 // days a person heard a miss; {instead: {n, day}}; last first-try times (ms)
    taughtDay: null, migrated: false,
  };
}

// ---- the tapping-pattern guard ----
// Sittings (ss) whose taps looked patterned: at some point the last `window` first-try taps had >= `samePosition` in one position and < `accuracyBelow` right.
export function patternedSessions(events) {
  const P = TUNING.pattern, by = new Map(), flagged = new Set();
  for (const e of events) {
    if (e.ev !== 'tap' || (e.n || 1) !== 1 || e.to || e.ps == null || flagged.has(e.ss)) continue;
    const w = by.get(e.ss) || by.set(e.ss, []).get(e.ss);
    w.push([e.ps, !!e.ok]); if (w.length > P.window) w.shift();
    if (patternHit(w)) flagged.add(e.ss);
  }
  return flagged;
}
export function patternHit(w) {
  const P = TUNING.pattern;
  if (w.length < P.window) return false;
  const pos = new Map(); for (const [p] of w) pos.set(p, (pos.get(p) || 0) + 1);
  return Math.max(...pos.values()) >= P.samePosition && w.filter(([, ok]) => ok).length / w.length < P.accuracyBelow;
}

// ---- one answer -> updates ----
function bkt(pL, correct, g, slip, w) {
  const post = correct ? pL * (1 - slip) / (pL * (1 - slip) + (1 - pL) * g) : pL * slip / (pL * slip + (1 - pL) * (1 - g));
  const mix = pL + w * (post - pL);
  return mix + (1 - mix) * TUNING.learn;
}
// what one event says about each skill: [{ id, correct, g, w, bucket }]
export function updatesOf(e, patterned = new Set()) {
  if ((e.n || 1) !== 1 || e.to || e.ev === 'self' || !e.sk?.length) return [];
  const W = TUNING.weight, kind = e.ev, thr = TUNING.noEvidenceAtOrAbove[kind];
  let w = 1;
  if (kind === 'tap' && patterned.has(e.ss)) w = W.patternedTap;
  if (kind === 'tap' && e.it?.startsWith('oral:')) w = Math.min(w, W.oralTask);
  if (e.ok && e.hint) w = Math.min(w, W.hintedRight);
  const out = [];
  if (e.ok) { for (const [id, g] of e.sk) if (g < thr) out.push({ id, correct: true, g, w, bucket: kind }); }
  else if (kind === 'heard') { for (const [id] of e.sk) out.push({ id, correct: false, g: TUNING.heardGuess, w: W.heardWrong * w, bucket: 'heardWeak' }); }
  else for (const [id] of e.mx || []) { const g = e.sk.find(s => s[0] === id)?.[1]; if (g != null && g < thr) out.push({ id, correct: false, g, w, bucket: kind }); }
  return w > 0 ? out.filter(u => u.w > 0) : [];
}

// Apply one event to the skill records `sk` (an object id -> record, changed in place; a missing record is created). Returns the ids that changed.
export function applyEvent(sk, e, patterned = new Set()) {
  const touched = new Set(), get = id => (sk[`${e.pid}|${id}`] ||= emptySkill(e.pid, id));
  if (e.ev === 'self') { for (const [id] of e.sk || []) { get(id).self.n++; touched.add(id); } return [...touched]; }
  if ((e.n || 1) !== 1) { for (const [id] of e.sk || []) { get(id).retries++; touched.add(id); } return [...touched]; }
  for (const u of updatesOf(e, patterned)) {
    const s = get(u.id), slip = TUNING.slip[e.ev === 'heard' ? 'heard' : e.ev];
    s.pL = bkt(s.pL, u.correct, u.g, slip ?? TUNING.slip.tap, u.w);
    s.by[u.bucket].n++; if (u.correct) s.by[u.bucket].k++;
    if (e.wk === 'real' || e.wk === 'pseudo') { const c = s[e.wk === 'real' ? 'real' : 'madeUp']; c.n++; if (u.correct) c.k++; }
    if (!s.days.includes(e.day)) s.days = [...s.days, e.day].sort().slice(-TUNING.keep.days);
    if (!s.firstDay || e.day < s.firstDay) s.firstDay = e.day;
    if (e.rt != null) s.rts = [...s.rts, e.rt].slice(-TUNING.keep.rts);
    if (u.correct) {
      if (!s.lastOkDay || e.day > s.lastOkDay) s.lastOkDay = e.day;
      if (e.ev === 'tap' && e.wk === 'pseudo') s.proof.madeUp = true;
      if (e.ev === 'tile') s.proof.tile = true;
      if (e.ev === 'heard' && e.src !== 'machine') s.proof.heard = true;   // a model's "I heard it" is positive evidence but never proof of "knows it": only a person's ear is
    } else if (u.bucket === 'heardWeak' || e.ev === 'heard') { if (!s.heardMiss.includes(e.day)) s.heardMiss = [...s.heardMiss, e.day].slice(-3); }
    touched.add(u.id);
  }
  for (const [id, instead] of e.mx || []) {   // a first-try wrong pick that points at one skill: remember what was picked instead (even at weight 0: it is what the child did)
    const s = get(id), m = s.mix[instead] || { n: 0, day: e.day };
    s.mix[instead] = { n: m.n + 1, day: e.day };
    const keys = Object.keys(s.mix); if (keys.length > TUNING.keep.mixups) { keys.sort((a, b) => s.mix[a].n - s.mix[b].n || (s.mix[a].day < s.mix[b].day ? -1 : 1)); delete s.mix[keys[0]]; }
    touched.add(id);
  }
  return [...touched];
}
// Fold events (oldest first) into records, starting from `start` (an object id -> record, e.g. the rolled-up part). The input is not changed.
export function foldEvents(start, events, patterned = patternedSessions(events)) {
  const sk = structuredClone(start || {});
  for (const e of events) applyEvent(sk, e, patterned);
  return sk;
}

// ---- the three states ----
export const median = a => { if (!a.length) return null; const s = [...a].sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; };
export function classify(s) {
  const G = TUNING.growing, n = s.by.tap.n + s.by.tile.n + s.by.heard.n;
  const base = { n, pL: s.pL, days: s.days.length, rtMedian: median(s.rts) };
  if (n >= G.minTries && s.days.length >= G.minDays && (s.pL < G.belowPL || s.heardMiss.length >= G.heardMissDays)) return { ...base, state: 'growing', why: s.pL < G.belowPL ? 'low-estimate' : 'person-heard-misses' };
  const ref = s.taughtDay || s.firstDay, proof = s.proof.madeUp || s.proof.tile || s.proof.heard;
  if (proof && ref && s.lastOkDay && s.lastOkDay > ref && s.pL >= TUNING.knows.atLeastPL) return { ...base, state: 'knows', why: 'proof-on-a-later-day' };
  const why = !n ? (s.taughtDay ? 'taught-no-evidence-yet' : 'unseen') : n < G.minTries ? 'few-tries' : s.days.length < G.minDays ? 'one-day-only'
    : !proof ? 'no-made-up-or-tile-proof' : !(s.lastOkDay && ref && s.lastOkDay > ref) ? 'no-later-day-pass' : 'not-yet-sure';
  return { ...base, state: 'notMet', why };
}
export const classifyAll = skills => Object.fromEntries(Object.values(skills).map(s => [s.skill, classify(s)]));
