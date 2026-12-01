// The two places a lesson screen gets a microphone turn. Both return null (and touch nothing) when this browser cannot record, so the screen stays exactly
// as it was. Loaded with import() only after listenOn() (flag.js) said yes.
import { turn } from './turn.js';
import { micSupport } from './rec.js';
import { model } from './model.js';
import * as listen from './listen.js';
import { urlFlag } from './flag.js';
import { entry } from '../content.js';
import { play, wait, mark, has } from '../audio.js';
import { teacher } from '../teacher.js';

let tried = false;
// get the listener ready in the background: load it if the files are kept; if they are not (the test flag, or a download that failed earlier) try
// to fetch them once per visit. Never blocks, never shows an error: a turn that finds no listener is "hear yourself and choose".
export async function preload() {
  try {
    if (!(await model.installed())) {
      if (tried || navigator.onLine === false) return;
      tried = true;
      mark('my-turn', { step: 'download', flag: urlFlag() });
      await model.install();
    }
    await listen.ensure();
    mark('my-turn', { step: 'loaded', ms: listen.state().initMs });
  } catch (e) { mark('my-turn', { step: 'load-failed', why: (e && e.code) || String(e && e.message) }); }
}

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

function usableMic(kind) {
  const s = micSupport();
  if (!s.ok) mark('my-turn', { step: 'unsupported', kind, reason: s.reason });
  return s.ok;
}

// single sounds (meetsound.js, the "Your turn" beat): record, hear the teacher's clip then yourself, choose. No machine judgement.
//   pill and row are the screen's own "say it" pill and its tick / again buttons; they are put back (row) if there is no microphone.
export function mountSound(ctx, s, { pid, pill, row, teach }) {
  if (!usableMic('sound')) return null;
  const t = turn({ kind: 'sound', track: ctx.track, pid, teach, ack: () => teacher.ack('sound'), fallback: [row] });
  s.querySelectorAll('.sm-wave:not(.mt-wave)').forEach(w => { w.hidden = true; });
  logResult(ctx, t, { pid });
  pill.replaceWith(t.el); row.hidden = true;
  return t;
}

// a whole word (blend.js, after the letters were tapped): same turn; a real word may be confirmed by the listener.
//   said and selfreport are the screen's own "I said it" button and its note; they come back if there is no microphone.
export function mountWord(ctx, s, { word, kind, spans, said, selfreport }) {
  if (!usableMic('word')) return null;
  const e = entry(word);
  const light = on => spans.forEach(x => x.classList.toggle('hl', on));
  const t = turn({
    kind: 'word', track: ctx.track, word, machine: kind === 'real',   // made-up words are not judged: the model leans towards real words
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
  preload();
  return t;
}
