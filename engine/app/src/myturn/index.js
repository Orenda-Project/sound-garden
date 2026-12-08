// The two places a lesson screen gets a microphone turn. Both return null (and touch nothing) when this browser cannot record, so the screen stays exactly
// as it was. Loaded with import() only after turnOn() (flag.js) said yes. The listening model (hear.js) is loaded from here ONLY when the caller says
// `listen` (listenOn() said yes); with it off, no model, listener or matcher code is fetched.
// One turn per kind (sound, word) per sitting: ctx is made once per sitting, so ctx.myTurns counts them. Later screens keep the old buttons.
import { turn } from './turn.js';
import { micSupport } from './rec.js';
import { entry } from '../content.js';
import { play, wait, mark, has } from '../audio.js';
import { teacher } from '../teacher.js';
import { soundCheckOn } from './flag.js';
import { canCheck } from './sc-sounds.js';

// every finished My turn goes into the weakness record through ctx.log (PR 7's event path), never waiting and never blocking the lesson:
//   a word the listener confirmed -> a 'heard' event with src 'machine' (positive evidence; learner.js does not take it as proof of "knows it")
//   "I said it right" -> a 'self' event (never moves a sound); a take it did not hear, a fallback, leaving -> no event
function logResult(ctx, t, { word, pid, machine }) {
  t.done.then(out => {
    const at = Date.now();
    if (out.outcome === 'confirmed' && word && machine) ctx.log(`say:${word}`, 'say', { judged: true, correct: true, mode: 'machine', picks: [{ n: 1, ok: true, at }] });
    else if (out.outcome === 'self') ctx.log(word || `mine:${pid}`, 'say', { selfReport: true, judged: false, picks: [{ n: 1, ok: true, at }] });
  }).catch(() => {});
}

function usableMic(ctx, kind) {
  ctx.myTurns = ctx.myTurns || new Set();
  if (ctx.myTurns.has(kind)) { mark('my-turn', { step: 'skipped', kind, why: 'once-per-sitting' }); return false; }
  const s = micSupport();
  if (!s.ok) mark('my-turn', { step: 'unsupported', kind, reason: s.reason });
  else ctx.myTurns.add(kind);
  return s.ok;
}

// single sounds (meetsound.js, the "Your turn" beat): record, hear the teacher's clip then yourself, choose. No machine judgement, with ONE optional exception:
//   for ten sounds (sc-sounds.js), and only when a grown-up ticked listening AND "I heard it" (flag.js soundCheckOn(), default off), the round-2 sound checker
//   (soundcheck.js, loaded only then) may add a quiet "I heard that one". It never says "wrong", never blocks a button, and is not written to the learner's record.
//   pill and row are the screen's own "say it" pill and its tick / again buttons; they are put back (row) if there is no microphone.
export function mountSound(ctx, s, { pid, pill, row, teach }) {
  if (!usableMic(ctx, 'sound')) return null;
  // asked after the take exists; an unlisted sound or a switch that is off never reaches import('./soundcheck.js')
  const check = async take => (canCheck(pid) && (await soundCheckOn()) ? (await import('./soundcheck.js')).check(take, pid) : null);
  const t = turn({ kind: 'sound', track: ctx.track, pid, teach, check, ack: () => teacher.ack('sound'), fallback: [row] });
  s.querySelectorAll('.sm-wave:not(.mt-wave)').forEach(w => { w.hidden = true; });
  logResult(ctx, t, { pid });
  pill.replaceWith(t.el); row.hidden = true;
  return t;
}

// a whole word (blend.js, after the letters were tapped): same turn; a real word may be confirmed by the listener.
//   said and selfreport are the screen's own "I said it" button and its note; they come back if there is no microphone.
export async function mountWord(ctx, s, { word, kind, spans, said, selfreport, listen = false }) {
  if (!usableMic(ctx, 'word')) return null;
  const hear = listen ? await import('./hear.js') : null;   // the listening model: only when a grown-up switched it on
  const e = entry(word);
  const light = on => spans.forEach(x => x.classList.toggle('hl', on));
  const t = turn({
    hear, kind: 'word', track: ctx.track, word, machine: kind === 'real',   // made-up words are not judged: the model leans towards real words
    teach: () => play(`w:${word}`),
    // no red, no "wrong": the sounds one at a time under the highlighter, then the sounds slid together
    async repair() {
      for (let i = 0; e && i < e.p.length; i++) { light(false); spans[i] && spans[i].classList.add('hl'); if ((await play(`ph:${e.p[i]}`)) === false) break; await wait(300); }
      light(false);
      if (has(`w:${word}`)) { light(true); await wait(250); await play(`w:${word}`); light(false); }
    },
    async confirm() { spans.forEach(x => x.classList.add('done', 'hl')); await wait(350); light(false); await teacher.right({ kind: 'sound' }); },
    ack: () => teacher.ack('sound'),
    fallback: [said, selfreport].filter(Boolean),
  });
  logResult(ctx, t, { word, machine: kind === 'real' });
  said.hidden = true; if (selfreport) selfreport.hidden = true;
  said.before(t.el);
  if (hear) hear.preload();
  return t;
}
