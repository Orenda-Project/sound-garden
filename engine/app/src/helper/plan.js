// The practice helper's choices. PURE: a profile (profile.js) and the app's own content in, a short list of steps out. No DOM, no database, no clock.
//
// env = { g2p, lexicon, options, hasClip(key), taught: Set<grapheme>, order: [skillId] (lesson order), annotate(word) -> { allKnown, chunks:[{g,p,silent}] },
//         stories: [{ lid, text, clips: [key], hearts: Set<word> }] }
// Only sounds that are "still growing" are ever chosen. A step with no clip or no material is skipped, never invented.
import { labelOf, splitSkill } from './profile.js';

export const MAX_SOUNDS = 2;
const OBSCURE = new Set(['bob', 'dan', 'pam', 'sam', 'nat', 'tat', 'kin', 'pip', 'nag', 'sap', 'vat', 'vex', 'jab', 'jot', 'fib', 'dam', 'gut', 'cot', 'cog', 'yum', 'sag', 'rid', 'nip', 'zap', 'tack', 'hid']);

// state: { runs: [{ day, skill }] } from the settings store. A sound that had helper rounds on 2 earlier days and is still growing is practised through the sound
// taught just before it in the lesson order (only if that one is taught). Returns the skill id to practise, or null.
export function stepBackFor(skill, state, today, order, taught) {
  // only rounds since the last step-back count: a step-back lasts one session, then the sound gets its own rounds again
  const mine = (state?.runs || []).filter(r => r.skill === skill), at = mine.map(r => !!r.back).lastIndexOf(true);
  const days = new Set(mine.slice(at + 1).filter(r => r.day !== today).map(r => r.day));
  if (days.size < 2) return null;
  for (let i = order.indexOf(skill) - 1; i >= 0; i--) {
    const [g] = splitSkill(order[i]);
    if (taught.has(g)) return order[i];
  }
  return null;
}

// still-growing sounds only. Sounds with a recorded wrong option first (most picks, then the lowest estimate), at most MAX_SOUNDS.
export function pickSounds(profile, state, today, env) {
  const grow = profile.sounds.filter(s => s.state === 'growing');
  grow.sort((a, b) => (b.mix[0]?.n || 0) - (a.mix[0]?.n || 0) || a.pL - b.pL || (a.skill < b.skill ? -1 : 1));
  const out = [];
  for (const s of grow) {
    if (out.length >= MAX_SOUNDS) break;
    const back = stepBackFor(s.skill, state, today, env.order, env.taught);
    if (back && out.some(o => o.skill === back)) continue;
    out.push({ skill: back || s.skill, forSkill: s.skill, stepBack: !!back, sound: s });
  }
  return out;
}

// the contrast pair: the sound and the one the learner picked instead (most picks first). Needs both letters to have a clip.
export function contrastFor(skill, mix, env) {
  const [g] = splitSkill(skill), clip = x => env.g2p[x] && env.hasClip(`ph:${env.g2p[x]}`);
  if (!clip(g)) return null;
  for (const m of mix || []) {
    const o = labelOf(m, env.g2p);
    if (o && o !== g && env.taught.has(o) && env.g2p[o] !== env.g2p[g] && clip(o)) return { a: g, b: o };
  }
  return null;
}

// words that use the sound, built only from taught sounds, with a whole-word clip. Real words first, then made-up words; short first.
export function wordsFor(skill, env) {
  const [g, p] = splitSkill(skill), out = [];
  for (const [w, e] of Object.entries(env.lexicon)) {
    if ((e.kind !== 'real' && e.kind !== 'pseudo') || !/^[a-z]+$/.test(w) || w.length < 2 || w.length > 6 || !env.hasClip(`w:${w}`)) continue;
    if (e.kind === 'real' && OBSCURE.has(w)) continue;
    if (!e.g?.includes(g) || e.p[e.g.indexOf(g)] !== p) continue;
    const r = env.annotate(w);
    if (!r.allKnown || r.chunks.length > 6 || r.chunks.some(c => c.silent) || !r.chunks.some(c => c.g === g && c.p === p)) continue;
    out.push({ w, kind: e.kind, read: !!env.options[w] });
  }
  return out.sort((a, b) => (a.kind === b.kind ? 0 : a.kind === 'real' ? -1 : 1) || a.w.length - b.w.length || (a.w < b.w ? -1 : 1));
}

// a course story that uses the sound and only taught patterns (every word is a taught sound pattern or a heart word the learner has met), with audio
export function storyFor(skill, env) {
  const [g, p] = splitSkill(skill);
  for (const st of env.stories || []) {
    if (!st.clips.some(k => env.hasClip(k))) continue;
    const words = st.text.split(/\s+/).map(t => t.replace(/^[^A-Za-z]+|[^A-Za-z]+$/g, '').toLowerCase()).filter(Boolean);
    if (!words.length || words.length > 40) continue;
    let uses = false, ok = true;
    for (const w of words) {
      const e = env.lexicon[w];
      if (!e) { ok = false; break; }
      if (e.kind === 'heart') { if (!st.hearts.has(w)) { ok = false; break; } continue; }
      const r = env.annotate(w);
      if (!r.allKnown || r.chunks.some(c => c.silent)) { ok = false; break; }
      if (r.chunks.some(c => c.g === g && c.p === p)) uses = true;
    }
    if (ok && uses) return { lid: st.lid };
  }
  return null;
}

// the steps for the chosen sounds. Fewer words per sound when two sounds share the session (about 2 minutes in all, an estimate).
export function planSession(profile, state, today, env) {
  const picks = pickSounds(profile, state, today, env), steps = [], one = picks.length === 1;
  let story = null;
  for (const pk of picks) {
    const [g] = splitSkill(pk.skill), mix = pk.stepBack ? [] : pk.sound.mix, block = [];
    const ph = env.g2p[g] && env.hasClip(`ph:${env.g2p[g]}`);
    if (ph) block.push({ type: 'hear', g, skill: pk.skill });
    const c = contrastFor(pk.skill, mix, env);
    if (c) block.push({ type: 'contrast', ...c, skill: pk.skill });
    const cand = wordsFor(pk.skill, env), nb = one ? 3 : 1, nr = one ? 2 : 1;
    const build = cand.slice(0, nb), rest = cand.filter(x => !build.includes(x) && x.read), read = (rest.length >= nr ? rest : [...rest, ...cand.filter(x => x.read && build.includes(x))]).slice(0, nr);
    for (const x of build) block.push({ type: 'build', word: x.w, kind: x.kind, skill: pk.skill });
    for (const x of read) block.push({ type: 'read', word: x.w, kind: x.kind, skill: pk.skill });
    steps.push(...block);
    story = story || storyFor(pk.skill, env);
  }
  return { picks: picks.map(({ skill, forSkill, stepBack }) => ({ skill, forSkill, stepBack })), steps, story };
}

// the settings value `helper:<pid>`: { runs: [{ day, skill }] (last 40), stepBacks: { skill: toSkill } }
export function noteRun(state, day, picks, keep = 40) {
  const s = { runs: [...(state?.runs || [])], stepBacks: { ...(state?.stepBacks || {}) } };
  for (const p of picks) {
    s.runs.push({ day, skill: p.forSkill, ...(p.stepBack ? { back: true } : {}) });
    if (p.stepBack) s.stepBacks[p.forSkill] = p.skill; else delete s.stepBacks[p.forSkill];   // the round on the sound itself clears the note
  }
  s.runs = s.runs.slice(-keep);
  return s;
}
// a step-back lasts only while the sound is still growing
export const activeStepBacks = (state, profile) => Object.fromEntries(Object.entries(state?.stepBacks || {}).filter(([k]) => profile.sounds.some(s => s.skill === k && s.state === 'growing')));
